#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="$ROOT_DIR/out_tarot_video"
mkdir -p "$OUT_DIR"

SLIDE_MD="$ROOT_DIR/tarot_course/tarot_slide_marp.md"
THEME_CSS="$ROOT_DIR/tarot_course/marp_theme_mystic_gold.css"

SLIDE_PNG="$OUT_DIR/slide.png"
AUDIO_MP3="$OUT_DIR/narration.mp3"
VIDEO_MP4="$OUT_DIR/tarot_lesson.mp4"

NARRATION_TEXT='这一张牌是愚者。愚者代表新的开始、未知与冒险。它不是鲁莽，而是带着信任迈出第一步。当你抽到愚者，常见含义是：你正站在一个全新的起点，需要允许自己试错，并保持开放的好奇心。但愚者也提醒你：自由不等于不负责任。你可以轻装上阵，但也要准备好基本的计划与边界。'

# 1) Export slide PNG via Marp
npx @marp-team/marp-cli "$SLIDE_MD" \
  --theme "$THEME_CSS" \
  --allow-local-files \
  --png \
  -o "$SLIDE_PNG"

# 2) Generate narration with Edge TTS
edge-tts --voice zh-CN-XiaoxiaoNeural \
  --text "$NARRATION_TEXT" \
  --write-media "$AUDIO_MP3"

# 3) Combine into video
ffmpeg -y -loop 1 -i "$SLIDE_PNG" -i "$AUDIO_MP3" \
  -c:v libx264 -tune stillimage -c:a aac -b:a 192k -pix_fmt yuv420p -shortest \
  "$VIDEO_MP4"

echo "Done"
echo "PNG: $SLIDE_PNG"
echo "MP3: $AUDIO_MP3"
echo "MP4: $VIDEO_MP4"
