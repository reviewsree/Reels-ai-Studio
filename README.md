# Reels AI Studio

Cloud-ত Reel বনোৱাৰ বাবে Rideep-ৰ নিজা project।

## এই project-এ কি কৰে?

1. এটা video বা audio file লয়
2. **Whisper** (faster-whisper) ব্যৱহাৰ কৰি কথা শুনি caption বনায়
3. **FFmpeg** ব্যৱহাৰ কৰি vertical (9:16) Reel video বনায়, caption সহ

## Files

| File | কাম |
|---|---|
| `make_reel.py` | মূল script — Reel বনায় |
| `requirements.txt` | লগা Python library-ৰ তালিকা |
| `GUIDE.md` | Step-by-step শিকিবলৈ guide (Assamese + English) |

## কেনেকৈ চলাব

```bash
pip install -r requirements.txt
python make_reel.py input.mp4 output.mp4
```

বিতংকৈ জানিবলৈ `GUIDE.md` পঢ়া।
