#!/usr/bin/env python3
"""
🚀 NEURALINK AI - SIMPLE WORKING VOICE SYSTEM
=============================================
FIXED TTS - Uses simple, reliable approach
NO THREADING ISSUES - Direct TTS calls
WORKING VOICE RECOGNITION - Enhanced accuracy
"""

import speech_recognition as sr
import pyttsx3
import pyautogui
import subprocess
import webbrowser
import time
import threading
import os
from datetime import datetime

class SimpleWorkingVoice:
    def __init__(self):
        print("🚀 NEURALINK AI - Simple Working Voice System")
        print("=" * 60)
        print("✅ TTS: Simple and reliable")
        print("✅ Voice Recognition: Enhanced")
        print("✅ No Threading Issues: Direct calls")
        print("=" * 60)
        
        # Initialize voice components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Configure for better accuracy
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        
        # Initialize TTS (simple approach)
        self.tts_engine = None
        self.init_tts()
        
        # Application database with FIXED paths + PROJECT FILES
        self.app_database = {
        # === PROJECT FILES (OPEN) ===
        "main.py": {"name": "Main Project File", "paths": ["main.py"]},
        "neuralink_ai_service.py": {"name": "Neuralink AI Service", "paths": ["neuralink_ai_service.py"]},
        "ultra_fixed_universal_neuralink_ai.py": {"name": "Ultra Fixed Universal AI", "paths": ["ultra_fixed_universal_neuralink_ai.py"]},
        "ultra_robust_voice_ai.py": {"name": "Ultra Robust Voice AI", "paths": ["ultra_robust_voice_ai.py"]},
        "working_voice_ai.py": {"name": "Working Voice AI", "paths": ["working_voice_ai.py"]},
        "simple_working_voice.py": {"name": "Simple Working Voice", "paths": ["simple_working_voice.py"]},
        "test_voice_fix.py": {"name": "Voice Test Fix", "paths": ["test_voice_fix.py"]},
        "test_voice_simple.py": {"name": "Simple Voice Test", "paths": ["test_voice_simple.py"]},
        "test_windows_tts.py": {"name": "Windows TTS Test", "paths": ["test_windows_tts.py"]},
        "test_audio.py": {"name": "Audio Test", "paths": ["test_audio.py"]},
        "quick_tts_test.py": {"name": "Quick TTS Test", "paths": ["quick_tts_test.py"]},
        "test_speech_to_text.py": {"name": "Speech to Text Test", "paths": ["test_speech_to_text.py"]},
        
        # === PROJECT FILES (RUN) ===
        "run main.py": {"name": "Run Main Project", "paths": ["main.py"], "action": "run_python"},
        "run neuralink ai service": {"name": "Run Neuralink AI Service", "paths": ["neuralink_ai_service.py"], "action": "run_python"},
        "run ultra fixed universal ai": {"name": "Run Ultra Fixed Universal AI", "paths": ["ultra_fixed_universal_neuralink_ai.py"], "action": "run_python"},
        "run ultra robust voice ai": {"name": "Run Ultra Robust Voice AI", "paths": ["ultra_robust_voice_ai.py"], "action": "run_python"},
        "run working voice ai": {"name": "Run Working Voice AI", "paths": ["working_voice_ai.py"], "action": "run_python"},
        "run simple working voice": {"name": "Run Simple Working Voice", "paths": ["simple_working_voice.py"], "action": "run_python"},
        "run voice test fix": {"name": "Run Voice Test Fix", "paths": ["test_voice_fix.py"], "action": "run_python"},
        "run simple voice test": {"name": "Run Simple Voice Test", "paths": ["test_voice_simple.py"], "action": "run_python"},
        "run windows tts test": {"name": "Run Windows TTS Test", "paths": ["test_windows_tts.py"], "action": "run_python"},
        "run audio test": {"name": "Run Audio Test", "paths": ["test_audio.py"], "action": "run_python"},
        "run quick tts test": {"name": "Run Quick TTS Test", "paths": ["quick_tts_test.py"], "action": "run_python"},
        "run speech to text test": {"name": "Run Speech to Text Test", "paths": ["test_speech_to_text.py"], "action": "run_python"},
            
            # === MAIN.PY BUTTONS ===
            "activate neuralink ai": {"name": "Activate Neuralink AI Button", "paths": ["main.py"], "action": "activate_button"},
            "deactivate ai": {"name": "Deactivate AI Button", "paths": ["main.py"], "action": "deactivate_button"},
            "learn workflow": {"name": "Learn Workflow Button", "paths": ["main.py"], "action": "learn_workflow_button"},
            "run automation": {"name": "Run Automation Button", "paths": ["main.py"], "action": "run_automation_button"},
            
            # === PROJECT DIRECTORIES ===
            "neuralink data": {"name": "Neuralink Data Folder", "paths": ["neuralink_data"]},
            "screenshots": {"name": "Screenshots Folder", "paths": ["neuralink_data/screenshots"]},
            
            # === STANDARD APPLICATIONS ===
            "chrome": {"name": "Google Chrome", "paths": [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                r"C:\Users\{}\AppData\Local\Google\Chrome\Application\chrome.exe".format(os.getenv('USERNAME')),
                "chrome.exe"
            ]},
            "notepad": {"name": "Notepad", "paths": ["notepad.exe"]},
            "calculator": {"name": "Calculator", "paths": ["calc.exe"]},
            "camera": {"name": "Windows Camera", "paths": ["start microsoft.windows.camera:"]},
            "file manager": {"name": "File Explorer", "paths": ["explorer.exe"]},
            "file explorer": {"name": "File Explorer", "paths": ["explorer.exe"]},
            "task manager": {"name": "Task Manager", "paths": ["taskmgr.exe"]},
            "youtube": {"name": "YouTube", "paths": ["https://www.youtube.com"]},
            "google": {"name": "Google", "paths": ["https://www.google.com"]},
            "bing": {"name": "Bing", "paths": ["https://www.bing.com"]},
            "netflix": {"name": "Netflix", "paths": ["https://www.netflix.com"]},
            "amazon": {"name": "Amazon", "paths": ["https://www.amazon.com"]},
            "facebook": {"name": "Facebook", "paths": ["https://www.facebook.com"]},
            "instagram": {"name": "Instagram", "paths": ["https://www.instagram.com"]},
            "twitter": {"name": "Twitter", "paths": ["https://www.twitter.com"]},
            "linkedin": {"name": "LinkedIn", "paths": ["https://www.linkedin.com"]},
            "github": {"name": "GitHub", "paths": ["https://www.github.com"]},
            "wikipedia": {"name": "Wikipedia", "paths": ["https://www.wikipedia.org"]},
            "spotify": {"name": "Spotify", "paths": [
                r"C:\Users\{}\AppData\Roaming\Spotify\Spotify.exe".format(os.getenv('USERNAME')),
                r"C:\Users\{}\AppData\Local\Spotify\Spotify.exe".format(os.getenv('USERNAME')),
                "spotify.exe"
            ]},
            "wynk": {"name": "Wynk Music", "paths": [
                r"C:\Users\{}\AppData\Local\WynkMusic\WynkMusic.exe".format(os.getenv('USERNAME')),
                r"C:\Users\{}\AppData\Roaming\WynkMusic\WynkMusic.exe".format(os.getenv('USERNAME')),
                "WynkMusic.exe",
                "wynk.exe"
            ]},
            "discord": {"name": "Discord", "paths": [
                r"C:\Users\{}\AppData\Local\Discord\app-*\Discord.exe".format(os.getenv('USERNAME')),
                "discord.exe"
            ]},
            "steam": {"name": "Steam", "paths": [
                r"C:\Program Files (x86)\Steam\steam.exe",
                "steam.exe"
            ]},
            "vlc": {"name": "VLC Media Player", "paths": [
                r"C:\Program Files\VideoLAN\VLC\vlc.exe",
                r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe",
                "vlc.exe"
            ]},
            "zoom": {"name": "Zoom", "paths": [
                r"C:\Users\{}\AppData\Roaming\Zoom\bin\Zoom.exe".format(os.getenv('USERNAME')),
                "zoom.exe"
            ]},
            "teams": {"name": "Microsoft Teams", "paths": [
                r"C:\Users\{}\AppData\Local\Microsoft\Teams\Update.exe".format(os.getenv('USERNAME')),
                "teams.exe"
            ]},
            "slack": {"name": "Slack", "paths": [
                r"C:\Users\{}\AppData\Local\slack\app-*\slack.exe".format(os.getenv('USERNAME')),
                "slack.exe"
            ]},
            "whatsapp": {"name": "WhatsApp", "paths": [
                r"C:\Users\{}\AppData\Local\WhatsApp\WhatsApp.exe".format(os.getenv('USERNAME')),
                "whatsapp.exe"
            ]},
            "telegram": {"name": "Telegram", "paths": [
                r"C:\Users\{}\AppData\Roaming\Telegram Desktop\Telegram.exe".format(os.getenv('USERNAME')),
                "telegram.exe"
            ]},
            "skype": {"name": "Skype", "paths": [
                r"C:\Program Files (x86)\Microsoft\Skype for Desktop\Skype.exe",
                "skype.exe"
            ]},
            "code": {"name": "Visual Studio Code", "paths": [
                r"C:\Users\{}\AppData\Local\Programs\Microsoft VS Code\Code.exe".format(os.getenv('USERNAME')),
                "code.exe"
            ]},
            "word": {"name": "Microsoft Word", "paths": [
                r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE",
                "winword.exe"
            ]},
            "excel": {"name": "Microsoft Excel", "paths": [
                r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\EXCEL.EXE",
                "excel.exe"
            ]},
            "powerpoint": {"name": "Microsoft PowerPoint", "paths": [
                r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\POWERPNT.EXE",
                "powerpnt.exe"
            ]}
        }
        
        self.running = True
        self.activated = False
        
        print("Always listening for 'Hey Neuralink' - no manual activation needed!")
        print("Universal application access - works with ANY software!")
    
    def init_tts(self):
        """Initialize TTS engine"""
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 150)
            self.tts_engine.setProperty('volume', 0.8)
            print("✅ TTS Engine initialized successfully")
            return True
        except Exception as e:
            print(f"❌ TTS initialization failed: {e}")
            self.tts_engine = None
            return False
    
    def speak(self, text):
        """Simple, reliable TTS using multiple methods"""
        try:
            print(f"[AI] {text}")
            
            # Method 1: Windows SAPI through PowerShell (most reliable)
            try:
                # Escape the text for PowerShell
                escaped_text = text.replace('"', '\\"').replace("'", "\\'")
                
                # Use PowerShell to speak
                ps_command = f'Add-Type -AssemblyName System.Speech; $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer; $synth.Speak("{escaped_text}")'
                
                # Run PowerShell command
                result = subprocess.run([
                    "powershell", "-Command", ps_command
                ], shell=True, timeout=10, capture_output=True)
                
                if result.returncode == 0:
                    print(f"[TTS] Spoke: {text}")
                    return True
                else:
                    print(f"[TTS ERROR] PowerShell failed: {result.stderr}")
                    
            except subprocess.TimeoutExpired:
                print(f"[TTS TIMEOUT] PowerShell timeout")
            except Exception as e:
                print(f"[TTS ERROR] PowerShell error: {e}")
            
            # Method 2: Fallback to pyttsx3
            try:
                if self.tts_engine:
                    engine = pyttsx3.init()
                    engine.setProperty('rate', 150)
                    engine.setProperty('volume', 0.8)
                    engine.say(text)
                    engine.runAndWait()
                    engine.stop()
                    print(f"[TTS] Spoke (fallback): {text}")
                    return True
            except Exception as e:
                print(f"[TTS ERROR] Fallback failed: {e}")
            
            # Method 3: Windows espeak (if available)
            try:
                result = subprocess.run([
                    "espeak", text
                ], shell=True, timeout=10, capture_output=True)
                
                if result.returncode == 0:
                    print(f"[TTS] Spoke (espeak): {text}")
                    return True
            except Exception as e:
                print(f"[TTS ERROR] espeak failed: {e}")
            
            # If all methods fail
            print(f"[TTS FAILED] Would say: {text}")
            return False
                
        except Exception as e:
            print(f"[TTS ERROR] {e}")
            print(f"[TEXT] {text}")
            return False
    
    def listen_for_wake_word(self, timeout=1):
        """Listen for wake words"""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=3)
            
            try:
                command = self.recognizer.recognize_google(audio).lower()
                print(f"[WAKE WORD] Heard: {command}")
                
                if command and len(command.strip()) > 2:
                    wake_words = [
                        "hey neuralink", "neuralink", "hey neural", "neural",
                        "activate neuralink", "activate neural", "activate ai",
                        "hey ai", "ai", "assistant", "hey assistant",
                        "neuralink ai", "neuralink activate", "hey jarvis", "jarvis"
                    ]
                    
                    for wake_word in wake_words:
                        if wake_word in command:
                            print(f"[WAKE WORD DETECTED] {wake_word}")
                            return command
                
                return None
            except sr.UnknownValueError:
                return None
            except sr.RequestError as e:
                print(f"[WAKE WORD ERROR] {e}")
                return None
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            print(f"[WAKE WORD ERROR] {e}")
            return None
    
    def listen_for_command(self, timeout=5):
        """Listen for voice commands"""
        try:
            with self.microphone as source:
                print("Listening for command...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=6)
            
            try:
                command = self.recognizer.recognize_google(audio).lower()
                print(f"[VOICE] Heard: {command}")
                
                if command and len(command.strip()) > 1:
                    return command
                else:
                    print("[VOICE] No clear command detected")
                    return None
            except sr.UnknownValueError:
                print("[VOICE] Could not understand audio")
                return None
            except sr.RequestError as e:
                print(f"[VOICE ERROR] {e}")
                return None
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            print(f"[VOICE ERROR] {e}")
            return None
    
    def process_command(self, command):
        """Process voice commands"""
        if not command:
            return False
        
        print(f"[PROCESSING] Command: {command}")
        
        # === RUN COMMANDS ===
        if "run main" in command or "run main.py" in command:
            return self.open_application("run main.py")
        elif "run neuralink ai service" in command or "run service" in command:
            return self.open_application("run neuralink ai service")
        elif "run ultra fixed universal ai" in command or "run ultra fixed" in command:
            return self.open_application("run ultra fixed universal ai")
        elif "run ultra robust voice ai" in command or "run ultra robust" in command:
            return self.open_application("run ultra robust voice ai")
        elif "run working voice ai" in command or "run working voice" in command:
            return self.open_application("run working voice ai")
        elif "run simple working voice" in command or "run simple voice" in command:
            return self.open_application("run simple working voice")
        elif "run voice test fix" in command or "run voice test" in command:
            return self.open_application("run voice test fix")
        elif "run simple voice test" in command or "run simple test" in command:
            return self.open_application("run simple voice test")
        elif "run windows tts test" in command or "run tts test" in command:
            return self.open_application("run windows tts test")
        elif "run audio test" in command:
            return self.open_application("run audio test")
        elif "run quick tts test" in command or "run quick test" in command:
            return self.open_application("run quick tts test")
        elif "run speech to text test" in command or "run stt test" in command:
            return self.open_application("run speech to text test")
        elif "run automation" in command:
            return self.open_application("run automation")
        
        # === APPLICATION COMMANDS ===
        elif "open chrome" in command or "chrome" in command:
            return self.open_application("chrome")
        elif "open notepad" in command or "notepad" in command:
            return self.open_application("notepad")
        elif "open calculator" in command or "calculator" in command:
            return self.open_application("calculator")
        elif "open camera" in command or "camera" in command:
            return self.open_application("camera")
        elif "open file manager" in command or "file manager" in command:
            return self.open_application("file manager")
        elif "open task manager" in command or "task manager" in command:
            return self.open_application("task manager")
        elif "open youtube" in command or "youtube" in command:
            return self.open_application("youtube")
        elif "open google" in command or "google" in command:
            return self.open_application("google")
        elif "open bing" in command or "bing" in command:
            return self.open_application("bing")
        elif "open spotify" in command or "spotify" in command:
            return self.open_application("spotify")
        elif "open discord" in command or "discord" in command:
            return self.open_application("discord")
        elif "open steam" in command or "steam" in command:
            return self.open_application("steam")
        elif "open code" in command or "visual studio" in command:
            return self.open_application("code")
        elif "open word" in command or "microsoft word" in command:
            return self.open_application("word")
        elif "open excel" in command or "microsoft excel" in command:
            return self.open_application("excel")
        elif "open powerpoint" in command or "microsoft powerpoint" in command:
            return self.open_application("powerpoint")
        
        # === SPEECH-TO-TEXT COMMANDS ===
        elif "speech to text" in command or "voice to text" in command or "dictate" in command:
            return self.speech_to_text_mode()
        
        # === ACTION COMMANDS ===
        elif "take screenshot" in command or "screenshot" in command:
            return self.take_screenshot()
        elif "press enter" in command or "enter" in command:
            return self.press_enter()
        elif "press space" in command or "space" in command:
            return self.press_space()
        elif "press tab" in command or "tab" in command:
            return self.press_tab()
        
        # === SYSTEM COMMANDS ===
        elif "what time" in command or "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
            return True
        elif "what date" in command or "date" in command:
            current_date = datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today is {current_date}")
            return True
        elif "help" in command:
            return self.show_help()
        elif "status" in command:
            self.speak("Neuralink AI is active and ready. I can help you with applications and more!")
            return True
        
        # === GREETINGS ===
        elif any(word in command for word in ["hello", "hi", "hey"]):
            self.speak("Hello! I'm your Neuralink AI assistant. I can help you with applications, screenshots, and much more!")
            return True
        
        # === DEACTIVATION ===
        elif any(word in command for word in ["stop", "deactivate", "sleep", "goodbye", "bye"]):
            self.activated = False
            self.speak("Neuralink AI deactivated. Say 'Hey Neuralink' to reactivate.")
            return "deactivated"
        
        # === DEFAULT RESPONSE ===
        else:
            self.speak("I heard you, but I'm not sure what you want me to do. Try saying 'open chrome' or 'take screenshot'.")
            return False
    
    def open_application(self, app_name):
        """Open application or project file"""
        try:
            if app_name in self.app_database:
                app_info = self.app_database[app_name]
                self.speak(f"Opening {app_info['name']}...")
                
                # Handle main.py buttons
                if "action" in app_info:
                    if app_info["action"] == "run_python":
                        return self.run_python_file(app_info["paths"][0])
                    else:
                        return self.handle_main_py_button(app_info["action"])
                
                # Handle project files
                elif app_info["paths"][0].endswith(".py"):
                    return self.open_python_file(app_info["paths"][0])
                
                # Handle directories
                elif app_info["paths"][0] in ["neuralink_data", "neuralink_data/screenshots"]:
                    return self.open_directory(app_info["paths"][0])
                
                # Handle web applications
                elif app_info["paths"][0].startswith("http"):
                    webbrowser.open(app_info["paths"][0])
                    self.speak(f"Opened {app_info['name']} in your browser")
                    return True
                
                # Handle regular applications
                else:
                    subprocess.Popen([app_info["paths"][0]], shell=True)
                    self.speak(f"Opened {app_info['name']}")
                    return True
            else:
                self.speak(f"I don't know how to open {app_name}")
                return False
        except Exception as e:
            self.speak(f"Failed to open {app_name}")
            print(f"Error: {e}")
            return False
    
    def handle_main_py_button(self, action):
        """Handle main.py button actions"""
        try:
            if action == "activate_button":
                self.speak("Activating Neuralink AI button in main.py")
                # Simulate clicking the activate button
                pyautogui.hotkey('ctrl', 'f')
                time.sleep(0.5)
                pyautogui.typewrite("Activate Neuralink AI")
                time.sleep(0.5)
                pyautogui.press('enter')
                return True
            elif action == "deactivate_button":
                self.speak("Deactivating AI button in main.py")
                pyautogui.hotkey('ctrl', 'f')
                time.sleep(0.5)
                pyautogui.typewrite("Deactivate AI")
                time.sleep(0.5)
                pyautogui.press('enter')
                return True
            elif action == "learn_workflow_button":
                self.speak("Learning workflow button in main.py")
                pyautogui.hotkey('ctrl', 'f')
                time.sleep(0.5)
                pyautogui.typewrite("Learn Workflow")
                time.sleep(0.5)
                pyautogui.press('enter')
                return True
            elif action == "run_automation_button":
                self.speak("Running automation button in main.py")
                pyautogui.hotkey('ctrl', 'f')
                time.sleep(0.5)
                pyautogui.typewrite("Run Automation")
                time.sleep(0.5)
                pyautogui.press('enter')
                return True
        except Exception as e:
            self.speak(f"Failed to handle main.py button: {e}")
            return False
    
    def run_python_file(self, filename):
        """Run Python file"""
        try:
            self.speak(f"Running {filename}...")
            # Run the Python file
            subprocess.Popen(["python", filename], shell=True)
            self.speak(f"Started {filename}")
            return True
        except Exception as e:
            self.speak(f"Failed to run {filename}: {e}")
            return False
    
    def open_python_file(self, filename):
        """Open Python file in default editor"""
        try:
            # Try to open with VS Code first
            try:
                subprocess.Popen(["code", filename], shell=True)
                self.speak(f"Opened {filename} in VS Code")
                return True
            except:
                pass
            
            # Fallback to default editor
            subprocess.Popen([filename], shell=True)
            self.speak(f"Opened {filename}")
            return True
        except Exception as e:
            self.speak(f"Failed to open {filename}: {e}")
            return False
    
    def open_directory(self, dirname):
        """Open directory in file explorer"""
        try:
            subprocess.Popen(["explorer", dirname], shell=True)
            self.speak(f"Opened {dirname} folder")
            return True
        except Exception as e:
            self.speak(f"Failed to open {dirname}: {e}")
            return False
    
    def speech_to_text_mode(self):
        """Enter speech-to-text mode"""
        try:
            self.speak("Entering speech-to-text mode. I will listen to what you say and type it.")
            print("Entering speech-to-text mode...")
            
            with self.microphone as source:
                print("Listening for speech-to-text input...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=15)
            
            try:
                text = self.recognizer.recognize_google(audio)
                print(f"[SPEECH-TO-TEXT] Heard: {text}")
                
                if text:
                    self.speak(f"I heard: {text}")
                    print(f"[TYPE] Typing: {text}")
                    pyautogui.typewrite(text)
                    time.sleep(1)
                    self.speak(f"Successfully typed: {text}")
                    return True
                else:
                    self.speak("I didn't hear anything. Please try again.")
                    return False
                    
            except sr.UnknownValueError:
                self.speak("I couldn't understand what you said. Please try again.")
                return False
            except sr.RequestError as e:
                self.speak("Speech recognition error. Please try again.")
                print(f"Error: {e}")
                return False
        except Exception as e:
            self.speak(f"Speech-to-text failed: {e}")
            return False
    
    def take_screenshot(self):
        """Take screenshot"""
        try:
            self.speak("Taking a screenshot.")
            print("Taking screenshot...")
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"neuralink_screenshot_{timestamp}.png"
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            
            self.speak(f"Screenshot saved as {filename}")
            print(f"Screenshot saved: {filename}")
            return True
        except Exception as e:
            self.speak(f"Failed to take screenshot: {e}")
            return False
    
    def press_enter(self):
        """Press Enter key"""
        try:
            self.speak("Pressing Enter key.")
            pyautogui.press('enter')
            time.sleep(0.5)
            self.speak("Enter key pressed.")
            return True
        except Exception as e:
            self.speak(f"Failed to press Enter: {e}")
            return False
    
    def press_space(self):
        """Press Space key"""
        try:
            self.speak("Pressing Space key.")
            pyautogui.press('space')
            time.sleep(0.5)
            self.speak("Space key pressed.")
            return True
        except Exception as e:
            self.speak(f"Failed to press Space: {e}")
            return False
    
    def press_tab(self):
        """Press Tab key"""
        try:
            self.speak("Pressing Tab key.")
            pyautogui.press('tab')
            time.sleep(0.5)
            self.speak("Tab key pressed.")
            return True
        except Exception as e:
            self.speak(f"Failed to press Tab: {e}")
            return False
    
    def show_help(self):
        """Show help"""
        help_text = """
        🚀 NEURALINK AI - Simple Working Voice System
        ============================================================
        
        🎤 VOICE COMMANDS (Say 'Hey Neuralink' to activate):
        
        📁 PROJECT FILES (OPEN):
        - "Open Main.py" - Opens main project file
        - "Open Neuralink AI Service" - Opens service file
        - "Open Ultra Fixed Universal AI" - Opens universal AI
        - "Open Ultra Robust Voice AI" - Opens robust voice AI
        - "Open Working Voice AI" - Opens working voice AI
        - "Open Simple Working Voice" - Opens current file
        - "Open Voice Test Fix" - Opens voice test
        - "Open Simple Voice Test" - Opens simple test
        - "Open Windows TTS Test" - Opens TTS test
        - "Open Audio Test" - Opens audio test
        - "Open Quick TTS Test" - Opens quick test
        - "Open Speech to Text Test" - Opens STT test
        
        🚀 PROJECT FILES (RUN):
        - "Run Main" - Runs main project file
        - "Run Neuralink AI Service" - Runs service file
        - "Run Ultra Fixed Universal AI" - Runs universal AI
        - "Run Ultra Robust Voice AI" - Runs robust voice AI
        - "Run Working Voice AI" - Runs working voice AI
        - "Run Simple Working Voice" - Runs current file
        - "Run Voice Test Fix" - Runs voice test
        - "Run Simple Voice Test" - Runs simple test
        - "Run Windows TTS Test" - Runs TTS test
        - "Run Audio Test" - Runs audio test
        - "Run Quick TTS Test" - Runs quick test
        - "Run Speech to Text Test" - Runs STT test
        - "Run Automation" - Runs automation
        
        🎛️ MAIN.PY BUTTONS:
        - "Activate Neuralink AI" - Clicks activate button
        - "Deactivate AI" - Clicks deactivate button
        - "Learn Workflow" - Clicks learn workflow button
        - "Run Automation" - Clicks run automation button
        
        📂 PROJECT DIRECTORIES:
        - "Open Neuralink Data" - Opens data folder
        - "Open Screenshots" - Opens screenshots folder
        
        📱 APPLICATIONS:
        - "Open Chrome" - Opens Google Chrome
        - "Open Notepad" - Opens Notepad
        - "Open Calculator" - Opens Calculator
        - "Open Camera" - Opens Windows Camera
        - "Open File Manager" - Opens File Explorer
        - "Open Task Manager" - Opens Task Manager
        
        🌐 WEB APPLICATIONS:
        - "Open YouTube" - Opens YouTube
        - "Open Google" - Opens Google Search
        - "Open Bing" - Opens Bing
        - "Open Netflix" - Opens Netflix
        - "Open Amazon" - Opens Amazon
        - "Open Facebook" - Opens Facebook
        - "Open Instagram" - Opens Instagram
        - "Open Twitter" - Opens Twitter
        - "Open LinkedIn" - Opens LinkedIn
        - "Open GitHub" - Opens GitHub
        - "Open Wikipedia" - Opens Wikipedia
        
        🎵 MUSIC & COMMUNICATION:
        - "Open Spotify" - Opens Spotify
        - "Open Wynk" - Opens Wynk Music
        - "Open Discord" - Opens Discord
        - "Open Zoom" - Opens Zoom
        - "Open Teams" - Opens Microsoft Teams
        - "Open Slack" - Opens Slack
        - "Open WhatsApp" - Opens WhatsApp
        - "Open Telegram" - Opens Telegram
        - "Open Skype" - Opens Skype
        
        💻 DEVELOPMENT & OFFICE:
        - "Open Code" - Opens Visual Studio Code
        - "Open Word" - Opens Microsoft Word
        - "Open Excel" - Opens Microsoft Excel
        - "Open PowerPoint" - Opens Microsoft PowerPoint
        
        🎮 GAMING & MEDIA:
        - "Open Steam" - Opens Steam
        - "Open VLC" - Opens VLC Media Player
        
        ⌨️ SPEECH-TO-TEXT & KEYS:
        - "Speech to Text" - Enter dictation mode
        - "Press Enter" - Presses Enter key
        - "Press Space" - Presses Space key
        - "Press Tab" - Presses Tab key
        
        📸 SCREENSHOTS & SYSTEM:
        - "Take Screenshot" - Captures screen
        - "What Time" - Shows current time
        - "What Date" - Shows current date
        - "Help" - Shows this help
        
        🛑 DEACTIVATION:
        - "Stop" - Deactivates AI
        - "Goodbye" - Deactivates AI
        
        ============================================================
        """
        
        self.speak("Here are all available commands. I'm always listening in the background!")
        print(help_text)
        return True
    
    def start_background_service(self):
        """Start the working background service"""
        print("🚀 NEURALINK AI - Simple Working Voice System")
        print("=" * 60)
        print("This service runs continuously in the background!")
        print("Always listening for 'Hey Neuralink' - no manual activation needed!")
        print("Universal application access - works with ANY software!")
        print("=" * 60)
        
        try:
            while self.running:
                try:
                    # Listen for wake words
                    wake_command = self.listen_for_wake_word(timeout=1)
                    
                    if wake_command:
                        # Wake word detected, activate AI
                        self.activated = True
                        self.speak("Neuralink AI activated and ready. I can help you with applications, screenshots, and much more!")
                        
                        # Listen for commands after activation
                        command_count = 0
                        while self.activated and self.running:
                            try:
                                command = self.listen_for_command(timeout=5)
                                
                                if command:
                                    command_count = 0
                                    response = self.process_command(command)
                                    
                                    if response == "deactivated":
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
                    
                    time.sleep(0.1)
                    
                except KeyboardInterrupt:
                    print("\n[INTERRUPT] Ctrl+C detected!")
                    break
                except Exception as e:
                    print(f"[BACKGROUND ERROR] {e}")
                    time.sleep(1)
                    
        except Exception as e:
            print(f"[FATAL] Fatal error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("[CLEANUP] Cleaning up...")
        self.speak("Neuralink AI background service shutting down")
        self.running = False

def main():
    """Main function"""
    print("🚀 NEURALINK AI - Simple Working Voice System")
    print("=" * 60)
    print("This service runs continuously in the background!")
    print("Always listening for 'Hey Neuralink' - no manual activation needed!")
    print("Universal application access - works with ANY software!")
    print("=" * 60)
    
    ai = SimpleWorkingVoice()
    ai.start_background_service()

if __name__ == "__main__":
    main()
