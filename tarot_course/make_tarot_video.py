import subprocess
import shutil
import os
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

from PIL import Image, ImageDraw, ImageFont
import pyttsx3


# -----------------------
# 配置区：你可以改
# -----------------------
OUTPUT_DIR = Path("./out_tarot_video")
OUTPUT_DIR.mkdir(exist_ok=True)

CARD_NAME = "愚者（The Fool）"
HEADING = f"塔罗单牌：{CARD_NAME}"

NARRATION_TEXT = (
    "这一张牌是愚者。愚者代表新的开始、未知与冒险。"
    "它不是鲁莽，而是带着信任迈出第一步。"
    "当你抽到愚者，常见含义是：你正站在一个全新的起点，"
    "需要允许自己试错，并保持开放的好奇心。"
    "但愚者也提醒你：自由不等于不负责任。"
    "你可以轻装上阵，但也要准备好基本的计划与边界。"
)

BODY_BULLETS = [
    "关键词：开始 / 冒险 / 自由 / 信任",
    "正位：新旅程、敢于尝试、保持开放",
    "逆位：冲动鲁莽、逃避责任、缺乏规划",
    "提问：我是否愿意允许自己“先上路再优化”？"
]

CARD_IMAGE_PATH = Path("./fool.png")

PPTX_PATH = OUTPUT_DIR / "tarot_slide.pptx"
SLIDE_PNG_PATH = OUTPUT_DIR / "slide.png"
AUDIO_WAV_PATH = OUTPUT_DIR / "narration.mp3"
VIDEO_MP4_PATH = OUTPUT_DIR / "tarot_lesson.mp4"


def _pick_cjk_font():
    # Prefer a CJK-capable font to avoid tofu (□) in Chinese text.
    candidates = [
        ("Noto Sans CJK SC", [
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
            "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttf",
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.otf",
        ]),
        ("Source Han Sans SC", [
            "/usr/share/fonts/opentype/source-han-sans/SourceHanSansSC-Regular.otf",
            "/usr/share/fonts/opentype/source-han-sans/SourceHanSansCN-Regular.otf",
        ]),
        ("Microsoft YaHei", [
            "C:\\\\Windows\\\\Fonts\\\\msyh.ttc",
            "C:\\\\Windows\\\\Fonts\\\\msyh.ttf",
        ]),
        ("SimHei", [
            "C:\\\\Windows\\\\Fonts\\\\simhei.ttf",
        ]),
        ("PingFang SC", [
            "/System/Library/Fonts/PingFang.ttc",
        ]),
    ]
    for name, paths in candidates:
        for p in paths:
            if Path(p).exists():
                return name, p
    return None, None


def ensure_card_image(img_path: Path):
    if img_path.exists():
        return

    w, h = 768, 1200
    im = Image.new("RGB", (w, h), (245, 245, 245))
    d = ImageDraw.Draw(im)
    d.rectangle([40, 40, w - 40, h - 40], outline=(60, 60, 60), width=6)
    title = "TAROT\nIMAGE\nPLACEHOLDER"
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 64)
    except Exception:
        font = ImageFont.load_default()

    box = d.multiline_textbbox((0, 0), title, font=font, align="center")
    tw, th = box[2], box[3]
    d.multiline_text(((w - tw) / 2, (h - th) / 2), title, font=font, fill=(40, 40, 40), align="center")
    im.save(img_path)


def make_pptx(pptx_path: Path, heading: str, bullets: list[str], img_path: Path):
    font_name, _ = _pick_cjk_font()
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(12.0), Inches(1.0))
    tf = tx_box.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = heading
    run.font.size = Pt(40)
    run.font.bold = True
    run.font.color.rgb = RGBColor(20, 20, 20)
    if font_name:
        run.font.name = font_name

    slide.shapes.add_picture(str(img_path), Inches(0.9), Inches(1.6), height=Inches(5.6))

    box2 = slide.shapes.add_textbox(Inches(6.4), Inches(1.6), Inches(6.6), Inches(5.6))
    tf2 = box2.text_frame
    tf2.word_wrap = True

    p0 = tf2.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "核心理解"
    r0.font.size = Pt(28)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(30, 30, 30)
    if font_name:
        r0.font.name = font_name

    for b in bullets:
        p_i = tf2.add_paragraph()
        p_i.text = b
        p_i.level = 0
        p_i.font.size = Pt(22)
        p_i.font.color.rgb = RGBColor(40, 40, 40)
        if font_name:
            p_i.font.name = font_name

    prs.save(str(pptx_path))


