# File transfer without bulk model content

Use only the bundled hosted connection. Never read a local file. Ask the user to upload an authorized file through the NetConverter web app.

The hosted `list_source_files(limit, cursor)` returns uploaded records visible to
the account. Names may be clipped or masked and duplicates can exist; select a
stable `file_id`, not a guessed server path. `start_prescan` rechecks ownership,
input support and limits. Neither listing proves that a file is a supported
configuration. Keep local discovery and server discovery distinct; connecting the
hosted service alone does not give it access to a customer's Mac folder.

## Reports and downloads

Keep the selected job and revision bound to the request. Use the authenticated NetConverter web app for authorized downloads. Never invent links, return whole files in chat or repeat a job to recover an artifact.
