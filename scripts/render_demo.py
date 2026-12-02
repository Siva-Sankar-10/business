#!/usr/bin/env python3
"""Render a self-contained Telugu 9:16 demo video using free local tools.

Requirements: Pillow, FFmpeg, and eSpeak/eSpeak-NG with Telugu voice data.
No API keys, paid services, or GPU are used.
"""
from PIL import Image, ImageDraw, ImageFont
import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

WIDTH, HEIGHT, FPS = 720, 1280, 12
OUTPUT = Path(os.environ.get("OUTPUT_VIDEO", "output/business-automation-demo.mp4"))
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

FONT_DIR = Path("/usr/share/fonts/truetype/noto")
BOLD_FONT = FONT_DIR / "NotoSansTeluguUI-Bold.ttf"
REGULAR_FONT = FONT_DIR / "NotoSansTelugu-Regular.ttf"
if not BOLD_FONT.exists():
    raise SystemExit("Noto Telugu font missing. Install fonts-noto-core.")
if not REGULAR_FONT.exists():
    REGULAR_FONT = BOLD_FONT

headline = ImageFont.truetype(str(BOLD_FONT), 48)
body = ImageFont.truetype(str(REGULAR_FONT), 36)
small = ImageFont.truetype(str(REGULAR_FONT), 24)

SCENES = [
    ("రోజూ చేసే పనులు...", "సమయం ఎక్కువగా తీసుకుంటున్నాయా?", "స్మార్ట్‌గా పని చేసే సమయం వచ్చింది."),
    ("01  పునరావృత పనులు", "మళ్లీ మళ్లీ చేసే పనులను", "ఆటోమేషన్‌తో సులభం చేయండి."),
    ("02  సరైన క్రమం", "పనులను చిన్న దశలుగా విభజించి", "ఒకే విధంగా అమలు చేయండి."),
    ("03  ఫలితాలను గమనించండి", "ఏది పనిచేస్తుందో కొలవండి.", "అవసరమైన చోట మెరుగుపరచండి."),
    ("తక్కువ శ్రమ. ఎక్కువ ఫలితం.", "చిన్న ఆటోమేషన్‌తో ప్రారంభించండి.", "ఈరోజే ఒక పనిని సులభం చేయండి."),
]
NARRATION = (
    "రోజూ చేసే పనులు సమయం ఎక్కువగా తీసుకుంటున్నాయా? "
    "పునరావృత పనులను ఆటోమేషన్‌తో సులభం చేయండి. "
    "పనులను చిన్న దశలుగా విభజించి ఒకే విధంగా అమలు చేయండి. "
    "ఫలితాలను గమనించండి. ఏది పనిచేస్తుందో కొలవండి. "
    "తక్కువ శ్రమతో ఎక్కువ ఫలితం పొందండి. చిన్న ఆటోమేషన్‌తో ఈరోజే ప్రారంభించండి."
)

# Draw the background gradient once; frames reuse this immutable base.
base = Image.new("RGB", (WIDTH, HEIGHT))
gradient = ImageDraw.Draw(base)
for y in range(HEIGHT):
    q = y / HEIGHT
    gradient.line((0, y, WIDTH, y), fill=(int(8 + 12*q), int(18 + 18*q), int(42 + 35*q)))

def draw_center(draw, text, y, font, fill, max_width=620):
    words, lines, current = text.split(" "), [], ""
    for word in words:
        candidate = (current + " " + word).strip()
        if draw.textbbox((0, 0), candidate, font=font, language="te")[2] <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    for line in lines:
        bounds = draw.textbbox((0, 0), line, font=font, language="te")
        x = (WIDTH - (bounds[2] - bounds[0])) // 2
        draw.text((x, y), line, font=font, fill=fill, language="te",
                  stroke_width=1, stroke_fill=(10, 20, 38))
        y += font.size + 22
    return y

espeak = shutil.which("espeak-ng") or shutil.which("espeak")
ffmpeg = shutil.which("ffmpeg")
if not espeak or not ffmpeg:
    raise SystemExit("Missing FFmpeg or eSpeak. Install ffmpeg and espeak-ng.")
with tempfile.TemporaryDirectory(prefix="business-video-") as work:
    work = Path(work)
    frames = work / "frames"
    frames.mkdir()
    voice = work / "voice.wav"
    for scene_index, scene in enumerate(SCENES):
        for frame_index in range(int(FPS * 3.2)):
            t = frame_index / (FPS * 3.2)
            im = base.copy()
            draw = ImageDraw.Draw(im, "RGBA")
            for radius in range(120, 420, 70):
                draw.ellipse((WIDTH-100-radius, 170-radius, WIDTH-100+radius, 170+radius),
                             outline=(50, 190, 220, 35), width=3)
            draw.rounded_rectangle((48, 54, 672, 1226), radius=34,
                                   outline=(100, 210, 235, 90), width=2,
                                   fill=(8, 20, 43, 120))
            draw.text((78, 82), "BUSINESS  /  AUTOMATION", font=small,
                      fill=(110, 225, 235, 255))
            draw.rounded_rectangle((78, 160, 642, 170), radius=5, fill=(255, 255, 255, 40))
            progress = 78 + int(564 * ((scene_index + t) / len(SCENES)))
            draw.rounded_rectangle((78, 160, progress, 170), radius=5,
                                   fill=(60, 220, 210, 255))
            draw.rounded_rectangle((78, 350, 642, 930), radius=34,
                                   fill=(255, 255, 255, 14),
                                   outline=(255, 255, 255, 55), width=2)
            dot_y = 310 + int(12 * math.sin(t * math.pi * 2))
            draw.ellipse((WIDTH//2-9, dot_y-9, WIDTH//2+9, dot_y+9),
                         fill=(70, 225, 210, 255))
            y = draw_center(draw, scene[0], 470, headline, (245, 250, 255, 255))
            y = draw_center(draw, scene[1], y+35, body, (190, 225, 238, 255))
            draw_center(draw, scene[2], y+22, body, (85, 230, 210, 255))
            draw.text((78, 1110), "ఒరిజినల్ డెమో వీడియో  •  9:16", font=small,
                      fill=(160, 185, 205, 255), language="te")
            draw.text((78, 1160), "Review before publishing", font=small,
                      fill=(160, 185, 205, 255))
            frame_number = scene_index * int(FPS * 3.2) + frame_index
            im.save(frames / f"frame_{frame_number:04d}.png")

    subprocess.run([espeak, "-v", "te", "-s", "145", "-a", "170",
                    "-w", str(voice), NARRATION], check=True)
    subprocess.run([
        ffmpeg, "-y", "-framerate", str(FPS), "-i", str(frames / "frame_%04d.png"),
        "-i", str(voice), "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-vf", "scale=720:1280", "-c:a", "aac", "-b:a", "128k",
        "-shortest", "-movflags", "+faststart", str(OUTPUT)
    ], check=True)
print(f"Rendered: {OUTPUT}")
