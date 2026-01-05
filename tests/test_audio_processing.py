import unittest
from core.audio_processor import AudioProcessor

class TestAudioProcessor(unittest.TestCase):
    def setUp(self):
        self.audio_processor = AudioProcessor()
    
    def test_emotion_detection(self):
        """Test emotion detection"""
        emotion = self.audio_processor.detect_emotion_from_voice("I'm so happy!")
        self.assertIn(emotion, ["happy", "frustrated", "confused", "excited", "calm", "focused"])
    
    def test_audio_queue(self):
        """Test audio queue"""
        self.assertIsNotNone(self.audio_processor.audio_queue)

if __name__ == '__main__':
    unittest.main()