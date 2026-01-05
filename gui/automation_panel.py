import tkinter as tk
from tkinter import scrolledtext

class AutomationPanel:
    def __init__(self, parent):
        self.parent = parent
        self.setup_automation_panel()
    
    def setup_automation_panel(self):
        # Automation panel
        self.automation_frame = tk.LabelFrame(
            self.parent, 
            text="🤖 WORKFLOW AUTOMATION",
            fg="#00ffff", 
            bg="#0a0a0a"
        )
        self.automation_frame.pack(fill=tk.X, pady=10)
        
        # Automation display
        self.automation_text = scrolledtext.ScrolledText(
            self.automation_frame, 
            height=3, 
            bg="#1a1a1a", 
            fg="#ff00ff"
        )
        self.automation_text.pack(fill=tk.X, padx=10, pady=10)
    
    def update_automation_data(self, data):
        """Update automation display"""
        self.automation_text.delete(1.0, tk.END)
        self.automation_text.insert(1.0, str(data))