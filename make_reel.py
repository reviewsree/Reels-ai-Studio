"""
make_reel.py — Cloud-ত Reel বনোৱা script
========================================

কাম:
  1. Input video/audio-ৰ কথা Whisper-এ শুনি caption (SRT file) বনায়
  2. FFmpeg-এ video-টো vertical 9:16 কৰি caption জ্বলাই (burn কৰি) দিয়ে

চলোৱাৰ নিয়ম:
  python make_reel.py input.mp4 output.mp4

আগতে লাগিব:
  - Python 3.10+
  - pip install -r requirements.txt   (faster-whisper install হ'ব)
  - FFmpeg computer/cloud-ত install থকা
"""

import subprocess
import sys
from pathlib import Path


def format_time(seconds: float) -> str:
    """Seconds-ক SRT caption-ৰ time format-লৈ সলায়। Example: 65.5 -> 00:01:05,500"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def make_captions(input_path: str, srt_path: str) -> None:
    """Whisper ব্যৱহাৰ কৰি কথাৰ পৰা caption (SRT) বনায়।"""
    from faster_whisper import WhisperModel

    # "tiny" model = আটাইতকৈ সৰু আৰু বেগী। ডাঙৰ model = বেছি শুদ্ধ, কিন্তু লেহেম।
    # Assamese/Hindi-ৰ বাবে "small" বা "medium" ভাল, কিন্তু RAM বেছি লাগে।
    model = WhisperModel("tiny", device="cpu", compute_type="int8")

    segments, info = model.transcribe(input_path)
    print(f"Language ধৰা পৰিল: {info.language}")

    with open(srt_path, "w", encoding="utf-8") as f:
        for i, segment in enumerate(segments, start=1):
            f.write(f"{i}\n")
            f.write(f"{format_time(segment.start)} --> {format_time(segment.end)}\n")
            f.write(f"{segment.text.strip()}\n\n")

    print(f"Caption সাজু: {srt_path}")


def make_vertical_reel(input_path: str, srt_path: str, output_path: str) -> None:
    """FFmpeg-এ video vertical 1080x1920 কৰে আৰু caption জ্বলাই দিয়ে।"""
    # scale + crop: video-টো 1080x1920 (9:16) frame-ত ভৰায়
    # subtitles: SRT caption video-ৰ ওপৰত জ্বলাই দিয়ে
    video_filter = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        f"subtitles={srt_path}:force_style='FontSize=18,PrimaryColour=&HFFFFFF&,"
        "OutlineColour=&H000000&,BorderStyle=1,Outline=2,Alignment=2,MarginV=60'"
    )

    command = [
        "ffmpeg", "-y",
        "-i", input_path,
        "-vf", video_filter,
        "-c:a", "aac",
        output_path,
    ]
    subprocess.run(command, check=True)
    print(f"Reel সাজু: {output_path}")


def main() -> None:
    if len(sys.argv) != 3:
        print("ব্যৱহাৰ: python make_reel.py input.mp4 output.mp4")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]
    srt_path = str(Path(output_path).with_suffix(".srt"))

    make_captions(input_path, srt_path)
    make_vertical_reel(input_path, srt_path, output_path)


if __name__ == "__main__":
    main()
