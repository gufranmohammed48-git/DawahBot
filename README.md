# DawahBot AI — Comparative Religion & Apologetics Platform

An open-source AI platform built to call people to Islam, answer questions from non-Muslims with verified citations, and train Muslims on Dawah techniques through interactive roleplay.

## Features
- **Seeker Mode (Non-Muslim Q&A):** Respectful, logical, and evidence-backed answers on Islamic theology, comparative religion, and common misconceptions.
- **YouTube Timestamp Matching:** Automatically matches questions to debate video segments and links directly to the exact minute (?t=X) where Muslim apologists address the topic.
- **Muslim Dawah Simulator:** Practice Dawah against simulated skeptic/apologist personas with real-time feedback.
- **Ultra-Fast Single-LLM Architecture:** Uses DeepSeek-R1-Distill-Qwen-14B via Ollama combined with SQLite hybrid retrieval (< 500ms time-to-first-token).

## Tech Stack
- **AI Engine:** DeepSeek-R1-Distill-Qwen-14B / Qwen 2.5 (via Ollama on GCP VM)
- **Database & Retrieval:** SQLite FTS5 + BM25 + Vector Search
- **Scraper Pipeline:** youtube-transcript-api + yt-dlp timestamp chunker
- **Backend:** FastAPI (Python)
- **Frontend:** HTML5 / Vanilla CSS / Modern JS with embedded YouTube player

## Quick Start
`ash
# Install dependencies
pip install -r requirements.txt

# Run YouTube Transcript Scraper for a playlist/channel
python scrapers/youtube_scraper.py --playlist https://www.youtube.com/@MuslimOrthodoxy/playlists

# Start FastAPI backend
python backend/main.py
`
