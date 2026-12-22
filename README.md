<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="In this pilot a domain spec in the prompt yields the fewest clusters per input token: 1.263 against 5.263 for repeated sampling and 7.601 for style personas." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![code license: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![paper license: CC BY 4.0](https://img.shields.io/badge/paper%20%26%20figures-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![ci](https://github.com/ulissesflores/grounding-doesnt-pay/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21445129.svg)](https://doi.org/10.5281/zenodo.21445129)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18543/badge)](https://www.bestpractices.dev/projects/18543)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** The registered domain-blind filter compared accented words against an unaccented stop list. Re-scored with accent folding the verdict holds, but the total uses needed for C7 to overtake repeated sampling drop from about 137 to about 67 (agglomerative clustering, English encoder, 0.10x read price), and the C7 cluster counts rise (161 -> 166 agglomerative, 9 -> 13 HDBSCAN). The published numbers below are the registered ones; see [`ERRATA.md`](ERRATA.md). The correction of the same day also limits two claims below: C7 stays below the style persona at any number of total uses under agglomerative clustering and under HDBSCAN with the multilingual encoder, but not under HDBSCAN with the English encoder (C2 has 2 clusters there and C7 passes it after 2 to 3 total uses), and the per-proposal gain no longer reverses under HDBSCAN with the English encoder.

> [!IMPORTANT]
> **Finding.** In a frozen pilot (one model, two creative queries, 180 ideas per arm), putting a domain specification in the prompt cost **6.8x** the input tokens of plain repeated sampling and bought **1.63x** the clusters with the English encoder (161 against 99). Per 1k input tokens that is **1.263** clusters, against **5.263** for repeated sampling and **7.601** for a style persona. Grounding adds clusters; it does not pay for them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="6.8x input tokens; 1.63x clusters with the English encoder, 161 against 99, ceiling 1.8x; 1.263 clusters per 1k input tokens for C7, last of three arms; 5.425, the best case for C7 with an unlimited cache at a 0.10x read price (English encoder), still below C2's 7.601." src="assets/brand/cards-en-light.svg" width="100%">
</picture>

Paper: [`docs/paper/paper-final.pdf`](docs/paper/paper-final.pdf) (English, first edition, July 2026; a second edition is in preparation), *Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity*. Cite the DOI [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129).

## What this contributes

1. **A per-token accounting of an in-context domain specification.** The three arms get the same number of ideas, so the cost difference is visible: C7 reads 127,470 input tokens, C1 reads 18,810.
2. **Two clustering algorithms and two encoders, reported side by side.** The order of the arms changes with the algorithm; the position of C7 against repeated sampling does not.
3. **A package anyone can check offline.** The 180 generation records are sealed with SHA-256; the paper numbers are checked against the frozen scores and the figures redrawn in a few seconds, and the scores themselves can be re-derived with the heavier Track 2.

## At a glance

| | |
|---|---|
| Question | Does an in-context domain specification buy creative diversity per input token? |
| Arms | **C1** repeated sampling of a generic prompt; **C2** a style persona with no domain knowledge; **C7-proxy** a full domain specification (domain, mode, persona) in the context |
| Model and data | Grok-4.20 (non-reasoning), temperature 0.9, two creative queries, 90 ideas per arm and query, 180 per arm; total logged cost US$ 0.26 |
| Score | Distinct embedding clusters (agglomerative and HDBSCAN) of the ideas, which are in Portuguese: an English MiniLM encoder, with a multilingual encoder as a check; no human or model judge, and no measure of quality or novelty |
| Decisive view | Clusters per 1k input tokens at equal idea counts |
| Result | C7 is below repeated sampling in all 12 uncached comparisons (4 scorings x 3 budget units), never first, last in 11 |

## See it

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal: the integrity check prints CHAIN INTACT and the number tests print 16/16 passed." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Quick start

```bash
pip install -r requirements.txt          # matplotlib, for the figures
python run_all.py                        # seal, paper numbers, figures
```

The last lines of the seal check, then the tests:

```text
CHAIN INTACT
...
20/20 passed
```

`run_all.py` verifies the integrity chain, asserts every paper number in `tests/test_paper_numbers.py` against the frozen data, and redraws the two paper figures (their bytes differ across matplotlib versions; they sit outside the seal). Track 2 re-embeds and re-clusters the frozen records and needs the heavy dependencies: `pip install -r requirements.txt -r requirements-full.txt` and `python run_all.py --with-rescore`. It compares the baseline cluster counts only; it is not a bit-for-bit check. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Clusters per 1k input tokens by arm, agglomerative clustering: C1 5.263, C2 7.601, C7 1.263. HDBSCAN: C1 0.585, C2 0.105, C7 0.071; C7 is last again." src="assets/brand/chart-en-light.svg" width="100%">
</picture>

| Arm | Input tokens | Clusters (agglomerative / HDBSCAN) | Clusters per idea (agglomerative) | Clusters per 1k input tokens (agglomerative / HDBSCAN) |
|---|---:|---:|---:|---:|
| C1 repeated sampling | 18,810 | 99 / 11 | 0.550 | 5.263 / 0.585 |
| C2 style persona | 19,076 | 145 / 2 | 0.806 | 7.601 / 0.105 |
| C7-proxy domain spec | 127,470 | 161 / 9 | 0.894 | 1.263 / 0.071 |

What the frozen data support, with selected figures checked in `tests/test_paper_numbers.py` or `assets/brand/test_brand_numbers.py`:

- **Per token, C7 loses to repeated sampling in every uncached comparison.** Four scorings (two algorithms, two encoders) by three budget units (input tokens, total tokens, US$): C7 is below C1 in 12 of 12 and never first. It is last of the three arms in 11; the exception is HDBSCAN with the English encoder per US$, where C7 (50.6 clusters per US$) is just above C2 (49.5), and C2 has only 2 clusters there.
- **Per idea, the gain is real but narrow.** On the agglomerative view with the English encoder C7 has 161 clusters over 180 ideas against 99 for C1: +0.344 per idea, and the ceiling that 180 ideas set over C1's 99 clusters is 1.8x (the multilingual encoder gives 141 against 66, 2.14x, and a ceiling of 2.73x; the 6.8x token ratio is larger than both). The paper reports bootstrap means of +0.19 (interval 0.13 to 0.26) and +0.26 with the multilingual encoder; resampling lowers a distinct-cluster count, so those means, and the per-token deficit of -2.89 against the observed -4.00, sit closer to zero than the counts do, and their intervals do not contain the observed differences. Read the direction, not the width. With the English encoder, the registered HDBSCAN result reverses the gain (9 clusters against 11); with accent folding C7 has 13 against 11 and the contrast is indistinguishable from zero (see [`ERRATA.md`](ERRATA.md)). Under agglomerative clustering, the registered difference against the style persona C2 is +0.045 with an interval that includes zero.
- **Caching narrows the gap, but under agglomerative clustering C7 does not reach the style persona.** With a spec cached once (written at 1.25x, read back at 0.10x or 0.16x), C7 stays below C2 at any number of total uses, at both read prices and with both encoders, under agglomerative clustering (best case 5.425 against 7.601 with the English encoder). That does not hold under HDBSCAN with the English encoder: C2 has only 2 clusters there, and C7 passes it after 3 total uses (2 with the accent-folded scoring of [`ERRATA.md`](ERRATA.md)). Against repeated sampling it depends on the encoder and the read price. English encoder, the paper's calculation: C7 overtakes C1 only after about 137 identical total uses at a 0.10x read price (limit 5.425 against 5.263), and never at the 0.16x rate listed for the model (limit 4.448). Multilingual encoder: after about 12 total uses at 0.10x and about 30 at 0.16x (about 9 and 15 with the accent-folded scoring). In the pilot, the 60 calls of C7 drew on 53 source identities, so a spec was used 1.1 times on average. These figures are illustrative, derived from the logged tokens, not from a bill. The paper's abstract words this as "any prompt-caching regime"; its section 5 gives the English-encoder exceptions, and this page and [`ERRATA.md`](ERRATA.md) give the multilingual and HDBSCAN cases.

## What is and isn't claimed

- **Claimed.** In this pilot, at equal idea counts, the domain specification yields fewer clusters per uncached input token than repeated sampling, under both algorithms and both encoders and in all three budget units. It does yield more clusters per idea on the agglomerative view, and with a heavily reused cache it can overtake repeated sampling per token, though not the style persona under agglomerative clustering.
- **Scoped.** *Which* cheap arm comes first depends on the algorithm (C2 under agglomerative, C1 under HDBSCAN). The registration asked for an ordering of the arms that holds under both algorithms; that criterion failed (`ordering.invariant` is `false` in `data/pilot_scores.json`). What survives is the narrower statement above.
- **"Token-matched" means normalised.** The arms have equal idea counts and unequal input budgets; nobody gave C1 the extra samples that C7's 127,470 tokens would buy. The result is a yield per token, not an equal-budget experiment.
- **The treatment is a bundle.** C7-proxy changes the domain text, the prompt length, the mode and the persona together, and draws on 53 distinct source identities against 39 for C2 and 1 for C1. The ten domains are all building and design fields (architecture, civil and structural engineering, urbanism, interiors, landscaping, acoustics, lighting and ventilation, facades). It does not isolate "grounding", and it is an in-context proxy, not retrieval. Targeted retrieval was not tested.
- **Not claimed.** That grounding is useless on any metric; that the result holds beyond Grok-4.20, two creative queries and one specification framework; that a cluster count measures creativity or quality (no human or novelty anchor); that the scores are free of the encoder and thresholds, which change the order of the arms and the cosine-distance ranking.

## Integrity

The seal is a SHA-256 Merkle tree and hash chain over five stages (code, registration, generation, scores, paper). `python scripts/verify_chain.py` recomputes it from the files on disk and exits non-zero if one byte changed. The generation stage is frozen evidence: an LLM at temperature 0.9 is not bit-reproducible, so the seal shows the 180 records were not altered, not that they regenerate. The scores are what can be re-derived.

The seal does **not** cover the README, `REPRODUCIBILITY.md`, the figures, the citation metadata or `runs/`, and it cannot show when the registration text was written: `data/PREREGISTRATION.md` is the working copy of the registered design, and it also holds the execution notes, the verdict and the amendment of 2026-07-08. This repository has no independent timestamp of the earlier version, so read "pre-registered" as the author's record. The registration states 90 ideas per arm; the run has 90 per arm and query, 180 per arm. Details: [`PROVENANCE.md`](PROVENANCE.md), [`docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md`](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md).

## Repository layout

```text
data/           frozen pilot: records, scores, post hoc, registration, robustness re-scores
code/           the harness (generation script is evidence of method, not runnable here)
scripts/        figures, re-scoring, and the seal (build_chain.py, verify_chain.py)
tests/          every paper number against the frozen data (standard library only)
assets/brand/   README pictures, drawn from data/pilot_scores.json, and their tests
assets/demo/    the terminal recordings (vhs tapes and GIFs)
docs/paper/     the published paper (PDF and DOCX)
docs/adr/       decisions
runs/           the sealed run record
```

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](http://lattes.cnpq.br/6905246706890561)

## Citation

Cite the concept DOI [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129), which always resolves to the latest version (see [`CITATION.cff`](CITATION.cff)):

```bibtex
@misc{flores2026grounding,
  author       = {Flores, Carlos Ulisses},
  orcid        = {https://orcid.org/0000-0002-6034-7765},
  title        = {Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity},
  year         = {2026},
  howpublished = {Codex Hash Research Laboratory, replication package},
  url          = {https://github.com/ulissesflores/grounding-doesnt-pay},
  doi          = {10.5281/zenodo.21445129}
}
```

## License

Source code under **Apache-2.0** ([`LICENSE`](LICENSE)); paper text and figures under **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). See [`NOTICE`](NOTICE). The laboratory mark is not covered by either license.
