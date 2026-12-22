"""The domain-blind filter compares words without accents when ``fold_accents`` is on."""

from __future__ import annotations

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


if __name__ == "__main__":
    test_fold_accents_removes_accented_seed_words()
    test_registered_config_does_not_fold()
    print("PASS")
