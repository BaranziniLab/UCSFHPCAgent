---
name: ucsf-hpc-compute
description: Use UCSFHPCAgent when working with UCSF HPC/SLURM data, APIs, local tools, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# UCSFHPCAgent Skill

Use this extension to plan and inspect UCSF HPC jobs. Remote execution and cancellation require explicit approval and should preserve job IDs and paths.

## Operating rules

- Start with `get_ucsfhpcagent_status` to confirm configured API targets, optional credentials, and command availability.
- Use `list_ucsfhpcagent_api_targets` before constructing API paths.
- Prefer read-only `GET` API calls while exploring.
- Do not use mutation-capable API methods unless the user explicitly approves the exact platform, resource, and expected side effect.
- Use `plan_ucsfhpcagent_command` before local or remote execution.
- Do not run `run_ucsfhpcagent_command` unless the user has approved the exact command, arguments, working directory, and side effects.
- Preserve accession IDs, DOIs, PMIDs, PMCID, versions, timestamps, file paths, command lines, and URLs in final reports.
- Never print API tokens, passwords, bearer headers, cookies, SSH keys, or session secrets.
