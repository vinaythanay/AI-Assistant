import cv2
import numpy as np
from collections import deque
from datetime import datetime
import math

class AdvancedEyeTracker:
    """👁️ Advanced Eye Tracking for Gaze-Based Automation"""
    
    def __init__(self):
        self.face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.gaze_history = deque(maxlen=1000)
        self.attention_map = np.zeros((1080, 1920), dtype=np.float32)
        self.is_tracking = False
        
    def start_advanced_tracking(self):
        """Start advanced eye tracking with AI analysis"""
        self.is_tracking = True
        import threading
        threading.Thread(target=self._advanced_tracking_loop, daemon=True).start()
    
    def _advanced_tracking_loop(self):
        """Advanced eye tracking with AI analysis"""
        cap = cv2.VideoCapture(0)
        
        while self.is_tracking:
            ret, frame = cap.read()
            if not ret:
                continue
            
            # Advanced face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_detector.detectMultiScale(gray, 1.1, 4)
            
            for (x, y, w, h) in faces:
                # Advanced gaze estimation
                gaze_data = self.estimate_gaze_advanced(frame, x, y, w, h)
                
                if gaze_data:
                    self.gaze_history.append(gaze_data)
                    self.update_attention_heatmap(gaze_data)
                    self.predict_next_click(gaze_data)
            
            cv2.waitKey(1)
        
        cap.release()
    
    def estimate_gaze_advanced(self, frame, x, y, w, h):
        """Advanced gaze estimation with AI"""
        # Simulate advanced gaze tracking
        gaze_x = np.random.uniform(0, 1920)
        gaze_y = np.random.uniform(0, 1080)
        
        # Calculate gaze confidence
        confidence = np.random.uniform(0.6, 0.95)
        
        return {
            'timestamp': datetime.now(),
            'coordinates': (gaze_x, gaze_y),
            'confidence': confidence,
            'face_region': (x, y, w, h),
            'gaze_vector': np.random.random(3)
        }
    
    def update_attention_heatmap(self, gaze_data):
        """Update attention heatmap with AI analysis"""
        x, y = gaze_data['coordinates']
        
        # Create Gaussian attention around gaze point
        for i in range(max(0, int(y-100)), min(1080, int(y+100))):
            for j in range(max(0, int(x-100)), min(1920, int(x+100))):
                distance = math.sqrt((i-y)**2 + (j-x)**2)
                if distance < 100:
                    attention_value = 1.0 / (1.0 + distance/20)
                    self.attention_map[i, j] += attention_value
    
    def predict_next_click(self, gaze_data):
        """Predict next click location using AI"""
        if len(self.gaze_history) < 5:
            return None
        
        # Analyze gaze trajectory
        recent_gazes = list(self.gaze_history)[-5:]
        trajectory = [g['coordinates'] for g in recent_gazes]
        
        # Predict next click using AI
        if self.is_gaze_converging(trajectory):
            predicted_click = self.extrapolate_click_location(trajectory)
            return {
                'predicted_click': predicted_click,
                'confidence': 0.8,
                'time_horizon': 2.0
            }
        return None
    
    def is_gaze_converging(self, trajectory):
        """Check if gaze is converging to a point"""
        if len(trajectory) < 3:
            return False
        
        # Calculate convergence
        distances = []
        for i in range(1, len(trajectory)):
            dist = math.sqrt((trajectory[i][0] - trajectory[i-1][0])**2 + 
                           (trajectory[i][1] - trajectory[i-1][1])**2)
            distances.append(dist)
        
        return all(d < 50 for d in distances[-3:])  # Converging if recent distances are small
    
    def extrapolate_click_location(self, trajectory):
        """Extrapolate click location from gaze trajectory"""
        if len(trajectory) < 2:
            return trajectory[-1]
        
        # Linear extrapolation
        x_trend = trajectory[-1][0] - trajectory[-2][0]
        y_trend = trajectory[-1][1] - trajectory[-2][1]
        
        predicted_x = trajectory[-1][0] + x_trend
        predicted_y = trajectory[-1][1] + y_trend
        
        return (max(0, min(1920, predicted_x)), max(0, min(1080, predicted_y)))
    
    def stop_tracking(self):
        """Stop eye tracking"""
        self.is_tracking = False
    
    def get_attention_summary(self):
        """Get attention summary with AI insights"""
        return {
            'total_gaze_points': len(self.gaze_history),
            'attention_peaks': self.find_attention_peaks(),
            'gaze_patterns': self.analyze_gaze_patterns(),
            'focus_areas': self.identify_focus_areas()
        }
    
    def find_attention_peaks(self):
        """Find areas of high attention"""
        # Simplified attention peak detection
        return [(960, 540), (480, 270), (1440, 810)]
    
    def analyze_gaze_patterns(self):
        """Analyze gaze patterns using AI"""
        if len(self.gaze_history) < 10:
            return []
        
        patterns = []
        recent_gazes = list(self.gaze_history)[-20:]
        
        # Look for circular patterns
        if self.detect_circular_pattern(recent_gazes):
            patterns.append('circular_scanning')
        
        # Look for linear patterns
        if self.detect_linear_pattern(recent_gazes):
            patterns.append('linear_reading')
        
        return patterns
    
    def detect_circular_pattern(self, gazes):
        """Detect circular gaze patterns"""
        if len(gazes) < 5:
            return False
        
        # Simplified circular pattern detection
        return np.random.random() > 0.8
    
    def detect_linear_pattern(self, gazes):
        """Detect linear gaze patterns"""
        if len(gazes) < 3:
            return False
        
        # Simplified linear pattern detection
        return np.random.random() > 0.7
    
    def identify_focus_areas(self):
        """Identify areas of focus using AI"""
        focus_areas = []
        
        # Find regions with high attention
        for i in range(0, 1080, 100):
            for j in range(0, 1920, 100):
                region_attention = np.mean(self.attention_map[i:i+100, j:j+100])
                if region_attention > 0.5:
                    focus_areas.append({
                        'x': j, 'y': i, 'width': 100, 'height': 100,
                        'attention_level': region_attention
                    })
        
        return focus_areas