#!/usr/bin/env python3
"""
🚀 AI ACTIVATION FROM GUI
Activates SimpleWorkingVoice immediately with TTS enabled
When activated from GUI, it speaks the activation message and listens for commands
"""

import sys
import os
import subprocess
import threading
import time
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from simple_working_voice import SimpleWorkingVoice

class VoiceAI(SimpleWorkingVoice):
    """Voice AI activated from GUI - uses normal TTS and activates immediately"""
    
    def __init__(self):
        # Call parent's __init__ to get all the setup (including TTS)
        super().__init__()
        
        self.running = True
        self.activated = False
        
        print("🚀 NEURALINK AI - GUI Activation")
        print("✅ TTS enabled - Normal voice mode")
        print("✅ Ready to listen for commands")
        
    def start_background_service(self):
        """Start the AI service - activate immediately and speak activation message"""
        print("=" * 60)
        print("✅ AI activated from GUI")
        print("✅ Listening for commands immediately")
        print("=" * 60)
        
        try:
            # Activate immediately (skip wake word when activated from GUI)
            self.activated = True
            
            # Speak the activation message
            self.speak("Neuralink AI activated and ready. I can help you with applications, screenshots, and much more!")
            
            # Start listening for commands immediately
            command_count = 0
            while self.activated and self.running:
                try:
                    command = self.listen_for_command(timeout=5)
                    
                    if command:
                        command_count = 0
                        # Process command normally (with TTS)
                        response = self.process_command(command)
                        
                        if response == "deactivated":
                            print("[AI] Neuralink AI deactivated.")
                            break
                        
                        print("[VOICE] Ready for next command...")
                    else:
                        command_count += 1
                        if command_count >= 3:
                            self.activated = False
                            self.speak("Neuralink AI is always listening. Say 'Hey Neuralink' to activate again.")
                            break
                        else:
                            time.sleep(1)
                except Exception as e:
                    print(f"[VOICE ERROR] {e}")
                    time.sleep(1)
                    continue
                    
        except KeyboardInterrupt:
            print("\n[INTERRUPT] Ctrl+C detected!")
            self.running = False
        except Exception as e:
            print(f"[FATAL] Fatal error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources silently"""
        print("[CLEANUP] Cleaning up...")
        self.running = False

def activate_ai_from_gui():
    """Activate AI from GUI - immediate activation with TTS"""
    def run_ai():
        ai = VoiceAI()
        ai.start_background_service()
    
    # Run in background thread
    thread = threading.Thread(target=run_ai, daemon=True)
    thread.start()
    print("✅ AI activated from GUI")
    return thread

if __name__ == "__main__":
    ai = VoiceAI()
    ai.start_background_service()

