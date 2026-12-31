# Troubleshooting NetConverter MCP

Phrase errors to the user plainly, keep credentials out of chat, and do not
retry a refusal in a loop. Current details:
the troubleshooting page in the NetConverter documentation.

## Connection and access

Check whether the bundled NetConverter connection is enabled in Claude.
Use Claude’s OAuth sign-in only when authentication is required. Never read
local secrets or request them in chat. Nothing answers until NetConverter has
approved the account: when a refusal says the account is waiting for approval,
tell the user so and do not retry. For any other refusal, stop and ask the user
to verify the selected organization and access with their administrator.
Keep the same connection and account.

## Tools present but refusing

- **No prescan yet.** If exposed, use `list_source_files` to identify an authorized upload and `start_prescan` with the selected file ID. Otherwise use the NetConverter web app.
- **Missing artifacts.** Check the selected job in the authenticated web app. Preserve any verified receipts and do not rerun the migration.

- **Write or guided tools missing, or refused as disabled.** Tool absence alone
  does not establish a tenant denial. Discover the exact current tools and call
  `get_account`. Compare the write gate,
  policy lookup status, view and approval capability. If account writes are enabled
  but the client catalog is stale, refresh that connection's tools using its
  supported control, then rediscover once. Retain the existing job and revision;
  reconcile an uncertain write before retrying it. If ordinary submission is
  supported and portal review is disabled, finish choices and approval in chat,
  then continue through `submit_conversion`, results and authorized files from the web app. If policy is
  unavailable, report service recovery; do not invent a missing tenant grant.
  Only an actual disabled/unsupported contract or unresolved compatibility gap
  warrants the supported editor/upgrade alternative. Never widen a view, change
  permissions, switch accounts or bypass a refusal to recover a capability.
- **Upload needs confirmation, or was declined.** Obtain any missing user
  authorization covering that exact upload before retrying. Reuse an explicit
  authorization already given; never manufacture a token or answer a human
  approval ceremony yourself. A decline is final. A server-approved conversion
  receipt does not require a repeated confirmation prompt for the same request.
- **Invalid arguments.** Re-read the tool's schema from the server. Remove
  fields you guessed. Do not invent vendor codes.
- **Local dispatch error such as `TypeError: ... is not a function`.** This
  does not establish a NetConverter outage or permission refusal. Discover the
  exact callable identifier and schema exposed in this conversation; do not
  construct a function name from the plugin's display name or reuse another
  client's namespace. Distinguish the main connection from similarly named
  test connections. If no server request was dispatched, invoke the authorized
  operation through the discovered tool once. If dispatch is uncertain, first
  reconcile the existing revision/job receipt; never repeat a proposal or queue
  new work merely to recover a client error. Report a missing callable as a
  client compatibility gap, without changing permissions or switching identity.
- **Too many requests / daily budget reached.** Pause, tell the user, and resume
  later. Don't retry in a loop.
- **Job not found.** Unknown, foreign and unselected jobs all look the same.
  Re-check with `list_jobs`; give `job_id` explicitly for non-conversion jobs.
- **Document changed since you read it** (guided migration). Re-read with
  `get_decision_document`, redo the change with the user, and use the new
  `sha256` in the next call.
- **Stale decision/mapping cursor.** Refresh the decision overview or restart
  mapping questions without a cursor. Keep job, view, limits and revision/hash
  consistent; never splice old pages into the refreshed result.
- **`approval_required`, pending, expired, revoked or stale review.** Follow the
  advertised server review workflow. A chat yes or native confirmation is not
  a verified receipt. If the client lacks the receipt fields, explain the
  upgrade/human-workflow gap; do not retry without them.
- **Unsupported file policy, oversize upload or ZIP prescan refused.** Respect
  the negotiated limit, vendor, selected scope and job-type contract. Selected
  Check Point/FMC ZIP prescans need compatible file-ID client/server support;
  other bundles or older transports may not support them. Do not paste, split,
  rename or automatically switch job types to bypass the refusal.
- **Explicit export absent or refused.** Use supported authenticated file/editor
  access, or report unavailability. Do not assemble a document from summaries.
  A revision/hash conflict requires reconciliation, not a latest-revision retry.

## Results that look wrong

- **Names look like tokens / addresses look like `<ip>`.** Expected in masked
  or stricter views. Long mapping names can also be tokenized in default view.
  Use returned identifiers and option values unchanged in later calls.
- **"Not available" for a target, report or section.** That artifact was not
  produced for this job (blocked, validate-only, unfinished). Say so.
- **`digest_truncated`, `truncated` or `data_quality` other than `full`.** Read
  the advertised sections/pages needed for the question, or disclose incomplete
  evidence. Missing warnings in a partial digest do not establish their absence.
- **Evidence identifies another job.** Set that result aside and retain the
  mismatch. Reconcile the explicit request, returned binding and artifact
  provenance; do not substitute a similar earlier job or count its warnings.
- **`NEEDS REVIEW` or `BLOCKED`.** A result, not an error. Use `get_evidence`,
  then the report.
- **Unsupported vendor or path.** Say so and name the
  supported-paths page on the NetConverter website. Never rename a file or
  vendor to force detection.

## Asking for help

Share the client version, OS, the operation, the safe error text and the job
id through the user's normal NetConverter support channel. Remove credentials
and customer data first.
