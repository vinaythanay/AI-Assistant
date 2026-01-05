#!/usr/bin/env python3
"""
🧠 INTEGRATED NEURALINK AUTOMATION SYSTEM
=========================================
Combines real learning automation with the main Neuralink AI system.
This is the complete automation solution you need!
"""

import time
import pyautogui as pg
import json
import threading
from datetime import datetime
from pathlib import Path
import sqlite3
from typing import List, Dict, Any
from pynput import mouse, keyboard

class IntegratedAutomationSystem:
    """🧠 Complete Integrated Automation System"""
    
    def __init__(self):
        self.learning = False
        self.learned_actions = []
        self.mouse_listener = None
        self.keyboard_listener = None
        self.is_automating = False
        self.automation_thread = None
        
        # Create data directory
        self.data_dir = Path("neuralink_data")
        self.data_dir.mkdir(exist_ok=True)
        
        # Initialize database
        self.init_database()
        
        try:
            print("🧠 Integrated Automation System initialized")
        except UnicodeEncodeError:
            print("Integrated Automation System initialized")
    
    def init_database(self):
        """Initialize database for automation workflows"""
        try:
            conn = sqlite3.connect(self.data_dir / "neuralink.db")
            cursor = conn.cursor()
            
            # Create automation workflows table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS automation_workflows (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    description TEXT,
                    actions TEXT,
                    pattern_type TEXT,
                    success_rate REAL,
                    execution_count INTEGER,
                    created_at TEXT,
                    last_executed TEXT
                )
            """)
            
            conn.commit()
            conn.close()
            try:
                print("💾 Database initialized")
            except UnicodeEncodeError:
                print("Database initialized")
            
        except Exception as e:
            try:
                print(f"❌ Database error: {e}")
            except UnicodeEncodeError:
                print(f"Database error: {e}")
    
    def start_learning(self):
        """Start learning from user actions"""
        print("🧠 STARTING REAL LEARNING MODE")
        print("=" * 50)
        print("👀 I'm now watching everything you do!")
        print("🎯 Do your normal actions - I'll learn from them!")
        print("⏹️  Press Ctrl+C to stop learning")
        print()
        
        self.learning = True
        self.learned_actions = []
        
        # Start listening to mouse and keyboard
        self.mouse_listener = mouse.Listener(
            on_click=self._on_mouse_click,
            on_scroll=self._on_mouse_scroll
        )
        
        self.keyboard_listener = keyboard.Listener(
            on_press=self._on_key_press,
            on_release=self._on_key_release
        )
        
        self.mouse_listener.start()
        self.keyboard_listener.start()
        
        try:
            while self.learning:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.stop_learning()
    
    def stop_learning(self):
        """Stop learning and process learned actions"""
        print("\n🛑 STOPPING LEARNING MODE")
        print("=" * 50)
        
        self.learning = False
        
        if self.mouse_listener:
            self.mouse_listener.stop()
        if self.keyboard_listener:
            self.keyboard_listener.stop()
        
        print(f"📊 Learned {len(self.learned_actions)} actions!")
        print()
        
        if self.learned_actions:
            print("🎯 Here's what I learned from you:")
            for i, action in enumerate(self.learned_actions, 1):
                print(f"   {i}. {action}")
            print()
            
            # Save learned actions
            self.save_learned_actions()
            
            # Create workflow from learned actions
            workflow = self.create_workflow_from_learned_actions()
            
            # Ask if user wants to repeat
            repeat = input("🔄 Do you want me to repeat these actions? (y/n): ").strip().lower()
            if repeat == 'y':
                self.execute_learned_workflow(workflow)
        else:
            print("❌ No actions learned. Try doing some actions while learning!")
    
    def _on_mouse_click(self, x, y, button, pressed):
        """Record mouse clicks"""
        if self.learning and pressed:
            action = f"Click {button.name} at ({x}, {y})"
            self.learned_actions.append(action)
            # Reduced logging - only log every 10 actions to reduce console spam
            if len(self.learned_actions) % 10 == 0:
                try:
                    print(f"👀 Learned {len(self.learned_actions)} actions...", flush=True)
                except UnicodeEncodeError:
                    print(f"Learned {len(self.learned_actions)} actions...", flush=True)
            self._update_status_file()
    
    def _on_mouse_scroll(self, x, y, dx, dy):
        """Record mouse scrolls"""
        if self.learning:
            direction = "up" if dy > 0 else "down"
            action = f"Scroll {direction} at ({x}, {y})"
            self.learned_actions.append(action)
            # Reduced logging - only log every 10 actions
            if len(self.learned_actions) % 10 == 0:
                try:
                    print(f"👀 Learned {len(self.learned_actions)} actions...", flush=True)
                except UnicodeEncodeError:
                    print(f"Learned {len(self.learned_actions)} actions...", flush=True)
            self._update_status_file()
    
    def _on_key_press(self, key):
        """Record key presses"""
        if self.learning:
            try:
                if hasattr(key, 'char') and key.char:
                    action = f"Type '{key.char}'"
                else:
                    action = f"Press {key.name}"
                self.learned_actions.append(action)
                # Reduced logging - only log every 10 actions
                if len(self.learned_actions) % 10 == 0:
                    try:
                        print(f"👀 Learned {len(self.learned_actions)} actions...", flush=True)
                    except UnicodeEncodeError:
                        print(f"Learned {len(self.learned_actions)} actions...", flush=True)
                self._update_status_file()
            except:
                pass
    
    def _on_key_release(self, key):
        """Record key releases"""
        pass
    
    def _update_status_file(self):
        """Update status file with current learning state (for GUI monitoring)"""
        try:
            status_file = self.data_dir / "gui_learning_status.json"
            if status_file.parent.exists():
                import json
                status_data = {
                    "learning": self.learning,
                    "event_count": len(self.learned_actions),
                    "status": "learning",
                    "last_action": self.learned_actions[-1] if self.learned_actions else None
                }
                # Write atomically to avoid file corruption
                import os
                temp_file = status_file.with_suffix('.tmp')
                temp_file.write_text(json.dumps(status_data))
                # Use os.replace for atomic operation (Python 3.3+)
                os.replace(str(temp_file), str(status_file))
                # Reduced logging - only log every 25 actions to minimize console spam
                if len(self.learned_actions) % 25 == 0 and len(self.learned_actions) > 0:
                    try:
                        print(f"📊 Events: {len(self.learned_actions)}", flush=True)
                    except UnicodeEncodeError:
                        print(f"Events: {len(self.learned_actions)}", flush=True)
        except Exception as e:
            try:
                print(f"⚠️ Error updating status file: {e}", flush=True)
            except UnicodeEncodeError:
                print(f"Error updating status file: {e}", flush=True)
    
    def save_learned_actions(self, save_json_backup: bool = True):
        """
        Save learned actions directly to element-based YAML format
        
        Args:
            save_json_backup: If True, also save JSON format for backward compatibility
        """
        try:
            from save_workflow_direct_to_yaml import save_workflow_dual_format, save_workflow_to_yaml
            
            # Save directly to YAML (primary format)
            if save_json_backup:
                # Save both YAML (primary) and JSON (backup)
                files = save_workflow_dual_format(
                    self.learned_actions,
                    data_dir=self.data_dir
                )
                print(f"✅ Workflow saved:")
                print(f"   📋 Primary (YAML): {files['yaml'].name}")
                print(f"   📄 Backup (JSON): {files['json'].name}")
                print(f"   💡 YAML format uses element-based actions (more stable)")
                print(f"   💡 JSON format kept for backward compatibility")
            else:
                # Save only YAML
                yaml_file = save_workflow_to_yaml(
                    self.learned_actions,
                    data_dir=self.data_dir,
                    save_json_backup=False
                )
                print(f"✅ Workflow saved to YAML: {yaml_file.name}")
                print(f"   💡 Using element-based format (stable across screen sizes)")
                
        except ImportError:
            # Fallback to JSON if YAML save fails
            print("⚠️ YAML save not available, falling back to JSON format")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"learned_actions_{timestamp}.json"
            filepath = self.data_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(self.learned_actions, f, indent=2)
            
            print(f"💾 Learned actions saved to: {filename}")
            print(f"   ⚠️ JSON format uses coordinates (less stable)")
            print(f"   💡 Run converter to create YAML version")
        except Exception as e:
            print(f"❌ Error saving workflow: {e}")
            # Fallback to JSON
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"learned_actions_{timestamp}.json"
            filepath = self.data_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(self.learned_actions, f, indent=2)
            
            print(f"💾 Fallback: Saved to JSON: {filename}")
    
    def create_workflow_from_learned_actions(self) -> Dict[str, Any]:
        """Create workflow from learned actions"""
        workflow_name = f"Learned Workflow {datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Convert learned actions to executable format
        actions = []
        for action_str in self.learned_actions:
            action = self._parse_learned_action(action_str)
            if action:
                actions.append(action)
        
        workflow = {
            "id": None,
            "name": workflow_name,
            "description": f"Workflow learned from {len(self.learned_actions)} actions",
            "actions": actions,
            "pattern_type": "learned",
            "success_rate": 0.0,
            "execution_count": 0,
            "created_at": datetime.now().isoformat(),
            "last_executed": None
        }
        
        # Save to database
        self.save_workflow_to_database(workflow)
        
        return workflow
    
    def _parse_learned_action(self, action_str: str) -> Dict[str, Any]:
        """Parse learned action string into executable format"""
        try:
            if action_str.startswith("Click"):
                parts = action_str.split()
                button = parts[1]
                coords = action_str.split("(")[1].split(")")[0]
                x, y = map(int, coords.split(", "))
                
                return {
                    "type": "click",
                    "x": x,
                    "y": y,
                    "button": button
                }
                
            elif action_str.startswith("Type"):
                char = action_str.split("'")[1]
                return {
                    "type": "type",
                    "text": char
                }
                
            elif action_str.startswith("Press"):
                key_name = action_str.split("Press ")[1]
                return {
                    "type": "key",
                    "key": key_name
                }
                
            elif action_str.startswith("Scroll"):
                parts = action_str.split()
                direction = parts[1]
                coords = action_str.split("(")[1].split(")")[0]
                x, y = map(int, coords.split(", "))
                
                return {
                    "type": "scroll",
                    "x": x,
                    "y": y,
                    "direction": direction
                }
                
        except Exception as e:
            print(f"❌ Error parsing action '{action_str}': {e}")
            return None
        
        return None
    
    def save_workflow_to_database(self, workflow: Dict[str, Any]) -> bool:
        """Save workflow to database"""
        try:
            conn = sqlite3.connect(self.data_dir / "neuralink.db")
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO automation_workflows 
                (name, description, actions, pattern_type, success_rate, 
                 execution_count, created_at, last_executed)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                workflow["name"],
                workflow["description"],
                json.dumps(workflow["actions"]),
                workflow["pattern_type"],
                workflow["success_rate"],
                workflow["execution_count"],
                workflow["created_at"],
                workflow["last_executed"]
            ))
            
            conn.commit()
            conn.close()
            print(f"💾 Workflow saved to database: {workflow['name']}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to save workflow: {e}")
            return False
    
    def execute_learned_workflow(self, workflow: Dict[str, Any]):
        """Execute learned workflow"""
        print("\n🔄 EXECUTING LEARNED WORKFLOW")
        print("=" * 50)
        print("👀 I'm now repeating exactly what you did!")
        print("⏳ Starting in 3 seconds...")
        
        for i in range(3, 0, -1):
            print(f"⏰ {i}...")
            time.sleep(1)
        
        print("🚀 Repeating actions...")
        
        # Start execution in separate thread
        self.is_automating = True
        self.automation_thread = threading.Thread(
            target=self._execute_workflow_thread,
            args=(workflow,),
            daemon=True
        )
        self.automation_thread.start()
    
    def _execute_workflow_thread(self, workflow: Dict[str, Any]):
        """Execute workflow in separate thread"""
        start_time = time.time()
        total_actions = len(workflow["actions"])
        successful_actions = 0
        
        try:
            for i, action in enumerate(workflow["actions"]):
                if not self.is_automating:
                    break
                
                print(f"📊 Action {i+1}/{total_actions}: {action['type']}")
                
                if self._execute_action(action):
                    successful_actions += 1
                else:
                    print(f"❌ Action failed: {action}")
                
                time.sleep(1)  # Wait between actions
            
            duration = time.time() - start_time
            success_rate = (successful_actions / total_actions) * 100 if total_actions > 0 else 0
            
            print(f"\n✅ Workflow completed!")
            print(f"📊 Success: {successful_actions}/{total_actions} actions ({success_rate:.1f}%)")
            print(f"⏱️ Duration: {duration:.2f} seconds")
            
            # Update workflow statistics
            self._update_workflow_stats(workflow, success_rate, duration)
            
        except Exception as e:
            print(f"❌ Workflow execution error: {e}")
        
        finally:
            self.is_automating = False
    
    def _execute_action(self, action: Dict[str, Any]) -> bool:
        """Execute a single action"""
        try:
            if action["type"] == "click":
                x = action["x"]
                y = action["y"]
                button = action.get("button", "left")
                
                if button == "left":
                    pg.click(x, y)
                elif button == "right":
                    pg.rightClick(x, y)
                elif button == "middle":
                    pg.middleClick(x, y)
                
            elif action["type"] == "type":
                text = action["text"]
                pg.write(text)
                
            elif action["type"] == "key":
                key = action["key"]
                pg.press(key)
                
            elif action["type"] == "scroll":
                x = action["x"]
                y = action["y"]
                direction = action["direction"]
                
                pg.moveTo(x, y)
                if direction == "up":
                    pg.scroll(3)
                else:
                    pg.scroll(-3)
            
            return True
            
        except Exception as e:
            print(f"❌ Action execution error: {e}")
            return False
    
    def _update_workflow_stats(self, workflow: Dict[str, Any], success_rate: float, duration: float):
        """Update workflow statistics"""
        try:
            conn = sqlite3.connect(self.data_dir / "neuralink.db")
            cursor = conn.cursor()
            
            new_execution_count = workflow.get("execution_count", 0) + 1
            new_success_rate = (workflow.get("success_rate", 0) + success_rate) / 2
            
            cursor.execute("""
                UPDATE automation_workflows 
                SET execution_count = ?, success_rate = ?, last_executed = ?
                WHERE name = ?
            """, (
                new_execution_count,
                new_success_rate,
                datetime.now().isoformat(),
                workflow["name"]
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"❌ Error updating stats: {e}")
    
    def load_workflows_from_database(self) -> List[Dict[str, Any]]:
        """Load workflows from database"""
        try:
            conn = sqlite3.connect(self.data_dir / "neuralink.db")
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT id, name, description, actions, pattern_type, success_rate, 
                       execution_count, created_at, last_executed
                FROM automation_workflows 
                ORDER BY created_at DESC
            """)
            
            workflows = []
            for row in cursor.fetchall():
                workflow = {
                    "id": row[0],
                    "name": row[1],
                    "description": row[2],
                    "actions": json.loads(row[3]) if row[3] else [],
                    "pattern_type": row[4],
                    "success_rate": row[5],
                    "execution_count": row[6],
                    "created_at": row[7],
                    "last_executed": row[8]
                }
                workflows.append(workflow)
            
            conn.close()
            return workflows
            
        except Exception as e:
            print(f"❌ Error loading workflows: {e}")
            return []
    
    def execute_saved_workflow(self, workflow_id: int):
        """Execute saved workflow by ID"""
        workflows = self.load_workflows_from_database()
        workflow = next((w for w in workflows if w["id"] == workflow_id), None)
        
        if not workflow:
            print(f"❌ Workflow with ID {workflow_id} not found")
            return False
        
        print(f"🚀 Executing workflow: {workflow['name']}")
        print(f"📊 Actions: {len(workflow['actions'])}")
        
        # Start execution
        self.is_automating = True
        self.automation_thread = threading.Thread(
            target=self._execute_workflow_thread,
            args=(workflow,),
            daemon=True
        )
        self.automation_thread.start()
        
        return True
    
    def stop_automation(self):
        """Stop current automation"""
        if self.is_automating:
            print("🛑 Stopping automation...")
            self.is_automating = False
            time.sleep(1)
            print("✅ Automation stopped")
        else:
            print("⚠️ No automation running")
    
    def get_status(self) -> Dict[str, Any]:
        """Get system status"""
        workflows = self.load_workflows_from_database()
        return {
            "learning": self.learning,
            "automating": self.is_automating,
            "learned_actions": len(self.learned_actions),
            "saved_workflows": len(workflows),
            "current_workflow": None  # Could be enhanced to track current workflow
        }

