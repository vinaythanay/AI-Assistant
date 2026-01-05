# Configuration settings for Neuralink AI
import os

class Settings:
    # Screen capture settings
    SCREEN_CAPTURE_INTERVAL = 0.5
    MAX_SCREENSHOTS = 1000
    
    # Audio processing settings
    AUDIO_SAMPLE_RATE = 44100
    AUDIO_CHUNK_SIZE = 1024
    
    # AI settings
    AI_CONFIDENCE_THRESHOLD = 0.7
    LEARNING_RATE = 0.1
    
    # Database settings
    DATABASE_PATH = "neuralink_data/neuralink.db"
    
    # File paths
    DATA_DIR = "data"
    SCREENSHOTS_DIR = "data/screenshots"
    AUDIO_DIR = "data/audio"
    WORKFLOWS_DIR = "data/workflows"
    MODELS_DIR = "data/models"