"""Mux silent rendered video with narration and verify the target MP4."""

import argparse
import json
import shutil
import subprocess
from pathlib import Path


DIMENSIONS = {"4:3": (1440, 1080), "3:4": (1080, 1440)}


def binary(name, supplied):
    if supplied:
        return supplied
    if Path("E:/common/video/ffmpeg/bin").is_dir():
        preferred = Path("E:/common/video/ffmpeg/bin") / f"{name}.exe"
        if preferred.is_file():
            return str(preferred)
    found = shutil.which(name)
    if not found:
        raise SystemExit(f"{name} was not found. Set --{name} to the executable path.")
    return found


def probe(executable, path):
    output = subprocess.check_output([
        executable, "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(path),
    ])
    return json.loads(output)


def first_stream(data, kind):
    for stream in data["streams"]:
        if stream["codec_type"] == kind:
            return stream
    raise SystemExit(f"No {kind} stream found.")


def duration(stream, data):
    return float(stream.get("duration") or data["format"]["duration"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("picture", type=Path, help="Rendered video in the target aspect ratio")
    parser.add_argument("narration", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ratio", choices=DIMENSIONS, required=True)
    parser.add_argument("--ffmpeg")
    parser.add_argument("--ffprobe")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".mp4" or args.output.exists():
        parser.error("Choose a new .mp4 output path.")

    ffmpeg = binary("ffmpeg", args.ffmpeg)
    ffprobe = binary("ffprobe", args.ffprobe)
    picture = probe(ffprobe, args.picture)
    audio = probe(ffprobe, args.narration)
    video_stream = first_stream(picture, "video")
    audio_stream = first_stream(audio, "audio")
    width, height = DIMENSIONS[args.ratio]
    source_width, source_height = video_stream["width"], video_stream["height"]
    if (source_width * height != source_height * width
            or video_stream.get("sample_aspect_ratio", "1:1") not in ("1:1", "N/A")):
        parser.error("Render the picture in the target aspect ratio with square pixels first.")
    if abs(duration(video_stream, picture) - duration(audio_stream, audio)) > 0.12:
        parser.error("Picture and narration lengths must match within 120 ms.")

    subprocess.run([
        ffmpeg, "-nostdin", "-v", "error", "-xerror", "-n",
        "-i", str(args.picture), "-i", str(args.narration),
        "-map", "0:v:0", "-map", "1:a:0",
        "-vf", f"scale={width}:{height}:flags=lanczos,setsar=1,format=yuv420p",
        "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", str(args.output),
    ], check=True)
    subprocess.run([
        ffmpeg, "-nostdin", "-v", "error", "-xerror", "-i", str(args.output),
        "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-",
    ], check=True)
    result = probe(ffprobe, args.output)
    print(json.dumps({
        "path": str(args.output.resolve()),
        "video": first_stream(result, "video")["codec_name"],
        "audio": first_stream(result, "audio")["codec_name"],
        "width": width, "height": height, "duration": result["format"]["duration"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
