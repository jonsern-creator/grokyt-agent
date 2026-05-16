import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

class Config(BaseModel):
    XAI_API_KEY: str = Field(default_factory=lambda: os.getenv("XAI_API_KEY"))
    
    # YouTube
    YOUTUBE_CLIENT_ID: str = Field(default_factory=lambda: os.getenv("YOUTUBE_CLIENT_ID"))
    YOUTUBE_CLIENT_SECRET: str = Field(default_factory=lambda: os.getenv("YOUTUBE_CLIENT_SECRET"))
    YOUTUBE_REFRESH_TOKEN: str = Field(default_factory=lambda: os.getenv("YOUTUBE_REFRESH_TOKEN"))
    
    # TTS
    ELEVENLABS_API_KEY: str = Field(default_factory=lambda: os.getenv("ELEVENLABS_API_KEY"))
    
    # Business
    CHANNEL_NICHE: str = Field(default="Mind-Blowing AI Facts, Future Technology, Top 10 Lists")
    DEFAULT_VIDEO_MINUTES: int = Field(default=10)
    MAX_DAILY_VIDEOS: int = Field(default=1)
    
    # Video settings
    MAX_VIDEO_EXTENSIONS: int = Field(default=35)  # ~5-10 min depending on extension length
    VIDEO_RESOLUTION: str = "720p"
    ASPECT_RATIO: str = "16:9"
    
    # Paths
    OUTPUT_DIR: str = Field(default="./videos")
    LOG_DIR: str = Field(default="./logs")
    
    # Model
    VIDEO_MODEL: str = "grok-imagine-video"

    # New Features
    TELEGRAM_BOT_TOKEN: str = Field(default_factory=lambda: os.getenv("TELEGRAM_BOT_TOKEN", ""))
    TELEGRAM_CHAT_ID: str = Field(default_factory=lambda: os.getenv("TELEGRAM_CHAT_ID", ""))
    
    # Multiple channels support (simple list for now)
    CHANNELS: list = Field(default_factory=lambda: [
        {"name": "main", "refresh_token": os.getenv("YOUTUBE_REFRESH_TOKEN", "")}
    ])
    
    # Music & Subtitles
    MUSIC_DIR: str = Field(default="./music")  # Place royalty-free tracks here
    ENABLE_SUBTITLES: bool = True
    ENABLE_BACKGROUND_MUSIC: bool = True
    
    # Analytics
    ENABLE_ANALYTICS_FEEDBACK: bool = True
    YOUTUBE_ANALYTICS_SCOPE: str = "https://www.googleapis.com/auth/yt-analytics.readonly"

config = Config()

# Ensure dirs
os.makedirs(config.OUTPUT_DIR, exist_ok=True)
os.makedirs(config.LOG_DIR, exist_ok=True)

print("✅ Config loaded successfully")
