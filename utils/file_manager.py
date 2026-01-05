import os
import shutil
from pathlib import Path

class FileManager:
    def __init__(self):
        self.data_dir = Path("data")
        self.screenshots_dir = self.data_dir / "screenshots"
        self.audio_dir = self.data_dir / "audio"
        self.workflows_dir = self.data_dir / "workflows"
        self.models_dir = self.data_dir / "models"
        
        self.create_directories()
    
    def create_directories(self):
        """Create necessary directories"""
        for directory in [self.data_dir, self.screenshots_dir, self.audio_dir, self.workflows_dir, self.models_dir]:
            directory.mkdir(exist_ok=True)
    
    def save_screenshot(self, screenshot_data, filename=None):
        """Save screenshot to file"""
        if filename is None:
            filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        
        filepath = self.screenshots_dir / filename
        # Save screenshot logic here
        return filepath
    
    def save_audio(self, audio_data, filename=None):
        """Save audio to file"""
        if filename is None:
            filename = f"audio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        
        filepath = self.audio_dir / filename
        # Save audio logic here
        return filepath
    
    def cleanup_old_files(self, days=30):
        """Clean up old files"""
        # Cleanup logic here
        pass