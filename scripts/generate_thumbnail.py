#!/usr/bin/env python3
"""Generate 1080x1920 vertical 'Topic + Face' podcast thumbnails via FFmpeg."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

CANVAS_W = 1080
CANVAS_H = 1920
DEFAULT_FONT = r"C:\Users\jayro\AppData\Local\Microsoft\Windows\Fonts\Poppins-ExtraBold.ttf"
FALLBACK_FONTS = [
    r"C:\Users\jayro\AppData\Local\CapCut\User Data\Cache\effect\7291877133331206658\db445fa3da0c1ede16100ae398ee64c2\TikTok-Display-Medium.ttf",
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
]


def require_bin(name: str) -> str:
    """Return full binary path or exit."""
    path = shutil.which(name)
    if not path:
        sys.exit(f"Error: required tool '{name}' was not found on PATH.")
    return path


def resolve_font(font_arg: str) -> Path:
    """Return requested font or a verified Windows fallback."""
    candidates = [Path(font_arg)] + [Path(f) for f in FALLBACK_FONTS]
    for cand in candidates:
        if cand.exists():
            return cand
    sys.exit("Error: no usable TTF font found.")


def escape_ff_path(path: Path) -> str:
    """Escape a path for FFmpeg filter options on Windows."""
    s = str(path.resolve()).replace("\\", "/")
    s = s.replace(":", r"\:")
    s = s.replace("'", r"\'")
    return s


def format_topic(raw_topic: str, keep_case: bool) -> list[str]:
    """Split topic into 1-2 crisp lines."""
    text = raw_topic.replace("\\n", "\n").strip()
    if not keep_case:
        text = text.lower()
    if "\n" in text:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()][:2]
    else:
        wrapped = textwrap.wrap(text, width=14)
        lines = wrapped[:2] if len(wrapped) <= 2 else [wrapped[0], " ".join(wrapped[1:])]
    if not lines:
        sys.exit("Error: --topic cannot be empty.")
    return lines


def pick_fontsize(lines: list[str]) -> int:
    """Choose bold headline font size fitting safely within x=112..985."""
    longest = max(len(ln) for ln in lines)
    if longest <= 10:
        return 138
    if longest <= 13:
        return 124
    if longest <= 16:
        return 110
    return 96


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render a 1080x1920 Topic + Face vertical podcast thumbnail."
    )
    parser.add_argument("--portrait", required=True, help="Input portrait image path.")
    parser.add_argument("--topic", required=True, help="1-2 line topic text (use \\n for break).")
    parser.add_argument("--output", required=True, help="Output PNG/JPG thumbnail path.")
    parser.add_argument("--font", default=DEFAULT_FONT, help="Headline TTF font path.")
    parser.add_argument(
        "--keep-case",
        action="store_true",
        help="Preserve original casing instead of auto-lowercasing topic text.",
    )
    parser.add_argument(
        "--grade-bw",
        action="store_true",
        help="Apply offline high-contrast B&W + subtle emerald/red rim grade to raw frames.",
    )
    parser.add_argument(
        "--text-y",
        type=int,
        default=490,
        help="Top Y coordinate of line 1 on 1080x1920 canvas. Default: 490.",
    )
    parser.add_argument(
        "--top-fade-end",
        type=int,
        default=840,
        help="Bottom Y coordinate where top pure-black fade reaches 0 alpha. Default: 840.",
    )
    parser.add_argument(
        "--blend",
        choices=["invert", "normal"],
        default="invert",
        help="Headline blend mode. 'invert' applies RGB difference blend over portrait. Default: invert.",
    )
    args = parser.parse_args()

    ffmpeg_bin = require_bin("ffmpeg")
    portrait_path = Path(args.portrait).expanduser().resolve()
    if not portrait_path.exists():
        sys.exit(f"Error: portrait image not found: {portrait_path}")

    out_path = Path(args.output).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    font_path = resolve_font(args.font)
    font_esc = escape_ff_path(font_path)

    lines = format_topic(args.topic, args.keep_case)
    fsize = pick_fontsize(lines)
    line_step = int(round(fsize * 1.15))

    fade_start = min(450, max(0, args.top_fade_end - 220))
    fade_span = max(1, args.top_fade_end - fade_start)

    with tempfile.TemporaryDirectory(prefix="podthumb_") as tmp:
        tmp_dir = Path(tmp)
        filters: list[str] = [
            f"[0:v]scale=w='iw*max({CANVAS_W}/iw,{CANVAS_H}/ih)':"
            f"h='ih*max({CANVAS_W}/iw,{CANVAS_H}/ih)',"
            f"crop={CANVAS_W}:{CANVAS_H},setsar=1,format=rgba[base]"
        ]
        cur = "base"

        if args.grade_bw:
            filters.append(
                f"[{cur}]hue=s=0,eq=contrast=1.28:brightness=-0.04,format=rgba[bw]"
            )
            filters.append(
                f"color=c=0x064E3B:s={CANVAS_W}x{CANVAS_H},format=rgba,"
                f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
                f"a='if(gt(Y,680),clip(round(125*(1-hypot((X-340)/520,(Y-1220)/540))),0,125),0)'[emerald]"
            )
            filters.append("[bw][emerald]overlay=0:0[bw_em]")
            filters.append(
                f"color=c=0xEF4444:s={CANVAS_W}x{CANVAS_H},format=rgba,"
                f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
                f"a='if(gt(Y,720)*gt(X,1010),clip(round(200*(X-1010)/70),0,200),0)'[redrim]"
            )
            filters.append("[bw_em][redrim]overlay=0:0[graded]")
            cur = "graded"

        # Smooth pure-black top fade so topic text sits cleanly in pitch black
        filters.append(
            f"color=c=black:s={CANVAS_W}x{CANVAS_H},format=rgba,"
            f"geq=r='0':g='0':b='0':"
            f"a='if(lt(Y,{fade_start}),255,"
            f"if(lt(Y,{args.top_fade_end}),round(255*(1-(Y-{fade_start})/{fade_span:.1f})),0))'[topfade]"
        )
        filters.append(f"[{cur}][topfade]overlay=0:0[stage_fade]")
        cur = "stage_fade"

        if args.blend == "invert":
            mask_lbl = "txt_mask_0"
            filters.append(f"color=c=black:s={CANVAS_W}x{CANVAS_H}:d=0.1[{mask_lbl}]")
            m_cur = mask_lbl
            for idx, line in enumerate(lines):
                txt_file = tmp_dir / f"line_{idx}.txt"
                txt_file.write_text(line, encoding="utf-8", newline="\n")
                m_next = f"txt_mask_{idx + 1}"
                ly = args.text_y + idx * line_step
                filters.append(
                    f"[{m_cur}]drawtext=fontfile='{font_esc}':textfile='{escape_ff_path(txt_file)}':"
                    f"expansion=none:fontsize={fsize}:fontcolor=white:x=112:y={ly}[{m_next}]"
                )
                m_cur = m_next
            filters.append(f"[{cur}]format=gbrp[fade_gbrp]")
            filters.append(f"[{m_cur}]format=gbrp[mask_gbrp]")
            filters.append("[fade_gbrp][mask_gbrp]blend=all_mode=difference,format=rgb24[v_out]")
        else:
            for idx, line in enumerate(lines):
                txt_file = tmp_dir / f"line_{idx}.txt"
                txt_file.write_text(line, encoding="utf-8", newline="\n")
                next_lbl = f"stage_t{idx}"
                ly = args.text_y + idx * line_step
                filters.append(
                    f"[{cur}]drawtext=fontfile='{font_esc}':textfile='{escape_ff_path(txt_file)}':"
                    f"expansion=none:fontsize={fsize}:fontcolor=white@0.95:"
                    f"shadowcolor=black@0.35:shadowx=0:shadowy=4:x=112:y={ly}[{next_lbl}]"
                )
                cur = next_lbl

            filters.append(f"[{cur}]format=rgb24[v_out]")
        filter_script = tmp_dir / "thumb_filters.txt"
        filter_script.write_text(";\n".join(filters), encoding="utf-8")

        cmd = [
            ffmpeg_bin,
            "-y",
            "-i",
            str(portrait_path),
            "-/filter_complex",
            str(filter_script),
            "-map",
            "[v_out]",
            "-frames:v",
            "1",
            str(out_path),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stderr, file=sys.stderr)
            sys.exit(f"FFmpeg thumbnail render failed with exit code {res.returncode}")

    print(f"Rendered thumbnail: {out_path} ({CANVAS_W}x{CANVAS_H})")


if __name__ == "__main__":
    main()
