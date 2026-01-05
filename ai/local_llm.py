import json
import random
from datetime import datetime

class LocalLLM:
    """🧠 Local Language Model for Understanding Actions"""
    
    def __init__(self):
        self.model_loaded = True
        self.context_memory = []
        self.understanding_threshold = 0.7
        
    def understand_user_action(self, action_data, context=None):
        """Understand user action using local LLM"""
        # Simulate local LLM understanding
        understanding = {
            'action_type': action_data.get('type', 'unknown'),
            'intent': self._extract_intent(action_data),
            'confidence': random.uniform(0.6, 0.95),
            'context': context or {},
            'timestamp': datetime.now()
        }
        
        # Store in context memory
        self.context_memory.append(understanding)
        
        return understanding
    
    def _extract_intent(self, action_data):
        """Extract user intent from action data"""
        action_type = action_data.get('type', 'unknown')
        
        intent_mapping = {
            'click': 'user wants to interact with UI element',
            'type': 'user wants to input text',
            'scroll': 'user wants to navigate content',
            'drag': 'user wants to move or resize element'
        }
        
        return intent_mapping.get(action_type, 'unknown intent')
    
    def generate_workflow_description(self, workflow_actions):
        """Generate human-readable workflow description"""
        descriptions = []
        
        for i, action in enumerate(workflow_actions):
            action_desc = self._describe_action(action, i+1)
            descriptions.append(action_desc)
        
        return {
            'workflow_description': ' → '.join(descriptions),
            'total_steps': len(workflow_actions),
            'complexity': self._assess_workflow_complexity(workflow_actions)
        }
    
    def _describe_action(self, action, step_number):
        """Describe a single action"""
        action_type = action.get('type', 'unknown')
        
        if action_type == 'click':
            coords = action.get('coordinates', (0, 0))
            return f"Step {step_number}: Click at ({coords[0]}, {coords[1]})"
        elif action_type == 'type':
            text = action.get('text', '')
            return f"Step {step_number}: Type '{text}'"
        elif action_type == 'scroll':
            direction = action.get('direction', 'down')
            return f"Step {step_number}: Scroll {direction}"
        else:
            return f"Step {step_number}: {action_type}"
    
    def _assess_workflow_complexity(self, workflow_actions):
        """Assess workflow complexity"""
        if len(workflow_actions) <= 3:
            return 'simple'
        elif len(workflow_actions) <= 7:
            return 'medium'
        else:
            return 'complex'
    
    def suggest_automation_improvements(self, workflow):
        """Suggest automation improvements using AI"""
        suggestions = []
        
        # Analyze workflow for improvement opportunities
        if len(workflow['actions']) > 5:
            suggestions.append("Consider breaking this workflow into smaller, more manageable steps")
        
        # Check for repetitive patterns
        action_types = [action.get('type') for action in workflow['actions']]
        if action_types.count('click') > 3:
            suggestions.append("Multiple clicks detected - consider using keyboard shortcuts")
        
        if action_types.count('type') > 2:
            suggestions.append("Multiple text inputs detected - consider using templates or macros")
        
        return suggestions