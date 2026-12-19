# Edit-video — เครื่องมือตัดต่อวิดีโอสั้น

ผู้ช่วยตัดต่อวิดีโอสั้นสำหรับ **TikTok, Reels และ YouTube Shorts**

| เครื่องมือ | ใช้ทำอะไร |
|---|---|
| FFmpeg | ตัดต่อ แปลงไฟล์ รวมเสียง ใส่ซับ ปรับเป็นแนวตั้ง 9:16 |
| faster-whisper | ถอดเสียงและสร้างซับ `.srt` / `.vtt` / `.txt` |
| OpenCV | วิเคราะห์ภาพและเฟรมวิดีโอ หาจุดตัดฉาก ดึงภาพตัวอย่าง |
| yt-dlp | ดาวน์โหลดวิดีโอจากลิงก์ |

> หมายเหตุ: ตัวโปรแกรมที่ติดตั้งแล้ว (`.venv`, ไฟล์ binary) ไม่ได้เก็บใน Git
> repo นี้เก็บสคริปต์และรายการแพ็กเกจไว้ รัน `install.sh` ครั้งเดียวเพื่อติดตั้งทุกอย่าง

## ติดตั้ง

ต้องมี Python 3.10+ และ FFmpeg ก่อน:

```bash
# Ubuntu/Debian
sudo apt update && sudo apt install -y ffmpeg python3-venv
# macOS
brew install ffmpeg

git clone https://github.com/hafidipb05/Edit-video.git
cd Edit-video
bash install.sh
```

เวอร์ชันที่ทดสอบแล้ว (19 ธ.ค. 2026, Python 3.12): FFmpeg 8.1.2,
faster-whisper 1.2.1, OpenCV 5.1.0, yt-dlp 2026.12.12
(`av` ถูกจำกัดไว้ที่ `<16` เพราะ faster-whisper 1.2.1 ใช้กับ PyAV รุ่นใหม่กว่านั้นไม่ได้)

## ใช้งาน

ถอดเสียง + สร้างซับ (โมเดล Whisper จะดาวน์โหลดครั้งแรกที่ใช้):

```bash
.venv/bin/python transcribe.py input.mp4 --model small --language th
# --language ms = มาเลย์, id = อินโดนีเซีย, en = อังกฤษ, ไม่ใส่ = ตรวจจับอัตโนมัติ
# โมเดล: tiny/base = เร็วแต่หยาบ, small = สมดุล, medium = แม่นกว่าแต่ช้ากว่า
```

วิเคราะห์เฟรม + ดึงภาพตัวอย่างทุก 1 วินาที:

```bash
.venv/bin/python analyze_frames.py input.mp4 --thumbs thumbs/
```

ตัดต่อด้วย FFmpeg:

```bash
.venv/bin/python edit_short.py vertical input.mp4 output.mp4
.venv/bin/python edit_short.py trim input.mp4 output.mp4 --start 00:00:05 --end 00:00:35
.venv/bin/python edit_short.py subtitles input.mp4 input.srt output.mp4
.venv/bin/python edit_short.py merge-audio input.mp4 voice.mp3 output.mp4
```

ดาวน์โหลดวิดีโอจากลิงก์:

```bash
.venv/bin/yt-dlp -o "%(title)s.%(ext)s" "<url>"
```
