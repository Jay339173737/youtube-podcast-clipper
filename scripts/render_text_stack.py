#!/usr/bin/env python3
"""Render Pinterest-style mixed-font text stacking onto a clean speaker-first podcast clip."""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

PY314 = r"C:\Users\jayro\AppData\Local\Programs\Python\Python314\python.exe"
try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    if Path(PY314).exists() and Path(sys.executable).resolve() != Path(PY314).resolve():
        sys.exit(subprocess.call([PY314, *sys.argv]))
    sys.exit("Error: Pillow (PIL) is required (install Pillow or run via Python 3.14).")

W = 1080
H = 1920
FPS = 30000 / 1001  # 29.97 fps matching CapCut 1204/1202
WIN_X = 50
WIN_Y = 585
WIN_W = 980
WIN_H = 1000
WIN_RADIUS = 52

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SANS = r"C:\Users\jayro\AppData\Local\Microsoft\Windows\Fonts\Poppins-SemiBold.ttf"
FALLBACK_SANS = [
    r"C:\Users\jayro\AppData\Local\Microsoft\Windows\Fonts\Poppins-Bold.ttf",
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
]
DEFAULT_SCRIPT = str(SKILL_ROOT / "assets" / "fonts" / "Yellowtail-Regular.ttf")
FALLBACK_SCRIPT = [
    str(SKILL_ROOT / "assets" / "fonts" / "GreatVibes-Regular.ttf"),
    r"C:\Windows\Fonts\GARAIT.TTF",
]

WHITE = (255, 255, 255)


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if v < lo else (hi if v > hi else v)


def ease_out_cubic(u: float) -> float:
    u = clamp(u)
    return 1.0 - (1.0 - u) ** 3


def resolve_font(primary: str, fallbacks: list[str]) -> str:
    for cand in [primary, *fallbacks]:
        if cand and Path(cand).exists():
            return cand
    sys.exit(f"Error: font file not found (tried {primary}).")


def parse_hex_color(hex_str: str) -> tuple[int, int, int]:
    h = hex_str.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return (245, 184, 46)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def parse_el(val: str | dict | None, default_at: float) -> tuple[str, float] | None:
    if val is None:
        return None
    if isinstance(val, dict):
        txt = str(val.get("text", "")).strip()
        if not txt:
            return None
        return txt, float(val.get("at", default_at))
    txt = str(val).strip()
    return (txt, default_at) if txt else None


def measure_tracked(text: str, font: ImageFont.FreeTypeFont, tracking: float) -> tuple[int, int, int, int]:
    """Return tight ink bounding box (w, h, y_top_offset, baseline_adjust) for tracked text."""
    if not text:
        return 0, 0, 0, 0
    dummy = Image.new("RGBA", (8, 8))
    d = ImageDraw.Draw(dummy)
    min_x, min_y = 10**9, 10**9
    max_x, max_y = -(10**9), -(10**9)
    cx = 0.0
    for idx, ch in enumerate(text):
        bx = d.textbbox((0, 0), ch, font=font)
        min_x = min(min_x, int(round(cx + bx[0])))
        min_y = min(min_y, bx[1])
        max_x = max(max_x, int(round(cx + bx[2])))
        max_y = max(max_y, bx[3])
        adv = d.textlength(ch, font=font)
        if idx < len(text) - 1:
            adv += tracking
        cx += adv
    return max(1, max_x - min_x), max(1, max_y - min_y), min_x, min_y


def draw_tracked_onto(
    layer: Image.Image,
    x: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: float,
) -> None:
    d = ImageDraw.Draw(layer, "RGBA")
    cx = x
    for idx, ch in enumerate(text):
        d.text((cx, y), ch, font=font, fill=fill)
        adv = d.textlength(ch, font=font)
        if idx < len(text) - 1:
            adv += tracking
        cx += adv


