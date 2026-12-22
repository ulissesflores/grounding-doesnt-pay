<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. Scope of the claims, and what the seal covers

- Status: accepted
- Date: 2026-12-22

## Context

The package is cited by DOI and its provenance chain seals the code, the registration, the frozen
generation, the scores and the paper. Two independent reviews (two model families, open instructions) recomputed what they could offline: token sums per arm from the
180 records, the efficiency ratios, the caching curve, the seal and the tests. The arithmetic holds (6.8x tokens, 1.63x
clusters, 5.263 / 7.601 / 1.263 clusters per 1k input tokens, break-even near 137 reuses). It also found places where the
paper and the landing page say more than the frozen files support:

1. The abstract says C7 stays below the cheap frontier "under any prompt-caching regime constructible from these tokens";
   section 5 and the tests show C7 overtaking repeated sampling after about 137 reuses at a 0.10x read price (floor 5.425
   against 5.263). Only at the model's own 0.16x rate does the crossing vanish, and only with the English encoder: with the
   multilingual encoder C7 crosses repeated sampling after about 12 reuses (0.10x) and about 30 (0.16x), and in both C7 never
   reaches the style persona.
2. The per-idea gains (+0.19 to +0.26) are bootstrap means of a distinct-cluster count, which resampling lowers; the
   observed difference on the agglomerative view is +0.344 (161 against 99 clusters over 180 ideas) and lies outside the
   reported interval. The paper discloses the convention; the README did not carry it.
3. The "at most 1.8x the achievable clusters" ceiling is 180/99 with the English encoder; with the multilingual encoder it is
   180/66 = 2.73x and the observed gain is 2.14x (141 against 66 clusters).
4. "Token-matched" is a normalisation (clusters per input token at equal idea counts), not an experiment in which the
   cheaper arms receive the extra samples that C7's input budget would buy.
5. The treatment bundles domain text, prompt length, mode and persona, and draws on 53 source identities against 39 and 1.
   The registration calls it C7-proxy; the README had shortened it to C7 and attributed the gain to grounding.
6. The registration's validity rule asked for an ordering of the arms that holds under both clustering algorithms; the
   frozen scores record `ordering.invariant = false`. The narrower statement that C7 is below C1 per input token holds in
   all 12 uncached comparisons (four scorings, three budget units); C7 is last in 11.
7. `data/PREREGISTRATION.md` is the working copy of the registered design: it also holds the execution state, the verdict
   and the amendment of 2026-07-08, and no independent timestamp of the earlier version exists in the repository. It states
   90 ideas per arm; the run has 90 per arm and query, 180 per arm.
8. `PROVENANCE.md` described a six-stage chain that includes the figures; the code builds five stages and keeps the figures
   outside the root. It also said the paper cites the Version DOI; the paper prints the concept DOI.
9. The ten domains of the specification are all building and design fields, the ideas are in Portuguese and scored with an
   English encoder, and nothing measures quality or novelty; the paper discloses part of this, the README did not.
10. `CONTRIBUTING.md` and its four translations said 22 files are under the seal and that 3 of the 4 `data/pilot_*` files are;
    the seal holds 23 files and all 4 pilot files. The committed run manifest was captured on the signing interpreter and does
    not list the scoring libraries; its repository fields still say "set at release".
11. Track 2 compares the baseline cluster counts only; it does not compare the bootstrap intervals or the other re-scores,
   and `requirements-full.txt` does not install matplotlib, which `run_all.py` needs.

## Decision

1. **Sealed files are not changed.** The paper, the registration, the code, the generation and the scores stay byte for byte
   as sealed, so `artifact_root` and the DOI describe the same files. Defects in the paper (the abstract's caching sentence
   and its ceiling, the reading of the bootstrap intervals, the title's "token-matched") and in sealed notes (the
   registration's N and cost, "3 encoders" in the robustness note, the stripping of accented and function words in the
   domain-blind step of the scorer) need a new version.
2. **The README states the narrower reading**: the 12 comparisons, the per-idea difference as observed with the bootstrap
   means labelled, caching with its 0.10x exception, the failed ordering criterion, "token-matched" defined, the treatment
   as a bundle, and the registration described as the author's record.
3. **`PROVENANCE.md` is corrected** (five stages, what is outside the root, what the root does not prove, the concept DOI,
   the manifest), and so are the Track 2 instruction in `README.md` and `REPRODUCIBILITY.md`, the numbers in the seal rule of
   `CONTRIBUTING.md` and its translations, the docstring of `run_all.py` and the `NOTICE` (the laboratory mark). These files
   are not under the seal.
4. **The pictures are drawn from the frozen scores** by `assets/brand/make_brand.py`; `assets/brand/test_brand_numbers.py`
   recomputes the drawn numbers from the raw records and locks the claims the README derives from them. It runs in the CI.
5. **Formatting.** Eleven sealed files would be reformatted by `ruff format`; they stay as they are, and the CI runs
   `ruff check` only. New files are formatted.

## Alternatives considered

- **Edit the paper and re-seal now.** Rejected: the DOI and the chain point at the sealed bytes; a correction belongs in a
  new version with its own DOI.
- **Keep the README as the paper's abstract.** Rejected: the abstract's caching sentence is contradicted by its own
  section 5.
- **Show the bootstrap means as the headline gain.** Rejected: they are not the quantity the counts show; the observed
  difference is the primary figure and the bootstrap means are labelled.

## Consequences

- Readers of the README get the narrow reading; readers of the paper get the sealed text, with the differences listed here.
- The next version corrects the abstract, restates the intervals (resampling at the call level, clustering refit in each
  replicate), renames the finding, publishes the registration and the amendment as separate, timestamped documents, and
  extends Track 2 to compare every reported analysis.

## Update 2026-12-22

The accent-folding issue of the domain-blind filter is recorded in `ERRATA.md`, with a dated re-score in `data/amendment-2026-12-22/` that leaves the frozen scores untouched. The original checksums of run `20260719T201522Z` are preserved for verification against its original files. Run `20261222T205020Z` adds the amendment files, and run `20261222T212948Z` adds the minimal-stopword re-score. The accompanying corrections to `ERRATA.md` and the README are outside the seal.
