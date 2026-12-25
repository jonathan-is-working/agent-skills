#!/usr/bin/env python3
"""Build a README animation from still frames or one video, using ffmpeg.

Examples:
  make_gif.py frames/*.png --out assets/demo.gif --hold 1.0 --last 2.0
  make_gif.py start.png key1.png:0.3 key2.png:0.3 result.png:2.5 --out assets/demo.gif
  make_gif.py recording.mp4 --out assets/demo.gif --fps 10

It also writes a contact sheet (--sheet), at most 16 samples, so the whole
animation can be checked in one image. Exit code: 0 written, 1 ffmpeg failed, 2 wrong usage.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VIDEO = {".mp4", ".webm", ".mov", ".mkv", ".avi"}
STILL = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
PALETTE = "split[a][b];[a]palettegen=stats_mode={stats}[p];[b][p]paletteuse={use}"


def ffmpeg(*args: str) -> None:
    done = subprocess.run(["ffmpeg", "-y", "-nostdin", "-loglevel", "error", *args], capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(done.stderr.strip() or "ffmpeg failed")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("inputs", nargs="+", help="stills in order, each with an optional :seconds, or one video")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--hold", type=float, default=1.0, help="seconds per still (default 1.0)")
    parser.add_argument("--last", type=float, help="seconds for the last still (default: twice --hold)")
    parser.add_argument("--fps", type=float, default=10, help="frames per second for a video (default 10)")
    parser.add_argument("--width", type=int, default=1000, help="maximum width in pixels (default 1000)")
    parser.add_argument("--sheet", type=Path, help="also write a contact sheet to this PNG")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        parser.error("ffmpeg is required")
    timing: list[float | None] = []
    paths: list[Path] = []
    for raw in args.inputs:
        timed = None if Path(raw).is_file() else re.fullmatch(r"(.+):(\d+(?:\.\d+)?)", raw)
        paths.append(Path(timed.group(1) if timed else raw))
        timing.append(float(timed.group(2)) if timed else None)
    args.inputs = paths
    missing = [str(path) for path in args.inputs if not path.is_file()]
    if missing:
        parser.error(f"not found: {', '.join(missing)}")
    if args.out.suffix.lower() != ".gif":
        parser.error("--out must end in .gif")
    if min(args.hold, args.fps, args.width) <= 0 or (args.last is not None and args.last <= 0):
        parser.error("--hold, --last, --fps and --width must be positive")
    if any(value is not None and value <= 0 for value in timing):
        parser.error("seconds after a still must be positive")
    kinds = {path.suffix.lower() for path in args.inputs}
    is_video = len(args.inputs) == 1 and kinds <= VIDEO
    if not is_video and not kinds <= STILL:
        parser.error("give stills (png, jpg, webp, bmp) or exactly one video")
    if not is_video and len(args.inputs) < 2:
        parser.error("an animation needs at least two stills")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    scale = f"scale='min({args.width},iw)':-2:flags=lanczos"
    last = args.last if args.last is not None else args.hold * 2
    default = [args.hold] * (len(args.inputs) - 1) + [last]
    holds = [value if value is not None else other for value, other in zip(timing, default)]
    try:
        if is_video:
            chain = f"fps={args.fps},{scale}," + PALETTE.format(stats="diff", use="dither=bayer:bayer_scale=5")
            ffmpeg("-i", str(args.inputs[0]), "-filter_complex", chain, "-loop", "0", str(args.out))
        else:
            seen = [hashlib.sha256(path.read_bytes()).digest() for path in args.inputs]
            for before, after, one, two in zip(args.inputs, args.inputs[1:], seen, seen[1:]):
                if one == two:
                    print(f"warning: {after.name} is identical to {before.name}: did the action work?")
            with tempfile.TemporaryDirectory() as folder:
                # Numbered PNG copies, so that any file name works.
                size = "scale=trunc(iw/2)*2:trunc(ih/2)*2"
                for index, path in enumerate(args.inputs):
                    ffmpeg("-i", str(path), "-vf", f"{scale},{size}", "-frames:v", "1", f"{folder}/{index:04d}.png")
                sizes = {Path(folder, f"{index:04d}.png").read_bytes()[16:24] for index in range(len(args.inputs))}
                if len(sizes) > 1:
                    raise RuntimeError("the stills have different sizes: capture them all with the same window")
                listing = Path(folder, "list.txt")
                rows = ["ffconcat version 1.0"]
                for index in range(len(args.inputs)):
                    rows += [f"file {index:04d}.png", f"duration {holds[index]}"]
                listing.write_text("\n".join(rows) + "\n")
                chain = PALETTE.format(stats="single", use="new=1:dither=none")
                ffmpeg("-f", "concat", "-i", str(listing), "-filter_complex", chain, "-fps_mode", "passthrough",
                       "-final_delay", str(round(holds[-1] * 100)), "-loop", "0", str(args.out))
        if args.sheet:
            args.sheet.parent.mkdir(parents=True, exist_ok=True)
            if is_video:
                pick, count = "fps=1,", 16
            else:
                step = math.ceil(len(args.inputs) / 16)
                pick = f"select=not(mod(n\\,{step}))," if step > 1 else ""
                count = math.ceil(len(args.inputs) / step)
            columns = min(4, count)
            box = "scale=480:480:force_original_aspect_ratio=decrease"
            tile = f"{pick}{box},tile={columns}x{math.ceil(count / columns)}:padding=8:color=gray"
            ffmpeg("-i", str(args.out), "-vf", tile, "-frames:v", "1", "-fps_mode", "passthrough", str(args.sheet))
    except RuntimeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    size = args.out.stat().st_size / 1_000_000
    print(f"{args.out}: {size:.2f} MB" + ("" if is_video else f", {sum(holds):.1f} s"))
    if size > 2:
        print("warning: over 2 MB: remove states, then lower --width, then --fps")
    return 0


if __name__ == "__main__":
    sys.exit(main())
