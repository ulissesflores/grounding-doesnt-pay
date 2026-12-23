# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from the frozen pilot files (``data/pilot_scores.json``, ``data/pilot_posthoc.json``); no number is typed by hand. Claim map ("no picture without a claim"): banner and card 3 and the chart, the tokens-matched view (clusters per 1k input tokens, C7 last of three arms under both clustering algorithms); card 1, the input-token cost of the in-context domain specification against repeated sampling; card 2, the raw cluster gain it buys, against the ceiling set by the 180 ideas; card 4, the per-idea gain over repeated sampling, which holds on the agglomerative view only and reverses under HDBSCAN.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/grounding-doesnt-pay
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only at plain spaces (a no-break space holds)."""
    lines, cur = [], ""
    for w in s.split(" "):
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def fit(s: str, width: int, most: int) -> list[str]:
    """Wrap ``s`` and refuse a text that needs more than ``most`` lines, instead of cutting it."""
    lines = wrap(s, width)
    if len(lines) > most:
        raise ValueError(f"{len(lines)} lines, at most {most}: {s}")
    return lines


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(fit(tag, 78 if not rtl else 66, 2)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(fit(label, 30 if not rtl else 26, 3)):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            body.append(f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            body.append(f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
ARMS = ("C1", "C2", "C7-proxy")


def measure() -> dict:
    """Read every number the pictures show from the frozen pilot files.

    Returns
    -------
    dict
        Input tokens, clusters and clusters per 1k input tokens of the three arms under both
        clustering algorithms, the ceiling of the cluster gain and the prompt-caching break-even; also written to ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    scores = json.loads((ROOT / "data" / "pilot_scores.json").read_text(encoding="utf-8"))
    m = scores["metrics"]
    out = {"n_ideas": m["C1"]["n_ideas"]}
    for arm in ARMS:
        key = arm.split("-")[0].lower()
        out[f"tok_{key}"] = m[arm]["input_tokens"]
        out[f"clu_{key}"] = m[arm]["clusters"]["agglomerative"]
        out[f"per1k_{key}"] = m[arm]["clusters_per_1k_input_tokens"]["agglomerative"]
        out[f"hdb_{key}"] = m[arm]["clusters_per_1k_input_tokens"]["hdbscan"]
    # Prompt caching (paper section 5): the spec of C7 is paid once at 1.25x and read back at 0.10x.
    base = out["tok_c1"] / out["n_ideas"]
    spec = out["tok_c7"] / out["n_ideas"] - base

    def effective(cpi: float, reuses: float, read: float) -> float:
        return cpi * 1000.0 / (base + spec * ((1.25 - read) / reuses + read))

    def breakeven(cpi: float, rival: float, read: float) -> float:
        lo, hi = 1.0, 1e6
        for _ in range(200):
            mid = (lo * hi) ** 0.5
            lo, hi = (mid, hi) if effective(cpi, mid, read) < rival else (lo, mid)
        return (lo * hi) ** 0.5

    english = m["C7-proxy"]["clusters_per_idea"]["agglomerative"]
    out["cache_breakeven_reuses"] = breakeven(english, out["per1k_c1"], 0.10)
    out["cache_floor_010"] = effective(english, 1e9, 0.10)
    out["cache_floor_016"] = effective(english, 1e9, 0.16)
    # The same calculation with the multilingual encoder (data/robustness).
    ml = json.loads(
        (ROOT / "data" / "robustness" / "rescore_multilingual.json").read_text("utf-8")
    )["metrics"]
    cpi = ml["C7-proxy"]["clusters_per_idea"]["agglomerative"]
    out["ml_clu_c1"] = ml["C1"]["clusters"]["agglomerative"]
    out["ml_clu_c7"] = ml["C7-proxy"]["clusters"]["agglomerative"]
    out["ml_per1k_c1"] = ml["C1"]["clusters_per_1k_input_tokens"]["agglomerative"]
    out["ml_per1k_c2"] = ml["C2"]["clusters_per_1k_input_tokens"]["agglomerative"]
    out["ml_cache_breakeven_010"] = breakeven(cpi, out["ml_per1k_c1"], 0.10)
    out["ml_cache_breakeven_016"] = breakeven(cpi, out["ml_per1k_c1"], 0.16)
    out["ml_cache_floor_010"] = effective(cpi, 1e9, 0.10)
    out["ml_cache_floor_016"] = effective(cpi, 1e9, 0.16)
    out["tok_x"] = out["tok_c7"] / out["tok_c1"]
    out["clu_x"] = out["clu_c7"] / out["clu_c1"]
    out["ceiling_x"] = out["n_ideas"] / out["clu_c1"]
    return out


