# Provenance: how this package proves nothing was altered

This replication package is sealed with a **Merkle tree + hash chain**. The seal
makes two distinct, honestly-scoped guarantees. Read this before trusting any
number in the paper.

## The two seals (and why they differ)

| Stage | What it is | What the seal proves |
|---|---|---|
| **Generation** | The 180 raw records the Grok-4.20 API returned on 2026-07-08 (`data/pilot_gen_full.jsonl`) | **Immutability.** An LLM at temperature 0.9 is *not* bit-reproducible, so the seal proves these records were **not altered since capture** — not that you can regenerate them. This is the pre-registration LOCK. |
| **Derivation** | Everything computed *from* the frozen generation: `pilot_scores.json`, the robustness re-scores, the paper numbers (the figures are drawn from them but sit outside the root) | **Reproducibility.** Given the frozen generation + this code + a compatible environment, `code/score_pilot.py` can re-derive the scores (modulo last-decimal embedding noise). `run_all.py --with-rescore` compares the baseline cluster counts only; the bootstrap intervals and the other re-scores are not compared automatically. |

Conflating the two would be an over-claim. The generation is **frozen evidence**;
the derivation is **reproducible**. The chain encodes exactly that.

## The structure

Each stage is hashed into a Merkle root over its files (leaves = per-file
SHA-256, in a fixed order: sorted by relative path; the file names are not part of
the leaf hashes, the order is). There are **five** stages, folded left to right
into a single **`artifact_root`**, the chain tip:

```
link[0]       = sha256( code_hash )
link[1]       = sha256( link[0] ‖ preregistration_hash )
link[2]       = sha256( link[1] ‖ generation_hash )      <- generation sealed here
link[3]       = sha256( link[2] ‖ scores_hash )
artifact_root = link[4] = sha256( link[3] ‖ paper_hash )
```

| Stage | Files |
|---|---|
| `code` | `code/*.py`, `code/*.json`, `scripts/*.py`, `tests/*.py` |
| `preregistration` | `data/PREREGISTRATION.md` |
| `generation` | `data/pilot_gen_full.jsonl` (file hash, record tree and the per-record re-derivation) |
| `scores` | `data/pilot_scores.json`, `data/pilot_posthoc.json`, `data/pilot_report.md`, `data/robustness/*` (the four re-scores and `ROBUSTNESS-FINDINGS.md`) |
| `paper` | `docs/paper/paper-final.pdf`, `docs/paper/paper-final.docx` |

**Not under the root:** the figures in `output/figures/` (their PNG bytes vary with
the matplotlib version; their hashes are recorded in `PROVENANCE.json` as context),
`run_all.py`, the requirements files, `README*`, `REPRODUCIBILITY.md`, this file,
the citation metadata (`CITATION.cff`, `codemeta.json`, `.zenodo.json`), `assets/`,
`docs/adr/`, `docs/community/` and `runs/`.

Changing **one byte** of any sealed file changes its stage hash, which changes
every downstream link, which changes `artifact_root`. The full tree, every leaf,
and the chain are recorded in [`PROVENANCE.json`](PROVENANCE.json).

The **generation** stage additionally re-derives each record's `record_sha256`
from its own content — `sha256(system_prompt ‖ user_prompt ‖ output_text)` — and
checks it, so the hash is tied to the bytes, not just asserted alongside them.

## Environment is context, not part of the root

`artifact_root` is deliberately **environment-independent**: the signing machine's
interpreter is recorded in `runs/<id>/manifest.json` for context but is **not** folded
into the root. That keeps the root **portable**: any reviewer on any machine recomputes
the same root. A differing interpreter is an `[INFO]` line in the verifier, never a
failure. The committed manifest was captured on the signing interpreter and does not
list the scoring libraries; the pins the scores were verified under are in
`requirements.lock` and `requirements-full.txt`, and derived scores may differ at the
last decimal under other versions.

## What the root proves, and what it does not

It proves that the sealed files are byte-identical to the files the seal was
computed from. It does not prove that the 180 records came from the API on the day
stated (nothing outside this repository timestamps them), and it does not prove
that the registration text existed in its present form before the first record was
collected: `data/PREREGISTRATION.md` is the working copy of the registered design,
and it also holds the execution state, the verdict and the amendment of 2026-07-08.
Read "pre-registered" as the author's record.

## The DOI

The Zenodo **concept DOI** `10.5281/zenodo.21445129` is the one the paper prints
in its reference to this package and the one `CITATION.cff` carries. It always
resolves to the latest version of the deposit. The sealed `runs/` manifest still
says "set at release" for the repository URL, commit and tag; it was written before
the release and is not rewritten here.

## Verify it yourself

```bash
python scripts/verify_chain.py    # exit 0 = intact, exit 1 = tampered
```

It recomputes the whole tree and chain from the on-disk files and fails loudly,
naming the drifted stage, if `artifact_root` does not match the seal. This is
proof by recomputation, not trust.
