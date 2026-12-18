"""Extract frames at explicit seconds from a local video using FFmpeg."""
import argparse
import math
from pathlib import Path
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="Local source video")
    parser.add_argument("output", type=Path, help="New directory for JPEG frames")
    parser.add_argument("seconds", nargs="+", type=float, help="Offsets in seconds")
    args = parser.parse_args()
    video = args.video.resolve()
    output = args.output.resolve()
    if not video.is_file():
        parser.error("video must be an existing local file")
    if output.exists():
        parser.error("output must be a new directory")
    if len(args.seconds) > 30 or any(not math.isfinite(t) or t < 0 for t in args.seconds):
        parser.error("provide up to 30 finite, nonnegative timestamps")
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        parser.error("install FFmpeg and ensure ffmpeg and ffprobe are on PATH")
    try:
        probe = subprocess.run(
            [ffprobe, "-v", "error", "-protocol_whitelist", "file",
             "-select_streams", "v:0", "-show_entries", "stream=codec_type",
             "-of", "default=nw=1:nk=1", str(video)],
            capture_output=True, text=True, check=True,
        )
        if probe.stdout.strip() != "video":
            parser.error("no video stream found")
        output.mkdir()
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Cannot open source or create output: {exc}", file=sys.stderr)
        return 1
    failed = False
    for index, timestamp in enumerate(args.seconds, 1):
        label = f"{timestamp:.6f}".rstrip("0").rstrip(".")
        image = output / f"frame-{index:02d}-{label}s.jpg"
        try:
            subprocess.run(
                [ffmpeg, "-v", "error", "-nostdin", "-n",
                 "-protocol_whitelist", "file", "-ss", str(timestamp),
                 "-i", str(video), "-map", "0:v:0", "-frames:v", "1",
                 "-q:v", "3", "-update", "1", str(image)],
                check=True,
            )
            if not image.is_file() or not image.stat().st_size:
                raise ValueError("no frame at this timestamp")
            print(f"{timestamp:g}s\t{image.name}")
        except (OSError, ValueError, subprocess.CalledProcessError) as exc:
            failed = True
            print(f"{timestamp:g}s: {exc}", file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