def main():
    """Main integrated automation interface"""
    print("🧠 NEURALINK AI INTEGRATED AUTOMATION SYSTEM")
    print("=" * 60)
    print("🎯 This learns from YOUR actual actions!")
    print("👀 No pre-built scripts - just learn and repeat!")
    print()
    
    automation = IntegratedAutomationSystem()
    
    while True:
        print("🧠 INTEGRATED AUTOMATION MENU:")
        print("1. 🎯 Start learning from your actions")
        print("2. 🔄 Execute previously learned workflow")
        print("3. 📋 List saved workflows")
        print("4. 🛑 Stop current automation")
        print("5. 📊 Show system status")
        print("6. ❌ Exit")
        
        choice = input("\nSelect option (1-6): ").strip()
        
        if choice == "1":
            automation.start_learning()
            
        elif choice == "2":
            workflows = automation.load_workflows_from_database()
            if not workflows:
                print("❌ No workflows available. Use option 1 to learn first!")
                continue
            
            print("\nAvailable workflows:")
            for i, workflow in enumerate(workflows, 1):
                print(f"{i}. {workflow['name']} ({len(workflow['actions'])} actions)")
            
            try:
                workflow_choice = int(input("Select workflow number: ")) - 1
                if 0 <= workflow_choice < len(workflows):
                    workflow = workflows[workflow_choice]
                    automation.execute_saved_workflow(workflow["id"])
                else:
                    print("❌ Invalid workflow number")
            except ValueError:
                print("❌ Please enter a valid number")
                
        elif choice == "3":
            workflows = automation.load_workflows_from_database()
            if workflows:
                print(f"\n📋 SAVED WORKFLOWS ({len(workflows)}):")
                print("=" * 50)
                for i, workflow in enumerate(workflows, 1):
                    print(f"{i}. {workflow['name']}")
                    print(f"   📊 Actions: {len(workflow['actions'])}")
                    print(f"   🎯 Success Rate: {workflow['success_rate']*100:.1f}%")
                    print(f"   🔄 Executions: {workflow['execution_count']}")
                    print(f"   📅 Created: {workflow['created_at']}")
                    print()
            else:
                print("❌ No workflows saved yet. Use option 1 to learn first!")
                
        elif choice == "4":
            automation.stop_automation()
            
        elif choice == "5":
            status = automation.get_status()
            print(f"\n📊 SYSTEM STATUS:")
            print(f"Learning: {'Yes' if status['learning'] else 'No'}")
            print(f"Automating: {'Yes' if status['automating'] else 'No'}")
            print(f"Learned Actions: {status['learned_actions']}")
            print(f"Saved Workflows: {status['saved_workflows']}")
            
        elif choice == "6":
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid option")

