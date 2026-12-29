#!/usr/bin/env python3
"""Create a vertical YouTube Short from a visual and voiceover."""

import argparse
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--visual", required=True)
    parser.add_argument("--voiceover", required=True)
    parser.add_argument("--subtitles")
    parser.add_argument("--output", default="output/short.mp4")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        raise SystemExit("FFmpeg is not installed.")

    visual = Path(args.visual)
    voiceover = Path(args.voiceover)

    if not visual.is_file() or not voiceover.is_file():
        raise SystemExit("Visual or voiceover file not found.")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    image_extensions = {".jpg", ".jpeg", ".png", ".webp"}
    if visual.suffix.lower() in image_extensions:
        video_input = ["-loop", "1", "-i", str(visual)]
    else:
        video_input = ["-stream_loop", "-1", "-i", str(visual)]

    command = ["ffmpeg", "-y"] + video_input + ["-i", str(voiceover)]

    video_filter = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,setsar=1"
    )

    if args.subtitles:
        subtitle_file = Path(args.subtitles)
        if not subtitle_file.is_file():
            raise SystemExit("Subtitle file not found.")
        video_filter += (
            f",subtitles='{subtitle_file.resolve().as_posix()}'"
        )

    command += [
        "-vf", video_filter,
        "-r", "30",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        str(output),
    ]

    subprocess.run(command, check=True)
    print(f"Video created: {output}")
    print("Review manually. No YouTube upload or publishing is performed.")


if __name__ == "__main__":
    main()
