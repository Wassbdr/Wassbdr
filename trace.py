#!/usr/bin/env python3
"""Generate trace-light.svg and trace-dark.svg: career timeline as an OpenTelemetry trace."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
MONO = "'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

THEMES = {
    "light": dict(
        surface="#faf9f5", panel="#f3f2ec", stroke="#d6d4cc", tick="#bab8ae",
        ink="#101113", ink2="#464a52", ink3="#686c76",
        base="#c8c6bc",
        series=["#1e66d6", "#0e925a", "#c8346e", "#c6780a"],
    ),
    "dark": dict(
        surface="#0c0d0f", panel="#121418", stroke="#282c34", tick="#383e4a",
        ink="#f4f5f7", ink2="#a2aab8", ink3="#6c7484",
        base="#343842",
        series=["#4d9cff", "#2dd48c", "#f06c9b", "#f5b234"],
    ),
}

SPANS = [
    ("EPITA · Ingénieur AI & ML",       "",               2021.667, 2026.500, None),
    ("McKay Brothers · Rust, HFT",      "6 mo · 50x sim", 2024.667, 2025.167, 0),
    ("Ministère des Armées · RAG",      "11 mo · QLoRA",  2025.083, 2026.000, 1),
    ("Devoteam Research · K8s AIOps",   "6 mo · RKE2",    2026.083, 2026.583, 2),
    ("Hospices Civils de Lyon · AI",    "since Jul 2026", 2026.500, 2026.917, 3),
]

W, H = 1200, 296
X0, X1 = 330, 1020
T0, T1 = 2021.67, 2026.95
ROW0, ROWH, BARH = 78, 30, 13


def x(t: float) -> float:
    return X0 + (t - T0) / (T1 - T0) * (X1 - X0)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(mode: str) -> str:
    t = THEMES[mode]
    n_rows = len(SPANS)
    ticks = []
    for tx in range(36, W - 36, 20):
        ht = 6 if (tx - 36) % 100 == 0 else 3
        ticks.append(f'<line x1="{tx}" y1="1" x2="{tx}" y2="{1 + ht}" stroke="{t["tick"]}"/>')
        ticks.append(f'<line x1="{tx}" y1="{H - 2}" x2="{tx}" y2="{H - 2 - ht}" stroke="{t["tick"]}"/>')

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="{MONO}" role="img" '
        f'aria-label="Career timeline of Wassim Badraoui rendered as an OpenTelemetry trace: '
        f'EPITA Engineering Degree in AI and ML 2021 to 2026, McKay Brothers 6 months, '
        f'Ministere des Armees 11 months, Devoteam Research 6 months, Hospices Civils de Lyon since July 2026.">',
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{t["surface"]}" stroke="{t["stroke"]}"/>',
        *ticks,
        f'<g stroke="{t["ink3"]}" stroke-width="1">'
        f'<line x1="10" y1="14" x2="18" y2="14"/><line x1="14" y1="10" x2="14" y2="18"/>'
        f'<line x1="{W - 19}" y1="14" x2="{W - 11}" y2="14"/><line x1="{W - 15}" y1="10" x2="{W - 15}" y2="18"/>'
        f'<line x1="10" y1="{H - 15}" x2="18" y2="{H - 15}"/><line x1="14" y1="{H - 19}" x2="14" y2="{H - 11}"/>'
        f'<line x1="{W - 19}" y1="{H - 15}" x2="{W - 11}" y2="{H - 15}"/><line x1="{W - 15}" y1="{H - 19}" x2="{W - 15}" y2="{H - 11}"/>'
        f'</g>',
        f'<text x="28" y="25" font-size="11" font-weight="600" fill="{t["ink2"]}">PLATE 02 // DISTRIBUTED CAREER TRACE (OTEL)</text>',
        f'<text x="{W - 28}" y="25" font-size="11" fill="{t["ink3"]}" text-anchor="end">$ otel trace --service wassim-badraoui --window 2021..2026</text>',
        f'<line x1="20" y1="36" x2="{W - 20}" y2="36" stroke="{t["stroke"]}" stroke-width="1"/>',
    ]

    for year in (2022, 2023, 2024, 2025, 2026):
        gx = x(year)
        o.append(
            f'<line x1="{gx:.1f}" y1="54" x2="{gx:.1f}" y2="{ROW0 + n_rows * ROWH - 12}" '
            f'stroke="{t["stroke"]}" stroke-width="1" stroke-dasharray="3 3"/>'
        )
        o.append(
            f'<text x="{gx:.1f}" y="{ROW0 + n_rows * ROWH + 4}" font-size="10.5" '
            f'fill="{t["ink3"]}" text-anchor="middle">{year}</text>'
        )

    for i, (label, dur, a, b, ci) in enumerate(SPANS):
        y = ROW0 + i * ROWH
        fill = t["base"] if ci is None else t["series"][ci]
        bx, bw = x(a), max(8, x(b) - x(a))
        o.append(f'<text x="28" y="{y + 4}" font-size="12.5" fill="{t["ink"]}">{esc(label)}</text>')
        o.append(f'<rect x="{bx:.1f}" y="{y - BARH + 4:.1f}" width="{bw:.1f}" height="{BARH}" rx="3.5" fill="{fill}"/>')
        if dur:
            o.append(f'<text x="{bx + bw + 12:.1f}" y="{y + 4}" font-size="11" fill="{t["ink2"]}">{esc(dur)}</text>')

    fy = H - 36
    o.append(f'<line x1="20" y1="{fy - 18}" x2="{W - 20}" y2="{fy - 18}" stroke="{t["stroke"]}" stroke-width="1"/>')
    o.append(
        f'<text x="28" y="{fy}" font-size="11.5" font-weight="600" fill="{t["ink"]}">'
        f'THREE CONSECUTIVE PODIUMS (NOV 2026) <tspan fill="{t["ink3"]}" font-weight="400">·</tspan> '
        f'<tspan font-weight="400">1st/44 European AI Championship</tspan> <tspan fill="{t["ink3"]}" font-weight="400">·</tspan> '
        f'<tspan font-weight="400">1st public leaderboard Deezer x Unaite</tspan> <tspan fill="{t["ink3"]}" font-weight="400">·</tspan> '
        f'<tspan font-weight="400">2nd H Company</tspan></text>'
    )
    o.append(
        f'<text x="28" y="{fy + 18}" font-size="10.5" fill="{t["ink3"]}">'
        f'paris · available immediately for a full-time ai / ml engineering role</text>'
    )
    o.append("</svg>\n")
    return "\n".join(o)


if __name__ == "__main__":
    for mode in ("light", "dark"):
        p = ROOT / f"trace-{mode}.svg"
        p.write_text(build(mode), encoding="utf-8")
        print(f"wrote {p} ({p.stat().st_size / 1024:.1f} KB)")
