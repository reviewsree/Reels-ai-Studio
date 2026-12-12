# GUIDE — নিজে কেনেকৈ কৰিবা (Step by Step)

এই guide-টো Rideep-ৰ বাবে। Lahe lahe পঢ়া, প্ৰতিটো step বুজি লোৱা।
Next time তুমি নিজেই এই কাম কৰিব পাৰিবা।

---

## 1. GitHub Repository মানে কি?

Repository (repo) মানে তোমাৰ project-ৰ এটা folder, যিটো GitHub-ৰ cloud-ত থাকে।
তোমাৰ repo: **reviewsree/Reels-ai-Studio**

- File যোগ কৰা = **commit**
- File GitHub-লৈ পঠিওৱা = **push**

## 2. Project-ৰ গাঁথনি (Structure)

```
Reels-ai-Studio/
├── README.md          <- project-ৰ পৰিচয়
├── GUIDE.md           <- এই guide
├── make_reel.py       <- মূল code (Reel বনায়)
└── requirements.txt   <- লগা library-ৰ নাম
```

## 3. Setup কেনেকৈ কৰে (নতুন computer/cloud-ত)

### Step 1: Python install কৰা
Python 3.10 বা তাৰ ওপৰৰ version লাগিব।

### Step 2: FFmpeg install কৰা
Video বনাবলৈ FFmpeg লাগে। Check কৰা:
```bash
ffmpeg -version
```

### Step 3: Library install কৰা
```bash
pip install -r requirements.txt
```
এইটোৱে `faster-whisper` install কৰিব — Whisper হ'ল কথা শুনি লিখা AI।

## 4. Reel কেনেকৈ বনায়

```bash
python make_reel.py input.mp4 output.mp4
```

ভিতৰত কি হয়:
1. `make_captions()` — Whisper-এ video-ৰ কথা শুনি `output.srt` caption file বনায়
2. `make_vertical_reel()` — FFmpeg-এ video 1080x1920 (9:16) কৰে আৰু caption জ্বলাই দিয়ে

## 5. সাধাৰণ ভুল (Common Mistakes)

| ভুল | কাৰণ | সমাধান |
|---|---|---|
| `ffmpeg: command not found` | FFmpeg install নাই | FFmpeg install কৰা |
| `ModuleNotFoundError: faster_whisper` | Library install নাই | `pip install -r requirements.txt` চলোৱা |
| Caption ভুল ভাষাত | tiny model সৰু | `make_reel.py`-ত `"tiny"` সলাই `"small"` কৰা |
| RAM শেষ / crash | Model ডাঙৰ | সৰু model ব্যৱহাৰ কৰা (`tiny`/`base`) |

## 6. নিজে code সলাবলৈ

- Caption-ৰ আকাৰ সলাবলৈ: `make_reel.py`-ত `FontSize=18` সলোৱা
- Whisper model সলাবলৈ: `WhisperModel("tiny", ...)`-ত নাম সলোৱা
  - `tiny` = বেগী, কম শুদ্ধ
  - `base` / `small` = লেহেম, বেছি শুদ্ধ
  - `medium` / `large` = আটাইতকৈ শুদ্ধ, কিন্তু বহুত RAM লাগে

## 7. মনত ৰাখিবা

- Code সলালে GitHub-ত push কৰিবা, নহ'লে cloud-ত পুৰণি code-এ থাকিব
- ডাঙৰ video file repo-ত নাৰাখিবা — repo code-ৰ বাবে, video-ৰ বাবে নহয়
- কিবা আটকালে Muse (Gundi)-ক সুধিবা, lahe lahe বুজাই দিম