def build_text_sprite(
    text: str,
    font_path: str,
    size_px: int,
    color_rgb: tuple[int, int, int],
    tracking_px: float,
    appear_u: float,
    is_script: bool = False,
) -> Image.Image | None:
    """Render a crisp 2x-supersampled text piece with settle scale and transparent margins."""
    if not text or appear_u <= 0.01:
        return None
    S = 2
    alpha_u = clamp(appear_u)
    settle = 0.95 + 0.05 * ease_out_cubic(alpha_u)
    eff_size = max(12, int(round(size_px * S * settle)))
    eff_track = 0.0 if is_script else tracking_px * S * settle
    font = ImageFont.truetype(font_path, eff_size)

    if is_script:
        dummy = Image.new("RGBA", (8, 8))
        bx = ImageDraw.Draw(dummy).textbbox((0, 0), text, font=font)
        tw, th = max(2, bx[2] - bx[0]), max(2, bx[3] - bx[1])
        ox, oy = bx[0], bx[1]
    else:
        tw, th, ox, oy = measure_tracked(text, font, eff_track)

    # Generous pad prevents script overhangs (f, g, y, j, S) from ever clipping
    pad = 68 if is_script else 36
    cw = tw + pad * 2
    ch = th + pad * 2
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw_x = pad - ox
    draw_y = pad - oy
    rgba = (*color_rgb, int(round(255 * alpha_u)))

    if is_script:
        ImageDraw.Draw(canvas, "RGBA").text((draw_x, draw_y), text, font=font, fill=rgba)
    else:
        draw_tracked_onto(canvas, draw_x, draw_y, text, font, rgba, eff_track)

    return canvas.resize((max(2, cw // S), max(2, ch // S)), Image.Resampling.LANCZOS), pad // S, tw // S, th // S


def render_lockup_overlay(
    lockup: dict,
    t: float,
    sans_font: str,
    script_font: str,
    accent_rgb: tuple[int, int, int],
    anchor_y: int,
) -> Image.Image:
    """Compose a single Pinterest-style stacked lockup into a WIN_W x WIN_H RGBA frame with subtle soft shadow."""
    st = float(lockup["start"])
    layer = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    layout = str(lockup.get("layout", "simple")).lower()
    base_cx = WIN_W // 2 + int(lockup.get("offset_x", 0))
    cy = int(lockup.get("anchor_y", anchor_y))

    def anim_u(at_t: float) -> float:
        return clamp((t - at_t) / 0.08)

    def place_sprite(
        sprite_info: tuple[Image.Image, int, int, int] | None,
        ink_x: int,
        ink_y: int,
    ) -> None:
        if sprite_info is None:
            return
        sp, pad, _, _ = sprite_info
        layer.alpha_composite(sp, (ink_x - pad, ink_y - pad))

    if layout == "simple":
        sans_sz = int(lockup.get("size", 52))
        track = float(lockup.get("tracking", -1.4))
        raw_lines = lockup.get("lines")
        if raw_lines is None:
            txt = str(lockup.get("text", "")).strip()
            raw_lines = [line for line in txt.splitlines() if line.strip()]
        parsed = [p for p in (parse_el(x, st) for x in raw_lines) if p is not None]
        if not parsed:
            return layer
        measured = []
        full_font = ImageFont.truetype(sans_font, sans_sz * 2)
        for text, at_t in parsed:
            tw2, th2, _, _ = measure_tracked(text, full_font, track * 2)
            measured.append((text, at_t, max(2, tw2 // 2), max(2, th2 // 2)))
        line_gap = int(round(sans_sz * 0.22))
        tot_h = sum(m[3] for m in measured) + line_gap * (len(measured) - 1)
        cur_y = cy - tot_h // 2
        for text, at_t, tw, th in measured:
            sp = build_text_sprite(text, sans_font, sans_sz, WHITE, track, anim_u(at_t), is_script=False)
            place_sprite(sp, base_cx - tw // 2, cur_y)
            cur_y += th + line_gap

    elif layout == "tier3":
        sans_sz = int(lockup.get("sans_size", 42))
        script_sz = int(lockup.get("hero_size", 116))
        track = float(lockup.get("tracking", -1.2))
        top_el = parse_el(lockup.get("top"), st)
        hero_el = parse_el(lockup.get("hero"), st)
        bot_el = parse_el(lockup.get("bottom"), st)

        f_sans = ImageFont.truetype(sans_font, sans_sz * 2)
        f_scr = ImageFont.truetype(script_font, script_sz * 2)
        blocks: list[tuple[str, str, float, int, int]] = []
        if top_el:
            tw2, th2, _, _ = measure_tracked(top_el[0], f_sans, track * 2)
            blocks.append(("sans", top_el[0], top_el[1], max(2, tw2 // 2), max(2, th2 // 2)))
        if hero_el:
            bx = ImageDraw.Draw(Image.new("RGBA", (8, 8))).textbbox((0, 0), hero_el[0], font=f_scr)
            blocks.append(("script", hero_el[0], hero_el[1], max(2, (bx[2] - bx[0]) // 2), max(2, (bx[3] - bx[1]) // 2)))
        if bot_el:
            tw2, th2, _, _ = measure_tracked(bot_el[0], f_sans, track * 2)
            blocks.append(("sans", bot_el[0], bot_el[1], max(2, tw2 // 2), max(2, th2 // 2)))

        # Tight editorial tuck where script ascenders/descenders kiss adjacent white lines
        gap = int(lockup.get("gap", -4))
        tot_h = sum(b[4] for b in blocks) + gap * max(0, len(blocks) - 1)
        cur_y = cy - tot_h // 2

        # Draw sans lines first, hero gold script on top (matches Pinterest layering)
        placed: list[tuple[str, str, float, int, int, int]] = []
        for kind, text, at_t, tw, th in blocks:
            placed.append((kind, text, at_t, tw, cur_y, th))
            cur_y += th + gap

        for pass_kind in ("sans", "script"):
            for kind, text, at_t, tw, py, _ in placed:
                if kind != pass_kind:
                    continue
                is_scr = kind == "script"
                sp = build_text_sprite(
                    text,
                    script_font if is_scr else sans_font,
                    script_sz if is_scr else sans_sz,
                    accent_rgb if is_scr else WHITE,
                    track,
                    anim_u(at_t),
                    is_script=is_scr,
                )
                place_sprite(sp, base_cx - tw // 2, py)

    elif layout == "bento_left":
        big_sz = int(lockup.get("left_size", 112))
        sm_sz = int(lockup.get("right_size", 38))
        hero_sz = int(lockup.get("hero_size", 114))
        track = float(lockup.get("tracking", -1.2))
        left_el = parse_el(lockup.get("left"), st)
        r_raw = lockup.get("right_lines", [])
        r_els = [p for p in (parse_el(x, st) for x in r_raw) if p is not None]
        hero_el = parse_el(lockup.get("bottom_hero") or lockup.get("hero"), st)

        f_big = ImageFont.truetype(sans_font, big_sz * 2)
        f_sm = ImageFont.truetype(sans_font, sm_sz * 2)
        f_scr = ImageFont.truetype(script_font, hero_sz * 2)

        lw, lh = (0, 0)
        if left_el:
            lw2, lh2, _, _ = measure_tracked(left_el[0], f_big, track * 2)
            lw, lh = max(2, lw2 // 2), max(2, lh2 // 2)
        r_meas = []
        for rt, rat in r_els:
            rw2, rh2, _, _ = measure_tracked(rt, f_sm, track * 2)
            r_meas.append((rt, rat, max(2, rw2 // 2), max(2, rh2 // 2)))
        r_gap = 6
        r_block_w = max((m[2] for m in r_meas), default=0)
        r_block_h = sum(m[3] for m in r_meas) + r_gap * max(0, len(r_meas) - 1)
        col_gap = 18
        top_w = lw + (col_gap if (lw and r_block_w) else 0) + r_block_w
        top_h = max(lh, r_block_h)

        hw, hh = (0, 0)
        if hero_el:
            hbx = ImageDraw.Draw(Image.new("RGBA", (8, 8))).textbbox((0, 0), hero_el[0], font=f_scr)
            hw, hh = max(2, (hbx[2] - hbx[0]) // 2), max(2, (hbx[3] - hbx[1]) // 2)

        v_gap = int(lockup.get("gap", -8))
        tot_h = top_h + (v_gap + hh if hh else 0)
        top_y = cy - tot_h // 2
        top_x0 = base_cx - top_w // 2

        if left_el:
            sp_l = build_text_sprite(left_el[0], sans_font, big_sz, WHITE, track, anim_u(left_el[1]), is_script=False)
            place_sprite(sp_l, top_x0, top_y + (top_h - lh) // 2)
        cur_ry = top_y + (top_h - r_block_h) // 2
        for rt, rat, rw, rh in r_meas:
            sp_r = build_text_sprite(rt, sans_font, sm_sz, WHITE, track, anim_u(rat), is_script=False)
            place_sprite(sp_r, top_x0 + lw + col_gap, cur_ry)
            cur_ry += rh + r_gap
        if hero_el:
            sp_h = build_text_sprite(hero_el[0], script_font, hero_sz, accent_rgb, 0.0, anim_u(hero_el[1]), is_script=True)
            place_sprite(sp_h, base_cx - hw // 2, top_y + top_h + v_gap)

    elif layout == "bento_script":
        top_sz = int(lockup.get("top_size", 108))
        sm_sz = int(lockup.get("right_size", 38))
        bot_sz = int(lockup.get("hero_size", 112))
        track = float(lockup.get("tracking", -1.2))
        top_el = parse_el(lockup.get("top_hero"), st)
        r_raw = lockup.get("right_lines", [])
        r_els = [p for p in (parse_el(x, st) for x in r_raw) if p is not None]
        bot_el = parse_el(lockup.get("bottom_hero"), st)

        f_top = ImageFont.truetype(script_font, top_sz * 2)
        f_sm = ImageFont.truetype(sans_font, sm_sz * 2)
        f_bot = ImageFont.truetype(script_font, bot_sz * 2)
        dummy_d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

        tw, th = (0, 0)
        if top_el:
            tbx = dummy_d.textbbox((0, 0), top_el[0], font=f_top)
            tw, th = max(2, (tbx[2] - tbx[0]) // 2), max(2, (tbx[3] - tbx[1]) // 2)
        r_meas = []
        for rt, rat in r_els:
            rw2, rh2, _, _ = measure_tracked(rt, f_sm, track * 2)
            r_meas.append((rt, rat, max(2, rw2 // 2), max(2, rh2 // 2)))
        r_gap = 6
        r_block_w = max((m[2] for m in r_meas), default=0)
        r_block_h = sum(m[3] for m in r_meas) + r_gap * max(0, len(r_meas) - 1)
        col_gap = 12
        top_w = tw + (col_gap if (tw and r_block_w) else 0) + r_block_w
        top_h = max(th, r_block_h)

        bw, bh = (0, 0)
        if bot_el:
            bbx = dummy_d.textbbox((0, 0), bot_el[0], font=f_bot)
            bw, bh = max(2, (bbx[2] - bbx[0]) // 2), max(2, (bbx[3] - bbx[1]) // 2)

        v_gap = int(lockup.get("gap", -14))
        tot_h = top_h + (v_gap + bh if bh else 0)
        top_y = cy - tot_h // 2
        top_x0 = base_cx - top_w // 2

        # Small white right-hand stack first, gold scripts on top
        cur_ry = top_y + (top_h - r_block_h) // 2 + 6
        for rt, rat, rw, rh in r_meas:
            sp_r = build_text_sprite(rt, sans_font, sm_sz, WHITE, track, anim_u(rat), is_script=False)
            place_sprite(sp_r, top_x0 + tw + col_gap, cur_ry)
            cur_ry += rh + r_gap
        if top_el:
            sp_t = build_text_sprite(top_el[0], script_font, top_sz, accent_rgb, 0.0, anim_u(top_el[1]), is_script=True)
            place_sprite(sp_t, top_x0, top_y + (top_h - th) // 2)
        if bot_el:
            sp_b = build_text_sprite(bot_el[0], script_font, bot_sz, accent_rgb, 0.0, anim_u(bot_el[1]), is_script=True)
            place_sprite(sp_b, base_cx - bw // 2, top_y + top_h + v_gap)

    # Subtle soft drop shadow (alpha=135, blur=7, offset=(0, 3)) — never hard black outline or box
    alpha_ch = layer.getchannel("A")
    shadow_alpha = alpha_ch.point(lambda p: int(p * 0.52)).filter(ImageFilter.GaussianBlur(radius=7))
    shadow = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    shadow_fill = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 255))
    shadow_fill.putalpha(shadow_alpha)
    shadow.alpha_composite(shadow_fill, (0, 3))
    shadow.alpha_composite(layer)
    return shadow


def build_aroll_vignette(strength: float = 0.28) -> Image.Image:
    vig = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    px = vig.load()
    cx, cy = WIN_W / 2.0, WIN_H * 0.45
    for y in range(WIN_H):
        dy = (y - cy) / (WIN_H * 0.56)
        for x in range(WIN_W):
            dx = (x - cx) / (WIN_W * 0.55)
            r = math.sqrt(dx * dx + dy * dy)
            edge = clamp((r - 0.64) / 0.58)
            a = min(145, int(round((edge ** 1.8) * 140.0 * strength)))
            px[x, y] = (4, 5, 8, a)
    return vig


def build_rounded_window_mask() -> Image.Image:
    scale = 2
    m = Image.new("L", (WIN_W * scale, WIN_H * scale), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle(
        (0, 0, WIN_W * scale - 1, WIN_H * scale - 1),
        radius=WIN_RADIUS * scale,
        fill=255,
    )
    return m.resize((WIN_W, WIN_H), Image.Resampling.LANCZOS)


def build_sub_breaths_filter(sub_breaths: list[float], no_subs: bool) -> str:
    if no_subs or not sub_breaths:
        return "[0:a]aresample=48000,aformat=channel_layouts=stereo[a_out]"
    filters = []
    mix_labels = ["[0:a]"]
    for idx, t0 in enumerate(sub_breaths):
        ms = max(0, int(round(float(t0) * 1000)))
        filters.append(
            f"sine=frequency=52:duration=0.45:sample_rate=48000,"
            f"aformat=channel_layouts=stereo,"
            f"afade=t=in:st=0:d=0.06,afade=t=out:st=0.20:d=0.25,"
            f"volume=-19.0dB,adelay={ms}|{ms}[sub_{idx}]"
        )
        mix_labels.append(f"[sub_{idx}]")
    filters.append(
        f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0,"
        f"alimiter=limit=0.82,volume=-0.4dB,aresample=48000,aformat=channel_layouts=stereo[a_out]"
    )
    return ";\n".join(filters)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render Pinterest-style mixed-font text stacking onto a clean base podcast Short."
    )
    parser.add_argument("--input", required=True, help="Clean captionless base MP4 from render_podcast_clip.py.")
    parser.add_argument("--stacks-json", required=True, help="JSON spec of stacked lockups & sub_breaths.")
    parser.add_argument("--output", required=True, help="Final output MP4 path.")
    parser.add_argument("--sans-font", default=DEFAULT_SANS, help="Primary geometric sans TTF path.")
    parser.add_argument("--script-font", default=DEFAULT_SCRIPT, help="Accent brush-script TTF path.")
    parser.add_argument("--accent-color", default="#F5B82E", help="Accent hex color. Default: #F5B82E.")
    parser.add_argument("--anchor-y", type=int, default=690, help="Vertical center inside 980x1000 window.")
    parser.add_argument("--no-grade", action="store_true", help="Disable subtle film grade & edge vignette.")
    parser.add_argument("--no-sub-breaths", action="store_true", help="Disable optional 52 Hz sub-breaths.")
    args = parser.parse_args()

    base_mp4 = Path(args.input).expanduser().resolve()
    if not base_mp4.exists():
        sys.exit(f"Error: input MP4 not found: {base_mp4}")
    spec_path = Path(args.stacks_json).expanduser().resolve()
    if not spec_path.exists():
        sys.exit(f"Error: stacks JSON not found: {spec_path}")

    raw_spec = json.loads(spec_path.read_text(encoding="utf-8-sig"))
    if isinstance(raw_spec, list):
        lockups = raw_spec
        sub_breaths: list[float] = []
    else:
        lockups = list(raw_spec.get("lockups", []))
        sub_breaths = [float(x) for x in raw_spec.get("sub_breaths", [])]

    sans_font = resolve_font(args.sans_font, FALLBACK_SANS)
    script_font = resolve_font(args.script_font, FALLBACK_SCRIPT)
    accent_rgb = parse_hex_color(args.accent_color)
    out_mp4 = Path(args.output).expanduser().resolve()
    out_mp4.parent.mkdir(parents=True, exist_ok=True)

    aroll_vig = build_aroll_vignette()
    win_mask = build_rounded_window_mask()

    with tempfile.TemporaryDirectory(prefix="text_stack_") as tmp:
        tmp_dir = Path(tmp)
        audio_fc = build_sub_breaths_filter(sub_breaths, args.no_sub_breaths)
        fc_file = tmp_dir / "audio.txt"
        fc_file.write_text(audio_fc, encoding="utf-8")

        if args.no_grade:
            dec_cmd = [
                "ffmpeg", "-v", "error", "-i", str(base_mp4),
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
            ]
        else:
            dec_fc = (
                f"[0:v]crop={WIN_W}:{WIN_H}:{WIN_X}:{WIN_Y},"
                f"eq=saturation=0.80:contrast=1.06:brightness=-0.015:gamma=0.97,"
                f"noise=alls=2:allf=t[graded];"
                f"[0:v][graded]overlay={WIN_X}:{WIN_Y},format=rgb24[v_dec]"
            )
            dec_cmd = [
                "ffmpeg", "-v", "error", "-i", str(base_mp4),
                "-filter_complex", dec_fc, "-map", "[v_dec]",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
            ]

        enc_cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(base_mp4),
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", f"{FPS:.4f}", "-i", "-",
            "-/filter_complex", str(fc_file),
            "-map", "1:v", "-map", "[a_out]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart", "-shortest", str(out_mp4),
        ]

        dec = subprocess.Popen(dec_cmd, stdout=subprocess.PIPE)
        enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)
        frame_bytes = W * H * 3
        frame_idx = 0
        try:
            assert dec.stdout is not None and enc.stdin is not None
            while True:
                buf = dec.stdout.read(frame_bytes)
                if len(buf) < frame_bytes:
                    break
                t = frame_idx / FPS
                canvas = Image.frombytes("RGB", (W, H), buf).convert("RGBA")
                win_img = canvas.crop((WIN_X, WIN_Y, WIN_X + WIN_W, WIN_Y + WIN_H))
                if not args.no_grade:
                    win_img.alpha_composite(aroll_vig)

                for lk in lockups:
                    if float(lk["start"]) <= t < float(lk["end"]):
                        ov = render_lockup_overlay(
                            lk, t, sans_font, script_font, accent_rgb, args.anchor_y
                        )
                        win_img.alpha_composite(ov)
                        break

                canvas.paste(win_img, (WIN_X, WIN_Y), win_mask)
                enc.stdin.write(canvas.convert("RGB").tobytes())
                frame_idx += 1
        finally:
            if dec.stdout:
                dec.stdout.close()
            if enc.stdin:
                enc.stdin.close()
            dec.wait()
            enc.wait()

        if dec.returncode != 0 or enc.returncode != 0:
            sys.exit(f"Pipeline failed: dec={dec.returncode}, enc={enc.returncode}")

    print(f"Rendered text-stack clip ({frame_idx} frames): {out_mp4}")


if __name__ == "__main__":
    main()
