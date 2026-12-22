"""The domain-blind filter compares words without accents when ``fold_accents`` is on."""

from __future__ import annotations

import contextlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
import score_pilot as sp  # noqa: E402


def test_fold_accents_removes_accented_seed_words():
    """"biomimético" is a seed word written with an accent; the registered filter kept it."""
    stop = {sp.fold_accents("biomimetico"), "humano"}
    text = "Um sistema biomimético humano de ventilação"
    assert "biomimético" in sp.domain_blind(text, stop)                     # registered behaviour
    assert "biomimético" not in sp.domain_blind(text, stop, fold=True)     # amended behaviour
    assert "ventilação" in sp.domain_blind(text, stop, fold=True)           # other words untouched


def test_registered_config_does_not_fold():
    cfg = sp.pc.load_config(str(Path(__file__).resolve().parent.parent / "code" / "pilot_config.json"))
    assert cfg["scoring"]["embedding"]["domain_blind"].get("fold_accents", False) is False


def test_score_and_stopset_use_the_fold_option(monkeypatch):
    """``score`` hands the embedder accent-folded-filtered text only when the option is on."""
    records = [
        {
            "arm": arm,
            "query_id": "q",
            "source_identity": "dominio-01-biomimetico",
            "input_tokens": 10,
            "output_tokens": 5,
            "output_text": "- sistema biomimético de ventilação natural",
        }
        for arm in ("C1", "C2", "C7-proxy")
    ]
    seen = {}

    def fake_embed(texts, cfg):
        seen["texts"] = list(texts)
        raise RuntimeError("stop after the filter")

    monkeypatch.setattr(sp, "embed_corpus", fake_embed)
    root = Path(__file__).resolve().parent.parent / "code"
    for name, expect_removed in (("pilot_config.json", False), ("pilot_config_accentfold.json", True)):
        cfg = sp.pc.load_config(str(root / name))
        with contextlib.suppress(RuntimeError):
            sp.score(records, cfg)
        assert ("biomimético" not in seen["texts"][0]) is expect_removed, name


if __name__ == "__main__":
    test_fold_accents_removes_accented_seed_words()
    test_registered_config_does_not_fold()
    print("PASS")
