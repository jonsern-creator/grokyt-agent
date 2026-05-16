# GrokYT Agent — Autonomous YouTube Video Generator (Powered by Grok Imagine API)

**Build once. Run forever on VPS. Make money on YouTube with fully automated long-form AI videos.**

This is an **agentic, production-ready system** that improves massively on the manual "Grok long-form video tutorial" by using the **official xAI Grok Imagine API** (2026) for programmatic video generation + seamless extensions.

## Why This is Better Than Manual Workflow
- **100% Automated** — No browser, no clicking, no CapCut
- **Official API** — Uses `client.video.generate()` + `client.video.extend()` for reliable chaining
- **Strong Consistency** — Engineered prompts + scene planning
- **Full Pipeline** — Idea → Script → Video (chained extensions) → Voiceover → Edited Video → SEO Metadata → Auto Upload to YouTube
- **Scalable** — Run daily/weekly on VPS with cron or systemd
- **Monetization Focused** — Generates faceless, high-RPM content (AI facts, tech explained, stories, lists)

## Features (Fully Implemented)
- **Multi-agent architecture** (Idea, Script, Video, Audio, Editor, Thumbnail, SEO, Upload, Analytics, Shorts)
- **Programmatic long-form video** using official Grok Imagine `generate()` + `extend()` API
- **Background music** mixing + **Auto subtitles** powered by Whisper (faster-whisper)
- **Analytics feedback loop** — automatically pulls YouTube performance data and improves future video ideas/prompts
- **Multiple channels support** (configure several YouTube channels)
- **Shorts version generator** — auto-creates 3 vertical YouTube Shorts from every long-form video
- **Telegram alerts** — instant notification when a video is successfully uploaded
- Full SEO optimization + one-click YouTube upload
- Robust retries and logging for reliable daily operation on VPS

## Tech Stack
- Python + `xai-sdk` (official)
- MoviePy + FFmpeg for editing
- google-api-python-client for YouTube uploads
- Edge-TTS (free) or ElevenLabs for voice
- faster-whisper for high-quality auto subtitles
- YouTube Analytics API for feedback loop

## Prerequisites
1. **xAI API Key** (for Grok Imagine Video) → Get at https://console.x.ai or docs.x.ai
2. **YouTube Data API** credentials (OAuth) — Enable YouTube Data API v3 in Google Cloud Console
3. VPS (Ubuntu/Debian recommended, 4GB+ RAM, good CPU for editing)
4. FFmpeg installed on VPS

## Quick Start on VPS

```bash
# 1. Clone or copy this folder to your VPS
cd /opt
# git clone ... or scp the folder

# 2. Install dependencies
cd grokyt-agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Configure
cp .env.example .env
nano .env   # Add your keys

# 4. Test one video
python main.py --mode test

# 5. Run continuously (recommended)
# Option A: Cron (daily at 10 AM)
crontab -e
# Add: 0 10 * * * cd /opt/grokyt-agent && /opt/grokyt-agent/venv/bin/python main.py >> logs/cron.log 2>&1

# Option B: Systemd service (always running with scheduler inside)
```

## Configuration (.env)

```env
XAI_API_KEY=your_xai_key_here

# YouTube
YOUTUBE_CLIENT_ID=...
YOUTUBE_CLIENT_SECRET=...
YOUTUBE_REFRESH_TOKEN=...   # Get via OAuth flow (see below)

# Optional
ELEVENLABS_API_KEY=...       
TELEGRAM_BOT_TOKEN=...       # For upload alerts
TELEGRAM_CHAT_ID=...

CHANNEL_NICHE="AI Explained, Future Technology, Mind Blowing Facts"
VIDEO_LENGTH_MIN=8
VIDEO_LENGTH_MAX=12
DAILY_VIDEOS=1

# Music folder: Put royalty-free .mp3 files in ./music/ for background tracks

```

## How the Agentic System Works

1. **IdeaAgent** — Grok generates  viral video ideas for your niche
2. **ScriptAgent** — Creates full script + detailed scene list (with consistency bible)
3. **VideoAgent** — 
   - Generates starting clip
   - Repeatedly calls `extend()` with "seamlessly continue from last frame + next scene action"
   - Builds 8-12 min video
4. **AudioAgent** — Generates voiceover from script (TTS)
5. **EditorAgent** — Stitches video + audio + auto subtitles + music + polish
6. **ThumbnailAgent** — Generates clickbait thumbnail with Grok Imagine
7. **SEOAgent** — Optimizes title, description, tags, chapters
8. **UploadAgent** — Uploads to YouTube + sets metadata

## Cost Considerations (Important for Profit)
Video generation with Grok Imagine is **paid per use**. 
- Estimate: Track your spend
- Start with shorter videos or fewer extensions
- Target niches with good RPM ($5–15+ per 1000 views)
- Many faceless AI channels profit well once consistent

## Safety & Best Practices
- Disclose AI-generated content if required by platform
- Avoid copyrighted material in prompts
- Monitor outputs for quality
- Set daily spend limits in your code/logic

## Extending the System
- Add new agents easily in `agents/`
- Change niche in config
- Add analytics feedback loop (fetch YT performance → improve prompts)

## Support
This system turns the manual tutorial you studied into a **money-making autonomous machine**.

Run it, tweak prompts for your niche, and scale.

Built for **SuperGrok** users who want to build real automated businesses.

---

**Next Steps After Setup**:
1. Get YouTube OAuth token (helper script coming or manual)
2. Customize `config.py` and prompts in agents
3. Launch first test video
4. Monitor logs/ and videos/
5. Scale to multiple channels

Let's make money with Grok + YouTube automation! 🚀
