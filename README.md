# UCSFHPCAgent

MCP helper for UCSF CHPC/SLURM job planning, queue inspection, module discovery, and guarded remote command/file-transfer workflows.

This repository is a BioRouter `.brxt` extension following the same root-manifest, Python-package, and bundled-skill convention used by `SPOKEAgent` and `UCSFOMOPAgent`.

## Tools

- `get_ucsfhpcagent_status`: show configured environment, API targets, and local command availability without revealing secrets.
- `list_ucsfhpcagent_api_targets`: list named external API bases.
- `call_ucsfhpcagent_api`: call a guarded API endpoint; write-capable HTTP methods require `allow_mutation=true`.
- `plan_ucsfhpcagent_command`: inspect whether a local command is allowlisted and what approval is needed.
- `run_ucsfhpcagent_command`: run an allowlisted command without shell expansion after explicit `allow_execute=true` approval.
- `summarize_ucsfhpcagent_resource`: summarize a JSON payload or export while preserving provenance fields.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `UCSF_HPC_HOST` | false | false | UCSF HPC login host or SSH alias |
| `UCSF_HPC_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/ucsfhpcagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/ucsfhpcagent.brxt
```

## License

Apache-2.0. See `LICENSE`.
