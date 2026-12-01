#!/usr/bin/env python3
"""Genere trace-light.svg et trace-dark.svg : le parcours en waterfall de spans."""

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "light": dict(
        surface="#fcfcfb", stroke="#e5e4df",
        ink="#0b0b0b", ink2="#52514e", ink3="#8a8984",
        base="#d6d5ce",
        series=["#2a78d6", "#008300", "#e87ba4", "#d97706"],
        prompt="#8a8984",
    ),
    "dark": dict(
        surface="#1a1a19", stroke="#33322f",
        ink="#ffffff", ink2="#c3c2b7", ink3="#8a8984",
        base="#3d3c38",
        series=["#3987e5", "#008300", "#d55181", "#f59e0b"],
        prompt="#8a8984",
    ),
}

SPANS = [
    ("EPITA · Ingénieur AI & ML",       "",               2021.667, 2026.500, None),
    ("McKay Brothers · Rust, HFT",      "6 mo",           2024.667, 2025.167, 0),
    ("Ministère des Armées · RAG",      "11 mo",          2025.083, 2026.000, 1),
    ("Devoteam · K8s AIOps",            "6 mo",           2026.083, 2026.583, 2),
    ("Hospices Civils de Lyon · AI",    "since Jul 2026", 2026.500, 2026.917, 3),
]

W, H = 780, 298
X0, X1 = 270, 695
T0, T1 = 2021.67, 2026.95
ROW0, ROWH, BARH = 76, 30, 13


def x(t):
    return X0 + (t - T0) / (T1 - T0) * (X1 - X0)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(mode):
    t = THEMES[mode]
    n_rows = len(SPANS)
    o = []
    o.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="{MONO}" role="img" '
        f'aria-label="Career timeline of Wassim Badraoui rendered as a distributed trace: '
        f'EPITA Engineering Degree in AI and ML 2021 to 2026, McKay Brothers 6 months, '
        f'Ministere des Armees 11 months, Devoteam 6 months, Hospices Civils de Lyon since July 2026.">'
    )
    o.append(f'<rect width="{W}" height="{H}" rx="8" fill="{t["surface"]}" stroke="{t["stroke"]}"/>')

    o.append(f'<text x="24" y="36" font-size="13" fill="{t["prompt"]}">$</text>')
    o.append(
        f'<text x="38" y="36" font-size="13" fill="{t["ink2"]}">'
        f'otel trace <tspan fill="{t["ink3"]}">--service</tspan> wassim-badraoui</text>'
    )

    for year in (2022, 2023, 2024, 2025, 2026):
        gx = x(year)
        o.append(
            f'<line x1="{gx:.1f}" y1="58" x2="{gx:.1f}" y2="{ROW0 + n_rows * ROWH - 12}" '
            f'stroke="{t["stroke"]}" stroke-width="1"/>'
        )
        o.append(
            f'<text x="{gx:.1f}" y="{ROW0 + n_rows * ROWH + 4}" font-size="10" '
            f'fill="{t["ink3"]}" text-anchor="middle">{year}</text>'
        )

    for i, (label, dur, a, b, ci) in enumerate(SPANS):
        y = ROW0 + i * ROWH
        fill = t["base"] if ci is None else t["series"][ci]
        bx, bw = x(a), max(4, x(b) - x(a))
        o.append(
            f'<text x="24" y="{y + 4}" font-size="12.5" fill="{t["ink"]}">{esc(label)}</text>'
        )
        o.append(
            f'<rect x="{bx:.1f}" y="{y - BARH + 4:.1f}" width="{bw:.1f}" height="{BARH}" '
            f'rx="3.5" fill="{fill}"/>'
        )
        if dur:
            o.append(
                f'<text x="{bx + bw + 8:.1f}" y="{y + 4}" font-size="10.5" '
                f'fill="{t["ink3"]}">{esc(dur)}</text>'
            )

    fy = H - 34
    o.append(
        f'<text x="24" y="{fy}" font-size="12.5" fill="{t["ink"]}">'
        f'wassim badraoui <tspan fill="{t["ink3"]}">·</tspan> '
        f'ai &amp; ml engineer <tspan fill="{t["ink3"]}">·</tspan> paris</text>'
    )
    o.append(
        f'<text x="24" y="{fy + 17}" font-size="11.5" fill="{t["ink2"]}">'
        f'1st of 44 · european ai championship (cispa, fraunhofer aisec, meta)</text>'
    )
    o.append("</svg>\n")
    return "\n".join(o)


if __name__ == "__main__":
    for mode in ("light", "dark"):
        p = f"trace-{mode}.svg"
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(build(mode))
        print(f"ecrit {p}")
