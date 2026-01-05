import unittest
from core.screen_capture import ScreenCapture

class TestScreenCapture(unittest.TestCase):
    def setUp(self):
        self.screen_capture = ScreenCapture()
    
    def test_capture_screen(self):
        """Test screen capture functionality"""
        result = self.screen_capture.capture_screen()
        self.assertIsNotNone(result)
        self.assertIn('timestamp', result)
    
    def test_start_recording(self):
        """Test start recording"""
        self.screen_capture.start_recording()
        self.assertTrue(self.screen_capture.is_recording)
    
    def test_stop_recording(self):
        """Test stop recording"""
        self.screen_capture.stop_recording()
        self.assertFalse(self.screen_capture.is_recording)

if __name__ == '__main__':
    unittest.main()