def make_slide_png(png_path: Path, heading: str, bullets: list[str], img_path: Path):
    w, h = 1920, 1080
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)

    _, font_path = _pick_cjk_font()

    def load_font(name_candidates, size):
        if font_path:
            try:
                return ImageFont.truetype(font_path, size)
            except Exception:
                pass
        for name in name_candidates:
            try:
                return ImageFont.truetype(name, size)
            except Exception:
                pass
        return ImageFont.load_default()

    font_title = load_font(["DejaVuSans.ttf", "Arial.ttf", "Arial"], 60)
    font_h2 = load_font(["DejaVuSans.ttf", "Arial.ttf", "Arial"], 42)
    font_body = load_font(["DejaVuSans.ttf", "Arial.ttf", "Arial"], 36)

    d.text((110, 70), heading, font=font_title, fill=(20, 20, 20))

    card = Image.open(img_path).convert("RGB")
    target_h = 800
    ratio = target_h / card.size[1]
    target_w = int(card.size[0] * ratio)
    card = card.resize((target_w, target_h))
    im.paste(card, (130, 210))

    d.text((920, 220), "核心理解", font=font_h2, fill=(30, 30, 30))
    y = 300
    for b in bullets:
        d.text((920, y), f"• {b}", font=font_body, fill=(40, 40, 40))
        y += 70

    d.line([(880, 200), (880, 1010)], fill=(230, 230, 230), width=4)

    im.save(png_path)


def _pick_voice_id(engine) -> str | None:
    # Prefer a Chinese-capable voice if available; fallback to first voice.
    voices = engine.getProperty("voices") or []
    preferred = []
    for v in voices:
        name = (getattr(v, "name", "") or "").lower()
        vid = (getattr(v, "id", "") or "").lower()
        if "zh" in name or "chinese" in name or "zh" in vid or "cmn" in vid:
            preferred.append(v)
    if preferred:
        return preferred[0].id
    return voices[0].id if voices else None


def _tts_with_espeak(wav_path: Path, text: str) -> bool:
    # Fallback to system espeak/espeak-ng if pyttsx3 init fails.
    for exe in ("espeak-ng", "espeak"):
        if shutil.which(exe):
            cmd = [exe, "-v", "zh", "-w", str(wav_path), text]
            subprocess.run(cmd, check=True)
            return True
    return False


EDGE_TTS_VOICE = "zh-CN-XiaoxiaoNeural"


def _tts_with_edge_tts(audio_path: Path, text: str, timeout_sec: int = 20) -> bool:
    # Uses Microsoft Edge TTS (online). Requires: pip install edge-tts
    # CLI: edge-tts --voice zh-CN-XiaoxiaoNeural --text "..." --write-media out.mp3
    if not shutil.which("edge-tts"):
        return False
    voice = os.environ.get("EDGE_TTS_VOICE", EDGE_TTS_VOICE)
    cmd = [
        "edge-tts",
        "--voice", voice,
        "--text", text,
        "--write-media", str(audio_path),
    ]
    subprocess.run(cmd, check=True, timeout=timeout_sec)
    return True


def make_tts_wav(wav_path: Path, text: str):
    try:
        # Set EDGE_TTS=0 to disable online TTS.
        if os.environ.get("EDGE_TTS", "1") != "0":
            if _tts_with_edge_tts(wav_path, text):
                return
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        engine.setProperty("volume", 1.0)
        voice_id = _pick_voice_id(engine)
        if voice_id:
            engine.setProperty("voice", voice_id)
        engine.save_to_file(text, str(wav_path))
        engine.runAndWait()
        return
    except Exception:
        if _tts_with_espeak(wav_path, text):
            return
        raise RuntimeError(
            "TTS failed. Install edge-tts (preferred) or espeak-ng/espeak, or fix pyttsx3 voice settings."
        )


def make_video_mp4(png_path: Path, wav_path: Path, mp4_path: Path):
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", str(png_path),
        "-i", str(wav_path),
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        str(mp4_path)
    ]
    subprocess.run(cmd, check=True)


def main():
    ensure_card_image(CARD_IMAGE_PATH)
    make_pptx(PPTX_PATH, HEADING, BODY_BULLETS, CARD_IMAGE_PATH)
    make_slide_png(SLIDE_PNG_PATH, HEADING, BODY_BULLETS, CARD_IMAGE_PATH)
    make_tts_wav(AUDIO_WAV_PATH, NARRATION_TEXT)
    make_video_mp4(SLIDE_PNG_PATH, AUDIO_WAV_PATH, VIDEO_MP4_PATH)

    print("Done")
    print("PPTX:", PPTX_PATH.resolve())
    print("PNG:", SLIDE_PNG_PATH.resolve())
    print("WAV:", AUDIO_WAV_PATH.resolve())
    print("MP4:", VIDEO_MP4_PATH.resolve())


if __name__ == "__main__":
    main()
