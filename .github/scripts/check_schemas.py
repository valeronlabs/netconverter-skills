#!/usr/bin/env python3
"""Validate plugin manifests against the vendored schemas in ``.github/schemas``. Offline.

The portable ZIP must validate as it is. The OpenAI ZIP carries the sign-in
extension that OpenAI documents on the server entry, which the Agent Plugins MCP
schema does not allow; only that one key is set aside before validating it.
"""
import argparse
import json
from pathlib import Path
import zipfile

from jsonschema.validators import validator_for
from referencing import Registry

SCHEMAS = Path(__file__).resolve().parents[1] / "schemas/agent-plugins-1.0.0"
CLAUDE_SCHEMAS = SCHEMAS.parent / "claude-code"
SCHEMA_FILES = {"plugin": SCHEMAS / "plugin.schema.json", "mcp": SCHEMAS / "mcp.schema.json",
                "claude-plugin": CLAUDE_SCHEMAS / "plugin.schema.json",
                "claude-marketplace": CLAUDE_SCHEMAS / "marketplace.schema.json"}


def errors(kind, document):
    """Messages for ``document`` against the vendored schema ``kind`` (see SCHEMA_FILES)."""
    schema = json.loads(SCHEMA_FILES[kind].read_text())
    validator = validator_for(schema)
    validator.check_schema(schema)
    # An empty registry: a remote $ref is an error, never a download.
    return [message for error in validator(schema, registry=Registry()).iter_errors(document)
            for message in explain(error)]


def explain(error):
    """The messages of the one ``oneOf`` branch whose type matched, else the error's own."""
    branches = {}
    for sub in error.context or ():
        branches.setdefault(sub.schema_path[0], []).append(sub)
    fits = [subs for subs in branches.values() if not any(s.validator == "const" for s in subs)]
    return [sub.json_path + ": " + sub.message for sub in (fits[0] if len(fits) == 1 else [error])]


def without_openai_extension(mcp):
    return {**mcp, "mcpServers": {
        name: {key: value for key, value in server.items()
               if not (key == "extensions" and set(value) == {"com.openai"})}
        for name, server in mcp["mcpServers"].items()}}


def check(directory):
    directory = Path(directory)
    artifacts = json.loads((directory / "release-manifest.json").read_text())["plugin"]["artifacts"]
    market = artifacts["marketplace"]
    packages = (("portable", artifacts["portable"], ""), ("openai", artifacts["openai"], ""),
                ("openai", market, "plugins/openai/"))
    problems = []
    for variant, name, prefix in packages:
        with zipfile.ZipFile(directory / name) as archive:
            for kind, member in (("plugin", "plugin.json"), ("mcp", "mcp.json")):
                document = json.loads(archive.read(prefix + member))
                if variant == "openai" and kind == "mcp":
                    document = without_openai_extension(document)
                problems += [name + "!" + prefix + member + ": " + message
                             for message in errors(kind, document)]
    if problems:
        raise ValueError("schema validation failed:\n" + "\n".join(problems))
    return len(packages)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory")
    print("Schemas valid: " + str(check(parser.parse_args().directory)) + " packaged manifest pairs")
