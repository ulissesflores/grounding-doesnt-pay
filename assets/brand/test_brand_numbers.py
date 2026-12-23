# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the frozen pilot.

Purpose
-------
``make_brand.py`` reads the pictures' numbers from ``data/pilot_scores.json``. This test
recomputes the token totals from the raw generation records and the cluster ratios from the
frozen counts, and compares them with ``facts.json`` and with the text of the generated images.
It also locks the numbers the README states that are derived from those files.

How to run
----------
``python -m pytest`` from the repository root (``assets/brand`` is in ``testpaths``), or
``python assets/brand/test_brand_numbers.py`` (no pytest needed).

Status
------
Presentation checks; the paper numbers are locked by ``tests/test_paper_numbers.py``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/grounding-doesnt-pay
"""

import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402

ARMS = {"c1": "C1", "c2": "C2", "c7": "C7-proxy"}


def _records() -> list[dict]:
    lines = (ROOT / "data" / "pilot_gen_full.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def test_tokens_come_from_the_raw_records() -> None:
    """Input tokens of each arm equal the sum over its 60 generation calls."""
    f = make_brand.measure()
    recs = _records()
    for key, arm in ARMS.items():
        mine = [r for r in recs if r["arm"] == arm]
        assert len(mine) == 60
        assert f[f"tok_{key}"] == sum(r["input_tokens"] for r in mine)


def test_per_1k_is_clusters_over_tokens() -> None:
    """Clusters per 1k input tokens is the frozen cluster count over the raw token total."""
    f = make_brand.measure()
    for key in ARMS:
        assert abs(f[f"per1k_{key}"] - 1000 * f[f"clu_{key}"] / f[f"tok_{key}"]) < 1e-9


def test_ratios_and_ceiling() -> None:
    """6.8x tokens, 1.63x clusters and the 1.8x ceiling that 180 ideas set over 99 clusters."""
    f = make_brand.measure()
    assert (f["tok_c1"], f["tok_c7"], f["clu_c1"], f["clu_c7"]) == (18810, 127470, 99, 161)
    assert round(f["tok_x"], 1) == 6.8
    assert round(f["clu_x"], 2) == 1.63
    assert round(f["ceiling_x"], 1) == 1.8
    assert f["n_ideas"] == 180


def test_c7_is_last_per_input_token() -> None:
    """Under both algorithms C7 has the lowest clusters per 1k input tokens of the three arms."""
    f = make_brand.measure()
    assert f["per1k_c7"] == min(f["per1k_c1"], f["per1k_c2"], f["per1k_c7"])
    assert f["hdb_c7"] == min(f["hdb_c1"], f["hdb_c2"], f["hdb_c7"])


def test_twelve_uncached_comparisons() -> None:
    """Four scorings by three budget units: C7 is never first, always below C1, last in eleven."""
    recs = _records()
    budget = {}
    for arm in ARMS.values():
        mine = [r for r in recs if r["arm"] == arm]
        inp = sum(r["input_tokens"] for r in mine)
        budget[arm] = {
            "input": (inp, 1000),
            "total": (inp + sum(r["output_tokens"] for r in mine), 1000),
            "usd": (sum(r["cost_usd"] for r in mine), 1),
        }
    scored = {
        "english": json.loads((ROOT / "data" / "pilot_scores.json").read_text(encoding="utf-8")),
        "multilingual": json.loads(
            (ROOT / "data" / "robustness" / "rescore_multilingual.json").read_text(encoding="utf-8")
        ),
    }
    below_c1, last = 0, 0
    exception = {}
    for scoring in scored.values():
        for algorithm in ("agglomerative", "hdbscan"):
            for unit in ("input", "total", "usd"):
                yields = {}
                for arm in ARMS.values():
                    amount, scale = budget[arm][unit]
                    yields[arm] = scoring["metrics"][arm]["clusters"][algorithm] * scale / amount
                assert max(yields, key=yields.get) != "C7-proxy"
                if (scoring is scored["english"], algorithm, unit) == (True, "hdbscan", "usd"):
                    exception = yields
                below_c1 += yields["C7-proxy"] < yields["C1"]
                last += min(yields, key=yields.get) == "C7-proxy"
    assert (below_c1, last) == (12, 11)
    # the one comparison in which C7 is not last: HDBSCAN, English encoder, per US$ (C2 has 2 clusters)
    assert round(exception["C7-proxy"], 1) == 50.6 and round(exception["C2"], 1) == 49.5


def test_caching_break_even() -> None:
    """English encoder: about 137 reuses at 0.10x; the 0.16x floor stays below repeated sampling."""
    f = make_brand.measure()
    assert round(f["cache_breakeven_reuses"]) == 137
    assert round(f["cache_floor_010"], 3) == 5.425 and f["cache_floor_010"] > f["per1k_c1"]
    assert round(f["cache_floor_016"], 3) == 4.448 and f["cache_floor_016"] < f["per1k_c1"]
    assert f["cache_floor_010"] < f["per1k_c2"]  # never reaches the style persona


def test_caching_with_the_multilingual_encoder() -> None:
    """Multilingual encoder: C7 crosses C1 after about 12 reuses (0.10x) or 30 (0.16x); C2 stays ahead."""
    f = make_brand.measure()
    assert (f["ml_clu_c1"], f["ml_clu_c7"]) == (66, 141)
    assert round(f["ml_cache_breakeven_010"], 1) == 11.9
    assert round(f["ml_cache_breakeven_016"], 1) == 29.7
    assert f["ml_cache_floor_016"] > f["ml_per1k_c1"]
    assert f["ml_cache_floor_010"] < f["ml_per1k_c2"]
    assert round(f["n_ideas"] / f["ml_clu_c1"], 2) == 2.73  # the ceiling moves with the encoder
    assert round(f["ml_clu_c7"] / f["ml_clu_c1"], 2) == 2.14


def test_ten_domains_all_from_building_and_design() -> None:
    """The ten domains of the C7 specification (README scope note) are all building and design fields."""
    names = {r["source_identity"].split("/")[0] for r in _records() if r["arm"] == "C7-proxy"}
    assert names == {
        "dominio-01-arquitetura-biomimetica",
        "dominio-02-engenharia-civil",
        "dominio-03-engenharia-estrutural",
        "dominio-04-urbanismo-sustentavel",
        "dominio-05-design-de-interiores",
        "dominio-06-paisagismo",
        "dominio-07-construcao-sustentavel",
        "dominio-08-acustica-arquitetonica",
        "dominio-09-iluminacao-e-ventilacao-natural",
        "dominio-10-engenharia-de-fachadas",
    }


def test_c7_spec_reuse_and_token_difference() -> None:
    """60 calls over 53 source identities (1.1 uses each); the observed per-1k deficit is -4.00."""
    f = make_brand.measure()
    c7 = [r for r in _records() if r["arm"] == "C7-proxy"]
    assert len(c7) == 60 and len({r["source_identity"] for r in c7}) == 53
    assert round(len(c7) / 53, 1) == 1.1
    assert round(f["per1k_c7"] - f["per1k_c1"], 2) == -4.00


def test_observed_per_idea_difference() -> None:
    """The raw difference in clusters per idea (README) is 161/180 - 99/180, not the bootstrap mean."""
    f = make_brand.measure()
    assert round((f["clu_c7"] - f["clu_c1"]) / f["n_ideas"], 3) == 0.344


def test_committed_facts_are_current() -> None:
    """``facts.json`` was regenerated after the last change of the scores."""
    assert json.loads((HERE / "facts.json").read_text(encoding="utf-8")) == make_brand.measure()


def test_committed_images_match_the_generator() -> None:
    """Every committed SVG is byte-identical to what ``make_brand.py`` draws from the data."""
    with tempfile.TemporaryDirectory() as tmp:
        facts = make_brand.measure()
        make_brand.fill_notes(facts)
        names = make_brand.write_all(make_brand.SPEC, Path(tmp), facts)
        assert sorted(names) == sorted(p.name for p in HERE.glob("*.svg"))
        for name in names:
            assert (HERE / name).read_bytes() == (Path(tmp) / name).read_bytes(), name


def test_images_show_the_numbers() -> None:
    """Each language version prints the headline numbers in its own number format."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for shown in (
                make_brand.fmt(f["tok_x"], lang, 1) + "x",
                make_brand.fmt(f["clu_x"], lang, 2) + "x",
                make_brand.fmt(f["per1k_c7"], lang, 3),
                make_brand.fmt(f["cache_floor_010"], lang, 3),
            ):
                assert shown in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for key in ("per1k_c1", "per1k_c2", "per1k_c7"):
                assert make_brand.fmt(f[key], lang, 3) in chart


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS  {name}")
            except AssertionError as err:
                failed += 1
                print(f"FAIL  {name}: {err!r}")
    raise SystemExit(1 if failed else 0)
