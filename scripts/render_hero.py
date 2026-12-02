#!/usr/bin/env python3
"""Render a high-legibility Character Select / Tactical HUD Hero GIF (dark & light)."""

from __future__ import annotations

import math
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT_DIR = Path("/home/wass/maturation-v2/slcmca/showcase/video/fonts")

# 1000x520 scales nearly 1:1 on GitHub (~896px) so all text stays crisp and large.
W, H = 1000, 520
FPS = 14
SCENE_SEC = 3.4
N_SCENES = 3
TOTAL_FRAMES = int(FPS * SCENE_SEC * N_SCENES)

THEMES = {
    "dark": {
        "bg": (9, 11, 16),
        "scan": (13, 16, 23),
        "panel": (15, 19, 28),
        "well": (11, 14, 21),
        "border": (42, 52, 72),
        "ink": (244, 247, 252),
        "ink2": (172, 184, 204),
        "ink3": (114, 128, 152),
        "cyan": (56, 196, 255),
        "green": (40, 230, 142),
        "gold": (248, 186, 48),
        "pink": (244, 96, 152),
        "purple": (172, 136, 255),
        "cyan_bg": (16, 38, 56),
        "green_bg": (14, 44, 34),
        "gold_bg": (46, 35, 14),
    },
    "light": {
        "bg": (246, 247, 250),
        "scan": (240, 242, 247),
        "panel": (255, 255, 255),
        "well": (242, 244, 249),
        "border": (196, 204, 218),
        "ink": (14, 18, 26),
        "ink2": (60, 70, 86),
        "ink3": (96, 108, 126),
        "cyan": (2, 118, 196),
        "green": (12, 142, 84),
        "gold": (184, 110, 6),
        "pink": (196, 42, 102),
        "purple": (114, 60, 214),
        "cyan_bg": (222, 240, 252),
        "green_bg": (218, 245, 232),
        "gold_bg": (252, 238, 208),
    },
}


def load_fonts() -> dict[str, ImageFont.FreeTypeFont]:
    return {
        "disp": ImageFont.truetype(str(FONT_DIR / "IBMPlexSans-SemiBold.ttf"), 28),
        "mono_b_16": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 16),
        "mono_b_14": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 14),
        "mono_r_13": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-Regular.ttf"), 13),
        "mono_b_13": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 13),
        "mono_b_12": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 12),
        "mono_r_12": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-Regular.ttf"), 12),
        "mono_b_11": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 11),
        "mono_r_11": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-Regular.ttf"), 11),
        "ascii": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 12),
    }


def lerp_c(c1: tuple[int, int, int], c2: tuple[int, int, int], a: float) -> tuple[int, int, int]:
    a = max(0.0, min(1.0, a))
    return (
        int(c1[0] + (c2[0] - c1[0]) * a),
        int(c1[1] + (c2[1] - c1[1]) * a),
        int(c1[2] + (c2[2] - c1[2]) * a),
    )


def chamfer_poly(x0: int, y0: int, x1: int, y1: int, ch: int = 10) -> list[tuple[int, int]]:
    return [
        (x0 + ch, y0),
        (x1 - ch, y0),
        (x1, y0 + ch),
        (x1, y1 - ch),
        (x1 - ch, y1),
        (x0 + ch, y1),
        (x0, y1 - ch),
        (x0, y0 + ch),
    ]


def draw_hud_box(
    d: ImageDraw.ImageDraw,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    fill: tuple[int, int, int],
    outline: tuple[int, int, int],
    ch: int = 10,
    width: int = 1,
) -> None:
    pts = chamfer_poly(x0, y0, x1, y1, ch)
    d.polygon(pts, fill=fill, outline=outline)
    if width > 1:
        for i in range(len(pts)):
            d.line([pts[i], pts[(i + 1) % len(pts)]], fill=outline, width=width)


