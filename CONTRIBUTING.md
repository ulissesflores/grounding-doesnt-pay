# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This is a research repository whose published numbers are sealed, so a few rules differ from an ordinary project.

## Setup

```bash
pip install -r requirements.txt   # Python 3.11 or 3.12
python run_all.py
pip install ruff   # only for the lint step of the gate
```

## The gate

Every change must leave all of these green (they are what the CI runs):

```bash
python scripts/verify_chain.py && \
python tests/test_paper_numbers.py && \
python scripts/make_figures.py && \
ruff check .
```

## Rules

1. **Every published number is asserted by a test.** If a number changes, change the test and say why in the pull request. New functionality (a script, a check, an analysis) comes with a test in `tests/`, added in the same pull request; the CI runs the suite on every pull request.
2. **Never edit a frozen file.** Frozen: `data/PREREGISTRATION.md`, `data/pilot_*`, `data/robustness/`, `PROVENANCE.json`, `output/`, `docs/paper/paper-final.*`. A correction goes in a dated erratum or a new version, never in place.
3. **Check the seal before and after your change** with `python scripts/verify_chain.py`. Files under the seal: 23, recorded in `runs/20260719T201522Z/chain.json`. Under the seal: `code/`, `scripts/` and `tests/` (Python and JSON files), `data/PREREGISTRATION.md`, `data/pilot_*`, `data/robustness/`, `docs/paper/paper-final.*`. Frozen by this rule only, so a change there would not make the check fail: `PROVENANCE.json` (files sealed: 0 of 1), `output/` (files sealed: 0 of 2); `.github/` and the community files are outside it; if a sealed file must change, say so in the pull request, because it needs a new seal and a new version.
4. **No private data.** No personal paths, tokens or private e-mail addresses; the author's public metadata is the only exception.
5. **Decisions go in an ADR** (`docs/adr/`), numbered and dated, never rewritten.

## Welcome

A command from the documentation that fails; an integrity check that fails on an unmodified copy; a published number that does not match its output; a dependency problem; a scientific or editorial disagreement, as a public issue.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under Apache-2.0 for code and CC-BY-4.0 for text and data, as stated in `NOTICE`.

## Security

Report vulnerabilities privately; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
