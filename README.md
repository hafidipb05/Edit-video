# Edit-video — เครื่องมือตัดต่อวิดีโอสั้น

ผู้ช่วยตัดต่อวิดีโอสั้นสำหรับ **TikTok, Reels และ YouTube Shorts**

| เครื่องมือ | ใช้ทำอะไร |
|---|---|
| FFmpeg | ตัดต่อ แปลงไฟล์ รวมเสียง ใส่ซับ ปรับเป็นแนวตั้ง 9:16 |
| faster-whisper | ถอดเสียงและสร้างซับ `.srt` / `.vtt` / `.txt` |
| OpenCV | วิเคราะห์ภาพและเฟรมวิดีโอ หาจุดตัดฉาก ดึงภาพตัวอย่าง |
| yt-dlp | ดาวน์โหลดวิดีโอจากลิงก์ |
| Remotion | สร้างวิดีโอด้วย React (ตัวหนังสือ/การ์ดเคลื่อนไหว เรนเดอร์เป็น MP4) |
| HyperFrames | สร้างวิดีโอจาก HTML/CSS/GSAP (ของ HeyGen, Apache-2.0) |

## สกิลทั้งหมด (Skills)

สกิลที่ติดตั้งใช้กับชุดนี้ 10 ตัว — Ghost Editor, Motion Video,
Short clip from reference, rea-video, Impeccable, Superpowers, Humanizer,
Instagram Agent, Grill Me, Reanimate
พร้อมแหล่งที่มา เวอร์ชันที่ล็อกไว้ และวิธีติดตั้งซ้ำ อยู่ใน [SKILLS.md](SKILLS.md)
ไฟล์ wrapper ของเราอยู่ในโฟลเดอร์ `skills/` (โค้ดต้นฉบับไม่เก็บใน repo
ให้โคลนจากต้นฉบับตาม commit ที่ระบุใน SKILLS.md)

## หมวดคอนเทนต์ (Categories)

งานแยกเป็น 7 หมวด — Finance (Style A–E), Motion Graphics (Style F),
Talking Head, Raw Edit, Reference, Writing, Design — แต่ละหมวด/สไตล์มี
โฟลเดอร์ `Assets/` แยก `Images`, `Voiceover`, `SFX`, `Music`
สำหรับวางองค์ประกอบของตัวเอง รายละเอียดใน [CATEGORIES.md](CATEGORIES.md)
วิธีทำงานประจำอยู่ใน [SUPERPOWERS-WORKFLOW.md](SUPERPOWERS-WORKFLOW.md)

กฎสำคัญ: **ถามก่อนใช้สกิล/หมวดทุกครั้ง** (ทวนหมวด + สกิล + สิ่งที่จะทำ
รอเจ้าของยืนยันก่อนเริ่ม) ต้นแบบเป็น **สไตล์เท่านั้น ไม่ก๊อป**
ไม่มีโลโก้/เครดิต/ลายน้ำของต้นแบบในงานของเรา

> หมายเหตุ: ตัวโปรแกรมที่ติดตั้งแล้ว (`.venv`, ไฟล์ binary) ไม่ได้เก็บใน Git
> repo นี้เก็บสคริปต์และรายการแพ็กเกจไว้ รัน `install.sh` ครั้งเดียวเพื่อติดตั้งทุกอย่าง

## ติดตั้ง

ต้องมี Python 3.10+, FFmpeg และ Node.js 22.19+ (สำหรับ Remotion/HyperFrames) ก่อน:

```bash
# Ubuntu/Debian
sudo apt update && sudo apt install -y ffmpeg python3-venv
# macOS
brew install ffmpeg

git clone https://github.com/hafidipb05/Edit-video.git
cd Edit-video
bash install.sh
```

เวอร์ชันที่ทดสอบแล้ว (19 ธ.ค. 2026, Python 3.12, Node 24): FFmpeg 8.1.2,
faster-whisper 1.2.1, OpenCV 5.1.0, yt-dlp 2026.12.12,
Remotion 4.0.550, HyperFrames 0.10.49 (ทั้งคู่ทดสอบเรนเดอร์ 1080×1920, 30fps แล้ว)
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

สร้างวิดีโอด้วย Remotion (React):

```bash
npm run remotion:studio        # เปิด Studio ดูตัวอย่าง
npm run remotion:render-test   # เรนเดอร์ตัวอย่าง examples/remotion/ เป็น MP4
```

สร้างวิดีโอด้วย HyperFrames (HTML/CSS):

```bash
npm run hyperframes:check        # ตรวจตัวอย่าง examples/hyperframes/
npm run hyperframes:render-test  # เรนเดอร์ตัวอย่างเป็น MP4
npx hyperframes init my-video --example blank --non-interactive --skip-skills
```

> Remotion มีเงื่อนไขลิขสิทธิ์ของตัวเอง (ใช้ฟรีสำหรับบุคคล/ทีมเล็ก
> บริษัทเกินเกณฑ์ที่กำหนดต้องซื้อลิขสิทธิ์) ส่วน HyperFrames เป็น Apache-2.0