def draw_frame(d: ImageDraw.ImageDraw, th: dict, fonts: dict, global_t: float) -> None:
    d.rectangle([0, 0, W, H], fill=th["bg"])
    draw_hud_box(d, 5, 5, W - 6, H - 6, fill=th["bg"], outline=th["border"], ch=14, width=1)
    for y in range(10, H - 10, 4):
        d.line([(10, y), (W - 10, y)], fill=th["scan"], width=1)

    for bx, by, dx, dy in ((14, 14, 1, 1), (W - 15, 14, -1, 1), (14, H - 15, 1, -1), (W - 15, H - 15, -1, -1)):
        d.line([(bx, by), (bx + dx * 20, by)], fill=th["cyan"], width=2)
        d.line([(bx, by), (bx, by + dy * 20)], fill=th["cyan"], width=2)

    # Top HUD bar
    d.line([(20, 44), (W - 20, 44)], fill=th["border"], width=1)
    d.rectangle([26, 16, 35, 34], fill=th["cyan"])
    d.text((44, 16), "CHARACTER SELECT // P1 READY", font=fonts["mono_b_14"], fill=th["cyan"])
    d.text((340, 17), "AI & ML ENGINEER · EPITA '26", font=fonts["mono_r_13"], fill=th["ink2"])

    pulse = 0.5 + 0.5 * math.sin(global_t * 4.0)
    dot = lerp_c(th["green"], th["ink"], 0.3 * pulse)
    d.ellipse([W - 252, 20, W - 242, 30], fill=dot)
    d.text((W - 234, 16), "PARIS · AVAILABLE NOW", font=fonts["mono_b_13"], fill=th["green"])

    # Bottom HUD bar
    d.line([(20, H - 42), (W - 20, H - 42)], fill=th["border"], width=1)
    d.text((26, H - 31), "SPLITS:", font=fonts["mono_b_12"], fill=th["cyan"])
    d.text((90, H - 31), "McKay (Rust) -> MinArm (RAG) -> Devoteam (K8s) -> HCL (Clinical AI)", font=fonts["mono_r_12"], fill=th["ink2"])
    blink = th["gold"] if int(global_t * 2.0) % 2 == 0 else th["ink3"]
    d.text((W - 26, H - 31), "[ CLICK CARDS BELOW ]", font=fonts["mono_b_12"], fill=blink, anchor="ra")


def draw_left_character(d: ImageDraw.ImageDraw, th: dict, fonts: dict, global_t: float, scene_idx: int) -> None:
    """Left column: Identity + 3D ASCII Core + Off-the-Clock Perks + Trophy Case."""
    x0, y0, x1, y1 = 22, 58, 354, H - 54
    draw_hud_box(d, x0, y0, x1, y1, fill=th["panel"], outline=th["border"], ch=10)

    d.text((x0 + 16, y0 + 12), "WASSIM BADRAOUI", font=fonts["disp"], fill=th["ink"])
    d.text((x0 + 16, y0 + 48), "AI Engineer · Hospices Civils de Lyon", font=fonts["mono_r_12"], fill=th["cyan"])

    # 3D ASCII Core Viewport
    vx0, vy0, vx1, vy1 = x0 + 16, y0 + 72, x1 - 16, y0 + 216
    draw_hud_box(d, vx0, vy0, vx1, vy1, fill=th["well"], outline=th["border"], ch=8)

    cols, rows = 30, 10
    cw, ch_px = 9.4, 13.0
    ox, oy = vx0 + 10, vy0 + 8
    buf: dict[tuple[int, int], tuple[float, str, tuple[int, int, int]]] = {}

    ay = global_t * 0.95
    ax = 0.44 + 0.16 * math.sin(global_t * 0.7)
    cy, sy = math.cos(ay), math.sin(ay)
    cx, sx = math.cos(ax), math.sin(ax)
    accent = [th["cyan"], th["green"], th["gold"]][scene_idx]

    def proj(x: float, y: float, z: float) -> tuple[int, int, float]:
        rx = x * cy + z * sy
        rz = -x * sy + z * cy
        ry = y * cx - rz * sx
        rz2 = y * sx + rz * cx
        sc = 3.5 / (3.5 - rz2)
        return int(cols * 0.5 + rx * sc * 7.8), int(rows * 0.5 + ry * sc * 3.5), rz2

    def plot(x: float, y: float, z: float, sym: str, col: tuple[int, int, int]) -> None:
        px, py, dz = proj(x, y, z)
        if 0 <= px < cols and 0 <= py < rows:
            prev = buf.get((px, py))
            if prev is None or dz > prev[0]:
                buf[(px, py)] = (dz, sym, col)

    oct_v = [(0, -1.1, 0), (0, 1.1, 0), (-1.05, 0, 0), (1.05, 0, 0), (0, 0, -1.05), (0, 0, 1.05)]
    oct_e = [
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 4), (4, 3), (3, 5), (5, 2),
    ]
    for a, b in oct_e:
        x_a, y_a, z_a = oct_v[a]
        x_b, y_b, z_b = oct_v[b]
        for s in range(13):
            u = s / 12.0
            plot(x_a + (x_b - x_a) * u, y_a + (y_b - y_a) * u, z_a + (z_b - z_a) * u, "+" if s in (0, 12) else ":", th["ink2"])

    for k in range(24):
        ang = (k / 24.0) * 2 * math.pi + global_t * 1.2
        plot(0.62 * math.cos(ang), 0.16 * math.sin(ang * 2), 0.62 * math.sin(ang), "#" if k % 3 == 0 else "*", accent)

    for (px, py), (dz, sym, base_c) in buf.items():
        col = lerp_c(th["border"], base_c, max(0.25, min(1.0, (dz + 1.3) / 2.4)))
        d.text((ox + px * cw, oy + py * ch_px), sym, font=fonts["ascii"], fill=col)

    # Passive Perks
    py0 = y0 + 226
    d.text((x0 + 16, py0), "PASSIVE PERKS", font=fonts["mono_b_12"], fill=th["ink3"])
    perks = [("35mm Photo", "Cinema (Cannes)"), ("Piano", "Running · Hackathons")]
    for i, (p1, p2) in enumerate(perks):
        ry = py0 + 20 + i * 28
        draw_hud_box(d, x0 + 16, ry, x0 + 132, ry + 23, fill=th["well"], outline=th["border"], ch=4)
        d.text((x0 + 24, ry + 4), p1, font=fonts["mono_r_11"], fill=th["ink2"])
        draw_hud_box(d, x0 + 140, ry, x1 - 16, ry + 23, fill=th["well"], outline=th["border"], ch=4)
        d.text((x0 + 148, ry + 4), p2, font=fonts["mono_r_11"], fill=th["ink2"])

    # Trophy Case compact
    ty0 = py0 + 82
    d.line([(x0 + 16, ty0), (x1 - 16, ty0)], fill=th["border"], width=1)
    d.text((x0 + 16, ty0 + 8), "HACKATHON TROPHIES", font=fonts["mono_b_12"], fill=th["gold"])
    trophies = [
        ("1ST/44", "European AI Champ '26", th["gold"]),
        ("1ST LB", "Deezer x Unaite (0.213)", th["pink"]),
        ("2ND", "H Company Agentic '26", th["cyan"]),
    ]
    for i, (rk, nm, col) in enumerate(trophies):
        ry = ty0 + 30 + i * 25
        draw_hud_box(d, x0 + 16, ry, x0 + 80, ry + 20, fill=th["well"], outline=col, ch=4)
        d.text((x0 + 48, ry + 10), rk, font=fonts["mono_b_11"], fill=col, anchor="mm")
        d.text((x0 + 90, ry + 3), nm, font=fonts["mono_r_12"], fill=th["ink"])


