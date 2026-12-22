#!/usr/bin/env python3
"""Dated amendment (2026-12-22): re-score the FROZEN generation with accent folding.

The registered domain-blind filter compared accented words against an unaccented stop list
("biomimetico" was removed, "biomimético" was not). This script re-runs the registered
scoring and the post-hoc analysis with ``domain_blind.fold_accents`` on
(``code/pilot_config_accentfold.json``) and writes the results next to, never over, the
frozen files, into ``data/amendment-2026-12-22/``.

Usage: python scripts/amend_accent_fold.py [--multilingual] [--minstop]

``--minstop`` re-runs the minimal-stopword ablation of ``scripts/rescore_robustness.py`` with
accent folding on (same stop list, ``strip_source_vocabulary`` off).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
import pilot_common as pc  # noqa: E402
import score_pilot as sp  # noqa: E402

OUT = ROOT / "data" / "amendment-2026-12-22"
MULTILINGUAL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def main() -> int:
    """Write the folded re-scores; return 0."""
    records = [json.loads(ln) for ln in (ROOT / "data" / "pilot_gen_full.jsonl").open()]
    OUT.mkdir(exist_ok=True)
    cfg = pc.load_config(str(ROOT / "code" / "pilot_config_accentfold.json"))
    res = sp.score(records, cfg)
    (OUT / "pilot_scores_accentfold.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=2, default=float), encoding="utf-8"
    )
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "code" / "posthoc_analysis.py"),
            "--in",
            str(ROOT / "data" / "pilot_gen_full.jsonl"),
            "--config",
            str(ROOT / "code" / "pilot_config_accentfold.json"),
            "--out",
            str(OUT / "pilot_posthoc_accentfold.json"),
        ],
        check=True,
    )
    if "--multilingual" in sys.argv:
        cfg["scoring"]["embedding"]["primary_model"] = MULTILINGUAL
        res = sp.score(records, cfg)
        (OUT / "rescore_multilingual_accentfold.json").write_text(
            json.dumps(res, ensure_ascii=False, indent=2, default=float), encoding="utf-8"
        )
    if "--minstop" in sys.argv:
        sys.path.insert(0, str(ROOT / "scripts"))
        import rescore_robustness as rr  # noqa: E402

        cfg = pc.load_config(str(ROOT / "code" / "pilot_config_accentfold.json"))
        db = cfg["scoring"]["embedding"]["domain_blind"]
        db["strip_source_vocabulary"] = False
        db["extra_stopwords"] = sorted(rr.minimal_stopset(records))
        res = sp.score(records, cfg)
        (OUT / "rescore_minstop_accentfold.json").write_text(
            json.dumps(res, ensure_ascii=False, indent=2, default=float), encoding="utf-8"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