def gui_mode():
    """GUI mode - start learning immediately and wait for stop signal"""
    import sys
    import signal
    import io
    
    # Fix Windows encoding issues - force UTF-8 for stdout
    if sys.platform == 'win32':
        try:
            # Try to set UTF-8 encoding
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace', line_buffering=True)
            sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace', line_buffering=True)
        except:
            # Fallback: use ASCII-safe output
            pass
    
    # Force unbuffered output
    sys.stdout.reconfigure(line_buffering=True) if hasattr(sys.stdout, 'reconfigure') else None
    
    automation = IntegratedAutomationSystem()
    
    # Control file to signal stop
    control_file = Path("neuralink_data") / "gui_learning_control.txt"
    control_file.parent.mkdir(exist_ok=True)
    
    # Status file to communicate events to GUI
    status_file = Path("neuralink_data") / "gui_learning_status.json"
    
    def signal_handler(sig, frame):
        """Handle stop signal"""
        print("\n🛑 Stop signal received, stopping learning...", flush=True)
        automation.stop_learning()
        if control_file.exists():
            control_file.unlink()
        sys.exit(0)
    
    # Register signal handlers
    try:
        signal.signal(signal.SIGTERM, signal_handler)
        signal.signal(signal.SIGINT, signal_handler)
    except:
        pass  # Windows might not support all signals
    
    try:
        print("🧠 GUI Mode - Starting learning...", flush=True)
        print("👀 I'm now watching everything you do!", flush=True)
        print("🛑 Stop signal will be sent via control file or process termination", flush=True)
    except UnicodeEncodeError:
        print("GUI Mode - Starting learning...", flush=True)
        print("I'm now watching everything you do!", flush=True)
        print("Stop signal will be sent via control file or process termination", flush=True)
    print("", flush=True)
    
    # Start learning
    automation.learning = True
    automation.learned_actions = []
    
    # Update status file
    try:
        import json
        status_data = {
            "learning": True,
            "event_count": 0,
            "status": "starting"
        }
        status_file.write_text(json.dumps(status_data))
    except:
        pass
    
    # Start listeners
    from pynput import mouse, keyboard
    
    automation.mouse_listener = mouse.Listener(
        on_click=automation._on_mouse_click,
        on_scroll=automation._on_mouse_scroll
    )
    
    automation.keyboard_listener = keyboard.Listener(
        on_press=automation._on_key_press,
        on_release=automation._on_key_release
    )
    
    automation.mouse_listener.start()
    automation.keyboard_listener.start()
    
    # Force flush to ensure output is sent immediately
    sys.stdout.flush()
    
    try:
        print("✅ Listeners started - all actions will be tracked!", flush=True)
        sys.stdout.flush()
        print(f"📊 Learned actions: {len(automation.learned_actions)}", flush=True)
    except UnicodeEncodeError:
        print("Listeners started - all actions will be tracked!", flush=True)
        sys.stdout.flush()
        print(f"Learned actions: {len(automation.learned_actions)}", flush=True)
    sys.stdout.flush()
    
    # Update status
    try:
        status_data = {
            "learning": True,
            "event_count": len(automation.learned_actions),
            "status": "listeners_started"
        }
        status_file.write_text(json.dumps(status_data))
    except:
        pass
    
    # Monitor for stop signal
    try:
        while automation.learning:
            # Check if stop signal file exists
            if control_file.exists():
                try:
                    print("\n🛑 Stop signal received from GUI, stopping learning...", flush=True)
                except UnicodeEncodeError:
                    print("\nStop signal received from GUI, stopping learning...", flush=True)
                automation.learning = False
                break
            
            # Update status file with current event count
            try:
                status_data = {
                    "learning": True,
                    "event_count": len(automation.learned_actions),
                    "status": "learning",
                    "last_action": automation.learned_actions[-1] if automation.learned_actions else None
                }
                status_file.write_text(json.dumps(status_data))
            except:
                pass
            
            time.sleep(0.5)
            
            # Print status every 10 actions (instead of every 10 seconds for more frequent updates)
            if len(automation.learned_actions) > 0 and len(automation.learned_actions) % 10 == 0:
                try:
                    print(f"📊 Learned {len(automation.learned_actions)} actions so far...", flush=True)
                except UnicodeEncodeError:
                    print(f"Learned {len(automation.learned_actions)} actions so far...", flush=True)
    
    except KeyboardInterrupt:
        automation.learning = False
    finally:
        # Stop listeners
        if automation.mouse_listener:
            automation.mouse_listener.stop()
        if automation.keyboard_listener:
            automation.keyboard_listener.stop()
        
        # Save learned actions if any
        if automation.learned_actions:
            try:
                print(f"\n📊 Learned {len(automation.learned_actions)} actions!", flush=True)
                print("🎯 Saving workflow...", flush=True)
            except UnicodeEncodeError:
                print(f"\nLearned {len(automation.learned_actions)} actions!", flush=True)
                print("Saving workflow...", flush=True)
            
            # Save learned actions
            automation.save_learned_actions()
            
            # Create workflow from learned actions
            workflow = automation.create_workflow_from_learned_actions()
            try:
                print(f"✅ Workflow saved: {workflow.get('name', 'Unknown')}", flush=True)
            except UnicodeEncodeError:
                print(f"Workflow saved: {workflow.get('name', 'Unknown')}", flush=True)
            
            # Update status
            try:
                import tempfile
                status_data = {
                    "learning": False,
                    "event_count": len(automation.learned_actions),
                    "status": "saved",
                    "workflow_name": workflow.get('name', 'Unknown')
                }
                # Write atomically
                import os
                temp_file = status_file.with_suffix('.tmp')
                temp_file.write_text(json.dumps(status_data))
                # Use os.replace for atomic operation (Python 3.3+)
                os.replace(str(temp_file), str(status_file))
                print(f"✅ Status file updated: workflow saved", flush=True)
            except Exception as e:
                try:
                    print(f"⚠️ Error updating status file after save: {e}", flush=True)
                except UnicodeEncodeError:
                    print(f"Error updating status file after save: {e}", flush=True)
        else:
            try:
                print("\n❌ No actions learned.", flush=True)
            except UnicodeEncodeError:
                print("\nNo actions learned.", flush=True)
            try:
                status_data = {
                    "learning": False,
                    "event_count": 0,
                    "status": "no_actions"
                }
                status_file.write_text(json.dumps(status_data))
            except:
                pass
        
        # Clean up control file
        if control_file.exists():
            control_file.unlink()
        
        sys.stdout.flush()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--gui-mode":
        gui_mode()
    else:
        main()