def draw_right_loadout(d: ImageDraw.ImageDraw, th: dict, fonts: dict, global_t: float, scene_idx: int, local_t: float) -> None:
    """Right panel (wide 610px): 3 selectable Builds with big readable typography + live signal."""
    x0, y0, x1, y1 = 370, 58, W - 22, H - 54
    draw_hud_box(d, x0, y0, x1, y1, fill=th["panel"], outline=th["border"], ch=10)

    tabs = [
        ("01 SILICON & BDD", th["cyan"], th["cyan_bg"]),
        ("02 CLINICAL & AIOPS", th["green"], th["green_bg"]),
        ("03 ARENA & EVAL", th["gold"], th["gold_bg"]),
    ]
    tw = (x1 - x0 - 40) // 3
    for i, (lbl, col, bg_c) in enumerate(tabs):
        tx = x0 + 14 + i * (tw + 6)
        act = i == scene_idx
        draw_hud_box(d, tx, y0 + 14, tx + tw, y0 + 44, fill=bg_c if act else th["well"], outline=col if act else th["border"], ch=6, width=2 if act else 1)
        prefix = "> " if act else "  "
        d.text((tx + 10, y0 + 21), prefix + lbl, font=fonts["mono_b_12"], fill=col if act else th["ink3"])

    by0 = y0 + 58
    if scene_idx == 0:
        title = "BUILD 01 // COMPILERS, SIMD & FORMAL VERIFICATION"
        acc = th["cyan"]
        items = [
            ("sklearn2c", "0 / 283,523 mismatches · 3.3 KB Flash · 32 B RAM (M0+)", 0.98, th["cyan"]),
            ("slacheck", "108/108 infeasible caught · 0 false pos · ISSRE '26", 0.95, th["green"]),
            ("matrix_simple", "3.47 ms 512x512 GEMM · 77.4 GFLOP/s · 125x vs naive", 0.88, th["pink"]),
        ]
    elif scene_idx == 1:
        title = "BUILD 02 // CLINICAL NLP & KUBERNETES AIOPS"
        acc = th["green"]
        items = [
            ("medanonymize", "98.5% recall AP-HP eds-pseudo · 63.6 ms CPU · 0 sockets", 0.98, th["green"]),
            ("ewat", "1.4% false alarms · 0.80 Avg@1 on 9-node RKE2", 0.90, th["cyan"]),
            ("memento", "Voice-first Alzheimer assistant · Whisper + Neo4j + TTS", 0.84, th["purple"]),
        ]
    else:
        title = "BUILD 03 // AI SECURITY, RANKING & LLM EVALUATION"
        acc = th["gold"]
        items = [
            ("marktrace", "1st / 44 European AI Champ · 0.8328 hidden · 16 GPUs", 0.99, th["gold"]),
            ("deezcovery", "1st public LB (0.213) · 8.3M->50 · 54 transformers", 0.96, th["pink"]),
            ("condorium", "79% vs 63% ChatEval · 0% order flip · 2,703 tok/dec", 0.91, th["purple"]),
        ]

    d.text((x0 + 18, by0), title, font=fonts["mono_b_13"], fill=acc)

    prog = min(1.0, local_t / 0.55)
    for i, (repo, desc, ratio, col) in enumerate(items):
        ry = by0 + 28 + i * 84
        draw_hud_box(d, x0 + 18, ry, x1 - 18, ry + 74, fill=th["well"], outline=th["border"], ch=7)
        d.rectangle([x0 + 18, ry + 10, x0 + 23, ry + 64], fill=col)
        d.text((x0 + 34, ry + 9), repo, font=fonts["mono_b_16"], fill=th["ink"])
        d.text((x0 + 34, ry + 32), desc, font=fonts["mono_r_13"], fill=th["ink2"])
        # Big segmented RPG stat bar
        bx, by = x0 + 34, ry + 54
        n_seg = 38
        filled = int(n_seg * ratio * prog)
        for s in range(n_seg):
            sx = bx + s * 14
            d.rectangle([sx, by, sx + 10, by + 8], fill=col if s < filled else th["border"])

    # Live signal strip at bottom
    oy0, oy1 = y1 - 58, y1 - 16
    draw_hud_box(d, x0 + 18, oy0, x1 - 18, oy1, fill=th["well"], outline=th["border"], ch=5)
    pts = []
    for i in range(96):
        u = i / 95.0
        px = x0 + 28 + u * (x1 - x0 - 56)
        s = (u * 3.0 + global_t * 1.4) % 3.0
        val = 0.14 * math.sin(s * 16.0) + 0.72 * math.exp(-((s - 2.15) / 0.09) ** 2)
        py = oy1 - 8 - val * 24
        pts.append((px, py, val))
    for i in range(len(pts) - 1):
        p1, p2 = pts[i], pts[i + 1]
        col = th["pink"] if max(p1[2], p2[2]) > 0.55 else acc
        d.line([(p1[0], p1[1]), (p2[0], p2[1])], fill=col, width=2)
    d.text((x0 + 28, oy0 + 4), "LIVE TELEMETRY // EWAT MMD2 DRIFT DETECTOR", font=fonts["mono_b_11"], fill=th["ink3"])
    d.text((x1 - 28, oy0 + 4), "UPSTREAM: otel-rust · litellm", font=fonts["mono_r_11"], fill=th["ink3"], anchor="ra")


