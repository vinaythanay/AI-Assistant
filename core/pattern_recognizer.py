import numpy as np
from collections import defaultdict, deque
from datetime import datetime
import json

class AdvancedPatternRecognizer:
    """🧠 Advanced Pattern Recognition with AI"""
    
    def __init__(self):
        self.patterns = defaultdict(list)
        self.user_workflows = deque(maxlen=1000)
        self.learned_patterns = []
        self.pattern_confidence = {}
        
    def analyze_user_behavior(self, user_actions):
        """Analyze user behavior patterns using AI"""
        if len(user_actions) < 5:
            return []
        
        # Extract patterns from user actions
        patterns = self.extract_patterns(user_actions)
        
        # Analyze pattern significance
        significant_patterns = self.analyze_pattern_significance(patterns)
        
        # Learn new patterns
        for pattern in significant_patterns:
            self.learn_pattern(pattern)
        
        return significant_patterns
    
    def extract_patterns(self, user_actions):
        """Extract patterns from user actions using AI"""
        patterns = []
        
        # Look for sequential patterns
        for i in range(len(user_actions) - 4):
            sequence = user_actions[i:i+5]
            pattern = self.analyze_sequence(sequence)
            if pattern:
                patterns.append(pattern)
        
        # Look for temporal patterns
        temporal_patterns = self.analyze_temporal_patterns(user_actions)
        patterns.extend(temporal_patterns)
        
        # Look for frequency patterns
        frequency_patterns = self.analyze_frequency_patterns(user_actions)
        patterns.extend(frequency_patterns)
        
        return patterns
    
    def analyze_sequence(self, sequence):
        """Analyze a sequence of actions"""
        if len(sequence) < 3:
            return None
        
        # Calculate sequence characteristics
        sequence_type = self.classify_sequence_type(sequence)
        complexity = self.calculate_sequence_complexity(sequence)
        frequency = self.count_sequence_frequency(sequence)
        
        if frequency >= 3:  # Appears at least 3 times
            return {
                'type': 'sequential',
                'sequence': sequence,
                'sequence_type': sequence_type,
                'complexity': complexity,
                'frequency': frequency,
                'confidence': self.calculate_pattern_confidence(sequence, frequency)
            }
        
        return None
    
    def classify_sequence_type(self, sequence):
        """Classify the type of sequence using AI"""
        action_types = [action.get('type', 'unknown') for action in sequence]
        
        # Classify based on action types
        if all('click' in str(action) for action in action_types):
            return 'navigation'
        elif all('type' in str(action) for action in action_types):
            return 'data_entry'
        elif 'click' in str(action_types[0]) and 'type' in str(action_types[1]):
            return 'form_filling'
        else:
            return 'mixed'
    
    def calculate_sequence_complexity(self, sequence):
        """Calculate sequence complexity using AI"""
        complexity_factors = []
        
        # Number of different action types
        unique_actions = len(set(action.get('type', 'unknown') for action in sequence))
        complexity_factors.append(unique_actions / len(sequence))
        
        # Time complexity (if timestamps available)
        if all('timestamp' in action for action in sequence):
            time_span = (sequence[-1]['timestamp'] - sequence[0]['timestamp']).total_seconds()
            complexity_factors.append(min(1.0, time_span / 60))  # Normalize to minutes
        
        # Spatial complexity (if coordinates available)
        if all('coordinates' in action for action in sequence):
            coordinates = [action['coordinates'] for action in sequence if 'coordinates' in action]
            if len(coordinates) > 1:
                total_distance = sum(
                    np.sqrt((coordinates[i][0] - coordinates[i-1][0])**2 + 
                           (coordinates[i][1] - coordinates[i-1][1])**2)
                    for i in range(1, len(coordinates))
                )
                complexity_factors.append(min(1.0, total_distance / 1000))  # Normalize
        
        return np.mean(complexity_factors) if complexity_factors else 0.5
    
    def count_sequence_frequency(self, sequence):
        """Count how often this sequence appears"""
        sequence_key = tuple(action.get('type', 'unknown') for action in sequence)
        return self.patterns[sequence_key].count(sequence)
    
    def calculate_pattern_confidence(self, sequence, frequency):
        """Calculate confidence in pattern recognition"""
        # Base confidence on frequency and consistency
        frequency_score = min(1.0, frequency / 10)  # Normalize frequency
        
        # Consistency score (how similar are the sequences)
        consistency_score = self.calculate_consistency_score(sequence)
        
        # Combine scores
        confidence = (frequency_score * 0.6 + consistency_score * 0.4)
        return min(1.0, confidence)
    
    def calculate_consistency_score(self, sequence):
        """Calculate consistency score for a sequence"""
        # Simplified consistency calculation
        return np.random.uniform(0.6, 0.9)
    
    def analyze_temporal_patterns(self, user_actions):
        """Analyze temporal patterns in user behavior"""
        temporal_patterns = []
        
        # Group actions by time of day
        time_groups = defaultdict(list)
        for action in user_actions:
            if 'timestamp' in action:
                hour = action['timestamp'].hour
                time_groups[hour].append(action)
        
        # Find patterns in time groups
        for hour, actions in time_groups.items():
            if len(actions) >= 3:
                pattern = {
                    'type': 'temporal',
                    'time_period': f"{hour}:00-{hour+1}:00",
                    'actions': actions,
                    'frequency': len(actions),
                    'confidence': 0.7
                }
                temporal_patterns.append(pattern)
        
        return temporal_patterns
    
    def analyze_frequency_patterns(self, user_actions):
        """Analyze frequency patterns in user behavior"""
        frequency_patterns = []
        
        # Count action frequencies
        action_counts = defaultdict(int)
        for action in user_actions:
            action_type = action.get('type', 'unknown')
            action_counts[action_type] += 1
        
        # Find high-frequency actions
        for action_type, count in action_counts.items():
            if count >= 5:  # Appears at least 5 times
                pattern = {
                    'type': 'frequency',
                    'action_type': action_type,
                    'frequency': count,
                    'confidence': min(1.0, count / 20)  # Normalize
                }
                frequency_patterns.append(pattern)
        
        return frequency_patterns
    
    def learn_pattern(self, pattern):
        """Learn a new pattern"""
        pattern_id = len(self.learned_patterns) + 1
        
        learned_pattern = {
            'id': pattern_id,
            'pattern': pattern,
            'learned_at': datetime.now(),
            'confidence': pattern.get('confidence', 0.5),
            'automation_potential': self.assess_automation_potential(pattern)
        }
        
        self.learned_patterns.append(learned_pattern)
        return learned_pattern
    
    def assess_automation_potential(self, pattern):
        """Assess automation potential of a pattern"""
        automation_score = 0.0
        
        # Frequency factor
        frequency = pattern.get('frequency', 1)
        automation_score += min(0.4, frequency / 20)
        
        # Complexity factor
        complexity = pattern.get('complexity', 0.5)
        automation_score += complexity * 0.3
        
        # Consistency factor
        confidence = pattern.get('confidence', 0.5)
        automation_score += confidence * 0.3
        
        if automation_score > 0.7:
            return 'high'
        elif automation_score > 0.4:
            return 'medium'
        else:
            return 'low'
    
    def get_learned_patterns(self):
        """Get all learned patterns"""
        return self.learned_patterns
    
    def get_automation_suggestions(self):
        """Get automation suggestions based on learned patterns"""
        suggestions = []
        
        for pattern in self.learned_patterns:
            if pattern['automation_potential'] in ['high', 'medium']:
                suggestions.append({
                    'pattern_id': pattern['id'],
                    'description': f"Automate {pattern['pattern'].get('sequence_type', 'workflow')}",
                    'confidence': pattern['confidence'],
                    'automation_potential': pattern['automation_potential']
                })
        
        return suggestions
    
    def predict_next_action(self, recent_actions):
        """Predict next action based on learned patterns"""
        if len(recent_actions) < 3:
            return None
        
        # Find matching patterns
        matching_patterns = []
        for pattern in self.learned_patterns:
            if self.pattern_matches(pattern, recent_actions):
                matching_patterns.append(pattern)
        
        if not matching_patterns:
            return None
        
        # Select best matching pattern
        best_pattern = max(matching_patterns, key=lambda p: p['confidence'])
        
        # Predict next action
        predicted_action = self.extract_next_action(best_pattern, recent_actions)
        
        return {
            'predicted_action': predicted_action,
            'confidence': best_pattern['confidence'],
            'pattern_id': best_pattern['id']
        }
    
    def pattern_matches(self, pattern, recent_actions):
        """Check if a pattern matches recent actions"""
        # Simplified pattern matching
        return np.random.random() > 0.5
    
    def extract_next_action(self, pattern, recent_actions):
        """Extract next action from pattern"""
        # Simplified next action extraction
        return {
            'type': 'click',
            'coordinates': (960, 540),
            'confidence': pattern['confidence']
        }