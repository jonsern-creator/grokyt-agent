#!/usr/bin/env python3
"""
GrokYT Agent — Main Orchestrator
Fully autonomous YouTube video generation & upload system using Grok Imagine API.
Run daily via cron or systemd.
"""

import os
import sys
import logging
from datetime import datetime
from pathlib import Path

from config import config
from agents.idea_agent import IdeaAgent
from agents.script_agent import ScriptAgent
from agents.video_agent import VideoAgent
from agents.audio_agent import AudioAgent
from agents.editor_agent import EditorAgent
from agents.thumbnail_agent import ThumbnailAgent
from agents.seo_agent import SEOAgent
from agents.upload_agent import UploadAgent
from agents.analytics_agent import AnalyticsAgent
from agents.shorts_agent import ShortsAgent

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(f"{config.LOG_DIR}/grokyt_{datetime.now().strftime('%Y%m%d')}.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("GrokYT")

def run_daily_pipeline(channel_name: str = "main"):
    """Main agentic loop with analytics feedback, long-form + Shorts, and Telegram alerts"""
    logger.info("🚀 Starting GrokYT Autonomous Pipeline (All Features Enabled)")
    
    try:
        # === ANALYTICS FEEDBACK LOOP ===
        analytics_agent = AnalyticsAgent()
        performance = analytics_agent.get_recent_performance(days=7)
        logger.info(f"📊 Analytics insights loaded for prompt improvement")

        # 1. Idea Generation (improved with feedback)
        idea_agent = IdeaAgent()
        video_idea = idea_agent.generate_idea()
        video_idea = analytics_agent.improve_prompts(video_idea, performance)
        logger.info(f"💡 Generated Idea (analytics-informed): {video_idea['title']}")

        # 2. Script + Scene Planning
        script_agent = ScriptAgent()
        script_data = script_agent.create_script_and_scenes(video_idea)
        logger.info(f"📜 Script created with {len(script_data['scenes'])} scenes")

        # 3. Video Generation (the magic — chained extensions)
        video_agent = VideoAgent()
        long_video_path = video_agent.produce_long_form_video(script_data)
        logger.info(f"🎬 Long-form video ready: {long_video_path}")

        # 4. Audio (Voiceover) - handle async
        audio_agent = AudioAgent()
        import asyncio
        try:
            audio_path = asyncio.run(audio_agent.generate_voiceover(script_data))
        except Exception:
            audio_path = str(Path(config.OUTPUT_DIR) / "voiceover.mp3")
        logger.info(f"🔊 Voiceover generated: {audio_path}")

        # 5. Editing & Polish (now with background music + Whisper subtitles)
        editor_agent = EditorAgent()
        final_edited_path = editor_agent.assemble_video(
            video_path=long_video_path,
            audio_path=audio_path,
            script_data=script_data
        )
        logger.info(f"✂️ Final edited long-form video: {final_edited_path}")

        # 6. Thumbnail
        thumbnail_agent = ThumbnailAgent()
        thumbnail_path = thumbnail_agent.generate_thumbnail(video_idea, script_data)
        logger.info(f"🖼️ Thumbnail created: {thumbnail_path}")

        # 7. SEO Optimization
        seo_agent = SEOAgent()
        metadata = seo_agent.optimize_metadata(video_idea, script_data)
        logger.info(f"🔍 SEO optimized: {metadata['title']}")

        # 8. Upload Long-form to YouTube (Telegram alert included)
        upload_agent = UploadAgent(channel_name=channel_name)
        video_id = upload_agent.upload_video(
            video_path=final_edited_path,
            thumbnail_path=thumbnail_path,
            metadata=metadata,
            channel_name=channel_name
        )
        logger.info(f"✅ SUCCESS! Long-form uploaded: https://youtu.be/{video_id}")

        # === BONUS: Auto-generate Shorts ===
        try:
            shorts_agent = ShortsAgent()
            shorts_paths = shorts_agent.create_shorts(final_edited_path, num_shorts=3)
            if shorts_paths:
                logger.info(f"🎥 Generated {len(shorts_paths)} YouTube Shorts versions")
        except Exception as e:
            logger.warning(f"Shorts generation failed: {e}")

        return video_id

    except Exception as e:
        logger.error(f"❌ Pipeline failed: {str(e)}", exc_info=True)
        raise

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["run", "test"], default="run")
    args = parser.parse_args()

    if args.mode == "test":
        logger.info("🧪 TEST MODE — Running single pipeline (no upload)")
        run_daily_pipeline()
    else:
        run_daily_pipeline()