def render_theme(mode: str) -> None:
    th = THEMES[mode]
    fonts = load_fonts()
    out_gif = ASSETS / f"hero-{mode}.gif"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for f in range(TOTAL_FRAMES):
            global_t = f / FPS
            scene_idx = min(N_SCENES - 1, int(global_t // SCENE_SEC))
            local_t = global_t - scene_idx * SCENE_SEC

            img = Image.new("RGB", (W, H), th["bg"])
            d = ImageDraw.Draw(img)
            draw_frame(d, th, fonts, global_t)
            draw_left_character(d, th, fonts, global_t, scene_idx)
            draw_right_loadout(d, th, fonts, global_t, scene_idx, local_t)

            img.save(tmp_dir / f"frame_{f:04d}.png")
            if f in (28, 76, 124):
                idx = {28: 1, 76: 2, 124: 3}[f]
                img.save(f"/tmp/hero_cs_{mode}_{idx}.png")

        palette = tmp_dir / "palette.png"
        subprocess.run(
            [
                "ffmpeg", "-y", "-framerate", str(FPS),
                "-i", str(tmp_dir / "frame_%04d.png"),
                "-vf", "palettegen=max_colors=128:stats_mode=diff",
                str(palette),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-framerate", str(FPS),
                "-i", str(tmp_dir / "frame_%04d.png"),
                "-i", str(palette),
                "-lavfi", "paletteuse=dither=bayer:bayer_scale=3",
                str(out_gif),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    print(f"wrote {out_gif} ({out_gif.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        render_theme(mode)


if __name__ == "__main__":
    main()
