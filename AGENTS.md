# Repository Guidelines

## Project Structure & Module Organization
- `tarot_course/` holds the working course content: Markdown lesson outlines, question banks (`.json`, `.csv`), Marp slide sources (`tarot_slide_marp.md`), themes (`marp_theme_*.css`), and scripts.
- `tarot_course/db/` contains SQL schema and seed data for the course database.
- `out_tarot_video/` is generated media output (slides, narration, MP4). Treat as build artifacts unless you are intentionally updating outputs.
- `塔罗书/`, `八字/`, `六爻/`, `奇门/`, `紫微斗数/` store reference PDFs/EPUBs.
- Root images like `fool.png` are shared assets used by scripts.

## Build, Test, and Development Commands
- `python tarot_course/make_tarot_video.py` generates a PPTX slide, PNG, narration audio, and MP4 in `out_tarot_video/`.
- `bash tarot_course/make_tarot_video_marp.sh` renders Marp slides, generates TTS audio, and merges video (requires `npx @marp-team/marp-cli`, `edge-tts`, and `ffmpeg`).
- There is no centralized build system; prefer the scripts above for media generation.

## Coding Style & Naming Conventions
- Python uses 4-space indentation and `snake_case` for functions and variables.
- Course files in `tarot_course/` follow a numbered prefix (`01_...`, `02_...`) to preserve learning order.
- Keep assets descriptive (`mystic_bg.jpg`, `marp_theme_mystic.css`) and colocated with the related content.

## Testing Guidelines
- No automated test suite is present. `tarot_course/minimax_test.py` is a manual API experiment rather than a repeatable test.
- If you add tests, place them under `tarot_course/tests/` and document the run command in this file.

## Commit & Pull Request Guidelines
- No Git history is available in this workspace, so there is no established commit convention to follow. Use clear, imperative messages (e.g., "Add Marp theme for tarot slides").
- PRs should summarize changes, list generated outputs (if any), and note required tools or environment variables.

## Security & Configuration Tips
- Sensitive tokens should be set via environment variables (e.g., `MINIMAX_API_KEY`, `EDGE_TTS`, `EDGE_TTS_VOICE`) and never committed.
- Media generation requires external tools and can be time-consuming; keep outputs in `out_tarot_video/` and avoid editing binaries by hand.
