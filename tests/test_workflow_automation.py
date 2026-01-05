import unittest
from core.workflow_automator import WorkflowAutomator

class TestWorkflowAutomator(unittest.TestCase):
    def setUp(self):
        self.automator = WorkflowAutomator()
    
    def test_learn_workflow(self):
        """Test workflow learning"""
        actions = [
            {"type": "click", "x": 100, "y": 100},
            {"type": "type", "text": "Hello World"}
        ]
        
        workflow = self.automator.learn_workflow(actions)
        self.assertIsNotNone(workflow)
        self.assertEqual(workflow['id'], 1)
    
    def test_execute_workflow(self):
        """Test workflow execution"""
        actions = [{"type": "click", "x": 100, "y": 100}]
        workflow = self.automator.learn_workflow(actions)
        
        result = self.automator.execute_workflow(workflow['id'])
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()