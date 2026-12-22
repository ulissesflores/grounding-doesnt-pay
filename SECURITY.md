# Security policy

This repository is a pre-registered replication package with a hash-chained provenance record. It runs no service and accepts no user data, and no key or secret is stored in it. The replay uses only frozen records; the frozen pilot harness `code/run_pilot_c1c7.py`, which is not part of the replay, can read an OpenRouter or Cerebras API key from the environment of whoever runs it.

## What counts as a security issue here

- A way to make the integrity check (`python scripts/verify_chain.py`) pass on altered content, or fail on unaltered content.
- Code in `code/`, `scripts/`, `tests/` and `run_all.py` that executes untrusted input, writes outside the paths it documents, or overwrites a frozen file.
- A vulnerable dependency (see the requirements files) that matters for running the code.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/grounding-doesnt-pay/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (`data/PREREGISTRATION.md`, `PROVENANCE.json` and `output/`) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the latest tagged release and the main branch is maintained, and only for the issues above.
