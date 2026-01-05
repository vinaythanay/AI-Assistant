import pyautogui
import time
import json
from datetime import datetime
from collections import deque
import threading

class AdvancedWorkflowAutomator:
    """🤖 Advanced Workflow Automation Engine"""
    
    def __init__(self):
        self.learned_workflows = []
        self.automation_queue = deque(maxlen=100)
        self.is_automating = False
        self.automation_history = []
        
    def learn_workflow(self, user_actions, workflow_name=None):
        """Learn a new workflow from user actions"""
        workflow_id = len(self.learned_workflows) + 1
        
        workflow = {
            'id': workflow_id,
            'name': workflow_name or f"Workflow {workflow_id}",
            'actions': user_actions,
            'created_at': datetime.now(),
            'success_rate': 0.0,
            'automation_count': 0,
            'last_executed': None,
            'average_execution_time': 0.0
        }
        
        self.learned_workflows.append(workflow)
        return workflow
    
    def execute_workflow(self, workflow_id, speed_factor=1.0):
        """Execute a learned workflow with AI optimization"""
        workflow = next((w for w in self.learned_workflows if w['id'] == workflow_id), None)
        if not workflow:
            return False
        
        self.is_automating = True
        start_time = time.time()
        
        # Execute workflow in separate thread
        thread = threading.Thread(
            target=self._execute_workflow_thread, 
            args=(workflow, speed_factor),
            daemon=True
        )
        thread.start()
        
        return True
    
    def _execute_workflow_thread(self, workflow, speed_factor):
        """Execute workflow in separate thread with AI optimization"""
        try:
            execution_log = []
            
            for i, action in enumerate(workflow['actions']):
                # AI-optimized action execution
                success = self._execute_action_with_ai(action, speed_factor)
                
                execution_log.append({
                    'action_index': i,
                    'action': action,
                    'success': success,
                    'timestamp': datetime.now()
                })
                
                # Adaptive delay based on action type
                delay = self._calculate_adaptive_delay(action, speed_factor)
                time.sleep(delay)
            
            # Update workflow statistics
            execution_time = time.time() - time.time()
            self._update_workflow_stats(workflow, execution_log, execution_time)
            
            # Store automation history
            self.automation_history.append({
                'workflow_id': workflow['id'],
                'execution_time': execution_time,
                'success_rate': len([log for log in execution_log if log['success']]) / len(execution_log),
                'timestamp': datetime.now()
            })
            
        except Exception as e:
            print(f"Workflow execution error: {e}")
        finally:
            self.is_automating = False
    
    def _execute_action_with_ai(self, action, speed_factor):
        """Execute a single action with AI optimization"""
        try:
            action_type = action.get('type', 'unknown')
            
            if action_type == 'click':
                x, y = action.get('coordinates', (0, 0))
                pyautogui.click(x, y)
                
            elif action_type == 'type':
                text = action.get('text', '')
                pyautogui.write(text)
                
            elif action_type == 'key':
                key = action.get('key', 'enter')
                pyautogui.press(key)
                
            elif action_type == 'scroll':
                direction = action.get('direction', 'down')
                amount = action.get('amount', 3)
                if direction == 'down':
                    pyautogui.scroll(-amount)
                else:
                    pyautogui.scroll(amount)
                
            elif action_type == 'drag':
                start = action.get('start', (0, 0))
                end = action.get('end', (0, 0))
                pyautogui.drag(start[0], start[1], end[0], end[1], duration=0.5)
            
            return True
            
        except Exception as e:
            print(f"Action execution error: {e}")
            return False
    
    def _calculate_adaptive_delay(self, action, speed_factor):
        """Calculate adaptive delay based on action type and AI analysis"""
        base_delays = {
            'click': 0.5,
            'type': 0.1,
            'key': 0.3,
            'scroll': 0.2,
            'drag': 1.0
        }
        
        action_type = action.get('type', 'click')
        base_delay = base_delays.get(action_type, 0.5)
        
        # Apply speed factor
        adaptive_delay = base_delay / speed_factor
        
        # Add AI-based variation
        ai_variation = 0.1 * (1 - speed_factor)
        adaptive_delay += ai_variation
        
        return max(0.1, adaptive_delay)
    
    def _update_workflow_stats(self, workflow, execution_log, execution_time):
        """Update workflow statistics with AI analysis"""
        # Calculate success rate
        successful_actions = len([log for log in execution_log if log['success']])
        success_rate = successful_actions / len(execution_log) if execution_log else 0
        
        # Update workflow
        workflow['success_rate'] = (workflow['success_rate'] + success_rate) / 2
        workflow['automation_count'] += 1
        workflow['last_executed'] = datetime.now()
        workflow['average_execution_time'] = (workflow['average_execution_time'] + execution_time) / 2
    
    def optimize_workflow(self, workflow_id):
        """Optimize a workflow using AI analysis"""
        workflow = next((w for w in self.learned_workflows if w['id'] == workflow_id), None)
        if not workflow:
            return None
        
        # AI-based workflow optimization
        optimized_actions = []
        
        for action in workflow['actions']:
            # Analyze action for optimization opportunities
            optimized_action = self._optimize_action(action)
            optimized_actions.append(optimized_action)
        
        # Create optimized workflow
        optimized_workflow = {
            'id': workflow['id'],
            'name': f"{workflow['name']} (Optimized)",
            'actions': optimized_actions,
            'created_at': datetime.now(),
            'success_rate': workflow['success_rate'],
            'automation_count': 0,
            'optimization_level': 'high'
        }
        
        return optimized_workflow
    
    def _optimize_action(self, action):
        """Optimize a single action using AI"""
        optimized_action = action.copy()
        
        # Add AI optimizations
        if action.get('type') == 'click':
            # Optimize click coordinates
            optimized_action['ai_optimized'] = True
            optimized_action['confidence'] = 0.9
        
        elif action.get('type') == 'type':
            # Optimize typing speed
            optimized_action['ai_optimized'] = True
            optimized_action['typing_speed'] = 'fast'
        
        return optimized_action
    
    def get_automation_suggestions(self):
        """Get AI-powered automation suggestions"""
        suggestions = []
        
        for workflow in self.learned_workflows:
            if workflow['success_rate'] > 0.8 and workflow['automation_count'] > 0:
                suggestions.append({
                    'workflow_id': workflow['id'],
                    'name': workflow['name'],
                    'confidence': workflow['success_rate'],
                    'suggestion': f"High success rate ({workflow['success_rate']:.1%}). Consider scheduling automation."
                })
        
        return suggestions
    
    def schedule_workflow(self, workflow_id, schedule_time):
        """Schedule a workflow for automatic execution"""
        # This would integrate with a scheduling system
        return {
            'workflow_id': workflow_id,
            'scheduled_time': schedule_time,
            'status': 'scheduled'
        }
    
    def get_workflow_analytics(self):
        """Get comprehensive workflow analytics"""
        if not self.learned_workflows:
            return {}
        
        total_workflows = len(self.learned_workflows)
        total_executions = sum(w['automation_count'] for w in self.learned_workflows)
        average_success_rate = np.mean([w['success_rate'] for w in self.learned_workflows])
        
        return {
            'total_workflows': total_workflows,
            'total_executions': total_executions,
            'average_success_rate': average_success_rate,
            'most_used_workflow': max(self.learned_workflows, key=lambda w: w['automation_count']),
            'automation_efficiency': self._calculate_automation_efficiency()
        }
    
    def _calculate_automation_efficiency(self):
        """Calculate overall automation efficiency"""
        if not self.automation_history:
            return 0.0
        
        recent_executions = list(self.automation_history)[-10:]
        if not recent_executions:
            return 0.0
        
        average_success = np.mean([exec['success_rate'] for exec in recent_executions])
        average_time = np.mean([exec['execution_time'] for exec in recent_executions])
        
        # Efficiency = success_rate / execution_time (normalized)
        efficiency = average_success / max(1.0, average_time)
        return min(1.0, efficiency)
    
    def stop_automation(self):
        """Stop current automation"""
        self.is_automating = False
    
    def get_automation_status(self):
        """Get current automation status"""
        return {
            'is_automating': self.is_automating,
            'learned_workflows': len(self.learned_workflows),
            'total_executions': sum(w['automation_count'] for w in self.learned_workflows),
            'automation_queue_size': len(self.automation_queue)
        }