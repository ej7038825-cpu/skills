import argparse
import json
from pathlib import Path

from faster_whisper import WhisperModel


def main():
    parser = argparse.ArgumentParser(description="Transcribe narration locally with word timestamps.")
    parser.add_argument("audio", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", default="small")
    parser.add_argument("--language")
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    if not args.audio.is_file() or args.output.exists():
        parser.error("Use an existing audio file and a new output path.")
    model = WhisperModel(
        args.model, device="cpu", compute_type="int8",
        download_root=str(args.cache) if args.cache else None,
    )
    segments, _ = model.transcribe(
        str(args.audio), language=args.language, word_timestamps=True, beam_size=5,
    )
    rows = []
    for segment in segments:
        rows.append({
            "start": segment.start, "end": segment.end, "text": segment.text.strip(),
            "words": [[w.start, w.end, w.word] for w in segment.words],
        })
        print(f"{segment.start:7.2f}  {segment.end:7.2f}  {segment.text.strip()}", flush=True)
    if not rows:
        raise SystemExit("No speech detected.")
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(rows, stream, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
