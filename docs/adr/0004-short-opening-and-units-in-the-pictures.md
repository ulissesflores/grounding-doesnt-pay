<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. A short opening, and pictures with the right unit

- Status: accepted
- Date: 2026-12-23

## Context

The banner gave clusters "per input token" for values that are per 1,000 input tokens. The README said that the order of
C7 and repeated sampling does not depend on the algorithm, which holds per uncached token and not per idea. It also said
that every paper number is tested; the upper limit of one interval and two values of the caching table are not. The
deposit description gave one ceiling (1.8x) for both encoders; with the multilingual encoder it is 2.73x.

## Decision

1. The banner and the text name the unit, 1k input tokens. A test redraws every picture and compares the bytes, and the
   generator refuses a caption of more than three lines.
2. The opening has three numbers. The other arms, caching and HDBSCAN stay in the results.
3. The README and the metadata say "selected paper numbers", and name the algorithm and the encoder where the result
   depends on them.

## Consequences

No sealed file changes, so the artifact root is the same. The published paper is not edited.
