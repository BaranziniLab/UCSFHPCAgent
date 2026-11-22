---
name: ucsf-hpc-compute
description: "Moved: use ucsf-hpc instead. This skill no longer holds instructions."
---

# ucsf-hpc-compute has moved

This skill was bundled with UCSFHPCAgent. Its content now lives in `ucsf-hpc`. Install `ucsf-hpc` from BAAM in Biorouter and use it instead.

UCSFHPCAgent was retired on 2026-11-22 and no longer calls any service. Why: It ran remote commands without the secret guard. The Developer extension is the one command runner and carries the guard. Use instead: Use the Developer extension with the ucsf-hpc skill.
