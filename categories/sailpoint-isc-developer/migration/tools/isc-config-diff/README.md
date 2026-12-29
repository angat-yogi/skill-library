# ISC configuration inventory diff

An offline, read-only MCP prototype for comparing **normalized** inventories supplied by an authorized user. It returns object status, changed JSON paths, and review prompts, without emitting configuration values. Object names and field paths can still be sensitive. It does not connect to tenants, ingest raw ConfigHub exports, infer mappings, generate a migration plan, or perform a deployment. It is not a substitute for SailPoint's ConfigHub draft/preview or expert review.

## Input contract

Each input is a JSON object shaped as `{"complete": false, "objects": [{"type": "ROLE", "name": "Example", "config": {"enabled": false}}]}`. Normalize exports yourself after reviewing their schema, using matching business names and object types across tenants. `complete` is a user assertion, not validated. A target-only entry never recommends deletion. Renames appear as separate objects. Arrays are order-sensitive. Missing objects in incomplete snapshots are labeled as uncertain. Reject duplicates rather than guessing identity. Inputs are limited to 500 objects and 1 MB per snapshot; up to 100 paths per object are returned.

The caller must use an approved environment for tenant data. No credentials should be supplied; do not place real exports in this public repository. Keys, paths, and names may disclose configuration even though values are omitted. Tool output contains advisory prompts only; it cannot determine access impact, dependencies, or safety exhaustively. Input handling and memory consumption are not production-hardened for hostile or exceptionally deep JSON.

## Run

Install `requirements.txt` in an isolated Python environment and start `python server.py` as a local MCP stdio server. Call `compare_inventories` with `source` and `target` objects matching the contract. Hosting and MCP Market Hub deployment have not been configured or security-tested. Do not expose this server publicly without appropriate authentication, authorization, isolation, and data handling.
