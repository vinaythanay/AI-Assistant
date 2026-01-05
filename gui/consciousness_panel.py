import tkinter as tk
from tkinter import scrolledtext

class ConsciousnessPanel:
    def __init__(self, parent):
        self.parent = parent
        self.setup_consciousness_panel()
    
    def setup_consciousness_panel(self):
        # Consciousness monitoring panel
        self.consciousness_frame = tk.LabelFrame(
            self.parent, 
            text="🤖 CONSCIOUSNESS MONITOR",
            fg="#00ffff", 
            bg="#0a0a0a"
        )
        self.consciousness_frame.pack(fill=tk.X, pady=10)
        
        # Consciousness display
        self.consciousness_text = scrolledtext.ScrolledText(
            self.consciousness_frame, 
            height=4, 
            bg="#1a1a1a", 
            fg="#ffff00"
        )
        self.consciousness_text.pack(fill=tk.X, padx=10, pady=10)
    
    def update_consciousness_data(self, data):
        """Update consciousness display"""
        self.consciousness_text.delete(1.0, tk.END)
        self.consciousness_text.insert(1.0, str(data))