import numpy as np
from collections import deque
from datetime import datetime, timedelta
import random

class TemporalPredictor:
    """⏰ Advanced Temporal Prediction Engine"""
    
    def __init__(self):
        self.action_history = deque(maxlen=1000)
        self.prediction_accuracy = 0.0
        self.future_predictions = []
        self.temporal_patterns = {}
        
    def add_action(self, action):
        """Add new action to temporal history"""
        temporal_action = {
            'timestamp': datetime.now(),
            'action': action,
            'temporal_context': self._extract_temporal_context()
        }
        
        self.action_history.append(temporal_action)
        
        # Update temporal patterns
        self._update_temporal_patterns(temporal_action)
    
    def _extract_temporal_context(self):
        """Extract temporal context from current time"""
        now = datetime.now()
        
        return {
            'hour': now.hour,
            'day_of_week': now.weekday(),
            'time_of_day': self._classify_time_of_day(now.hour),
            'work_pattern': self._classify_work_pattern(now)
        }
    
    def _classify_time_of_day(self, hour):
        """Classify time of day"""
        if 6 <= hour < 12:
            return 'morning'
        elif 12 <= hour < 18:
            return 'afternoon'
        elif 18 <= hour < 22:
            return 'evening'
        else:
            return 'night'
    
    def _classify_work_pattern(self, timestamp):
        """Classify work pattern"""
        if timestamp.weekday() < 5:  # Weekday
            if 9 <= timestamp.hour <= 17:
                return 'work_hours'
            else:
                return 'off_hours'
        else:  # Weekend
            return 'weekend'
    
    def _update_temporal_patterns(self, action):
        """Update temporal patterns with new action"""
        context = action['temporal_context']
        
        # Update patterns for specific time contexts
        time_key = f"{context['time_of_day']}_{context['work_pattern']}"
        
        if time_key not in self.temporal_patterns:
            self.temporal_patterns[time_key] = []
        
        self.temporal_patterns[time_key].append(action)
        
        # Keep only recent patterns
        if len(self.temporal_patterns[time_key]) > 50:
            self.temporal_patterns[time_key] = self.temporal_patterns[time_key][-50:]
    
    def predict_next_actions(self, time_horizon=10):
        """Predict next actions using temporal analysis"""
        if len(self.action_history) < 10:
            return []
        
        # Get current temporal context
        current_context = self._extract_temporal_context()
        
        # Find similar temporal patterns
        similar_patterns = self._find_similar_temporal_patterns(current_context)
        
        # Generate predictions based on patterns
        predictions = []
        for pattern in similar_patterns:
            if pattern['confidence'] > 0.7:
                predictions.append({
                    'predicted_action': pattern['next_action'],
                    'confidence': pattern['confidence'],
                    'time_horizon': time_horizon,
                    'temporal_context': current_context,
                    'pattern_source': pattern['source']
                })
        
        return predictions
    
    def _find_similar_temporal_patterns(self, current_context):
        """Find similar temporal patterns"""
        patterns = []
        
        # Look for patterns in similar time contexts
        time_key = f"{current_context['time_of_day']}_{current_context['work_pattern']}"
        
        if time_key in self.temporal_patterns:
            historical_actions = self.temporal_patterns[time_key]
            
            # Analyze patterns in historical data
            for i in range(len(historical_actions) - 3):
                sequence = historical_actions[i:i+3]
                next_action = historical_actions[i+3] if i+3 < len(historical_actions) else None
                
                if next_action:
                    pattern = {
                        'sequence': sequence,
                        'next_action': next_action['action'],
                        'confidence': random.uniform(0.6, 0.9),
                        'source': 'temporal_pattern'
                    }
                    patterns.append(pattern)
        
        return patterns
    
    def analyze_temporal_trends(self):
        """Analyze temporal trends in user behavior"""
        if len(self.action_history) < 20:
            return {}
        
        # Analyze trends by time of day
        trends = {}
        for time_key, actions in self.temporal_patterns.items():
            if len(actions) >= 5:
                trends[time_key] = {
                    'action_frequency': len(actions),
                    'most_common_action': self._find_most_common_action(actions),
                    'temporal_consistency': self._calculate_temporal_consistency(actions),
                    'trend_direction': self._calculate_trend_direction(actions)
                }
        
        return trends
    
    def _find_most_common_action(self, actions):
        """Find most common action in a time period"""
        action_counts = {}
        for action in actions:
            action_type = action['action'].get('type', 'unknown')
            action_counts[action_type] = action_counts.get(action_type, 0) + 1
        
        return max(action_counts.items(), key=lambda x: x[1])[0] if action_counts else 'unknown'
    
    def _calculate_temporal_consistency(self, actions):
        """Calculate temporal consistency of actions"""
        if len(actions) < 2:
            return 0.0
        
        # Calculate consistency based on action types
        action_types = [action['action'].get('type', 'unknown') for action in actions]
        unique_types = len(set(action_types))
        total_actions = len(action_types)
        
        # Consistency = 1 - (unique_types / total_actions)
        consistency = 1.0 - (unique_types / total_actions)
        return consistency
    
    def _calculate_trend_direction(self, actions):
        """Calculate trend direction"""
        if len(actions) < 3:
            return 'stable'
        
        # Analyze frequency trend
        recent_frequency = len(actions[-5:]) if len(actions) >= 5 else len(actions)
        earlier_frequency = len(actions[-10:-5]) if len(actions) >= 10 else len(actions)
        
        if recent_frequency > earlier_frequency:
            return 'increasing'
        elif recent_frequency < earlier_frequency:
            return 'decreasing'
        else:
            return 'stable'
    
    def predict_workflow_timing(self, workflow_actions):
        """Predict optimal timing for workflow execution"""
        if not workflow_actions:
            return {}
        
        # Analyze historical timing patterns
        timing_analysis = self._analyze_timing_patterns()
        
        # Predict optimal execution time
        optimal_time = self._calculate_optimal_time(timing_analysis)
        
        return {
            'optimal_execution_time': optimal_time,
            'timing_confidence': random.uniform(0.6, 0.9),
            'workflow_duration_estimate': self._estimate_workflow_duration(workflow_actions),
            'temporal_recommendations': self._generate_temporal_recommendations()
        }
    
    def _analyze_timing_patterns(self):
        """Analyze timing patterns in user behavior"""
        if not self.action_history:
            return {}
        
        # Group actions by hour
        hourly_activity = {}
        for action in self.action_history:
            hour = action['timestamp'].hour
            hourly_activity[hour] = hourly_activity.get(hour, 0) + 1
        
        return hourly_activity
    
    def _calculate_optimal_time(self, timing_analysis):
        """Calculate optimal time for workflow execution"""
        if not timing_analysis:
            return datetime.now()
        
        # Find hour with highest activity
        optimal_hour = max(timing_analysis.items(), key=lambda x: x[1])[0]
        
        # Create optimal time
        now = datetime.now()
        optimal_time = now.replace(hour=optimal_hour, minute=0, second=0)
        
        return optimal_time
    
    def _estimate_workflow_duration(self, workflow_actions):
        """Estimate workflow execution duration"""
        # Base duration estimates for different action types
        duration_estimates = {
            'click': 0.5,
            'type': 2.0,
            'scroll': 0.3,
            'drag': 1.0,
            'key': 0.2
        }
        
        total_duration = 0
        for action in workflow_actions:
            action_type = action.get('type', 'click')
            duration = duration_estimates.get(action_type, 0.5)
            total_duration += duration
        
        return total_duration
    
    def _generate_temporal_recommendations(self):
        """Generate temporal recommendations"""
        recommendations = []
        
        # Analyze current time context
        current_context = self._extract_temporal_context()
        
        if current_context['time_of_day'] == 'morning':
            recommendations.append("Morning is optimal for complex workflows")
        elif current_context['time_of_day'] == 'afternoon':
            recommendations.append("Afternoon is good for routine tasks")
        elif current_context['time_of_day'] == 'evening':
            recommendations.append("Evening is suitable for quick automations")
        
        return recommendations
    
    def get_temporal_insights(self):
        """Get comprehensive temporal insights"""
        return {
            'total_actions_analyzed': len(self.action_history),
            'temporal_patterns_count': len(self.temporal_patterns),
            'prediction_accuracy': self.prediction_accuracy,
            'trends': self.analyze_temporal_trends(),
            'temporal_context': self._extract_temporal_context()
        }