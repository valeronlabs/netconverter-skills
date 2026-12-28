#!/usr/bin/env python3
"""Check a published toolkit tree and, with --assets, its release downloads. Offline.

    python .github/scripts/check_distribution.py [TREE] [--assets DIR] [--accept-openai-signin]

Covers manifests against the vendored schemas, the hosted connection, versions, skill
folders, relative links, a secret scan, checksums and archive contents. It reports every
problem it finds and exits 1 if there is any. External links are not fetched.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote
import zipfile

sys.dont_write_bytecode = True
import check_schemas  # noqa: E402
import yaml  # noqa: E402

# The documented hosted connection. The client ID is a public OAuth identifier, not a secret.
HOSTED_URL = "https://api.netconverter.ai/mcp/v1/"
CLAUDE_OAUTH = {"clientId": "RjSv1z2Gms6iS96s", "callbackPort": 33418}
OPENAI_SIGNIN = {"com.openai": {"auth": {
    "type": "oauth", "client": {"mode": "cimd"},
    "authorizationUrl": "https://clerk.netconverter.ai/oauth/authorize",
    "tokenUrl": "https://clerk.netconverter.ai/oauth/token"}}}
SERVERS = {
    "plugins/claude/.mcp.json": {"type": "http", "url": HOSTED_URL, "oauth": CLAUDE_OAUTH},
    "plugins/openai/mcp.json": {"type": "streamable-http", "url": HOSTED_URL, "extensions": OPENAI_SIGNIN},
    "plugins/portable/mcp.json": {"type": "streamable-http", "url": HOSTED_URL},
}
OPENAI_MCP = "plugins/openai/mcp.json"
OPENAI_MARKETPLACE = ".agents/plugins/marketplace.json"
# Every manifest and its schema. None: no published schema, checked by hand below.
MANIFESTS = {
    ".claude-plugin/marketplace.json": "claude-marketplace",
    OPENAI_MARKETPLACE: None,
    "plugins/claude/.claude-plugin/plugin.json": "claude-plugin",
    "plugins/claude/.mcp.json": None,
    "plugins/openai/plugin.json": "plugin",
    OPENAI_MCP: "mcp",
    "plugins/portable/plugin.json": "plugin",
    "plugins/portable/mcp.json": "mcp",
}
MANIFEST_NAMES = {"plugin.json", "marketplace.json", "mcp.json", ".mcp.json"}
SUMS, RECORD = "SHA256SUMS.txt", "release-manifest.json"
MAX_UNPACKED = 64 * 1024 * 1024

# One list for this check and for the publisher's leak scan.
SECRETS = [
    r"\bgh[pousr]_[A-Za-z0-9]{20,}", r"\bgithub_pat_[A-Za-z0-9_]{20,}",
    r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b", r"\bnck_live_[A-Za-z0-9]+",
    r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}", r"\b[sr]k_(?:live|test)_[A-Za-z0-9]{16,}",
    r"\bxox[abprs]-[A-Za-z0-9-]{10,}", r"\bAIza[0-9A-Za-z_-]{35}\b",
    r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----", r"\bnpm_[A-Za-z0-9]{36}\b",
    r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}",   # JWT
    r"(?i)\b(?:aws_secret_access_key|client_secret|api[_-]?key|password|passwd)\b"
    r"[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9/+_=-]{12,}",
]
SECRET_RE = [re.compile(p) for p in SECRETS]
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
FENCE = re.compile(r"^( {0,3})(```+|~~~+).*?^ {0,3}\2[`~]*[ \t]*$", re.S | re.M)
CODE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)")  # inline code on one line
LINK = re.compile(r"\]\(\s*(<[^>]*>|[^)\s]+)")
REFERENCE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)", re.M)
HTML_LINK = re.compile(r"<(?:a|img)\s(?:[^>]*\s)?(?:href|src)=[\"']([^\"'>]+)", re.I)
SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:|//")


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def read_tree(root, errors):
    """path -> bytes for every file outside .git. Symlinks are refused, never followed."""
    files = {}
    for folder, dirs, names in os.walk(root):
        here = Path(folder)
        for name in sorted(dirs + names):
            if (here / name).is_symlink():
                errors.append((here / name).relative_to(root).as_posix() + ": symlink refused")
        dirs[:] = sorted(d for d in dirs if not (here / d).is_symlink()
                         and not (here == root and d == ".git"))
        for name in sorted(names):
            path = here / name
            if path.is_file() and not path.is_symlink() and not (here == root and name == ".git"):
                files[path.relative_to(root).as_posix()] = path.read_bytes()
    return files


def load_json(files, errors):
    def unique(pairs):
        if len({key for key, _ in pairs}) != len(pairs):
            raise ValueError("duplicate key")
        return dict(pairs)

    out = {}
    for path, raw in files.items():
        if path.endswith(".json"):
            try:
                out[path] = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
            except ValueError as exc:
                errors.append(path + ": invalid JSON (" + type(exc).__name__ + ")")
    return out


def servers(document):
    value = document.get("mcpServers") if isinstance(document, dict) else None
    return value if isinstance(value, dict) else {}


def check_manifests(files, documents, accept_openai_signin, errors, warnings):
    for path in sorted(set(files) - set(MANIFESTS)):
        if PurePosixPath(path).name in MANIFEST_NAMES:
            errors.append(path + ": manifest this check does not know; add it to MANIFESTS")
    for path, kind in MANIFESTS.items():
        if path not in files:
            errors.append(path + ": manifest missing")
            continue
        if path not in documents:
            continue  # invalid JSON, already reported
        document = documents[path]
        if path in SERVERS and servers(document) != {"netconverter": SERVERS[path]}:
            errors.append(path + ": MCP server differs from the documented URL and sign-in settings")
        if kind:
            found = check_schemas.errors(kind, document)
            # Only the exact documented object, in this one file, and only when asked.
            if (found and path == OPENAI_MCP and accept_openai_signin
                    and servers(document) == {"netconverter": SERVERS[path]}
                    and not check_schemas.errors(kind, check_schemas.without_openai_extension(document))):
                warnings.append(path + ": does not validate against the schema it declares, only because"
                                " of the sign-in settings OpenAI documents (accepted)")
            else:
                errors.extend(path + ": schema: " + message for message in found)
    for path, parent, manifest in ((".claude-plugin/marketplace.json", "claude", ".claude-plugin/plugin.json"),
                                   (OPENAI_MARKETPLACE, "openai", "plugin.json")):
        document = documents.get(path)
        entries = document.get("plugins") if isinstance(document, dict) else None
        if not isinstance(entries, list) or len(entries) != 1 or not isinstance(entries[0], dict):
            errors.append(path + ": must list exactly one plugin")
            continue
        folder = "plugins/" + parent
        source = "./" + folder if parent == "claude" else {"source": "local", "path": "./" + folder}
        plugin = documents.get(folder + "/" + manifest)
        if entries[0].get("source") != source:
            errors.append(path + ": plugin source is not ./" + folder)
        if not isinstance(plugin, dict) or entries[0].get("name") != plugin.get("name"):
            errors.append(path + ": plugin name differs from " + folder + "/" + manifest)


def check_versions(files, documents, version, errors):
    named = ["PUBLICATION.json"] + [p for p in MANIFESTS if p.endswith("/plugin.json")]
    for path in named:
        document = documents.get(path)
        if not isinstance(document, dict) or document.get("version") != version:
            errors.append(path + ": version is not " + version)
    for path, raw in files.items():
        if PurePosixPath(path).name == "VERSION" and raw.decode("utf-8", "replace").strip() != version:
            errors.append(path + ": version is not " + version)


def check_skills(files, record, errors):
    bundled = record["plugin"]["skills"]
    roots = {"skills/": record["skills"], **{"plugins/" + p + "/skills/": bundled
                                             for p in ("claude", "openai", "portable")}}
    for base, expected in roots.items():
        present = {path[len(base):].split("/")[0] for path in files if path.startswith(base)}
        for name in sorted(present ^ set(expected)):
            errors.append(base + name + ": " + ("not in " + RECORD if name in present else "missing"))
        for name in sorted(present):
            folder = base + name + "/"
            # A plugin carries its legal files once, at its root; a standalone skill has its own.
            for required in ("SKILL.md", "VERSION") + (("LICENSE", "NOTICE") if base == "skills/" else ()):
                if folder + required not in files:
                    errors.append(folder + required + ": missing")
            if folder + "SKILL.md" not in files:
                continue
            label = folder + "SKILL.md: front matter: "
            match = FRONT.match(files[folder + "SKILL.md"].decode("utf-8", "replace"))
            try:
                front = yaml.safe_load(match.group(1)) if match else None
            except yaml.YAMLError:
                front = None
            if not isinstance(front, dict):
                errors.append(label + "missing or invalid")
                continue
            if front.get("name") != name or not re.fullmatch(r"[a-z0-9-]{1,64}", name):
                errors.append(label + "name does not match the folder")
            description = front.get("description")
            if not isinstance(description, str) or not 1 <= len(description) <= 1024:
                errors.append(label + "description must be 1 to 1024 characters")
            if front.get("license") != "Apache-2.0":
                errors.append(label + "license is not Apache-2.0")
            metadata = front.get("metadata")
            if not isinstance(metadata, dict) or not re.fullmatch(r"\d+\.\d+\.\d+", str(metadata.get("version"))):
                errors.append(label + "metadata.version missing")


def anchors(text):
    """GitHub heading anchors plus explicit id/name attributes."""
    out, seen = set(re.findall(r"<[^>]*\b(?:id|name)=[\"']([^\"']+)", text)), {}
    for heading in re.findall(r"^ {0,3}#{1,6}[ \t]+(.+?)[ \t#]*$", FENCE.sub("", text), re.M):
        heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).strip().replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        out.add(slug + ("-" + str(count) if count else ""))
    return out


def check_links(files, errors):
    folders = {str(parent) for path in files for parent in PurePosixPath(path).parents}
    texts = {p: raw.decode("utf-8", "replace") for p, raw in files.items() if p.endswith(".md")}
    for path, text in sorted(texts.items()):
        body = CODE.sub(" ", FENCE.sub("", text))  # a space: joined text could hide a key from redaction
        for link in LINK.findall(body) + REFERENCE.findall(body) + HTML_LINK.findall(body):
            link = link.strip("<>")
            if SCHEME.match(link):
                continue
            target, _, fragment = link.partition("#")
            target = unquote(target)
            resolved = path if not target else os.path.normpath(
                str(PurePosixPath(path).parent / target)).replace(os.sep, "/")
            skill = re.match(r"(?:plugins/[^/]+/)?skills/[^/]+/", path)
            if target.startswith("/") or resolved.startswith("..") or (
                    skill and not (resolved + "/").startswith(skill.group())):
                errors.append(path + ": link leaves its folder: " + link)
            elif resolved not in files and resolved not in folders:
                errors.append(path + ": link target missing: " + link)
            elif fragment and resolved in texts and unquote(fragment) not in anchors(texts[resolved]):
                errors.append(path + ": link anchor missing: " + link)


def secret_lines(raw):
    """Line numbers with a possible secret; NUL bytes dropped so UTF-16 text is read too."""
    return [number for number, line in enumerate(raw.replace(b"\0", b"").decode("latin-1").splitlines(), 1)
            if any(pattern.search(line) for pattern in SECRET_RE)]


def read_sums(raw, errors):
    sums = {}
    for number, line in enumerate(raw.decode("utf-8", "replace").splitlines(), 1):
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9][A-Za-z0-9._-]*)", line)
        if not match or match.group(2) in sums:
            errors.append(SUMS + ":" + str(number) + ": invalid or duplicate entry")
        else:
            sums[match.group(2)] = match.group(1)
    return sums


def check_sums(files, record, errors):
    sums = read_sums(files.get(SUMS, b""), errors)
    listed = {name: value for name, value in sums.items() if name != RECORD}
    if listed != record["assets"] or RECORD not in sums:
        errors.append(SUMS + ": differs from the assets in " + RECORD)
    wanted = {name + ".zip" for name in record["skills"]} | set(record["plugin"]["artifacts"].values())
    for name in sorted(wanted - set(sums)):
        errors.append(SUMS + ": no entry for " + name)
    for name, value in sums.items():
        if name in files and sha256(files[name]) != value:
            errors.append(name + ": SHA-256 differs from " + SUMS)
    return sums


def read_archive(name, raw, errors):
    """member -> bytes, or None when the archive is unsafe or damaged. Nothing is written."""
    out, total = {}, 0
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            for info in archive.infolist():
                member, parts = info.orig_filename, PurePosixPath(info.orig_filename).parts
                if (not member or member.startswith("/") or ".." in parts or "\\" in member
                        or ":" in member or re.search(r"[\x00-\x1f\x7f]", member)):
                    raise ValueError("unsafe member path")
                if info.is_dir() or (info.external_attr >> 16) & 0o170000 not in (0, 0o100000):
                    raise ValueError("member is not a regular file")
                if member in out:
                    raise ValueError("duplicate member")
                total += info.file_size
                if info.flag_bits & 1 or total > MAX_UNPACKED:
                    raise ValueError("encrypted or oversized member")
                if info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                    raise ValueError("unsupported compression")
                # Bounded: read() without a size unpacks everything, whatever size is declared.
                with archive.open(info) as stream:
                    out[member] = stream.read(info.file_size + 1)  # also verifies the CRC
    except (ValueError, OSError, EOFError, RuntimeError, NotImplementedError,
            zipfile.BadZipFile, zipfile.zlib.error) as exc:
        errors.append(name + ": archive refused: " + (str(exc) if type(exc) is ValueError else type(exc).__name__))
        return None
    return out


def check_assets(files, record, sums, folder, errors):
    assets = {}
    for path in sorted(Path(folder).iterdir()):
        if path.is_symlink() or not path.is_file():
            errors.append("release asset " + path.name + ": not a regular file")
        else:
            assets[path.name] = path.read_bytes()
    for name in sorted(set(assets) ^ (set(sums) | {SUMS})):
        errors.append("release asset " + name + ": " + ("not in " + SUMS if name in assets else "missing"))
    if assets.get(SUMS) != files.get(SUMS):
        errors.append("release asset " + SUMS + ": differs from this repository")
    artifacts = record["plugin"]["artifacts"]
    prefixes = {artifacts[kind]: "plugins/" + kind + "/" for kind in ("claude", "openai", "portable")}
    prefixes[artifacts["marketplace"]] = ""
    packed = set()
    for name, raw in assets.items():
        if name in sums and sha256(raw) != sums[name]:
            errors.append("release asset " + name + ": SHA-256 differs from " + SUMS)
        if not name.endswith((".zip", ".skill")):
            continue
        members = read_archive("release asset " + name, raw, errors)
        for member, body in (members or {}).items():
            path = prefixes.get(name, "skills/") + member
            packed.add(path)
            if files.get(path) != body:
                errors.append("release asset " + name + "!" + member + ": differs from this repository")
            errors.extend("release asset " + name + "!" + member + ":" + str(n) + ": possible secret (redacted)"
                          for n in secret_lines(body))
    for path in sorted(files):
        if path.startswith(("skills/", "plugins/", ".agents/", ".claude-plugin/")) and path not in packed:
            errors.append(path + ": not in any release archive")


def check(tree, assets=None, accept_openai_signin=False):
    """(errors, warnings) for a tree and, when given, the folder of its release downloads."""
    errors, warnings = [], []
    files = read_tree(Path(tree), errors)
    for path, raw in files.items():
        errors.extend(path + ":" + str(n) + ": possible secret (redacted)" for n in secret_lines(raw))
    documents = load_json(files, errors)
    check_manifests(files, documents, accept_openai_signin, errors, warnings)
    check_links(files, errors)
    record = documents.get(RECORD)
    try:
        version = record["version"]
        if not (isinstance(version, str) and isinstance(record["assets"], dict)
                and set(record["plugin"]["artifacts"]) == {"claude", "openai", "portable", "marketplace"}
                and all(isinstance(n, str) for n in record["skills"] + record["plugin"]["skills"]
                        + list(record["plugin"]["artifacts"].values()))):
            raise ValueError
    except (KeyError, TypeError, ValueError):
        errors.append(RECORD + ": missing or malformed; versions, skills, hashes and archives not checked")
        return errors, warnings
    check_versions(files, documents, version, errors)
    check_skills(files, record, errors)
    sums = check_sums(files, record, errors)
    if assets is not None:
        check_assets(files, record, sums, assets, errors)
    return errors, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("tree", nargs="?", default=".")
    parser.add_argument("--assets", help="folder with the release downloads of this version")
    parser.add_argument("--accept-openai-signin", action="store_true",
                        help="warn, not fail, for OpenAI's documented sign-in object in " + OPENAI_MCP)
    args = parser.parse_args(argv)
    errors, warnings = check(args.tree, args.assets, args.accept_openai_signin)
    actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for level, lines in (("warning", warnings), ("error", errors)):
        for line in lines:
            line = re.sub(r"[\x00-\x1f\x7f]", "?", line)
            for pattern in SECRET_RE:  # a link or a schema message can quote the file
                line = pattern.sub("<redacted>", line)
            print("::" + level + "::" + line.replace("%", "%25") if actions else level.upper() + ": " + line)
    print("archives: " + ("checked" if args.assets else "NOT CHECKED (no --assets)"))
    print(str(len(errors)) + " error(s), " + str(len(warnings)) + " warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