def _vars(f: dict, lang: str) -> dict:
    v = {
        "c1": fmt(f["per1k_c1"], lang, 3),
        "c2": fmt(f["per1k_c2"], lang, 3),
        "c7": fmt(f["per1k_c7"], lang, 3),
        "t1": fmt(f["tok_c1"], lang, 0),
        "t7": fmt(f["tok_c7"], lang, 0),
        "k1": fmt(f["clu_c1"], lang, 0),
        "k7": fmt(f["clu_c7"], lang, 0),
        "n": fmt(f["n_ideas"], lang, 0),
        "ceilx": fmt(f["ceiling_x"], lang, 1) + "x",
        "be": fmt(f["cache_breakeven_reuses"], lang, 0),
        "h1": fmt(f["hdb_c1"], lang, 3),
        "h2": fmt(f["hdb_c2"], lang, 3),
        "h7": fmt(f["hdb_c7"], lang, 3),
    }
    if MARKS[lang]["rtl"]:
        # Each number is its own left-to-right isolate, so lists keep their order in Hebrew.
        v = {k: "\u2066" + x + "\u2069" for k, x in v.items()}
    return v


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "grounding-doesnt-pay",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="Grounding doesn't pay",
            tag="{c7} clusters per 1k input tokens with a domain spec in the prompt, {c1} with repeated sampling (English encoder, agglomerative clustering).",
            chips="per 1k input tokens  ·  judge-free scoring  ·  180 frozen records  ·  sealed SHA-256 chain",
            cards=[
                "input tokens of C7 (domain spec) against C1 (repeated sampling)",
                "clusters of C7 against C1, English encoder: {k7} and {k1}; ceiling {ceilx}",
                "clusters per 1k input tokens for C7, last of the three arms (C1\u00a0{c1}, C2\u00a0{c2})",
                "C7 in its best cache case, agglomerative, English encoder; C2:\u00a0{c2}",
            ],
            chart_title="Clusters per 1k input tokens, by arm (agglomerative clustering)",
            note="One model (Grok-4.20), two creative queries, {n} ideas per arm. HDBSCAN: C1 {h1}, C2 {h2}, C7 {h7}; C7 is last again.",
        ),
        "pt-BR": dict(
            title="Ancorar não compensa",
            tag="{c7} grupos por 1k tokens de entrada com uma especificação de domínio no prompt, {c1} com amostragem repetida (codificador inglês, aglomerativo).",
            chips="por 1k tokens de entrada  ·  pontuação sem juiz  ·  180 registros congelados  ·  cadeia SHA-256 selada",
            cards=[
                "tokens de entrada do C7 (especificação) contra o C1 (amostragem repetida)",
                "grupos do C7 contra o C1, codificador inglês: {k7} e {k1}; teto {ceilx}",
                "grupos por 1k tokens de entrada no C7, o último (C1\u00a0{c1}, C2\u00a0{c2})",
                "C7 no melhor caso de cache, aglomerativo, codificador inglês; C2:\u00a0{c2}",
            ],
            chart_title="Grupos por 1k tokens de entrada, por braço (agrupamento aglomerativo)",
            note="Um modelo (Grok-4.20), duas consultas criativas, {n} ideias por braço. HDBSCAN: C1 {h1}, C2 {h2}, C7 {h7}; o C7 fica em último de novo.",
        ),
        "es": dict(
            title="Anclar no compensa",
            tag="{c7} grupos por 1k tokens de entrada con una especificación de dominio en el prompt, {c1} con muestreo repetido (codificador inglés, aglomerativo).",
            chips="por 1k tokens de entrada  ·  puntuación sin juez  ·  180 registros congelados  ·  cadena SHA-256 sellada",
            cards=[
                "tokens de entrada de C7 (especificación) frente a C1 (muestreo repetido)",
                "grupos de C7 frente a C1, codificador inglés: {k7} y {k1}; techo {ceilx}",
                "grupos por 1k tokens de entrada en C7, el último (C1\u00a0{c1}, C2\u00a0{c2})",
                "C7 en su mejor caso de caché, aglomerativo, codificador inglés; C2:\u00a0{c2}",
            ],
            chart_title="Grupos por 1k tokens de entrada, por brazo (agrupamiento aglomerativo)",
            note="Un modelo (Grok-4.20), dos consultas creativas, {n} ideas por brazo. HDBSCAN: C1 {h1}, C2 {h2}, C7 {h7}; C7 queda último otra vez.",
        ),
        "it": dict(
            title="Ancorare non conviene",
            tag="{c7} gruppi per 1k token di input con una specifica di dominio nel prompt, {c1} con campionamento ripetuto (codificatore inglese, agglomerativo).",
            chips="ogni 1k token di input  ·  punteggio senza giudice  ·  180 record congelati  ·  catena SHA-256 sigillata",
            cards=[
                "token di input di C7 (specifica) rispetto a C1 (campionamento ripetuto)",
                "gruppi di C7 rispetto a C1, codificatore inglese: {k7} e {k1}; tetto {ceilx}",
                "gruppi ogni 1k token di input in C7, l'ultimo (C1\u00a0{c1}, C2\u00a0{c2})",
                "C7 nel caso migliore di cache, agglomerativo, codificatore inglese; C2:\u00a0{c2}",
            ],
            chart_title="Gruppi ogni 1k token di input, per braccio (clustering agglomerativo)",
            note="Un modello (Grok-4.20), due richieste creative, {n} idee per braccio. HDBSCAN: C1 {h1}, C2 {h2}, C7 {h7}; C7 è di nuovo ultimo.",
        ),
        "he": dict(
            title="עיגון לא משתלם",
            tag="{c7} אשכולות לכל 1,000 אסימוני קלט עם מפרט תחומי בפרומפט, {c1} בדגימה חוזרת (מקודד אנגלי, אשכול אגלומרטיבי).",
            chips="לכל 1,000 אסימוני קלט  ·  ניקוד ללא שופט  ·  180 רשומות קפואות  ·  שרשרת SHA-256 חתומה",
            cards=[
                "אסימוני הקלט של C7 (מפרט) מול C1 (דגימה חוזרת)",
                "אשכולות C7 מול C1, מקודד אנגלי: {k7} ו-{k1}; תקרה {ceilx}",
                "אשכולות לכל 1,000 אסימוני קלט ב-C7, האחרונה (C1\u00a0{c1})",
                "מקרה המטמון הטוב של C7, אגלומרטיבי, מקודד אנגלי; C2:\u00a0{c2}",
            ],
            chart_title="אשכולות לכל 1,000 אסימוני קלט, לפי זרוע (אשכול אגלומרטיבי)",
            note="מודל אחד (Grok-4.20), שתי שאילתות יצירתיות, {n} רעיונות לכל זרוע. HDBSCAN: C1 {h1}, C2 {h2}, C7 {h7}; C7 שוב אחרונה.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["tok_x"], lang, 1) + "x", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["clu_x"], lang, 2) + "x", "tone": "ink"},
        {"value": lambda f, lang: fmt(f["per1k_c7"], lang, 3), "tone": "acc"},
        {"value": lambda f, lang: fmt(f["cache_floor_010"], lang, 3), "tone": "neg"},
    ],
    "chart": {
        "decimals": 3,
        "rows": [
            {
                "label": _row(
                    "C1  repeated sampling",
                    "C1  amostragem repetida",
                    "C1  muestreo repetido",
                    "C1  campionamento ripetuto",
                    "C1  דגימה חוזרת",
                ),
                "value": lambda f: f["per1k_c1"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "C2  style persona",
                    "C2  persona de estilo",
                    "C2  persona de estilo",
                    "C2  persona di stile",
                    "C2  פרסונת סגנון",
                ),
                "value": lambda f: f["per1k_c2"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "C7  domain spec in context",
                    "C7  especificação de domínio no contexto",
                    "C7  especificación de dominio en contexto",
                    "C7  specifica di dominio nel contesto",
                    "C7  מפרט תחומי בהקשר",
                ),
                "value": lambda f: f["per1k_c7"],
                "tone": "acc",
            },
        ],
    },
}


def fill_notes(facts: dict) -> None:
    """Put the numbers into the footnote of the chart; every caller of ``write_all`` needs it."""
    for lang, t in SPEC["text"].items():
        SPEC["chart"].setdefault("note", {})[lang] = t["note"].format(**_vars(facts, lang))


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    fill_notes(facts)
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
