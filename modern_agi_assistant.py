#!/usr/bin/env python3
"""
🚀 The AGI Assistant - Desktop AI Dashcam
Modern and Advanced UI with Full Automation Capabilities
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import json
import time
from datetime import datetime
from pathlib import Path
import pyautogui as pg
from typing import List, Dict, Any, Optional, Callable
import sqlite3
import os
import yaml
from PIL import Image, ImageDraw, ImageTk
import math

class RoundedButton(tk.Canvas):
    """Modern sleek rounded button with gradient background and shadow"""
    
    def __init__(self, parent, text="", command=None, width=120, height=40, 
                 gradient_colors=None, text_color="#ffffff", 
                 hover_gradient=None, corner_radius=12, font=("Segoe UI", 10, "bold"),
                 shadow=True, border_width=0):
        self.width = width
        self.height = height
        self.command = command
        self.corner_radius = corner_radius
        self.font = font
        self.text_color = text_color
        self.shadow = shadow
        self.border_width = border_width
        self.is_hovered = False
        self.is_pressed = False
        
        # Default gradients
        if gradient_colors is None:
            gradient_colors = ["#6366f1", "#8b5cf6"]  # Modern purple-blue gradient
        if hover_gradient is None:
            hover_gradient = ["#7c3aed", "#a78bfa"]  # Lighter on hover
        
        self.gradient_colors = gradient_colors
        self.hover_gradient = hover_gradient
        self.current_gradient = gradient_colors
        
        # Calculate canvas size with shadow
        canvas_width = width + (8 if shadow else 0)
        canvas_height = height + (8 if shadow else 0)
        
        super().__init__(parent, width=canvas_width, height=canvas_height, 
                        highlightthickness=0, borderwidth=0, bg=parent.cget("bg"))
        
        self.text = text
        self.draw_button()
        self.bind("<Button-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Motion>", self._on_motion)
        
    def draw_button(self):
        """Draw the sleek rounded button with gradient and shadow"""
        self.delete("all")
        
        # Offset for shadow
        shadow_offset = 4 if self.shadow else 0
        btn_x = shadow_offset
        btn_y = shadow_offset
        
        # Create larger image for shadow
        img_width = self.width + shadow_offset
        img_height = self.height + shadow_offset
        img = Image.new("RGBA", (img_width, img_height), color=(0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw shadow (subtle, not too dark)
        if self.shadow and not self.is_pressed:
            shadow_img = Image.new("RGBA", (self.width, self.height), color=(0, 0, 0, 0))
            shadow_draw = ImageDraw.Draw(shadow_img)
            shadow_mask = Image.new("L", (self.width, self.height), 0)
            shadow_mask_draw = ImageDraw.Draw(shadow_mask)
            shadow_mask_draw.rounded_rectangle(
                [(0, 0), (self.width, self.height)], 
                radius=self.corner_radius, fill=60  # Semi-transparent shadow
            )
            shadow_img.putalpha(shadow_mask)
            # Blur effect approximation
            img.paste(shadow_img, (shadow_offset, shadow_offset), shadow_img)
        
        # Draw button with gradient
        button_img = Image.new("RGB", (self.width, self.height), color="#000000")
        button_draw = ImageDraw.Draw(button_img)
        
        # Enhanced gradient with more steps for smoother transition
        steps = self.height * 2
        for i in range(steps):
            ratio = i / steps
            r1, g1, b1 = tuple(int(self.current_gradient[0][j:j+2], 16) for j in (1, 3, 5))
            r2, g2, b2 = tuple(int(self.current_gradient[1][j:j+2], 16) for j in (1, 3, 5))
            
            # Add subtle brightness adjustment on hover
            brightness = 1.05 if self.is_hovered and not self.is_pressed else 1.0
            if self.is_pressed:
                brightness = 0.95  # Darker when pressed
            
            r = int((r1 + (r2 - r1) * ratio) * brightness)
            g = int((g1 + (g2 - g1) * ratio) * brightness)
            b = int((b1 + (b2 - b1) * ratio) * brightness)
            
            r = min(255, max(0, r))
            g = min(255, max(0, g))
            b = min(255, max(0, b))
            
            color = (r, g, b)
            y_pos = int(i * self.height / steps)
            if y_pos < self.height:
                button_draw.rectangle([(0, y_pos), (self.width, y_pos + 1)], fill=color)
        
        # Round corners
        mask = Image.new("L", (self.width, self.height), 0)
        mask_draw = ImageDraw.Draw(mask)
        mask_draw.rounded_rectangle(
            [(0, 0), (self.width, self.height)], 
            radius=self.corner_radius, fill=255
        )
        
        # Add subtle border
        if self.border_width > 0:
            border_mask = Image.new("L", (self.width, self.height), 0)
            border_mask_draw = ImageDraw.Draw(border_mask)
            border_mask_draw.rounded_rectangle(
                [(self.border_width, self.border_width), 
                 (self.width - self.border_width, self.height - self.border_width)], 
                radius=self.corner_radius - self.border_width, fill=255
            )
            # Create border effect
            border_overlay = Image.new("RGBA", (self.width, self.height), (255, 255, 255, 30))
            border_overlay.putalpha(border_mask)
            button_img = Image.alpha_composite(
                button_img.convert("RGBA"), 
                border_overlay
            )
        
        button_rgba = button_img.convert("RGBA")
        button_rgba.putalpha(mask)
        
        # Paste button on image
        img.paste(button_rgba, (btn_x, btn_y), button_rgba)
        
        # Convert to PhotoImage
        self.photo = ImageTk.PhotoImage(img)
        self.create_image(img_width//2, img_height//2, image=self.photo)
        
        # Add text with subtle shadow for depth
        text_x = img_width//2
        text_y = img_height//2 + (shadow_offset if not self.shadow else 0)
        
        # Main text (no shadow needed - gradients provide enough contrast)
        self.create_text(text_x, text_y, text=self.text, 
                        fill=self.text_color, font=self.font, anchor="center")
    
    def _on_press(self, event):
        self.is_pressed = True
        self.draw_button()
    
    def _on_release(self, event):
        self.is_pressed = False
        self.draw_button()
        # Check if still hovering and trigger command
        if self.is_hovered and self.command:
            self.command()
    
    def _on_enter(self, event):
        self.is_hovered = True
        self.current_gradient = self.hover_gradient
        self.draw_button()
        self.config(cursor="hand2")
    
    def _on_leave(self, event):
        self.is_hovered = False
        self.is_pressed = False
        self.current_gradient = self.gradient_colors
        self.draw_button()
        self.config(cursor="")
    
    def _on_motion(self, event):
        # Update hover state on motion
        if not self.is_hovered:
            self._on_enter(event)
    
    def update_button(self, text=None, bg=None):
        """Update button text and/or background color"""
        if text is not None:
            self.text = text
        if bg is not None:
            # Update gradient colors based on bg color
            if bg == "#ff4444" or bg == "#ef4444" or "red" in str(bg).lower():
                self.gradient_colors = ["#ef4444", "#dc2626"]
                self.hover_gradient = ["#f87171", "#ef4444"]
            elif bg == "#00ff88" or bg == "#10b981" or "green" in str(bg).lower():
                self.gradient_colors = ["#10b981", "#059669"]
                self.hover_gradient = ["#34d399", "#10b981"]
            elif bg == "#6366f1" or "#8b5cf6" in str(bg) or "purple" in str(bg).lower() or "indigo" in str(bg).lower():
                self.gradient_colors = ["#6366f1", "#8b5cf6"]
                self.hover_gradient = ["#818cf8", "#a78bfa"]
            self.current_gradient = self.gradient_colors
        self.draw_button()
    
    def config(self, **kwargs):
        """Update button configuration - supports text and bg for compatibility"""
        if "text" in kwargs:
            self.text = kwargs["text"]
            self.draw_button()
        if "bg" in kwargs:
            bg_color = kwargs["bg"]
            if bg_color == "#ff4444" or bg_color == "#ef4444" or "red" in str(bg_color).lower():
                self.gradient_colors = ["#ef4444", "#dc2626"]
                self.hover_gradient = ["#f87171", "#ef4444"]
            elif bg_color == "#00ff88" or bg_color == "#10b981" or "green" in str(bg_color).lower():
                self.gradient_colors = ["#0ea5e9", "#3b82f6"]  # Changed to blue
                self.hover_gradient = ["#38bdf8", "#60a5fa"]
            elif bg_color == "#6366f1" or "#8b5cf6" in str(bg_color) or "purple" in str(bg_color).lower() or "indigo" in str(bg_color).lower():
                self.gradient_colors = ["#8b5cf6", "#7c3aed"]
                self.hover_gradient = ["#a78bfa", "#9333ea"]
            self.current_gradient = self.gradient_colors
            self.draw_button()
        # Call parent config for canvas-specific options
        canvas_kwargs = {k: v for k, v in kwargs.items() if k not in ["text", "bg"]}
        if canvas_kwargs:
            super().config(**canvas_kwargs)


class GradientFrame(tk.Canvas):
    """Frame with gradient background"""
    
    def __init__(self, parent, gradient_colors=None, **kwargs):
        if gradient_colors is None:
            gradient_colors = ["#0f172a", "#1e293b", "#334155"]  # Modern dark gradient
        
        self.gradient_colors = gradient_colors
        super().__init__(parent, highlightthickness=0, borderwidth=0, **kwargs)
        self.bind("<Configure>", self._on_configure)
        self._draw_gradient()
    
    def _on_configure(self, event):
        self._draw_gradient()
    
    def _draw_gradient(self):
        width = self.winfo_width()
        height = self.winfo_height()
        
        if width <= 1 or height <= 1:
            return
        
        img = Image.new("RGB", (width, height), color="#000000")
        draw = ImageDraw.Draw(img)
        
        # Draw gradient
        steps = height
        num_colors = len(self.gradient_colors)
        
        for i in range(steps):
            ratio = i / steps
            color_idx = int(ratio * (num_colors - 1))
            next_color_idx = min(color_idx + 1, num_colors - 1)
            local_ratio = (ratio * (num_colors - 1)) - color_idx
            
            c1 = tuple(int(self.gradient_colors[color_idx][j:j+2], 16) for j in (1, 3, 5))
            c2 = tuple(int(self.gradient_colors[next_color_idx][j:j+2], 16) for j in (1, 3, 5))
            
            r = int(c1[0] + (c2[0] - c1[0]) * local_ratio)
            g = int(c1[1] + (c2[1] - c1[1]) * local_ratio)
            b = int(c1[2] + (c2[2] - c1[2]) * local_ratio)
            
            color = f"#{r:02x}{g:02x}{b:02x}"
            draw.rectangle([(0, i), (width, i+1)], fill=color)
        
        self.photo = ImageTk.PhotoImage(img)
        self.create_image(width//2, height//2, image=self.photo, anchor="center")


class SettingsManager:
    """⚙️ Settings Manager for Modern AGI Assistant"""
    
    def __init__(self):
        self.settings_file = Path("neuralink_data/settings.json")
        self.default_settings = {
            # Execution Settings
            "execution_speed": 1.0,  # 0.5 = slow, 1.0 = normal, 2.0 = fast
            "delay_between_actions": 0.3,  # seconds
            "countdown_before_start": 3,  # seconds
            
            # Safety Settings
            "block_dangerous_actions": True,
            "block_close_button_clicks": True,
            "block_ctrl_c": True,
            "block_escape": True,
            "require_confirmation": True,
            
            # UI Settings
            "auto_refresh_workflows": True,
            "refresh_interval": 5,  # seconds
            "show_progress_details": True,
            "theme": "dark",  # dark, light
            
            # Workflow Settings
            "max_workflows_to_load": 50,  # Increased to load more workflows
            "filter_empty_workflows": True,
            "auto_save_execution_log": True,
            
            # Advanced Settings
            "coordinate_validation": True,
            "screen_bounds_check": True,
            "close_button_area_margin": 30,  # pixels from right edge (very small - only actual close button)
            "close_button_area_top": 20,  # pixels from top (very small - only actual close button)
            
            # Logging
            "log_level": "info",  # debug, info, warning, error
            "log_to_file": True,
            "log_file_path": "neuralink_data/execution_log.txt"
        }
        self.settings = self.load_settings()
    
    def load_settings(self) -> Dict[str, Any]:
        """Load settings from file or return defaults"""
        if self.settings_file.exists():
            try:
                with open(self.settings_file, 'r') as f:
                    loaded = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    settings = self.default_settings.copy()
                    settings.update(loaded)
                    return settings
            except Exception as e:
                print(f"⚠️ Error loading settings: {e}")
                return self.default_settings.copy()
        return self.default_settings.copy()
    
    def save_settings(self, settings: Dict[str, Any]):
        """Save settings to file"""
        try:
            self.settings_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.settings_file, 'w') as f:
                json.dump(settings, f, indent=2)
            self.settings = settings
            return True
        except Exception as e:
            print(f"❌ Error saving settings: {e}")
            return False
    
    def get(self, key: str, default=None):
        """Get a setting value"""
        return self.settings.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set a setting value"""
        self.settings[key] = value
        self.save_settings(self.settings)


class ModernWorkflowExecutor:
    """🤖 Advanced Workflow Executor with Real-time Feedback"""
    
    def __init__(self, settings_manager: Optional[SettingsManager] = None):
        self.is_running = False
        self.current_workflow = None
        self.execution_thread = None
        self.progress_callback = None
        self.data_dir = Path("neuralink_data")
        self.data_dir.mkdir(exist_ok=True)
        self.settings = settings_manager or SettingsManager()
        
    def load_workflows_from_json(self) -> List[Dict[str, Any]]:
        """Load workflows from learned_actions YAML and JSON files (prioritizes YAML)"""
        workflows = []
        processed_basenames = set()  # Track which workflows we've already loaded
        
        # Load YAML files first (primary format)
        # Include both .yaml and .element_based.yaml files
        # Sort by modification time (newest first) instead of filename
        yaml_files_list = (
            list(self.data_dir.glob("learned_actions_*.yaml")) + 
            list(self.data_dir.glob("learned_actions_*.element_based.yaml"))
        )
        yaml_files = sorted(yaml_files_list, key=lambda f: f.stat().st_mtime, reverse=True)
        max_workflows = self.settings.get("max_workflows_to_load", 50)  # Default to 50
        # Ensure we load at least 50 workflows (override settings if too low)
        if max_workflows < 50:
            max_workflows = 50
            # Use SettingsManager.set() method instead of dictionary assignment
            self.settings.set("max_workflows_to_load", 50)
        
        workflow_count = 0
        for yaml_file in yaml_files:
            if workflow_count >= max_workflows:
                break
                
            try:
                # Get base filename (without extension) to avoid duplicates
                # Handle both .yaml and .element_based.yaml files
                if yaml_file.name.endswith('.element_based.yaml'):
                    base_name = yaml_file.name.replace('.element_based.yaml', '')
                else:
                    base_name = yaml_file.stem
                
                # Skip if we already loaded this workflow (by base name)
                if base_name in processed_basenames:
                    continue
                
                # Load YAML file silently (only log errors)
                with open(yaml_file, 'r', encoding='utf-8') as f:
                    yaml_content = yaml.safe_load(f)
                
                if not yaml_content:
                    continue
                
                # Check for 'steps' key (new format) or 'actions' key (old format)
                if 'steps' not in yaml_content and 'actions' not in yaml_content:
                    continue
                
                # Convert YAML steps to actions format
                steps_or_actions = yaml_content.get('steps', yaml_content.get('actions', []))
                parsed_actions = self._parse_yaml_steps_to_actions(steps_or_actions)
                
                if parsed_actions:
                    workflow = {
                        "id": workflow_count + 1,
                        "name": f"Workflow from {base_name}",
                        "description": yaml_content.get('description', f"Loaded from {yaml_file.name} (YAML)"),
                        "actions": parsed_actions,
                        "pattern_type": "learned",
                        "success_rate": 0.0,
                        "execution_count": 0,
                        "created_at": datetime.fromtimestamp(yaml_file.stat().st_mtime).isoformat(),
                        "file_path": str(yaml_file),
                        "format": "yaml"
                    }
                    workflows.append(workflow)
                    processed_basenames.add(base_name)
                    workflow_count += 1
            except Exception as e:
                import traceback
                print(f"❌ Error loading YAML {yaml_file}: {e}")
                print(f"❌ Traceback: {traceback.format_exc()}")
        
        # Load JSON files (only if YAML version doesn't exist)
        # Sort by modification time (newest first) instead of filename
        json_files_list = list(self.data_dir.glob("learned_actions_*.json"))
        json_files = sorted(json_files_list, key=lambda f: f.stat().st_mtime, reverse=True)
        
        for json_file in json_files:
            if workflow_count >= max_workflows:
                break
                
            # Check if we already loaded the YAML version
            base_name = json_file.stem
            if base_name in processed_basenames:
                continue
            
            # Check if YAML version exists
            yaml_version = json_file.with_suffix('.yaml')
            element_based_yaml = json_file.with_suffix('.element_based.yaml')
            if yaml_version.exists() or element_based_yaml.exists():
                processed_basenames.add(base_name)  # Mark as processed
                continue
                
            try:
                # Load JSON file silently (only log errors)
                with open(json_file, 'r', encoding='utf-8') as f:
                    learned_actions = json.load(f)
                
                # Handle different JSON formats
                if not isinstance(learned_actions, list):
                    # If it's a dict, try to extract actions
                    if isinstance(learned_actions, dict) and 'actions' in learned_actions:
                        learned_actions = learned_actions['actions']
                    else:
                        continue
                
                # Parse actions
                parsed_actions = []
                for action_str in learned_actions:
                    if isinstance(action_str, str):
                        action = self._parse_learned_action(action_str)
                        if action:
                            parsed_actions.append(action)
                    elif isinstance(action_str, dict):
                        # Already parsed action dict
                        parsed_actions.append(action_str)
                
                if parsed_actions:
                    workflow = {
                        "id": workflow_count + 1,
                        "name": f"Workflow from {base_name}",
                        "description": f"Loaded from {json_file.name} (JSON)",
                        "actions": parsed_actions,
                        "pattern_type": "learned",
                        "success_rate": 0.0,
                        "execution_count": 0,
                        "created_at": datetime.fromtimestamp(json_file.stat().st_mtime).isoformat(),
                        "file_path": str(json_file),
                        "format": "json"
                    }
                    workflows.append(workflow)
                    processed_basenames.add(base_name)
                    workflow_count += 1
            except Exception as e:
                import traceback
                print(f"❌ Error loading JSON {json_file}: {e}\n{traceback.format_exc()}")
        
        # Also try to load from database
        try:
            db_workflows = self._load_workflows_from_database()
            workflows.extend(db_workflows)
        except Exception as e:
            print(f"⚠️ Could not load from database: {e}")
        
        # Sort workflows by file modification time (newest first) to ensure newest workflows appear at top
        # This ensures newly saved workflows are visible even if there are many old ones
        try:
            def get_sort_key(workflow):
                """Get sort key for workflow (file modification time)"""
                file_path = workflow.get('file_path', '')
                if file_path:
                    try:
                        path = Path(file_path)
                        if path.exists():
                            # Use file modification time (most reliable)
                            return path.stat().st_mtime
                    except:
                        pass
                # Fallback: try to parse created_at
                created_at = workflow.get('created_at', '')
                if created_at:
                    try:
                        # Parse ISO format datetime string
                        if isinstance(created_at, str):
                            # Try to parse ISO format: "2025-11-08T18:22:10.123456"
                            dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                            return dt.timestamp()
                        elif isinstance(created_at, datetime):
                            return created_at.timestamp()
                    except:
                        pass
                # Last resort: use 0 (will sort to bottom)
                return 0.0
            
            workflows.sort(key=get_sort_key, reverse=True)
            # Only log if workflows were loaded (not on every reload)
        except Exception as e:
            print(f"⚠️ Error sorting workflows: {e}")
            import traceback
            traceback.print_exc()
            # If sorting fails, workflows are already in reverse file order (newest first)
            pass
        
        # Limit to max_workflows (but ensure we always show the newest ones)
        # Delete oldest workflows if we exceed the limit
        if len(workflows) > max_workflows:
            print(f"🗑️ Limiting workflows from {len(workflows)} to {max_workflows} (deleting oldest)")
            # Keep newest workflows
            workflows_to_keep = workflows[:max_workflows]
            # Get oldest workflows to delete
            workflows_to_delete = workflows[max_workflows:]
            
            # Delete oldest workflow files
            deleted_count = 0
            for workflow in workflows_to_delete:
                try:
                    file_path = workflow.get('file_path', '')
                    if file_path:
                        path = Path(file_path)
                        if path.exists():
                            # Delete the workflow file
                            path.unlink()
                            deleted_count += 1
                            
                            # Also delete related files (YAML/JSON pairs)
                            if path.suffix == '.json':
                                # Try to delete corresponding YAML files
                                yaml_file = path.with_suffix('.yaml')
                                element_yaml = path.with_suffix('.element_based.yaml')
                                if yaml_file.exists():
                                    yaml_file.unlink()
                                if element_yaml.exists():
                                    element_yaml.unlink()
                            elif path.suffix == '.yaml' or path.name.endswith('.element_based.yaml'):
                                # Try to delete corresponding JSON file
                                json_file = path.with_suffix('.json')
                                if json_file.exists():
                                    json_file.unlink()
                except Exception as e:
                    print(f"⚠️ Error deleting workflow file {file_path}: {e}")
            
            if deleted_count > 0:
                print(f"✅ Deleted {deleted_count} oldest workflow file(s)")
            
            workflows = workflows_to_keep
        
        return workflows
    
    def _parse_yaml_steps_to_actions(self, steps: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Convert YAML workflow steps to action format"""
        actions = []
        
        for step in steps:
            if not step:
                continue
                
            step_type = list(step.keys())[0] if step else None
            step_value = step[step_type] if step_type else None
            
            if step_type == "open_app":
                actions.append({
                    "type": "open_app",
                    "app": step_value
                })
            elif step_type == "wait_for_text":
                if isinstance(step_value, dict):
                    actions.append({
                        "type": "wait_for_text",
                        "text": step_value.get("text", ""),
                        "timeout": step_value.get("timeout", 10)
                    })
            elif step_type == "click_text":
                if isinstance(step_value, dict):
                    actions.append({
                        "type": "click",
                        "element": "text",
                        "text": step_value.get("text", ""),
                        "button": step_value.get("button", "left")
                    })
            elif step_type == "click_coordinate":
                if isinstance(step_value, dict):
                    actions.append({
                        "type": "click",
                        "x": step_value.get("x", 0),
                        "y": step_value.get("y", 0),
                        "button": step_value.get("button", "left")
                    })
            elif step_type == "type_text":
                if isinstance(step_value, dict):
                    text = step_value.get("text", "")
                    # Break text into individual character types for compatibility
                    for char in text:
                        if char == " ":
                            actions.append({"type": "press", "key": "space"})
                        else:
                            actions.append({"type": "type", "text": char})
                elif isinstance(step_value, str):
                    for char in step_value:
                        if char == " ":
                            actions.append({"type": "press", "key": "space"})
                        else:
                            actions.append({"type": "type", "text": char})
            elif step_type == "press_key":
                key = step_value if isinstance(step_value, str) else step_value.get("key", "")
                actions.append({
                    "type": "press",
                    "key": key
                })
            elif step_type == "scroll":
                if isinstance(step_value, dict):
                    actions.append({
                        "type": "scroll",
                        "direction": step_value.get("direction", "down"),
                        "amount": step_value.get("clicks", step_value.get("amount", 3)),
                        "x": step_value.get("x"),  # May be None
                        "y": step_value.get("y")   # May be None
                    })
        
        return actions
    
    def _load_workflows_from_database(self) -> List[Dict[str, Any]]:
        """Load workflows from SQLite database"""
        workflows = []
        db_path = self.data_dir / "neuralink.db"
        
        if not db_path.exists():
            return workflows
        
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Try automation_workflows table
            try:
                cursor.execute("""
                    SELECT id, name, description, actions, pattern_type, success_rate, 
                           execution_count, created_at, last_executed
                    FROM automation_workflows 
                    ORDER BY created_at DESC
                    LIMIT 10
                """)
                
                for row in cursor.fetchall():
                    workflow = {
                        "id": row[0],
                        "name": row[1],
                        "description": row[2] or "",
                        "actions": json.loads(row[3]) if row[3] else [],
                        "pattern_type": row[4] or "learned",
                        "success_rate": row[5] or 0.0,
                        "execution_count": row[6] or 0,
                        "created_at": row[7] or datetime.now().isoformat(),
                        "last_executed": row[8]
                    }
                    workflows.append(workflow)
            except sqlite3.OperationalError:
                # Table doesn't exist, try learned_workflows
                try:
                    cursor.execute("""
                        SELECT id, name, actions, success_rate, created_at 
                        FROM learned_workflows 
                        ORDER BY created_at DESC
                        LIMIT 10
                    """)
                    
                    for row in cursor.fetchall():
                        workflow = {
                            "id": row[0],
                            "name": row[1],
                            "description": "Workflow from database",
                            "actions": json.loads(row[2]) if row[2] else [],
                            "pattern_type": "learned",
                            "success_rate": row[3] or 0.0,
                            "execution_count": 0,
                            "created_at": row[4] or datetime.now().isoformat(),
                            "last_executed": None
                        }
                        workflows.append(workflow)
                except sqlite3.OperationalError:
                    pass
            
            conn.close()
        except Exception as e:
            print(f"❌ Database error: {e}")
        
        return workflows
    
    def _is_dangerous_action(self, action_str: str) -> bool:
        """Check if an action is dangerous (could close windows/terminals)"""
        # Check if safety blocking is enabled
        if not self.settings.get("block_dangerous_actions", True):
            return False
        
        # Allow empty Type actions - they might be valid (like clearing fields)
        if action_str.startswith("Type") and ("''" in action_str or "Type ''" in action_str):
            return False  # Don't block empty types
        
        # Allow Ctrl key presses - they might be shortcuts
        if action_str.startswith("Press") and ("ctrl_l" in action_str.lower() or "ctrl_r" in action_str.lower()):
            return False  # Don't block Ctrl key alone
        
        dangerous_patterns = []
        
        # Only block actual Ctrl+C combination, not just Ctrl key
        if self.settings.get("block_ctrl_c", True):
            # Only block if it's specifically Ctrl+C combination
            if 'ctrl+c' in action_str.lower() or '\u0003' in action_str:
                dangerous_patterns.append('ctrl+c')
            # Don't block ctrl_l/ctrl_r alone - they might be part of shortcuts
        
        if self.settings.get("block_escape", True):
            # Only block ESC key, not other keys
            if action_str.startswith("Press") and "esc" in action_str.lower():
                dangerous_patterns.append('esc')
            elif '\u001b' in action_str:
                dangerous_patterns.append('\u001b')
        
        action_lower = action_str.lower()
        for pattern in dangerous_patterns:
            if pattern in action_lower:
                return True
        
        # Check for close button coordinates (top-right corner) - but be very conservative
        if self.settings.get("block_close_button_clicks", True) and "Click" in action_str and "(" in action_str:
            try:
                coords = action_str.split("(")[1].split(")")[0]
                x, y = map(int, coords.split(", "))
                screen_width, screen_height = pg.size()
                # Use very small margin - only block actual close button (usually 20-30px from corner)
                margin = self.settings.get("close_button_area_margin", 30)  # Very small
                top_margin = self.settings.get("close_button_area_top", 20)  # Very small
                # Only block if extremely close to corner (actual close button)
                if x > screen_width - margin and y < top_margin:
                    return True
            except:
                pass
        
        return False
    
    def _parse_learned_action(self, action_str: str) -> Optional[Dict[str, Any]]:
        """Parse learned action string into executable format"""
        try:
            # Check if action is dangerous (but be less verbose - only log if actually blocking)
            if self._is_dangerous_action(action_str):
                # Only print warning if it's actually being blocked (not just checked)
                # This reduces spam during workflow loading
                return None
            
            if action_str.startswith("Click"):
                # Parse: "Click left at (100, 200)" or "Click right at (100, 200)"
                parts = action_str.split()
                button = parts[1]  # left, right, middle
                coords = action_str.split("(")[1].split(")")[0]
                x, y = map(int, coords.split(", "))
                
                # Validate coordinates are within screen bounds
                if self.settings.get("screen_bounds_check", True):
                    screen_width, screen_height = pg.size()
                    if x < 0 or x > screen_width or y < 0 or y > screen_height:
                        print(f"⚠️ Skipping click outside screen bounds: ({x}, {y})")
                        return None
                
                # Skip clicks in dangerous areas (close buttons, etc.)
                if self.settings.get("block_close_button_clicks", True):
                    screen_width, screen_height = pg.size()
                    margin = self.settings.get("close_button_area_margin", 100)
                    top_margin = self.settings.get("close_button_area_top", 50)
                    if x > screen_width - margin and y < top_margin:
                        print(f"⚠️ Skipping click in close button area: ({x}, {y})")
                        return None
                
                return {
                    "type": "click",
                    "x": x,
                    "y": y,
                    "button": button
                }
                
            elif action_str.startswith("Type"):
                # Parse: "Type 'hello'" or "Type '\u0003'" or "Type ''"
                if "'" in action_str:
                    text = action_str.split("'")[1]
                    # Handle escape sequences
                    try:
                        text = text.encode().decode('unicode_escape')
                    except:
                        pass  # Keep original if decode fails
                    
                    # Only block actual dangerous characters, not empty strings
                    if text == '\u0003':  # Ctrl+C
                        if self.settings.get("block_ctrl_c", True):
                            # Silently skip - no warning spam
                            return None
                    elif text == '\u001b':  # ESC
                        if self.settings.get("block_escape", True):
                            # Silently skip - no warning spam
                            return None
                    # Allow empty strings - they might be valid (clearing fields, etc.)
                else:
                    text = action_str.replace("Type ", "")
                
                return {
                    "type": "type",
                    "text": text
                }
                
            elif action_str.startswith("Press"):
                # Parse: "Press ctrl_l" or "Press enter" or "Press action"
                key_name = action_str.replace("Press ", "").strip().lower()
                
                # Skip invalid key names like "action"
                if not key_name or key_name == "action":
                    return None  # Skip invalid press actions
                
                # Map common key names to pyautogui format
                key_map = {
                    "ctrl_l": "ctrl",
                    "ctrl_r": "ctrl",
                    "alt_l": "alt",
                    "alt_r": "alt",
                    "shift_l": "shift",
                    "shift_r": "shift",
                    "enter": "enter",
                    "space": "space",
                    "tab": "tab",
                    "esc": "esc",
                    "escape": "esc",
                    "backspace": "backspace"
                }
                key = key_map.get(key_name, key_name)
                
                # Validate that the key is recognized by pyautogui
                valid_keys = ["ctrl", "alt", "shift", "enter", "space", "tab", "esc", "backspace", 
                             "up", "down", "left", "right", "home", "end", "pageup", "pagedown",
                             "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9", "f10", "f11", "f12"]
                
                # Don't block Ctrl/Alt keys alone - they might be part of shortcuts
                # Only block if explicitly dangerous (silently to avoid spam)
                if key_name == "esc" or key_name == "escape":
                    if self.settings.get("block_escape", True):
                        return None  # Silently skipped
                
                # If key is not in our map and not obviously valid, skip it
                if key not in valid_keys and key_name not in valid_keys:
                    # Try a few more common keys
                    if len(key_name) == 1 and key_name.isalnum():
                        # Single character keys (a-z, 0-9) are valid
                        key = key_name
                    else:
                        # Unknown key - skip it
                        return None
                
                return {
                    "type": "key",
                    "key": key,
                    "original_key": key_name  # Keep original for reference
                }
                
            elif action_str.startswith("Scroll"):
                # Parse: "Scroll up at (100, 200)" or "Scroll down at (None, None)"
                parts = action_str.split()
                direction = parts[1]  # "up" or "down"
                
                # Extract coordinates, handling None values
                try:
                    coords = action_str.split("(")[1].split(")")[0]
                    coord_parts = coords.split(", ")
                    
                    # Handle None values gracefully
                    if coord_parts[0].strip().lower() == "none" or coord_parts[1].strip().lower() == "none":
                        x = None
                        y = None
                    else:
                        x, y = map(int, coord_parts)
                except (ValueError, IndexError):
                    # If parsing fails, use None coordinates
                    x = None
                    y = None
                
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
    
    def execute_workflow(self, workflow: Dict[str, Any], progress_callback: Optional[Callable] = None) -> bool:
        """Execute a workflow with real-time progress updates"""
        if self.is_running:
            return False
        
        self.current_workflow = workflow
        self.progress_callback = progress_callback
        self.is_running = True
        
        # Start execution in separate thread
        self.execution_thread = threading.Thread(
            target=self._execute_workflow_thread,
            args=(workflow,),
            daemon=True
        )
        self.execution_thread.start()
        
        return True
    
    def _execute_workflow_thread(self, workflow: Dict[str, Any]):
        """Execute workflow in background thread"""
        start_time = time.time()
        total_actions = len(workflow["actions"])
        successful_actions = 0
        
        try:
            if self.progress_callback:
                self.progress_callback(0, "🚀 Starting automation...", "info")
            
            # Countdown before starting (from settings)
            countdown = self.settings.get("countdown_before_start", 3)
            for i in range(countdown, 0, -1):
                if not self.is_running:
                    return
                if self.progress_callback:
                    self.progress_callback(0, f"⏰ Starting in {i} seconds...", "info")
                time.sleep(1)
            
            # Track execution stats
            executed_count = 0
            skipped_count = 0
            failed_count = 0
            
            # Check if workflow starts with typing (likely needs Start menu open)
            # If first action is typing and there's no click before it, open Start menu first
            if workflow["actions"] and len(workflow["actions"]) > 0:
                first_action = workflow["actions"][0]
                starts_with_typing = first_action.get("type") == "type"
                
                # Check if there's a click action in the first few actions
                has_click_at_start = False
                for action in workflow["actions"][:3]:
                    if action.get("type") == "click":
                        has_click_at_start = True
                        break
                
                # If workflow starts with typing and no click, press Win key to open Start menu
                if starts_with_typing and not has_click_at_start:
                    if self.progress_callback:
                        self.progress_callback(0, "🔍 Opening Start menu...", "info")
                    try:
                        # Press Windows key using Windows API (most reliable method)
                        import ctypes
                        VK_LWIN = 0x5B  # Virtual key code for Left Windows key
                        KEYEVENTF_KEYUP = 0x0002
                        
                        # Press Windows key
                        ctypes.windll.user32.keybd_event(VK_LWIN, 0, 0, 0)
                        time.sleep(0.05)  # Very short delay
                        # Release Windows key
                        ctypes.windll.user32.keybd_event(VK_LWIN, 0, KEYEVENTF_KEYUP, 0)
                        
                        time.sleep(0.8)  # Wait for Start menu to fully open and be ready
                        if self.progress_callback:
                            self.progress_callback(0, "✅ Start menu opened, ready to type...", "info")
                    except Exception as e:
                        print(f"⚠️ Failed to open Start menu: {e}")
                        if self.progress_callback:
                            self.progress_callback(0, f"⚠️ Could not open Start menu: {e}", "warning")
                        # Try alternative method using pynput
                        try:
                            from pynput.keyboard import Key, Controller
                            keyboard = Controller()
                            keyboard.press(Key.cmd_l)  # Left Windows key
                            keyboard.release(Key.cmd_l)
                            time.sleep(0.8)
                        except Exception as e2:
                            print(f"⚠️ Alternative Start menu method also failed: {e2}")
            
            # Track previous action to detect typing + Enter pattern (launching app)
            previous_action = None
            
            # Execute each action
            for i, action in enumerate(workflow["actions"]):
                if not self.is_running:
                    break
                
                progress = (i / total_actions) * 100
                action_desc = self._format_action_description(action)
                
                if self.progress_callback:
                    self.progress_callback(progress, f"Executing: {action_desc}", "executing")
                
                # Execute action
                result = self._execute_action(action)
                if result is True:
                    successful_actions += 1
                    executed_count += 1
                elif result is False:
                    failed_count += 1
                    if self.progress_callback:
                        self.progress_callback(progress, f"❌ Failed: {action_desc}", "error")
                else:
                    # None means skipped
                    skipped_count += 1
                    if self.progress_callback:
                        self.progress_callback(progress, f"⏭️ Skipped: {action_desc}", "warning")
                
                # Check if this is Enter after typing (likely launching an application)
                is_launching_app = False
                if action.get("type") in ["press", "key"]:
                    key = action.get("key", "").lower()
                    if key == "enter" and previous_action and previous_action.get("type") == "type":
                        # This looks like launching an app - we already waited in _execute_action
                        is_launching_app = True
                
                # Wait between actions (from settings)
                delay = self.settings.get("delay_between_actions", 0.3)
                speed_factor = self.settings.get("execution_speed", 1.0)
                
                # Increase delay for typing actions to ensure they're registered properly
                if action.get("type") == "type":
                    # Typing actions need more time to ensure characters are registered
                    delay = max(delay, 0.2)  # At least 0.2 seconds between typing actions
                elif is_launching_app:
                    # Already waited in _execute_action, but add a bit more for safety
                    delay = 0.5  # Small additional delay after Enter
                
                time.sleep(delay / speed_factor)
                
                # Store current action as previous for next iteration
                previous_action = action
            
            # Log execution summary
            if self.progress_callback:
                summary = f"Executed: {executed_count}, Skipped: {skipped_count}, Failed: {failed_count}"
                self.progress_callback(progress, summary, "info")
            
            # Calculate final results
            duration = time.time() - start_time
            success_rate = (successful_actions / total_actions) * 100 if total_actions > 0 else 0
            
            if self.progress_callback:
                if successful_actions == total_actions:
                    self.progress_callback(100, f"✅ Completed! {successful_actions}/{total_actions} actions ({duration:.2f}s)", "success")
                else:
                    self.progress_callback(100, f"⚠️ Completed with errors: {successful_actions}/{total_actions} actions ({duration:.2f}s)", "warning")
            
        except Exception as e:
            if self.progress_callback:
                self.progress_callback(100, f"❌ Automation failed: {e}", "error")
        finally:
            self.is_running = False
            self.current_workflow = None
    
    def _format_action_description(self, action: Dict[str, Any]) -> str:
        """Format action for display"""
        action_type = action.get("type", "unknown")
        
        if action_type == "click":
            return f"Click {action.get('button', 'left')} at ({action.get('x')}, {action.get('y')})"
        elif action_type == "type":
            text = action.get("text", "")
            if len(text) > 20:
                text = text[:20] + "..."
            return f"Type '{text}'"
        elif action_type == "key":
            return f"Press {action.get('key', 'key')}"
        elif action_type == "scroll":
            x = action.get('x')
            y = action.get('y')
            if x is None or y is None:
                return f"Scroll {action.get('direction', '')} at (screen center)"
            return f"Scroll {action.get('direction', '')} at ({x}, {y})"
        else:
            return f"{action_type} action"
    
    def _execute_action(self, action: Dict[str, Any]) -> Optional[bool]:
        """Execute a single action with safety checks
        Returns: True if executed, False if failed, None if skipped"""
        try:
            action_type = action.get("type")
            
            # Additional safety check before execution
            if action_type == "type":
                text = action.get("text", "")
                # Block dangerous characters (silently to avoid spam)
                if text in ['\u0003', '\x03']:  # Ctrl+C
                    if self.settings.get("block_ctrl_c", True):
                        return None  # Silently skipped
                if text in ['\u001b', '\x1b']:  # ESC
                    if self.settings.get("block_escape", True):
                        return None  # Silently skipped
            
            if action_type == "click":
                # Handle click_text (element-based) or click_coordinate
                if "element" in action and action["element"] == "text":
                    # Element-based click using text recognition
                    text = action.get("text", "")
                    button = action.get("button", "left")
                    
                    if not text:
                        return False
                    
                    # Try to find text on screen using OCR
                    try:
                        from core.ui_element_recognizer import UIElementRecognizer
                        recognizer = UIElementRecognizer(self.data_dir)
                        coords = recognizer.find_element_by_text(text)
                        
                        if coords:
                            x, y = coords
                            if button == "left":
                                pg.click(x, y)
                            elif button == "right":
                                pg.rightClick(x, y)
                            elif button == "middle":
                                pg.middleClick(x, y)
                            # Add delay after clicking to ensure focus is established
                            time.sleep(0.2)
                            return True
                        else:
                            print(f"⚠️ Could not find text '{text}' on screen")
                            return False
                    except Exception as e:
                        print(f"⚠️ Text recognition failed: {e}")
                        return False
                
                elif "x" in action and "y" in action:
                    # Coordinate-based click
                    x = action["x"]
                    y = action["y"]
                    button = action.get("button", "left")
                    
                    # Validate coordinates are not None and are valid numbers
                    if x is None or y is None:
                        print(f"⚠️ Invalid click action: coordinates are None")
                        return False
                    
                    try:
                        x = float(x)
                        y = float(y)
                    except (TypeError, ValueError):
                        print(f"⚠️ Invalid click action: coordinates are not valid numbers")
                        return False
                    
                    # Validate coordinates are within screen bounds
                    screen_width, screen_height = pg.size()
                    if x < 0 or x >= screen_width or y < 0 or y >= screen_height:
                        print(f"⚠️ Click coordinates ({x}, {y}) out of screen bounds ({screen_width}x{screen_height})")
                        return False
                    
                    # Final safety check for close button area - less aggressive
                    if self.settings.get("block_close_button_clicks", True):
                        margin = self.settings.get("close_button_area_margin", 50)
                        top_margin = self.settings.get("close_button_area_top", 30)
                        # Only block if very close to corner (silently to avoid spam)
                        if x > screen_width - margin and y < top_margin:
                            return None  # Silently skipped
                    
                    # Execute click
                    if button == "left":
                        pg.click(x, y)
                    elif button == "right":
                        pg.rightClick(x, y)
                    elif button == "middle":
                        pg.middleClick(x, y)
                    else:
                        print(f"⚠️ Invalid click button: {button}")
                        return False
                    
                    # Add a small delay after clicking to ensure window is focused
                    # This is important before typing actions (like opening Start menu)
                    time.sleep(0.2)
                    
                    return True
                else:
                    print(f"⚠️ Invalid click action: missing coordinates or text")
                    return False
                
            elif action_type == "type":
                text = action.get("text", "")
                if not text:
                    print("⚠️ Type action has no text")
                    return False
                
                # Final check before typing
                if text in ['\u0003', '\x03', '\u001b', '\x1b']:
                    print("⚠️ Blocked dangerous character")
                    return False
                
                try:
                    # Add a small delay before typing to ensure window is ready
                    time.sleep(0.1)
                    pg.write(text)
                    # Add a small delay after typing to ensure character is registered
                    time.sleep(0.15)
                    return True
                except Exception as e:
                    print(f"⚠️ Type action failed: {e}")
                    return False
                
            elif action_type == "press" or action_type == "key":
                # Handle both "press" (from YAML) and "key" (from JSON)
                key = action.get("key", "")
                original_key = action.get("original_key", key)
                
                if not key:
                    return False
                
                # Block dangerous key combinations (silently to avoid spam)
                if "ctrl" in original_key.lower() and key.lower() in ["c", "w", "q"]:
                    if self.settings.get("block_ctrl_c", True):
                        return None  # Silently skipped
                
                # Handle modifier keys - allow them to be pressed
                # They might be part of valid workflows (like opening menus)
                if original_key in ["ctrl_l", "ctrl_r"]:
                    # Allow Ctrl - it might be used for shortcuts like Ctrl+N (new), Ctrl+O (open)
                    pg.press("ctrl")
                    return True
                elif original_key in ["alt_l", "alt_r"]:
                    # Allow Alt - it might be used for menu navigation
                    pg.press("alt")
                    return True
                elif original_key in ["shift_l", "shift_r"]:
                    pg.press("shift")
                    return True
                else:
                    # Normalize key names for pyautogui
                    key_map = {
                        "enter": "enter",
                        "space": "space",
                        "tab": "tab",
                        "escape": "esc",
                        "esc": "esc"
                    }
                    normalized_key = key_map.get(key.lower(), key.lower())
                    pg.press(normalized_key)
                    
                    # If Enter is pressed, add a longer delay to allow application to launch
                    # This is especially important when launching applications from Start menu
                    if normalized_key == "enter":
                        time.sleep(2.0)  # Wait 2 seconds for application to start launching
                    
                    return True
                
            elif action_type == "scroll":
                x = action.get("x")
                y = action.get("y")
                direction = action.get("direction", "down")
                
                # Handle None coordinates by using screen center or current mouse position
                if x is None or y is None:
                    # Use screen center as fallback
                    screen_width, screen_height = pg.size()
                    x = screen_width // 2
                    y = screen_height // 2
                    pg.moveTo(x, y)
                else:
                    # Validate coordinates are within screen bounds
                    screen_width, screen_height = pg.size()
                    x = max(0, min(x, screen_width - 1))
                    y = max(0, min(y, screen_height - 1))
                    pg.moveTo(x, y)
                
                # Execute scroll
                scroll_amount = action.get("amount", 3)
                if direction == "up":
                    pg.scroll(scroll_amount)
                else:
                    pg.scroll(-scroll_amount)
            
            elif action_type == "wait_for_text":
                # Wait for text to appear on screen
                text = action.get("text", "")
                timeout = action.get("timeout", 10)
                
                if not text:
                    return True  # Skip if no text specified
                
                try:
                    from core.ui_element_recognizer import UIElementRecognizer
                    recognizer = UIElementRecognizer(self.data_dir)
                    
                    # Wait for text to appear
                    start_time = time.time()
                    while time.time() - start_time < timeout:
                        coords = recognizer.find_element_by_text(text)
                        if coords:
                            return True  # Text found
                        time.sleep(0.5)  # Check every 0.5 seconds
                    
                    print(f"⚠️ Timeout: Text '{text}' not found after {timeout} seconds")
                    return False  # Timeout
                except Exception as e:
                    print(f"⚠️ Wait for text failed: {e}")
                    return True  # Continue even if wait fails
            
            elif action_type == "open_app":
                # Open an application
                app_name = action.get("app", "")
                if not app_name:
                    return False
                
                try:
                    import subprocess
                    # Try to open the application
                    if app_name.lower() == "chrome":
                        subprocess.Popen(["chrome.exe"])
                    elif app_name.lower() == "excel":
                        subprocess.Popen(["excel.exe"])
                    elif app_name.lower() == "word":
                        subprocess.Popen(["winword.exe"])
                    else:
                        # Try generic launch
                        subprocess.Popen([f"{app_name}.exe"])
                    time.sleep(2)  # Wait for app to open
                    return True
                except Exception as e:
                    print(f"⚠️ Failed to open app '{app_name}': {e}")
                    return False
            
            return True
            
        except Exception as e:
            print(f"❌ Action execution error: {e}")
            return False
    
    def stop_automation(self):
        """Stop current automation"""
        if self.is_running:
            self.is_running = False
            if self.progress_callback:
                self.progress_callback(0, "🛑 Automation stopped", "info")
            time.sleep(0.5)  # Give thread time to stop
    
    def get_status(self) -> Dict[str, Any]:
        """Get current execution status"""
        return {
            "is_running": self.is_running,
            "current_workflow": self.current_workflow["name"] if self.current_workflow else None,
            "progress": 0  # Will be updated by callback
        }


class ModernAGIAssistant:
    """🖥️ Modern AGI Assistant Desktop Application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("The AGI Assistant - Desktop AI Dashcam")
        self.root.geometry("1600x1000")
        # Use gradient background for root
        self.root.configure(bg="#0f172a")
        
        # Create gradient background canvas
        self.gradient_bg = GradientFrame(
            self.root, 
            gradient_colors=["#0f172a", "#1e293b", "#334155", "#475569"]
        )
        self.gradient_bg.pack(fill=tk.BOTH, expand=True)
        
        # Initialize settings manager
        self.settings_manager = SettingsManager()
        
        # Initialize workflow executor
        self.executor = ModernWorkflowExecutor(self.settings_manager)
        self.executor.progress_callback = self._on_progress_update
        
        # Initialize integrated automation system
        try:
            from integrated_automation import IntegratedAutomationSystem
            self.integrated_automation = IntegratedAutomationSystem()
            self.has_integrated_automation = True
        except ImportError:
            print("⚠️ integrated_automation.py not found - learning features disabled")
            self.integrated_automation = None
            self.has_integrated_automation = False
        
        # Initialize AI workflow analyzer
        try:
            from ai.workflow_analyzer import WorkflowAnalyzer
            self.workflow_analyzer = WorkflowAnalyzer()
            self.has_ai_analyzer = True
        except ImportError:
            print("⚠️ AI workflow analyzer not available - using local analysis")
            self.workflow_analyzer = None
            self.has_ai_analyzer = False
        
        # Initialize UI element recognizer
        try:
            from core.ui_element_recognizer import UIElementRecognizer, SmartWorkflowConverter
            self.ui_recognizer = UIElementRecognizer(self.executor.data_dir)
            self.workflow_converter = SmartWorkflowConverter(self.ui_recognizer)
            self.has_ui_recognition = True
        except ImportError as e:
            print(f"⚠️ UI element recognition not available: {e}")
            self.ui_recognizer = None
            self.workflow_converter = None
            self.has_ui_recognition = False
        
        # State
        self.is_observing = False
        self.is_learning_workflow = False  # Track if Learn Workflow button is active
        self.learning_thread = None
        self.learn_workflow_thread = None  # Thread for Learn Workflow button (legacy, not used anymore)
        self.learn_workflow_process = None  # Subprocess for learn workflow
        self.learn_workflow_monitor_thread = None  # Thread to monitor learn workflow process
        self.learn_workflow_status_monitor_thread = None  # Thread to monitor status file
        self.workflows = []
        self.current_progress = 0
        self.metrics = {
            "screenshots": 0,
            "events": 0,
            "transcriptions": 0,
            "patterns": 0
        }
        
        # Initialize data directory (needed before _setup_ui)
        self.data_dir = Path("neuralink_data")
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Track known workflows for change detection
        self.known_workflow_files = set()
        self.last_workflow_count = 0
        self.last_db_mtime = None
        
        # Auto-refresh timer
        if self.settings_manager.get("auto_refresh_workflows", True):
            self._start_auto_refresh()
        
        # Create main container on gradient background
        self.main_container = tk.Frame(self.gradient_bg, bg="#0f172a")
        self.main_container_window_id = self.gradient_bg.create_window(0, 0, window=self.main_container, anchor="nw")
        
        def update_container_size(event):
            self.gradient_bg.coords(self.main_container_window_id, 0, 0)
            self.gradient_bg.itemconfig(self.main_container_window_id, width=event.width, height=event.height)
            self.main_container.update_idletasks()
        
        self.gradient_bg.bind("<Configure>", update_container_size)
        
        # Setup UI
        self._setup_ui()
        self._load_workflows()
        
        # Initialize known files
        self._update_known_workflow_files()
        
        # Initialize database mtime tracking
        self._init_db_tracking()
        
        # Start update loop
        self._start_update_loop()
    
    def _init_db_tracking(self):
        """Initialize database modification time tracking"""
        try:
            db_path = self.executor.data_dir / "neuralink.db"
            if db_path.exists():
                self.last_db_mtime = db_path.stat().st_mtime
            else:
                self.last_db_mtime = None
        except:
            self.last_db_mtime = None
    
    def _setup_ui(self):
        """Setup the modern UI"""
        # Header
        self._setup_header()
        
        # Main content area with gradient background
        main_container = tk.Frame(self.main_container, bg="#0f172a")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left panel - increased width for better AI Understanding panel display
        left_panel = tk.Frame(main_container, bg="#1a1a1a", width=600)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Right panel
        right_panel = tk.Frame(main_container, bg="#1a1a1a")
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Setup panels
        self._setup_status_panel(left_panel)
        self._setup_metrics_panel(left_panel)
        self._setup_ai_understanding_panel(left_panel)
        self._setup_workflows_panel(right_panel)
        self._setup_automation_panel(right_panel)
    
    def _setup_header(self):
        """Setup header with title and controls"""
        # Header with gradient background - use Frame with gradient background
        header = tk.Frame(self.main_container, bg="#1e1b4b", height=80)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        # Title section
        title_frame = tk.Frame(header, bg="#1e1b4b")
        title_frame.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Icon and title
        title_label = tk.Label(
            title_frame,
            text="🤖 The AGI Assistant",
            font=("Segoe UI", 20, "bold"),
            fg="#ffffff",
            bg="#1e1b4b"
        )
        title_label.pack(side=tk.LEFT, padx=(0, 10))
        
        subtitle_label = tk.Label(
            title_frame,
            text="Desktop AI Dashcam",
            font=("Segoe UI", 12),
            fg="#c7d2fe",
            bg="#1e1b4b"
        )
        subtitle_label.pack(side=tk.LEFT)
        
        # Control buttons
        controls_frame = tk.Frame(header, bg="#1e1b4b")
        controls_frame.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # Modern sleek buttons with refined design
        # Renamed from "Start Observing" to "Start Monitoring" - for monitoring/recording only
        self.start_button = RoundedButton(
            controls_frame,
            text="📹 Start Monitoring",
            command=self._toggle_monitoring,
            width=170,
            height=42,
            gradient_colors=["#0ea5e9", "#3b82f6"],  # Modern blue gradient
            hover_gradient=["#38bdf8", "#60a5fa"],
            text_color="#ffffff",
            font=("Segoe UI", 10, "bold"),
            corner_radius=10,
            shadow=True,
            border_width=0
        )
        self.start_button.pack(side=tk.LEFT, padx=6)
        
        # Activate AI button
        self.activate_ai_button = RoundedButton(
            controls_frame,
            text="🎤 Activate AI",
            command=self._activate_ai_silently,
            width=155,
            height=42,
            gradient_colors=["#8b5cf6", "#7c3aed"],  # Purple gradient
            hover_gradient=["#a78bfa", "#9333ea"],
            text_color="#ffffff",
            font=("Segoe UI", 10, "bold"),
            corner_radius=10,
            shadow=True,
            border_width=0
        )
        self.activate_ai_button.pack(side=tk.LEFT, padx=6)
        
        # Learn Workflow button - runs integrated_automation.py directly
        self.learn_workflow_button = RoundedButton(
            controls_frame,
            text="📚 Learn Workflow",
            command=self._learn_workflow_direct,
            width=160,
            height=42,
            gradient_colors=["#10b981", "#059669"],  # Green gradient
            hover_gradient=["#34d399", "#10b981"],
            text_color="#ffffff",
            font=("Segoe UI", 10, "bold"),
            corner_radius=10,
            shadow=True,
            border_width=0
        )
        self.learn_workflow_button.pack(side=tk.LEFT, padx=6)
        
        settings_button = RoundedButton(
            controls_frame,
            text="⚙️ Settings",
            command=self._show_settings,
            width=135,
            height=42,
            gradient_colors=["#64748b", "#475569"],  # Slate gray gradient
            hover_gradient=["#94a3b8", "#64748b"],
            text_color="#ffffff",
            font=("Segoe UI", 10),
            corner_radius=10,
            shadow=True,
            border_width=0
        )
        settings_button.pack(side=tk.LEFT, padx=6)
        
        # Track AI activation state
        self.ai_activated = False
        self.ai_thread = None
        self.ai_process = None  # Store subprocess to be able to terminate it
        
        # Track recording states (automatic when observing)
        self.is_recording_audio = False
        self.is_recording_screen = False
        self.is_auto_screenshotting = False
        self.audio_recording_thread = None
        self.screen_recording_thread = None
        self.screenshot_thread = None
        self.audio_frames = []
        self.screen_frames = []
        
        # Initialize directories
        self.screenshots_dir = self.data_dir / "screenshots"
        self.audio_dir = self.data_dir / "audio"
        self.recordings_dir = self.data_dir / "recordings"
        self.screenshots_dir.mkdir(parents=True, exist_ok=True)
        self.audio_dir.mkdir(parents=True, exist_ok=True)
        self.recordings_dir.mkdir(parents=True, exist_ok=True)
    
    def _setup_status_panel(self, parent):
        """Setup status panel"""
        panel = tk.LabelFrame(
            parent,
            text="Status",
            font=("Segoe UI", 11, "bold"),
            fg="#00d4ff",
            bg="#1a1a1a",
            relief=tk.FLAT,
            borderwidth=1,
            padx=15,
            pady=10
        )
        panel.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = tk.Label(
            panel,
            text="● Stopped",
            font=("Segoe UI", 12),
            fg="#ff4444",
            bg="#1a1a1a"
        )
        self.status_label.pack(anchor=tk.W, pady=5)
    
    def _setup_metrics_panel(self, parent):
        """Setup metrics panel"""
        panel = tk.LabelFrame(
            parent,
            text="Metrics",
            font=("Segoe UI", 11, "bold"),
            fg="#00d4ff",
            bg="#1a1a1a",
            relief=tk.FLAT,
            borderwidth=1,
            padx=15,
            pady=10
        )
        panel.pack(fill=tk.X, pady=(0, 10))
        
        self.metrics_status_label = tk.Label(
            panel,
            text="Status: Not Observing",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#1a1a1a"
        )
        self.metrics_status_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.metrics_text = tk.Text(
            panel,
            height=8,
            font=("Consolas", 9),
            bg="#0d0d0d",
            fg="#00ff88",
            relief=tk.FLAT,
            borderwidth=0,
            wrap=tk.WORD
        )
        self.metrics_text.pack(fill=tk.BOTH, expand=True)
        self.metrics_text.insert("1.0", "Click 'Start Observing' to begin!\n\n")
        self.metrics_text.insert(tk.END, "Screenshots: 0\n")
        self.metrics_text.insert(tk.END, "Events: 0\n")
        self.metrics_text.insert(tk.END, "Transcriptions: 0\n")
        self.metrics_text.insert(tk.END, "Patterns: 0\n")
        self.metrics_text.config(state=tk.DISABLED)
    
    def _setup_ai_understanding_panel(self, parent):
        """Setup AI understanding panel"""
        panel = tk.LabelFrame(
            parent,
            text="AI Understanding",
            font=("Segoe UI", 11, "bold"),
            fg="#00d4ff",
            bg="#1a1a1a",
            relief=tk.FLAT,
            borderwidth=1,
            padx=15,
            pady=10
        )
        panel.pack(fill=tk.BOTH, expand=True)
        
        # Real-time click tracker (shown when learning)
        self.click_tracker_frame = tk.Frame(panel, bg="#1a1a1a")
        self.click_tracker_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.click_tracker_label = tk.Label(
            self.click_tracker_frame,
            text="",
            font=("Consolas", 9),
            fg="#00ff88",
            bg="#1a1a1a",
            anchor=tk.W
        )
        self.click_tracker_label.pack(fill=tk.X)
        self.click_tracker_label.pack_forget()  # Hide initially
        
        self.ai_text = scrolledtext.ScrolledText(
            panel,
            height=12,
            font=("Segoe UI", 9),
            bg="#0d0d0d",
            fg="#ffffff",
            relief=tk.FLAT,
            borderwidth=0,
            wrap=tk.WORD
        )
        self.ai_text.pack(fill=tk.BOTH, expand=True)
        
        initial_text = """Waiting for observation to start...

Click 'Start Observing' to begin tracking:
• Screen activity
• Mouse clicks & movements
• Keyboard input
• Window focus changes
• Voice commands

The AI will learn your patterns and suggest automations!"""
        self.ai_text.insert("1.0", initial_text)
        self.ai_text.config(state=tk.DISABLED)
        
        # Track recent clicks for display
        self.recent_clicks = []
    
    def _setup_workflows_panel(self, parent):
        """Setup detected workflows panel"""
        panel = tk.LabelFrame(
            parent,
            text="Detected Workflows",
            font=("Segoe UI", 11, "bold"),
            fg="#00d4ff",
            bg="#1a1a1a",
            relief=tk.FLAT,
            borderwidth=1,
            padx=15,
            pady=10
        )
        panel.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Workflow list with scrollbar
        list_frame = tk.Frame(panel, bg="#1a1a1a")
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.workflows_listbox = tk.Listbox(
            list_frame,
            font=("Segoe UI", 10),
            bg="#0d0d0d",
            fg="#ffffff",
            selectbackground="#00d4ff",
            selectforeground="#000000",
            relief=tk.FLAT,
            borderwidth=0,
            yscrollcommand=scrollbar.set
        )
        self.workflows_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.workflows_listbox.yview)
        
        # Buttons
        buttons_frame = tk.Frame(panel, bg="#1a1a1a")
        buttons_frame.pack(fill=tk.X, pady=(10, 0))
        
        execute_button = RoundedButton(
            buttons_frame,
            text="▶ Execute Selected",
            command=self._execute_selected_workflow,
            width=165,
            height=38,
            gradient_colors=["#0ea5e9", "#3b82f6"],
            hover_gradient=["#38bdf8", "#60a5fa"],
            text_color="#ffffff",
            font=("Segoe UI", 9, "bold"),
            corner_radius=10,
            shadow=True
        )
        execute_button.pack(side=tk.LEFT, padx=5)
        
        refresh_button = RoundedButton(
            buttons_frame,
            text="🔄 Refresh Now",
            command=lambda: self._load_workflows(show_notification=True),
            width=145,
            height=38,
            gradient_colors=["#64748b", "#475569"],
            hover_gradient=["#94a3b8", "#64748b"],
            text_color="#ffffff",
            font=("Segoe UI", 9),
            corner_radius=10,
            shadow=True
        )
        refresh_button.pack(side=tk.LEFT, padx=5)
        
        # Auto-refresh indicator
        self.auto_refresh_indicator = tk.Label(
            buttons_frame,
            text="🔄 Auto-refresh: ON" if self.settings_manager.get("auto_refresh_workflows", True) else "⏸ Auto-refresh: OFF",
            font=("Segoe UI", 9),
            fg="#888888",
            bg="#1a1a1a"
        )
        self.auto_refresh_indicator.pack(side=tk.LEFT, padx=10)
        
        details_button = RoundedButton(
            buttons_frame,
            text="ℹ️ Details",
            command=self._show_workflow_details,
            width=125,
            height=38,
            gradient_colors=["#64748b", "#475569"],
            hover_gradient=["#94a3b8", "#64748b"],
            text_color="#ffffff",
            font=("Segoe UI", 9),
            corner_radius=10,
            shadow=True
        )
        details_button.pack(side=tk.LEFT, padx=5)
    
    def _setup_automation_panel(self, parent):
        """Setup automation panel"""
        panel = tk.LabelFrame(
            parent,
            text="Automation",
            font=("Segoe UI", 11, "bold"),
            fg="#00d4ff",
            bg="#1a1a1a",
            relief=tk.FLAT,
            borderwidth=1,
            padx=15,
            pady=10
        )
        panel.pack(fill=tk.BOTH, expand=True)
        
        # Progress bar
        self.progress_label = tk.Label(
            panel,
            text="Start observing to detect workflows for automation.",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#1a1a1a"
        )
        self.progress_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.progress_bar = ttk.Progressbar(
            panel,
            mode='determinate',
            length=400
        )
        self.progress_bar.pack(fill=tk.X, pady=(0, 10))
        
        # Status text
        self.automation_status_text = scrolledtext.ScrolledText(
            panel,
            height=8,
            font=("Consolas", 9),
            bg="#0d0d0d",
            fg="#00ff88",
            relief=tk.FLAT,
            borderwidth=0,
            wrap=tk.WORD
        )
        self.automation_status_text.pack(fill=tk.BOTH, expand=True)
        self.automation_status_text.insert("1.0", "Ready to execute workflows...\n")
        self.automation_status_text.config(state=tk.DISABLED)
        
        # Control buttons
        controls_frame = tk.Frame(panel, bg="#1a1a1a")
        controls_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.stop_button = tk.Button(
            controls_frame,
            text="🛑 Stop",
            font=("Segoe UI", 10),
            bg="#ff4444",
            fg="#ffffff",
            activebackground="#cc3333",
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2",
            command=self._stop_automation,
            state=tk.DISABLED
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)
    
    def _toggle_monitoring(self):
        """Toggle monitoring/recording mode - screenshots, audio, screen recording only (no workflow learning)"""
        self.is_observing = not self.is_observing
        
        if self.is_observing:
            # Start monitoring/recording only
            self.start_button.config(text="⏸ Stop Monitoring", bg="#ef4444")
            self.start_button.update_idletasks()
            self.status_label.config(text="● Monitoring...", fg="#00ff88")
            self.metrics_status_label.config(text="Status: Monitoring", fg="#00ff88")
            # Reset metrics when starting a new monitoring session
            self._reset_metrics_for_new_session()
            self._update_ai_text("📹 Monitoring mode started! Recording screenshots, audio, and screen.")
            self._update_automation_status("📹 Monitoring mode active - recording in progress\n")
            
            # Automatically start screenshots, audio recording, and screen recording
            self._start_auto_screenshots()
            self._start_audio_recording()
            self._start_screen_recording()
            
        else:
            # Stop monitoring
            self._stop_monitoring()
    
    def _stop_monitoring(self):
        """Stop monitoring/recording"""
        self.is_observing = False
        
        # Stop all automatic recordings
        self._stop_auto_screenshots()
        self._stop_audio_recording()
        self._stop_screen_recording()
        
        # Update UI
        self.start_button.config(text="📹 Start Monitoring", bg="#0ea5e9")
        self.start_button.update_idletasks()
        self.status_label.config(text="● Ready", fg="#00ff88")
        self.metrics_status_label.config(text="Status: Ready", fg="#00ff88")
        self._update_ai_text("🛑 Monitoring stopped.")
        self._update_automation_status("🛑 Monitoring stopped\n")
        
        # Update metrics display
        self.root.after(0, self._update_metrics_display)
    
    def _start_integrated_automation_process(self):
        """Start integrated_automation.py in GUI mode as subprocess"""
        try:
            import subprocess
            import sys
            import os
            
            # Get the path to integrated_automation.py
            script_path = Path(__file__).parent / "integrated_automation.py"
            if not script_path.exists():
                self.root.after(0, lambda: messagebox.showerror("Error", f"integrated_automation.py not found at {script_path}"))
                return
            
            # Remove control file if it exists
            control_file = self.data_dir / "gui_learning_control.txt"
            if control_file.exists():
                control_file.unlink()
            
            # Start the subprocess with unbuffered output
            python_exe = sys.executable
            env = os.environ.copy()
            env['PYTHONUNBUFFERED'] = '1'  # Force unbuffered output
            
            self.automation_process = subprocess.Popen(
                [python_exe, "-u", str(script_path), "--gui-mode"],  # -u flag for unbuffered
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,  # Combine stderr with stdout to capture all output
                text=True,
                bufsize=0,  # Unbuffered
                universal_newlines=True,
                env=env
            )
            
            # Start thread to monitor process output
            self.process_monitor_thread = threading.Thread(
                target=self._monitor_automation_process,
                daemon=True
            )
            self.process_monitor_thread.start()
            
            # Start thread to monitor status file (backup method if subprocess output fails)
            self.status_monitor_thread = threading.Thread(
                target=self._monitor_status_file,
                daemon=True
            )
            self.status_monitor_thread.start()
            
            # Update UI
            self.root.after(0, lambda: self._update_ai_text("👀 integrated_automation.py is running and learning your actions..."))
            self.root.after(0, lambda: self._update_automation_status("✅ integrated_automation.py started - all actions will be tracked!\n"))
            
            print(f"✅ Started integrated_automation.py (PID: {self.automation_process.pid})")
            
        except Exception as e:
            import traceback
            error_msg = f"❌ Failed to start integrated_automation.py: {e}\n{traceback.format_exc()}"
            print(error_msg)
            self.root.after(0, lambda: self._update_ai_text(error_msg))
            self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to start integrated_automation.py: {e}"))
            self.is_observing = False
    
    def _monitor_automation_process(self):
        """Monitor the integrated_automation.py subprocess output"""
        try:
            if not hasattr(self, 'automation_process') or not self.automation_process:
                print("⚠️ No automation process to monitor")
                return
            
            # Use the current event count from metrics, don't start from 0
            event_count = max(self.metrics.get('events', 0), 0)
            import sys
            import queue
            import threading
            
            # Create a queue to collect output lines
            output_queue = queue.Queue()
            
            def enqueue_output(pipe, queue):
                """Helper function to read from pipe and put in queue"""
                try:
                    # Use errors='replace' to handle Unicode encoding issues
                    for line in iter(pipe.readline, ''):
                        if line:
                            # Decode with error handling for Unicode issues
                            try:
                                if isinstance(line, bytes):
                                    line = line.decode('utf-8', errors='replace')
                                queue.put(line)
                            except Exception as decode_error:
                                # If decoding fails, try with replace
                                try:
                                    if isinstance(line, bytes):
                                        line = line.decode('utf-8', errors='ignore')
                                    queue.put(line)
                                except:
                                    # Skip problematic lines
                                    pass
                        else:
                            break
                except Exception as e:
                    # Only log non-Unicode errors (Unicode errors are expected and handled)
                    if 'codec' not in str(e).lower() and 'unicode' not in str(e).lower() and 'charmap' not in str(e).lower():
                        print(f"⚠️ Error reading from pipe: {e}")
                finally:
                    try:
                        pipe.close()
                    except:
                        pass
            
            # Start threads to read stdout
            stdout_thread = threading.Thread(target=enqueue_output, args=(self.automation_process.stdout, output_queue), daemon=True)
            stdout_thread.start()
            
            print(f"✅ Started monitoring subprocess (PID: {self.automation_process.pid})")
            
            # Read output from queue
            while self.is_observing:
                try:
                    # Check if process is still running
                    if self.automation_process.poll() is not None:
                        # Process has ended, read remaining output
                        print("⚠️ Process ended, reading remaining output...")
                        break
                    
                    # Try to get a line from the queue (with timeout)
                    try:
                        line = output_queue.get(timeout=0.5)
                        line = line.strip()
                        
                        if line:
                            print(f"[integrated_automation.py] {line}")
                            sys.stdout.flush()
                            
                            # Update events count in real-time when actions are learned
                            if "Learned:" in line or "👀 Learned:" in line or "Learned" in line:
                                event_count += 1
                                # Always use the maximum value (don't reset to lower values)
                                current_events = self.metrics.get('events', 0)
                                if event_count > current_events:
                                    self.metrics["events"] = event_count
                                    # Force immediate update
                                    self.root.after(0, lambda e=event_count: self._force_update_metrics(e, self.metrics.get("patterns", 0)))
                                    self.root.after(0, self._update_metrics_display)
                                
                                # Update click tracker
                                if hasattr(self, 'recent_clicks'):
                                    # Extract the action from the line
                                    action = line.replace("👀 Learned: ", "").replace("Learned: ", "").strip()
                                    if action and not action.startswith("📊"):
                                        self.recent_clicks.append(action)
                                        if len(self.recent_clicks) > 5:
                                            self.recent_clicks.pop(0)
                                        
                                        # Update click tracker display
                                        click_display = f"Last: {self.recent_clicks[-1] if self.recent_clicks else 'None'} | Total: {event_count} actions"
                                        self.root.after(0, lambda cd=click_display: self.click_tracker_label.config(text=cd))
                            
                            elif "Listeners started" in line:
                                self.root.after(0, lambda: self._update_automation_status("✅ Listeners started - all clicks will be tracked!\n"))
                            
                            elif "Learned" in line and "actions" in line and "so far" not in line:
                                # Extract number of actions learned from summary
                                import re
                                match = re.search(r'(\d+)\s+actions', line)
                                if match:
                                    count = int(match.group(1))
                                    if count > event_count:
                                        event_count = count
                                        self.metrics["events"] = count
                                        self.root.after(0, self._update_metrics_display)
                            
                            elif "Workflow saved:" in line or "✅ Workflow saved:" in line:
                                # Workflow was saved, reload workflows and analyze
                                self.root.after(500, lambda: self._load_workflows(show_notification=True))
                                self.root.after(1500, lambda: self._analyze_latest_workflow())
                    
                    except queue.Empty:
                        # No output available, continue
                        continue
                
                except Exception as e:
                    print(f"⚠️ Error processing output: {e}")
                    import traceback
                    traceback.print_exc()
                    time.sleep(0.5)
                    continue
            
            # Process has ended - read any remaining output from queue
            print("📥 Reading remaining output from queue...")
            remaining_lines = []
            timeout_count = 0
            while timeout_count < 10:  # Wait up to 5 seconds for remaining output
                try:
                    line = output_queue.get(timeout=0.5)
                    if line:
                        remaining_lines.append(line.strip())
                        if "Learned:" in line:
                            event_count += 1
                    timeout_count = 0
                except queue.Empty:
                    timeout_count += 1
                    if timeout_count >= 2:  # No output for 1 second, probably done
                        break
            
            # Process remaining lines
            for line in remaining_lines:
                print(f"[integrated_automation.py] {line}")
                if "Learned:" in line:
                    event_count += 1
            
            # Wait for stdout thread to finish
            stdout_thread.join(timeout=2)
            
            # Get final return code
            return_code = self.automation_process.returncode
            
            # Store final event count (only update if higher than current)
            current_events = self.metrics.get('events', 0)
            if event_count > current_events:
                self.metrics["events"] = event_count
                print(f"📊 Final event count: {event_count}")
            self.root.after(0, self._update_metrics_display)
            
            # After process ends, reload workflows and analyze if any actions were learned
            if event_count > 0:
                print(f"✅ Process completed with {event_count} events. Reloading workflows...")
                self.root.after(500, lambda: self._load_workflows(show_notification=True))
                self.root.after(2000, lambda: self._analyze_latest_workflow())
            else:
                print("⚠️ No events were captured. Check if integrated_automation.py is outputting correctly.")
            
            if return_code != 0 and self.is_observing:
                print(f"⚠️ integrated_automation.py exited with code {return_code}")
                
        except Exception as e:
            import traceback
            print(f"⚠️ Error monitoring process: {e}\n{traceback.format_exc()}")
    
    def _monitor_status_file(self):
        """Monitor status file as backup method to track events"""
        status_file = self.data_dir / "gui_learning_status.json"
        last_event_count = 0
        check_count = 0
        action_types_seen = set()  # Track unique action types for patterns
        
        print(f"📊 Starting status file monitor. File path: {status_file}")
        
        # Continue monitoring for a while even after learning stops (to catch saved workflows)
        max_checks_after_stop = 60  # 60 seconds after stop
        
        while self.is_observing or check_count < max_checks_after_stop:
            try:
                if not self.is_observing:
                    check_count += 1
                
                if status_file.exists():
                    import json
                    try:
                        status_data = json.loads(status_file.read_text())
                        event_count = status_data.get("event_count", 0)
                        
                        # Track action types for patterns
                        if "last_action" in status_data and status_data["last_action"]:
                            action = status_data["last_action"]
                            if "Click" in action:
                                action_types_seen.add("click")
                            elif "Type" in action:
                                action_types_seen.add("type")
                            elif "Press" in action:
                                action_types_seen.add("press")
                            elif "Scroll" in action:
                                action_types_seen.add("scroll")
                        
                        # Only update if count increased (never decrease events)
                        if event_count != last_event_count and event_count > last_event_count:
                            # Always use maximum event count (never reset to lower values)
                            current_events = self.metrics.get('events', 0)
                            if event_count > current_events:
                                self.metrics["events"] = event_count
                                last_event_count = event_count
                                
                                # Calculate patterns based on unique action types and event count
                                if event_count > 0:
                                    # Patterns = number of unique action types (minimum 1 if events > 0)
                                    patterns = max(1, len(action_types_seen))
                                    # Cap at reasonable maximum based on event count
                                    if event_count >= 50:
                                        patterns = min(patterns, 8)
                                    elif event_count >= 20:
                                        patterns = min(patterns, 6)
                                    else:
                                        patterns = min(patterns, 4)
                                    self.metrics["patterns"] = patterns
                                
                                # Force immediate GUI update
                                current_patterns = self.metrics.get("patterns", 0)
                                self.root.after(0, lambda e=event_count, p=current_patterns: self._force_update_metrics(e, p))
                            elif event_count == last_event_count:
                                # Count didn't change, but update display periodically
                                last_event_count = event_count
                            
                            # Update click tracker if last action available
                            if "last_action" in status_data and status_data["last_action"]:
                                if hasattr(self, 'recent_clicks'):
                                    action = status_data["last_action"]
                                    # Only add if it's a new action (avoid duplicates)
                                    if not self.recent_clicks or self.recent_clicks[-1] != action:
                                        self.recent_clicks.append(action)
                                        if len(self.recent_clicks) > 5:
                                            self.recent_clicks.pop(0)
                                        click_display = f"Last: {self.recent_clicks[-1] if self.recent_clicks else 'None'} | Total: {event_count} actions"
                                        self.root.after(0, lambda cd=click_display: self.click_tracker_label.config(text=cd))
                        # Update display periodically even if count didn't change (but less frequently)
                        if check_count % 50 == 0:  # Every 50 checks (~5 seconds while learning)
                            self.root.after(0, self._update_metrics_display)
                        
                        # Check if workflow was saved
                        if status_data.get("status") == "saved":
                            workflow_name = status_data.get("workflow_name", "Unknown")
                            print(f"✅ Workflow saved detected in status file: {workflow_name}")
                            # Reset action types for next workflow
                            action_types_seen = set()
                            self.root.after(500, lambda: self._load_workflows(show_notification=True))
                            self.root.after(1500, lambda: self._analyze_latest_workflow())
                            check_count = max_checks_after_stop  # Stop monitoring
                    except json.JSONDecodeError:
                        # File might be partially written, skip this iteration
                        pass
                    except Exception as e:
                        print(f"⚠️ Error reading status file: {e}")
                else:
                    # File doesn't exist yet - this is normal at startup
                    if check_count == 0:
                        print(f"📊 Status file does not exist yet: {status_file}")
                
                # Check more frequently while learning (every 0.1 seconds for real-time updates), less frequently after stop
                if self.is_observing:
                    time.sleep(0.1)  # Check every 0.1 seconds while learning for real-time updates
                else:
                    time.sleep(1)  # Check every 1 second after learning stops
                    
            except Exception as e:
                print(f"⚠️ Error in status file monitor: {e}")
                import traceback
                traceback.print_exc()
                time.sleep(1)
                continue
        
        print("📊 Status file monitor stopped")
    
    def _start_workflow_monitor(self):
        """Monitor for new workflow files and reload them"""
        if hasattr(self, 'workflow_monitor_thread') and self.workflow_monitor_thread.is_alive():
            return
        
        self.workflow_monitor_thread = threading.Thread(
            target=self._monitor_workflow_files,
            daemon=True
        )
        self.workflow_monitor_thread.start()
    
    def _monitor_workflow_files(self):
        """Monitor for new workflow files and reload workflows"""
        # Use executor.data_dir (the correct directory) instead of self.data_dir
        data_dir = self.executor.data_dir
        known_files = set()
        last_reload_time = 0
        check_count = 0
        
        # Initialize known files - sync with self.known_workflow_files
        try:
            # Use the same logic as _update_known_workflow_files to be consistent
            for yaml_file in data_dir.glob("learned_actions_*.yaml"):
                known_files.add(yaml_file.name)
            for yaml_file in data_dir.glob("learned_actions_*.element_based.yaml"):
                known_files.add(yaml_file.name)
            for json_file in data_dir.glob("learned_actions_*.json"):
                # Only add JSON if YAML version doesn't exist (same logic as _update_known_workflow_files)
                yaml_version = json_file.with_suffix('.yaml')
                element_based_yaml = json_file.with_suffix('.element_based.yaml')
                if not yaml_version.exists() and not element_based_yaml.exists():
                    known_files.add(json_file.name)
            
            # Sync with self.known_workflow_files
            self.known_workflow_files = known_files.copy()
            print(f"📋 Workflow monitor initialized with {len(known_files)} known files")
        except Exception as e:
            print(f"⚠️ Error initializing workflow monitor: {e}")
        
        # Continue monitoring even after learning stops (for a while) to catch saved workflows
        monitor_duration = 0
        max_monitor_duration = 90  # Monitor for 90 seconds after learning stops (increased from 60)
        
        while self.is_observing or monitor_duration < max_monitor_duration:
            try:
                check_count += 1
                
                # Check for new workflow files - use same logic as _load_workflows
                current_files = set()
                file_times = {}
                
                # Check YAML files (primary format)
                for yaml_file in data_dir.glob("learned_actions_*.yaml"):
                    current_files.add(yaml_file.name)
                    file_times[yaml_file.name] = yaml_file.stat().st_mtime
                
                for yaml_file in data_dir.glob("learned_actions_*.element_based.yaml"):
                    current_files.add(yaml_file.name)
                    file_times[yaml_file.name] = yaml_file.stat().st_mtime
                
                # Check JSON files (only if YAML doesn't exist)
                for json_file in data_dir.glob("learned_actions_*.json"):
                    yaml_version = json_file.with_suffix('.yaml')
                    element_based_yaml = json_file.with_suffix('.element_based.yaml')
                    if not yaml_version.exists() and not element_based_yaml.exists():
                        current_files.add(json_file.name)
                        file_times[json_file.name] = json_file.stat().st_mtime
                
                # Detect new files or modified files
                new_files = current_files - known_files
                modified_files = []
                
                # Check for recently modified files (within last 10 seconds)
                current_time = time.time()
                for filename in current_files & known_files:
                    if filename in file_times:
                        file_time = file_times[filename]
                        # File was modified in the last 10 seconds
                        if current_time - file_time < 10 and file_time > last_reload_time:
                            modified_files.append(filename)
                
                if new_files or modified_files:
                    print(f"🆕 Detected {len(new_files)} new workflow file(s)")
                    # Update known_files
                    known_files = current_files.copy()
                    
                    # Reload workflows in GUI immediately
                    self.root.after(0, lambda: self._load_workflows(show_notification=True))
                    # Also trigger analysis after a short delay
                    self.root.after(2000, lambda: self._analyze_latest_workflow())
                    last_reload_time = current_time
                    monitor_duration = 0  # Reset monitor duration when new files detected
                    # Also update metrics display
                    self.root.after(0, self._update_metrics_display)
                else:
                    # Check if files were deleted (current_files < known_files)
                    deleted_files = known_files - current_files
                    if deleted_files:
                        known_files = current_files.copy()
                        # Silent reload to reflect deletions
                        self.root.after(0, lambda: self._load_workflows(show_notification=False))
                
                if not self.is_observing:
                    monitor_duration += 1
                    # When stopped, check more aggressively for saved workflows
                    # Check every 2 seconds for the first 30 seconds, then every 5 seconds
                    check_interval = 2 if monitor_duration < 15 else 5
                    if monitor_duration % check_interval == 0:
                        # Force a reload check even if no files detected (workflow might be saving)
                        # Compare current files with known_workflow_files to detect new ones
                        new_files_check = current_files - self.known_workflow_files
                        if new_files_check:
                            print(f"🆕 Found {len(new_files_check)} new workflow file(s)")
                            self.root.after(0, lambda: self._load_workflows(show_notification=True))
                        else:
                            # Silent reload to catch any changes (no logging)
                            self.root.after(0, lambda: self._load_workflows(show_notification=False))
                
                # Check more frequently while learning, less frequently after stop
                if self.is_observing:
                    time.sleep(0.5)  # Check every 0.5 seconds while learning
                else:
                    time.sleep(1)  # Check every 1 second after learning stops
                
            except Exception as e:
                print(f"⚠️ Error monitoring workflow files: {e}")
                import traceback
                traceback.print_exc()
                time.sleep(2)
        
        print("📋 Workflow monitor stopped")
    
    def _on_mouse_click(self, x, y, button, pressed):
        """Handle mouse clicks during learning - matches integrated_automation.py"""
        # Only process when button is pressed (not released) and learning is active
        if not pressed:
            return
            
        # Check if learning is active
        if not hasattr(self, 'integrated_automation') or not self.integrated_automation:
            return
            
        if not self.integrated_automation.learning:
            return
        
        # Exclude clicks within the GUI window bounds (to avoid recording button clicks)
        try:
            # Get GUI window position and size (use rootx/rooty for absolute screen coordinates)
            gui_x = self.root.winfo_rootx()
            gui_y = self.root.winfo_rooty()
            gui_width = self.root.winfo_width()
            gui_height = self.root.winfo_height()
            
            # Check if click is within GUI window bounds
            is_in_gui = (gui_x <= x <= gui_x + gui_width and 
                        gui_y <= y <= gui_y + gui_height)
            
            if is_in_gui:
                # Click is within GUI window - ignore it (don't record as learned action)
                # Only log first few for debugging
                if len(self.integrated_automation.learned_actions) < 3:
                    print(f"🔍 [DEBUG] Click filtered (within GUI window at {x}, {y})")
                return
            else:
                # Click is outside GUI - will be captured (including minimize/close buttons)
                # Log for debugging to verify window control clicks are detected
                if len(self.integrated_automation.learned_actions) < 5:
                    print(f"🔍 [DEBUG] Click outside GUI at ({x}, {y}) - WILL BE CAPTURED")
        except Exception as e:
            # If we can't get window bounds, continue (better to record than miss)
            print(f"⚠️ [DEBUG] Window bounds check error: {e} - continuing to capture click")
            pass
        
        # Record the click action - ALL clicks outside GUI window are recorded
        # This includes minimize buttons, close buttons, taskbar clicks, etc.
        action = f"Click {button.name} at ({x}, {y})"
        self.integrated_automation.learned_actions.append(action)
        self.metrics["events"] = len(self.integrated_automation.learned_actions)
        
        # Always log clicks for debugging (helps verify minimize/close clicks are captured)
        # Check if this might be a window control button (top-right corner area)
        import pyautogui as pg
        screen_width, screen_height = pg.size()
        is_window_control = (x > screen_width - 150 and y < 50)  # Top-right corner area
        
        if is_window_control:
            print(f"🪟 Captured window control: {action} (Total: {len(self.integrated_automation.learned_actions)} actions)")
        elif len(self.integrated_automation.learned_actions) <= 10:
            print(f"✅ Captured: {action} (Total: {len(self.integrated_automation.learned_actions)} actions)")
        elif len(self.integrated_automation.learned_actions) % 5 == 0:
            print(f"✅ Captured: {action} (Total: {len(self.integrated_automation.learned_actions)} actions)")
        
        # Track recent clicks (keep last 5)
        if not hasattr(self, 'recent_clicks'):
            self.recent_clicks = []
        self.recent_clicks.append(f"Click {button.name} at ({x}, {y})")
        if len(self.recent_clicks) > 5:
            self.recent_clicks.pop(0)
        
        # Update click tracker display
        if hasattr(self, 'click_tracker_label'):
            click_display = f"Last: {self.recent_clicks[-1]} | Total: {len(self.integrated_automation.learned_actions)} clicks"
            self.root.after(0, lambda cd=click_display: self.click_tracker_label.config(text=cd))
        
        # Update metrics display
        self.root.after(0, self._update_metrics_display)
        
        # Also update status file for monitoring
        if hasattr(self.integrated_automation, '_update_status_file'):
            try:
                self.integrated_automation._update_status_file()
            except:
                pass
    
    def _on_mouse_scroll(self, x, y, dx, dy):
        """Handle mouse scrolls during learning - matches integrated_automation.py"""
        # Check if learning is active
        if not hasattr(self, 'integrated_automation') or not self.integrated_automation:
            return
            
        if not self.integrated_automation.learning:
            return
        
        # Exclude scrolls within the GUI window bounds
        try:
            # Use rootx/rooty for absolute screen coordinates
            gui_x = self.root.winfo_rootx()
            gui_y = self.root.winfo_rooty()
            gui_width = self.root.winfo_width()
            gui_height = self.root.winfo_height()
            
            if (gui_x <= x <= gui_x + gui_width and 
                gui_y <= y <= gui_y + gui_height):
                # Scroll is within GUI window - ignore it
                return
        except Exception:
            pass
        
        # Record the scroll action
        direction = "up" if dy > 0 else "down"
        action = f"Scroll {direction} at ({x}, {y})"
        self.integrated_automation.learned_actions.append(action)
        self.metrics["events"] = len(self.integrated_automation.learned_actions)
        
        # Log first few actions for debugging
        if len(self.integrated_automation.learned_actions) <= 5:
            print(f"✅ Captured: {action} (Total: {len(self.integrated_automation.learned_actions)} actions)")
        
        # Update metrics display
        self.root.after(0, self._update_metrics_display)
        
        # Also update status file for monitoring
        if hasattr(self.integrated_automation, '_update_status_file'):
            try:
                self.integrated_automation._update_status_file()
            except:
                pass
    
    def _on_key_press(self, key):
        """Handle key presses during learning - matches integrated_automation.py"""
        # Check if learning is active
        if not hasattr(self, 'integrated_automation') or not self.integrated_automation:
            return
            
        if not self.integrated_automation.learning:
            return
        
        try:
            if hasattr(key, 'char') and key.char:
                action = f"Type '{key.char}'"
            else:
                action = f"Press {key.name}"
            
            # Record the key action
            self.integrated_automation.learned_actions.append(action)
            self.metrics["events"] = len(self.integrated_automation.learned_actions)
            
            # Log first few actions for debugging
            if len(self.integrated_automation.learned_actions) <= 5:
                print(f"✅ Captured: {action} (Total: {len(self.integrated_automation.learned_actions)} actions)")
            
            # Update metrics display
            self.root.after(0, self._update_metrics_display)
            
            # Also update status file for monitoring
            if hasattr(self.integrated_automation, '_update_status_file'):
                try:
                    self.integrated_automation._update_status_file()
                except:
                    pass
        except Exception as e:
            print(f"⚠️ Key press handler error: {e}")
            import traceback
            traceback.print_exc()
    
    def _on_key_release(self, key):
        """Handle key releases during learning"""
        pass
    
    def _stop_learning(self):
        """Stop learning by stopping the integrated_automation.py subprocess"""
        self.is_observing = False
        # Record when we stopped (to avoid showing "No workflows" too soon)
        self._last_stop_time = time.time()
        
        # Stop all automatic recordings
        self._stop_auto_screenshots()
        self._stop_audio_recording()
        self._stop_screen_recording()
        
        # Stop the integrated_automation.py subprocess
        if hasattr(self, 'automation_process') and self.automation_process:
            try:
                # Create control file to signal stop
                control_file = self.data_dir / "gui_learning_control.txt"
                control_file.parent.mkdir(exist_ok=True)
                control_file.write_text("stop")
                
                # Wait a bit for graceful shutdown
                time.sleep(0.5)
                
                # If still running, terminate
                if self.automation_process.poll() is None:
                    print("🛑 Terminating integrated_automation.py process...")
                    self.automation_process.terminate()
                    
                    # Wait a bit more
                    try:
                        self.automation_process.wait(timeout=2)
                    except subprocess.TimeoutExpired:
                        # Force kill if still running
                        self.automation_process.kill()
                        self.automation_process.wait()
                
                # Clean up control file
                if control_file.exists():
                    control_file.unlink()
                
                print("✅ integrated_automation.py process stopped")
                
            except Exception as e:
                print(f"⚠️ Error stopping process: {e}")
                # Force kill if needed
                try:
                    if hasattr(self, 'automation_process') and self.automation_process:
                        self.automation_process.kill()
                except:
                    pass
        
        # Update UI
        self.start_button.config(text="▶ Start Observing", bg="#0ea5e9")
        self.start_button.update_idletasks()
        self.status_label.config(text="● Ready", fg="#00ff88")
        self.metrics_status_label.config(text="Status: Ready", fg="#00ff88")
        self._update_ai_text("🛑 Learning stopped. Workflows have been saved.")
        
        # Don't reset metrics immediately - wait for workflow to be saved and analyzed
        # Metrics will be reset after workflow analysis completes (see _analyze_latest_workflow)
        self.root.after(0, self._update_metrics_display)
        
        # Reload workflows multiple times to ensure we catch the saved workflow
        # (workflow might be saved with a small delay)
        # Silent reloads - only show notification if new workflows are found
        self.root.after(2000, lambda: self._load_workflows(show_notification=False))
        self.root.after(4000, lambda: self._load_workflows(show_notification=False))
        self.root.after(6000, lambda: self._load_workflows(show_notification=True))
        self.root.after(8000, lambda: self._analyze_latest_workflow())
        self.root.after(10000, lambda: self._load_workflows(show_notification=False))
        self.root.after(15000, lambda: self._load_workflows(show_notification=False))
    
    def _analyze_latest_workflow(self):
        """Analyze the most recently saved workflow and display suggestions/insights"""
        try:
            # Find the most recent workflow file
            workflow_files = []
            for yaml_file in self.data_dir.glob("learned_actions_*.yaml"):
                workflow_files.append((yaml_file.stat().st_mtime, yaml_file))
            for json_file in self.data_dir.glob("learned_actions_*.json"):
                workflow_files.append((json_file.stat().st_mtime, json_file))
            
            if not workflow_files:
                print("⚠️ No workflow files found to analyze")
                return
            
            # Get the most recent file
            latest_file = max(workflow_files, key=lambda x: x[0])[1]
            print(f"📋 Analyzing latest workflow: {latest_file.name}")
            
            # Load the workflow
            workflows = self.executor.load_workflows_from_json()
            if not workflows:
                print("⚠️ No workflows loaded")
                return
            
            # Find the workflow that matches this file
            latest_workflow = None
            for workflow in workflows:
                if 'file_path' in workflow and latest_file.name in workflow['file_path']:
                    latest_workflow = workflow
                    break
            
            # If not found by file_path, get the first one (should be latest)
            if not latest_workflow and workflows:
                latest_workflow = workflows[0]
            
            if not latest_workflow:
                print("⚠️ Could not find workflow to analyze")
                return
            
            # Extract actions from the workflow
            actions = []
            workflow_actions = latest_workflow.get('actions', [])
            
            print(f"📊 Workflow has {len(workflow_actions)} actions, first action type: {type(workflow_actions[0]) if workflow_actions else 'empty'}")
            
            # Handle case where actions might be strings directly
            if workflow_actions and len(workflow_actions) > 0:
                if isinstance(workflow_actions[0], str):
                    # Actions are already strings
                    actions = workflow_actions
                    print(f"📊 Actions are strings, using directly")
                else:
                    # Convert action dicts to string format
                    for action in workflow_actions:
                        if isinstance(action, str):
                            actions.append(action)
                        elif isinstance(action, dict):
                            if action.get('type') == 'click':
                                if 'x' in action and 'y' in action:
                                    actions.append(f"Click {action.get('button', 'left')} at ({action['x']}, {action['y']})")
                                elif 'text' in action:
                                    actions.append(f"Click {action.get('button', 'left')} on '{action['text']}'")
                            elif action.get('type') == 'type':
                                actions.append(f"Type '{action.get('text', '')}'")
                            elif action.get('type') == 'key' or action.get('type') == 'press':
                                actions.append(f"Press {action.get('key', '')}")
                            elif action.get('type') == 'scroll':
                                direction = action.get('direction', 'down')
                                x = action.get('x', '?')
                                y = action.get('y', '?')
                                actions.append(f"Scroll {direction} at ({x}, {y})")
                    print(f"📊 Converted {len(actions)} actions from dicts to strings")
            
            print(f"📊 Extracted {len(actions)} actions from workflow object")
            
            # Always try loading from file directly to ensure we get all actions
            # This is more reliable than relying on the workflow object which may have parsing issues
            file_actions = []
            try:
                if latest_file.suffix == '.json':
                    with open(latest_file, 'r', encoding='utf-8') as f:
                        json_data = json.load(f)
                        print(f"📋 Loaded JSON file directly: {latest_file.name}, type: {type(json_data)}")
                        if isinstance(json_data, list):
                            print(f"📋 JSON contains {len(json_data)} items (list)")
                            # JSON is a list of action strings - use directly
                            file_actions = json_data
                            print(f"✅ Loaded {len(file_actions)} actions directly from JSON file")
                        elif isinstance(json_data, dict):
                            print(f"📋 JSON keys: {list(json_data.keys())}")
                            # JSON is a dict with actions array
                            if 'actions' in json_data:
                                dict_actions = json_data['actions']
                                if isinstance(dict_actions, list):
                                    # Check if they're strings or dicts
                                    if dict_actions and isinstance(dict_actions[0], str):
                                        file_actions = dict_actions
                                    else:
                                        # Convert dicts to strings
                                        for action in dict_actions:
                                            if isinstance(action, str):
                                                file_actions.append(action)
                                            elif isinstance(action, dict):
                                                if action.get('type') == 'click':
                                                    file_actions.append(f"Click {action.get('button', 'left')} at ({action.get('x', 0)}, {action.get('y', 0)})")
                                                elif action.get('type') == 'type':
                                                    file_actions.append(f"Type '{action.get('text', '')}'")
                                                elif action.get('type') == 'key' or action.get('type') == 'press':
                                                    file_actions.append(f"Press {action.get('key', '')}")
                                print(f"✅ Loaded {len(file_actions)} actions from JSON dict")
                            elif 'steps' in json_data:
                                file_actions = json_data['steps']
            except Exception as e:
                print(f"⚠️ Error loading from file: {e}")
            
            # Use file actions if we got more actions from file, or if workflow extraction failed
            if len(file_actions) > len(actions):
                print(f"✅ Using {len(file_actions)} actions from file (more than {len(actions)} from workflow object)")
                actions = file_actions
            elif not actions or len(actions) == 0:
                if file_actions:
                    print(f"✅ Using {len(file_actions)} actions from file (workflow object had none)")
                    actions = file_actions
                elif latest_file.suffix == '.yaml':
                    try:
                        with open(latest_file, 'r') as f:
                            yaml_content = yaml.safe_load(f)
                            if 'steps' in yaml_content:
                                # Convert YAML steps to action strings
                                for step in yaml_content['steps']:
                                    step_type = list(step.keys())[0] if step else None
                                    step_value = step[step_type] if step_type else None
                                    
                                    if step_type == 'click_text':
                                        actions.append(f"Click on '{step_value.get('text', '')}'")
                                    elif step_type == 'click_coordinate':
                                        actions.append(f"Click at ({step_value.get('x', 0)}, {step_value.get('y', 0)})")
                                    elif step_type == 'type_text':
                                        text = step_value.get('text', '') if isinstance(step_value, dict) else step_value
                                        for char in text:
                                            actions.append(f"Type '{char}'")
                                    elif step_type == 'press_key':
                                        key = step_value if isinstance(step_value, str) else step_value.get('key', '')
                                        actions.append(f"Press {key}")
                                    elif step_type == 'scroll':
                                        direction = step_value.get('direction', 'down') if isinstance(step_value, dict) else 'down'
                                        actions.append(f"Scroll {direction}")
                    except Exception as e:
                        print(f"⚠️ Error loading actions from YAML file: {e}")
            
            if actions:
                print(f"📊 Found {len(actions)} actions in workflow")
                # Analyze and display the workflow
                self._analyze_and_display_workflow(latest_workflow, actions)
            else:
                print("⚠️ No actions found in workflow")
                # Don't overwrite with error if we're still loading workflows
                if not hasattr(self, '_last_stop_time') or (time.time() - self._last_stop_time) > 5:
                    self._update_ai_text(f"✅ Workflow saved: {latest_workflow.get('name', 'Unknown')}\n\n⚠️ No actions found to analyze.")
                
        except Exception as e:
            import traceback
            error_msg = f"⚠️ Error analyzing workflow: {e}\n{traceback.format_exc()}"
            print(error_msg)
            # Fix lambda closure - capture error message in variable
            error_text = f"⚠️ Error analyzing workflow: {e}"
            self.root.after(0, lambda et=error_text: self._update_ai_text(et))
        
        # Hide click tracker
        self.click_tracker_label.pack_forget()
        self.recent_clicks = []
    
    def _analyze_and_display_workflow(self, workflow: Dict, actions: List[str]):
        """Analyze workflow with AI and display intelligent insights"""
        if not self.workflow_analyzer:
            # Fallback without AI
            self._update_ai_text(f"✅ Workflow saved: {workflow['name']}\n\n📋 {len(actions)} actions learned.")
            # Reset metrics after workflow is saved (before analysis)
            # Will reset again after analysis completes
            self._reset_metrics_after_workflow()
            return
        
        # Show analyzing message
        self._update_ai_text("🧠 Analyzing workflow with AI...")
        
        # Analyze in background thread
        def analyze_thread():
            try:
                analysis = self.workflow_analyzer.analyze_workflow(actions, workflow.get('name', ''))
                
                # Format AI response - clean and concise
                description = analysis.get('description', 'No description available')
                if len(description) > 150:
                    description = description[:147] + "..."
                
                ai_response = f"✅ Workflow Saved: {workflow['name']}\n\n"
                ai_response += f"📊 {description}\n\n"
                
                # Format suggestions (max 3)
                suggestions = analysis.get('suggestions', [])[:3]
                if suggestions:
                    ai_response += "💡 Suggestions:\n"
                    for i, suggestion in enumerate(suggestions, 1):
                        # Remove any duplicate emojis and clean
                        clean_suggestion = suggestion.strip()
                        if not clean_suggestion.startswith("💡"):
                            clean_suggestion = f"• {clean_suggestion}"
                        ai_response += f"  {clean_suggestion}\n"
                
                # Format insights (max 2)
                insights = analysis.get('insights', [])[:2]
                if insights:
                    ai_response += "\n🔍 Insights:\n"
                    for insight in insights:
                        clean_insight = insight.strip()
                        if not clean_insight.startswith("📊") and not clean_insight.startswith("🔍"):
                            clean_insight = f"• {clean_insight}"
                        ai_response += f"  {clean_insight}\n"
                
                # Add workflow type if available
                if analysis.get('workflow_type'):
                    ai_response += f"\n🏷️ Type: {analysis['workflow_type']}"
                
                # Check if UI element recognition conversion is suggested
                suggestions_text = " ".join(suggestions).lower()
                if ("coordinate" in suggestions_text or "element" in suggestions_text or "stable" in suggestions_text) and self.has_ui_recognition:
                    ai_response += "\n\n🔧 Convert to element-based format available in workflow details"
                
                # Reset metrics after workflow is saved and analyzed
                self._reset_metrics_after_workflow()
                
                # Update UI
                self.root.after(0, lambda: self._update_ai_text(ai_response))
                self.root.after(0, lambda: self._update_automation_status(
                    f"✅ Workflow saved: {workflow['name']} ({len(actions)} actions)\n"
                    f"🧠 AI Analysis Complete - See suggestions above\n"
                ))
                
            except Exception as e:
                print(f"⚠️ AI analysis error: {e}")
                # Reset metrics even if analysis fails
                self._reset_metrics_after_workflow()
                self.root.after(0, lambda: self._update_ai_text(
                    f"✅ Workflow saved: {workflow['name']}\n\n"
                    f"📋 {len(actions)} actions learned.\n\n"
                    f"⚠️ AI analysis unavailable: {e}"
                ))
        
        threading.Thread(target=analyze_thread, daemon=True).start()
    
    def _learn_workflow_direct(self):
        """Run integrated_automation.py as subprocess (same as console) to learn workflow"""
        # Check if integrated_automation.py exists
        script_path = Path(__file__).parent / "integrated_automation.py"
        if not script_path.exists():
            messagebox.showerror("Error", f"integrated_automation.py not found at {script_path}\n\nPlease ensure integrated_automation.py is in the project directory.")
            return
        
        if self.is_learning_workflow:
            # Stop learning
            self._stop_learn_workflow()
        else:
            # Start learning
            self._start_learn_workflow()
    
    def _start_learn_workflow(self):
        """Start learning workflow - runs integrated_automation.py --gui-mode as subprocess (same as console)"""
        try:
            import subprocess
            import sys
            import os
            
            # Get the path to integrated_automation.py
            script_path = Path(__file__).parent / "integrated_automation.py"
            if not script_path.exists():
                messagebox.showerror("Error", f"integrated_automation.py not found at {script_path}")
                return
            
            # Remove control file if it exists
            control_file = self.data_dir / "gui_learning_control.txt"
            if control_file.exists():
                control_file.unlink()
            
            # Update UI
            self.is_learning_workflow = True
            self.learn_workflow_button.config(text="⏸ Stop Learning", bg="#ef4444")
            self.learn_workflow_button.update_idletasks()
            self.status_label.config(text="● Learning Workflow...", fg="#00ff88")
            self._update_ai_text("📚 Learning workflow started! Perform actions to learn...")
            self._update_automation_status("📚 Learning workflow - perform actions to learn\nClick 'Stop Learning' to save workflow\n")
            
            # Reset metrics for new learning session
            self._reset_metrics_for_new_session()
            
            # Start the subprocess with unbuffered output (same as console)
            python_exe = sys.executable
            env = os.environ.copy()
            env['PYTHONUNBUFFERED'] = '1'  # Force unbuffered output
            
            self.learn_workflow_process = subprocess.Popen(
                [python_exe, "-u", str(script_path), "--gui-mode"],  # -u flag for unbuffered, --gui-mode flag
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,  # Combine stderr with stdout
                text=True,
                bufsize=0,  # Unbuffered
                universal_newlines=True,
                env=env
            )
            
            # Start thread to monitor process output
            self.learn_workflow_monitor_thread = threading.Thread(
                target=self._monitor_learn_workflow_process,
                daemon=True
            )
            self.learn_workflow_monitor_thread.start()
            
            # Start thread to monitor status file (to track events)
            self.learn_workflow_status_monitor_thread = threading.Thread(
                target=self._monitor_learn_workflow_status_file,
                daemon=True
            )
            self.learn_workflow_status_monitor_thread.start()
            
            print(f"✅ Started integrated_automation.py --gui-mode (PID: {self.learn_workflow_process.pid})")
            print("🧠 Learning workflow started - same as running from console!")
            print("👀 Perform your actions - they will be learned and saved when you click Stop")
            
        except Exception as e:
            import traceback
            error_msg = f"❌ Failed to start Learn Workflow: {e}\n{traceback.format_exc()}"
            print(error_msg)
            messagebox.showerror("Error", f"Failed to start Learn Workflow:\n{e}")
            self.is_learning_workflow = False
            self.learn_workflow_button.config(text="📚 Learn Workflow", bg="#10b981")
    
    def _monitor_learn_workflow_process(self):
        """Monitor the learn workflow subprocess output"""
        try:
            if not hasattr(self, 'learn_workflow_process') or not self.learn_workflow_process:
                return
            
            import queue
            
            # Create a queue to collect output lines
            output_queue = queue.Queue()
            
            def enqueue_output(pipe, queue):
                """Helper function to read from pipe and put in queue"""
                try:
                    for line in iter(pipe.readline, ''):
                        if line:
                            try:
                                if isinstance(line, bytes):
                                    line = line.decode('utf-8', errors='replace')
                                queue.put(line)
                            except Exception:
                                pass
                        else:
                            break
                except Exception:
                    pass
            
            # Start thread to read stdout
            stdout_thread = threading.Thread(target=enqueue_output, args=(self.learn_workflow_process.stdout, output_queue), daemon=True)
            stdout_thread.start()
            
            # Process output lines
            while self.is_learning_workflow:
                try:
                    if self.learn_workflow_process.poll() is not None:
                        # Process has ended
                        break
                    
                    try:
                        line = output_queue.get(timeout=0.1)
                        if line:
                            line = line.strip()
                            print(f"[learn_workflow] {line}")
                    except queue.Empty:
                        continue
                    
                except Exception as e:
                    print(f"⚠️ Error processing output: {e}")
                    time.sleep(0.5)
                    continue
            
            # Process has ended
            return_code = self.learn_workflow_process.returncode
            if return_code != 0:
                print(f"⚠️ learn_workflow process exited with code {return_code}")
            else:
                print("✅ learn_workflow process completed successfully")
                
        except Exception as e:
            import traceback
            print(f"⚠️ Error monitoring learn workflow process: {e}\n{traceback.format_exc()}")
    
    def _monitor_learn_workflow_status_file(self):
        """Monitor status file to track learning progress (same approach as _monitor_status_file)"""
        status_file = self.data_dir / "gui_learning_status.json"
        last_event_count = 0
        
        print(f"📊 Starting learn workflow status file monitor. File path: {status_file}")
        
        while self.is_learning_workflow:
            try:
                if status_file.exists():
                    import json
                    try:
                        status_data = json.loads(status_file.read_text())
                        event_count = status_data.get("event_count", 0)
                        learning_status = status_data.get("status", "unknown")
                        
                        # Update metrics if count increased
                        if event_count > last_event_count:
                            current_events = self.metrics.get('events', 0)
                            if event_count > current_events:
                                self.metrics["events"] = event_count
                                last_event_count = event_count
                                self.root.after(0, self._update_metrics_display)
                        
                        # Check if workflow was saved
                        if learning_status == "saved":
                            workflow_name = status_data.get("workflow_name", "Unknown")
                            print(f"✅ Workflow saved detected: {workflow_name}")
                            # The process will exit automatically, so we'll handle cleanup in _stop_learn_workflow
                            break
                            
                    except json.JSONDecodeError:
                        # File might be in the middle of being written, ignore
                        pass
                    except Exception as e:
                        print(f"⚠️ Error reading status file: {e}")
                
                time.sleep(0.5)  # Check every 0.5 seconds
                
            except Exception as e:
                print(f"⚠️ Error in status file monitor: {e}")
                time.sleep(1)
    
    def _stop_learn_workflow(self):
        """Stop learning workflow subprocess and save workflow"""
        if not self.is_learning_workflow:
            return
        
        self.is_learning_workflow = False
        
        try:
            import subprocess
            print("🛑 Stopping learn workflow...")
            
            # Create control file to signal stop (integrated_automation.py --gui-mode watches for this)
            control_file = self.data_dir / "gui_learning_control.txt"
            control_file.parent.mkdir(exist_ok=True)
            control_file.write_text("stop")
            
            # Wait a bit for graceful shutdown
            time.sleep(0.5)
            
            # If process is still running, terminate it
            if hasattr(self, 'learn_workflow_process') and self.learn_workflow_process:
                if self.learn_workflow_process.poll() is None:
                    print("🛑 Terminating learn workflow process...")
                    self.learn_workflow_process.terminate()
                    
                    # Wait a bit more
                    try:
                        self.learn_workflow_process.wait(timeout=2)
                    except subprocess.TimeoutExpired:
                        # Force kill if still running
                        self.learn_workflow_process.kill()
                        self.learn_workflow_process.wait()
                    
                    print("✅ Learn workflow process stopped")
            
            # Check status file to see if workflow was saved
            status_file = self.data_dir / "gui_learning_status.json"
            if status_file.exists():
                try:
                    import json
                    status_data = json.loads(status_file.read_text())
                    if status_data.get("status") == "saved":
                        workflow_name = status_data.get("workflow_name", "Unknown")
                        event_count = status_data.get("event_count", 0)
                        print(f"✅ Workflow saved: {workflow_name} ({event_count} actions)")
                    else:
                        print(f"⚠️ Workflow status: {status_data.get('status', 'unknown')}")
                except Exception as e:
                    print(f"⚠️ Error reading status file: {e}")
            
            # Clean up control file
            if control_file.exists():
                control_file.unlink()
            
        except Exception as e:
            import traceback
            print(f"⚠️ Error stopping learn workflow: {e}\n{traceback.format_exc()}")
        
        # Update UI
        self.learn_workflow_button.config(text="📚 Learn Workflow", bg="#10b981")
        self.status_label.config(text="● Ready", fg="#00ff88")
        self._update_ai_text("✅ Learning stopped. Workflow has been saved.")
        self._update_automation_status("✅ Learning stopped - workflow saved\n")
        
        # Reload workflows to catch the saved workflow
        self.root.after(1000, lambda: self._load_workflows(show_notification=True))
        self.root.after(2000, lambda: self._analyze_latest_workflow())
        
        # Reset metrics after workflow is saved
        self.root.after(3000, lambda: self._reset_metrics_after_workflow())
    
    def _reset_metrics_for_new_session(self):
        """Reset metrics to zero when starting a new observation session"""
        print("🔄 Resetting metrics for new observation session...")
        self.metrics = {
            "screenshots": 0,
            "events": 0,
            "transcriptions": 0,
            "patterns": 0
        }
        # Also reset the last displayed metrics to avoid comparison issues
        if hasattr(self, '_last_displayed_metrics'):
            self._last_displayed_metrics = {
                'events': -1,
                'screenshots': -1,
                'patterns': -1,
                'transcriptions': -1
            }
        # Update the display immediately
        self.root.after(0, self._update_metrics_display)
        print("✅ Metrics reset to zero for new session")
    
    def _reset_metrics_after_workflow(self):
        """Reset metrics to zero after a workflow is saved"""
        print("🔄 Resetting metrics after workflow save...")
        self.metrics = {
            "screenshots": 0,
            "events": 0,
            "transcriptions": 0,
            "patterns": 0
        }
        # Also reset the last displayed metrics to avoid comparison issues
        if hasattr(self, '_last_displayed_metrics'):
            self._last_displayed_metrics = {
                'events': -1,
                'screenshots': -1,
                'patterns': -1,
                'transcriptions': -1
            }
        # Update the display immediately
        self.root.after(0, self._update_metrics_display)
        print("✅ Metrics reset to zero after workflow save")
    
    def _force_update_metrics(self, events, patterns):
        """Force update metrics with specific values"""
        try:
            self.metrics["events"] = events
            self.metrics["patterns"] = patterns
            self._update_metrics_display()
        except Exception as e:
            print(f"⚠️ Error in _force_update_metrics: {e}")
    
    def _update_metrics_display(self):
        """Update metrics display - only log when values change significantly"""
        try:
            # Get current values
            screenshots = self.metrics.get('screenshots', 0)
            events = self.metrics.get('events', 0)
            transcriptions = self.metrics.get('transcriptions', 0)
            patterns = self.metrics.get('patterns', 0)
            
            # Check if metrics_text exists
            if not hasattr(self, 'metrics_text') or not self.metrics_text:
                return
            
            # Store previous values to detect significant changes
            if not hasattr(self, '_last_displayed_metrics'):
                self._last_displayed_metrics = {'events': -1, 'screenshots': -1, 'patterns': -1, 'transcriptions': -1}
            
            # Check if values changed significantly (only log when events change or significant change)
            events_changed = events != self._last_displayed_metrics['events']
            significant_change = (
                events_changed or 
                abs(screenshots - self._last_displayed_metrics['screenshots']) >= 1 or
                patterns != self._last_displayed_metrics['patterns']
            )
            
            # Force update the text widget
            try:
                self.metrics_text.config(state=tk.NORMAL)
                self.metrics_text.delete("1.0", tk.END)
                self.metrics_text.insert("1.0", f"Screenshots: {screenshots}\n")
                self.metrics_text.insert(tk.END, f"Events: {events}\n")
                self.metrics_text.insert(tk.END, f"Transcriptions: {transcriptions}\n")
                self.metrics_text.insert(tk.END, f"Patterns: {patterns}\n")
                self.metrics_text.config(state=tk.DISABLED)
                
                # Force GUI update
                self.metrics_text.update_idletasks()
                
                # Also update status label if it exists
                if hasattr(self, 'metrics_status_label') and self.metrics_status_label:
                    status_text = f"Status: {'Learning Your Actions' if self.is_observing else 'Ready'}"
                    self.metrics_status_label.config(text=status_text)
                    self.metrics_status_label.update_idletasks()
                
                # Only log when values actually changed significantly (reduce spam)
                if significant_change:
                    self._last_displayed_metrics = {
                        'events': events,
                        'screenshots': screenshots,
                        'patterns': patterns,
                        'transcriptions': transcriptions
                    }
                    # Only log events changes or when learning stops/starts
                    if events_changed or not self.is_observing:
                        print(f"📊 Metrics: Events={events}, Screenshots={screenshots}, Patterns={patterns}")
            except tk.TclError as e:
                # Silently ignore TclError (widget might be destroyed)
                pass
            except Exception as e:
                # Only log actual errors, not routine updates
                if "does not exist" not in str(e).lower():
                    print(f"⚠️ Error updating metrics: {e}")
        except Exception as e:
            # Only log unexpected errors
            import traceback
            if "does not exist" not in str(e).lower():
                print(f"⚠️ Error in _update_metrics_display: {e}")
    
    def _load_workflows(self, show_notification=True):
        """Load workflows from YAML and JSON files"""
        # Get current workflow files (both YAML and JSON)
        current_files = set()
        
        # Check YAML files (primary format) - both .yaml and .element_based.yaml
        # Sort by modification time to get newest first
        yaml_files_list = (
            list(self.executor.data_dir.glob("learned_actions_*.yaml")) + 
            list(self.executor.data_dir.glob("learned_actions_*.element_based.yaml"))
        )
        yaml_files = sorted(yaml_files_list, key=lambda f: f.stat().st_mtime, reverse=True)
        for yaml_file in yaml_files:
            current_files.add(yaml_file.name)
        
        # Check JSON files (backup format, only if YAML doesn't exist)
        # Sort by modification time to get newest first
        json_files_list = list(self.executor.data_dir.glob("learned_actions_*.json"))
        json_files = sorted(json_files_list, key=lambda f: f.stat().st_mtime, reverse=True)
        for json_file in json_files:
            # Only add JSON if corresponding YAML doesn't exist
            yaml_version = json_file.with_suffix('.yaml')
            element_based_yaml = json_file.with_suffix('.element_based.yaml')
            if not yaml_version.exists() and not element_based_yaml.exists():
                current_files.add(json_file.name)
        
        # Detect new workflows
        new_files = current_files - self.known_workflow_files
        old_count = len(self.workflows)
        
        # Load workflows (this method now handles both YAML and JSON)
        try:
            old_workflow_count = len(self.workflows) if hasattr(self, 'workflows') else 0
            
            # Only log when new files are detected
            if new_files:
                print(f"🔄 Loading workflows... (detected {len(new_files)} new file(s))")
            
            self.workflows = self.executor.load_workflows_from_json()
            new_workflow_count = len(self.workflows)
            
            # Only log when new workflows are actually added
            if new_files and new_workflow_count > old_workflow_count:
                print(f"✅ Loaded {new_workflow_count} workflows (+{new_workflow_count - old_workflow_count} new)")
        except Exception as e:
            print(f"⚠️ Error loading workflows: {e}")
            import traceback
            traceback.print_exc()
            self.workflows = []
        
        # Clear and repopulate listbox
        if hasattr(self, 'workflows_listbox') and self.workflows_listbox:
            try:
                # Clear the listbox
                self.workflows_listbox.delete(0, tk.END)
            except Exception as e:
                print(f"⚠️ Error clearing listbox: {e}")
        else:
            print("⚠️ workflows_listbox does not exist or is None!")
            return
        
        if self.workflows:
            new_workflow_indices = []
            workflows_added = 0
            for idx, workflow in enumerate(self.workflows):
                action_count = len(workflow.get('actions', []))
                display_text = f"{workflow['name']} ({action_count} actions)"
                try:
                    # Insert at the beginning (index 0) to show newest workflows first
                    # But we want to maintain order, so insert at END and let sorting handle it
                    self.workflows_listbox.insert(tk.END, display_text)
                    workflows_added += 1
                    
                    # Check if this is a new workflow
                    file_path = workflow.get('file_path', '')
                    file_name = None
                    if file_path:
                        file_name = Path(file_path).name
                        if file_name in new_files:
                            new_workflow_indices.append(idx)
                            # Log when adding new workflows
                            print(f"  ✓ Added NEW workflow to listbox: {workflow['name']} ({action_count} actions) - index {idx}")
                except Exception as e:
                    print(f"⚠️ Error adding workflow to listbox: {e}")
                    import traceback
                    traceback.print_exc()
            
            # Only log when workflows are added or changed significantly
            if new_workflow_indices or workflows_added != old_count:
                if new_workflow_indices:
                    print(f"✅ Added {len(new_workflow_indices)} new workflow(s) to list (total: {self.workflows_listbox.size()} workflows)")
            
            # Scroll to top to show newest workflows (always scroll to top after reload)
            try:
                self.workflows_listbox.see(0)
            except Exception as e:
                pass  # Silently ignore scroll errors
            
            # Highlight new workflows
            for idx in new_workflow_indices:
                self.workflows_listbox.itemconfig(idx, bg="#1a3a1a", fg="#00ff88")
                # Reset after 5 seconds
                self.root.after(5000, lambda i=idx: self.workflows_listbox.itemconfig(i, bg="#0d0d0d", fg="#ffffff"))
            
            # Show notification if new workflows detected
            if new_files and show_notification:
                new_count = len(new_workflow_indices)
                if new_count > 0:
                    # Only show in automation status, not AI Understanding panel
                    new_files_str = ', '.join(list(new_files)[:3]) + ('...' if len(new_files) > 3 else '')
                    self._update_automation_status(f"🆕 New workflows detected: {new_files_str}\n")
                    # Show notification in status
                    self.status_label.config(text=f"● {len(self.workflows)} workflows loaded (🆕 {new_count} new)", fg="#00ff88")
                    # Reset status after 10 seconds
                    self.root.after(10000, lambda: self.status_label.config(
                        text="● Stopped" if not self.is_observing else "● Observing",
                        fg="#ff4444" if not self.is_observing else "#00ff88"
                    ))
                elif new_files:
                    # New files detected but not in workflows - might be loading issue
                    print(f"⚠️ Warning: {len(new_files)} new file(s) detected but {new_count} workflow(s) added to list")
                    print(f"⚠️ New files: {list(new_files)}")
                    print(f"⚠️ This might indicate the workflow file couldn't be loaded or parsed")
        else:
            self.workflows_listbox.insert(0, "Click 'Start Observing' to begin detecting workflows!")
            # Only show "No workflows" message if:
            # 1. Explicitly requested (show_notification=True)
            # 2. We're not currently observing (workflows might still be saving)
            # 3. We haven't just stopped observing (give time for workflows to save)
            if show_notification and not self.is_observing:
                # Check if we just stopped observing (within last 15 seconds)
                if not hasattr(self, '_last_stop_time') or (time.time() - self._last_stop_time) > 15:
                    self._update_ai_text("⚠️ No workflows found. Start observing to learn workflows.")
        
        # Update known files - CRITICAL: This must happen AFTER loading workflows
        # Always update known_workflow_files to match what's actually in the directory
        self._update_known_workflow_files()
        
        self.last_workflow_count = len(self.workflows)
        
        # Force GUI refresh - ensure listbox is visible and updated
        try:
            self.workflows_listbox.update_idletasks()
            self.root.update_idletasks()
        except Exception as e:
            pass  # Silently ignore refresh errors
    
    def _update_known_workflow_files(self):
        """Update the set of known workflow files (both YAML and JSON)"""
        known_files = set()
        
        # Add YAML files (primary format) - both .yaml and .element_based.yaml
        yaml_files = sorted(
            list(self.executor.data_dir.glob("learned_actions_*.yaml")) + 
            list(self.executor.data_dir.glob("learned_actions_*.element_based.yaml")),
            reverse=True
        )
        for yaml_file in yaml_files:
            known_files.add(yaml_file.name)
        
        # Add JSON files (only if YAML version doesn't exist)
        json_files = sorted(self.executor.data_dir.glob("learned_actions_*.json"), reverse=True)
        for json_file in json_files:
            yaml_version = json_file.with_suffix('.yaml')
            element_based_yaml = json_file.with_suffix('.element_based.yaml')
            if not yaml_version.exists() and not element_based_yaml.exists():
                known_files.add(json_file.name)
        
        self.known_workflow_files = known_files
    
    def _execute_selected_workflow(self):
        """Execute the selected workflow"""
        selection = self.workflows_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a workflow to execute.")
            return
        
        workflow = self.workflows[selection[0]]
        
        # Check for dangerous actions
        dangerous_count = 0
        for action in workflow['actions']:
            # Check action dictionary directly
            action_type = action.get("type", "")
            if action_type == "type":
                text = action.get("text", "")
                if text in ['\u0003', '\x03', '\u001b', '\x1b']:
                    dangerous_count += 1
            elif action_type == "key":
                original_key = action.get("original_key", "").lower()
                if "ctrl" in original_key or "alt" in original_key:
                    dangerous_count += 1
            elif action_type == "click":
                x = action.get("x", 0)
                y = action.get("y", 0)
                screen_width, screen_height = pg.size()
                if x > screen_width - 100 and y < 50:
                    dangerous_count += 1
        
        # Show warning if dangerous actions detected
        warning_msg = f"Execute workflow: {workflow['name']}?\n\n"
        warning_msg += f"Actions: {len(workflow['actions'])}\n"
        if dangerous_count > 0:
            warning_msg += f"\n⚠️ WARNING: {dangerous_count} potentially dangerous actions detected!\n"
            warning_msg += "These actions may close windows or terminals.\n"
            warning_msg += "Dangerous actions will be automatically skipped.\n"
        warning_msg += "\nStarting in 3 seconds..."
        
        # Confirm execution (if required by settings)
        if self.settings_manager.get("require_confirmation", True):
            response = messagebox.askyesno(
                "Confirm Execution",
                warning_msg
            )
            if not response:
                return
        else:
            # Auto-confirm if confirmation not required
            response = True
        
        if response:
            self.stop_button.config(state=tk.NORMAL)
            self.executor.execute_workflow(workflow, self._on_progress_update)
            self._update_automation_status(f"🚀 Starting workflow: {workflow['name']}\n")
            if dangerous_count > 0:
                self._update_automation_status(f"⚠️ {dangerous_count} dangerous actions will be skipped for safety.\n")
    
    def _stop_automation(self):
        """Stop current automation"""
        self.executor.stop_automation()
        self.stop_button.config(state=tk.DISABLED)
        self._update_automation_status("🛑 Automation stopped by user.\n")
    
    def _on_progress_update(self, progress: float, message: str, status_type: str = "info"):
        """Handle progress updates from executor"""
        self.current_progress = progress
        self.progress_bar['value'] = progress
        
        # Update status text with color coding
        status_colors = {
            "info": "#00d4ff",
            "executing": "#00ff88",
            "success": "#00ff88",
            "warning": "#ffaa00",
            "error": "#ff4444"
        }
        
        color = status_colors.get(status_type, "#ffffff")
        self._update_automation_status(f"[{status_type.upper()}] {message}\n", color)
    
    def _update_automation_status(self, text: str, color: str = "#00ff88"):
        """Update automation status text"""
        self.automation_status_text.config(state=tk.NORMAL)
        self.automation_status_text.insert(tk.END, text)
        self.automation_status_text.see(tk.END)
        self.automation_status_text.config(state=tk.DISABLED)
    
    def _update_ai_text(self, text: str):
        """Update AI understanding text"""
        self.ai_text.config(state=tk.NORMAL)
        self.ai_text.insert(tk.END, f"\n{datetime.now().strftime('%H:%M:%S')} - {text}")
        self.ai_text.see(tk.END)
        self.ai_text.config(state=tk.DISABLED)
    
    def _update_metrics(self):
        """Update metrics display"""
        if self.is_observing:
            # Get real metrics from integrated automation
            if self.integrated_automation:
                self.metrics["events"] = len(self.integrated_automation.learned_actions)
                # Update patterns based on unique action types
                unique_actions = set()
                for action in self.integrated_automation.learned_actions:
                    if action.startswith("Click"):
                        unique_actions.add("click")
                    elif action.startswith("Type"):
                        unique_actions.add("type")
                    elif action.startswith("Press"):
                        unique_actions.add("key")
                    elif action.startswith("Scroll"):
                        unique_actions.add("scroll")
                self.metrics["patterns"] = len(unique_actions)
            
            self.metrics_text.config(state=tk.NORMAL)
            self.metrics_text.delete("1.0", tk.END)
            self.metrics_text.insert("1.0", f"Screenshots: {self.metrics['screenshots']}\n")
            self.metrics_text.insert(tk.END, f"Events: {self.metrics['events']}\n")
            self.metrics_text.insert(tk.END, f"Transcriptions: {self.metrics['transcriptions']}\n")
            self.metrics_text.insert(tk.END, f"Patterns: {self.metrics['patterns']}\n")
            self.metrics_text.config(state=tk.DISABLED)
    
    def _start_update_loop(self):
        """Start the update loop"""
        if self.is_observing:
            self._update_metrics()
        
        # Check automation status
        if not self.executor.is_running:
            if self.stop_button['state'] == tk.NORMAL:
                self.stop_button.config(state=tk.DISABLED)
        
        self.root.after(1000, self._start_update_loop)
    
    def _activate_ai_silently(self):
        """Activate AI silently without speaking"""
        import threading
        import subprocess
        from pathlib import Path
        
        if self.ai_activated:
            # Already activated - deactivate it
            self._deactivate_ai()
            return
        
        try:
            # Run the silent activation script in a separate process
            script_path = Path(__file__).parent / "activate_ai_silent.py"
            
            if script_path.exists():
                # Launch in background and store process handle
                self.ai_process = subprocess.Popen(
                    ["python", str(script_path)],
                    creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
                )
                self.ai_activated = True
                self.activate_ai_button.config(
                    text="🛑 Stop AI",
                    bg="#ef4444",
                    state=tk.NORMAL
                )
                print("✅ AI activated silently")
            else:
                print("⚠️ activate_ai_silent.py not found")
        except Exception as e:
            print(f"❌ Error activating AI: {e}")
    
    def _deactivate_ai(self):
        """Deactivate AI and stop the process"""
        import subprocess
        try:
            if self.ai_process:
                # Terminate the AI process
                self.ai_process.terminate()
                try:
                    # Wait a bit for graceful shutdown
                    self.ai_process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    # Force kill if it doesn't terminate
                    self.ai_process.kill()
                    self.ai_process.wait()
                self.ai_process = None
            
            self.ai_activated = False
            self.activate_ai_button.config(
                text="🎤 Activate AI",
                bg="#6366f1",
                state=tk.NORMAL
            )
            print("✅ AI deactivated")
        except Exception as e:
            print(f"❌ Error deactivating AI: {e}")
            # Reset state anyway
            self.ai_activated = False
            self.ai_process = None
            self.activate_ai_button.config(
                text="🎤 Activate AI",
                bg="#6366f1",
                state=tk.NORMAL
            )
    
    def _take_screenshot(self):
        """Take a screenshot and save it"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
            filename = f"screenshot_{timestamp}.png"
            filepath = self.screenshots_dir / filename
            
            # Take screenshot using pyautogui
            screenshot = pg.screenshot()
            screenshot.save(filepath)
            
            # Update metrics
            self.metrics["screenshots"] += 1
            self._update_metrics_display()
            
            print(f"✅ Screenshot saved: {filepath}")
            
        except Exception as e:
            print(f"❌ Error taking screenshot: {e}")
    
    def _start_auto_screenshots(self):
        """Start automatic periodic screenshots"""
        if self.is_auto_screenshotting:
            return
        
        self.is_auto_screenshotting = True
        
        def screenshot_loop():
            """Take screenshots periodically"""
            screenshot_interval = 5  # Take screenshot every 5 seconds
            while self.is_auto_screenshotting and self.is_observing:
                try:
                    self._take_screenshot()
                    time.sleep(screenshot_interval)
                except Exception as e:
                    print(f"❌ Auto screenshot error: {e}")
                    time.sleep(screenshot_interval)
        
        self.screenshot_thread = threading.Thread(target=screenshot_loop, daemon=True)
        self.screenshot_thread.start()
        print("📸 Automatic screenshots started")
    
    def _stop_auto_screenshots(self):
        """Stop automatic screenshots"""
        self.is_auto_screenshotting = False
        if self.screenshot_thread:
            self.screenshot_thread.join(timeout=2)
        print("📸 Automatic screenshots stopped")
    
    def _start_audio_recording(self):
        """Start recording audio"""
        if self.is_recording_audio:
            return
        
        try:
            import pyaudio
            import wave
            
            self.is_recording_audio = True
            self.audio_frames = []
            
            # Audio settings
            CHUNK = 1024
            FORMAT = pyaudio.paInt16
            CHANNELS = 1
            RATE = 44100
            
            self.audio = pyaudio.PyAudio()
            self.audio_stream = self.audio.open(
                format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK
            )
            
            def record_audio_loop():
                """Record audio in a separate thread"""
                try:
                    while self.is_recording_audio and self.is_observing:
                        data = self.audio_stream.read(CHUNK, exception_on_overflow=False)
                        self.audio_frames.append(data)
                except Exception as e:
                    print(f"❌ Audio recording error: {e}")
            
            self.audio_recording_thread = threading.Thread(target=record_audio_loop, daemon=True)
            self.audio_recording_thread.start()
            
            print("🎤 Audio recording started")
            
        except ImportError:
            print("⚠️ pyaudio not available - audio recording disabled")
            print("   Install with: pip install pyaudio")
            self.is_recording_audio = False
        except Exception as e:
            print(f"❌ Error starting audio recording: {e}")
            self.is_recording_audio = False
    
    def _stop_audio_recording(self):
        """Stop recording audio and save"""
        try:
            import wave
            
            if not self.is_recording_audio:
                return
            
            self.is_recording_audio = False
            
            # Stop stream
            if hasattr(self, 'audio_stream'):
                try:
                    self.audio_stream.stop_stream()
                    self.audio_stream.close()
                except:
                    pass
            if hasattr(self, 'audio'):
                try:
                    self.audio.terminate()
                except:
                    pass
            
            # Wait for thread to finish
            if self.audio_recording_thread:
                self.audio_recording_thread.join(timeout=2)
            
            # Save audio file
            if self.audio_frames:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                filename = f"audio_{timestamp}.wav"
                filepath = self.audio_dir / filename
                
                # Audio settings
                CHANNELS = 1
                RATE = 44100
                
                wf = wave.open(str(filepath), 'wb')
                wf.setnchannels(CHANNELS)
                wf.setsampwidth(2)  # 16-bit = 2 bytes
                wf.setframerate(RATE)
                wf.writeframes(b''.join(self.audio_frames))
                wf.close()
                
                print(f"✅ Audio recording saved: {filepath}")
                
                # Update metrics
                self.metrics["transcriptions"] += 1
                self._update_metrics_display()
            
            print("🎤 Audio recording stopped")
            
        except Exception as e:
            print(f"❌ Error stopping audio recording: {e}")
            self.is_recording_audio = False
    
    def _start_screen_recording(self):
        """Start recording screen"""
        if self.is_recording_screen:
            return
        
        try:
            import cv2
            import numpy as np
            
            self.is_recording_screen = True
            self.screen_frames = []
            
            def record_screen_loop():
                """Record screen in a separate thread"""
                try:
                    fps = 5  # 5 frames per second (reduced for lower CPU usage)
                    frame_time = 1.0 / fps
                    
                    while self.is_recording_screen and self.is_observing:
                        start_time = time.time()
                        
                        # Capture screen
                        screenshot = pg.screenshot()
                        frame = np.array(screenshot)
                        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                        self.screen_frames.append(frame)
                        
                        # Maintain frame rate
                        elapsed = time.time() - start_time
                        sleep_time = max(0, frame_time - elapsed)
                        time.sleep(sleep_time)
                        
                except Exception as e:
                    print(f"❌ Screen recording error: {e}")
            
            self.screen_recording_thread = threading.Thread(target=record_screen_loop, daemon=True)
            self.screen_recording_thread.start()
            
            print("🎥 Screen recording started")
            
        except ImportError:
            print("⚠️ opencv-python not available - screen recording disabled")
            print("   Install with: pip install opencv-python numpy")
            self.is_recording_screen = False
        except Exception as e:
            print(f"❌ Error starting screen recording: {e}")
            self.is_recording_screen = False
    
    def _stop_screen_recording(self):
        """Stop recording screen and save"""
        try:
            import cv2
            
            if not self.is_recording_screen:
                return
            
            self.is_recording_screen = False
            
            # Wait for thread to finish
            if self.screen_recording_thread:
                self.screen_recording_thread.join(timeout=3)
            
            # Save video file
            if self.screen_frames:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                filename = f"screen_recording_{timestamp}.mp4"
                filepath = self.recordings_dir / filename
                
                # Get frame dimensions
                height, width = self.screen_frames[0].shape[:2]
                
                # Define codec and create VideoWriter
                fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                out = cv2.VideoWriter(str(filepath), fourcc, 5.0, (width, height))
                
                # Write frames
                for frame in self.screen_frames:
                    out.write(frame)
                
                out.release()
                
                print(f"✅ Screen recording saved: {filepath}")
                
                # Update metrics
                self.metrics["events"] += 1
                self._update_metrics_display()
            
            # Clear frames to save memory
            self.screen_frames = []
            
            print("🎥 Screen recording stopped")
            
        except Exception as e:
            print(f"❌ Error stopping screen recording: {e}")
            self.is_recording_screen = False
    
    def _show_settings(self):
        """Show advanced settings dialog"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("⚙️ Advanced Settings")
        settings_window.geometry("1000x850")
        settings_window.configure(bg="#1a1a1a")
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        # Configure notebook style for better appearance
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', 
                       background='#1a1a1a', 
                       borderwidth=0,
                       tabmargins=[2, 5, 2, 0])  # Top, right, bottom, left margins
        # Make tabs wider with better padding and no text truncation
        style.configure('TNotebook.Tab', 
                       background='#2a2a2a', 
                       foreground='#ffffff', 
                       padding=[30, 15],  # More padding: [horizontal, vertical]
                       font=('Segoe UI', 9, 'normal'),
                       borderwidth=1,
                       relief='flat')
        style.map('TNotebook.Tab', 
                 background=[('selected', '#00d4ff'), ('!selected', '#2a2a2a'), ('active', '#3a3a3a')], 
                 foreground=[('selected', '#000000'), ('!selected', '#ffffff')],
                 bordercolor=[('selected', '#00d4ff'), ('!selected', '#444444')],
                 expand=[('selected', [1, 1, 1, 0])])  # Expand selected tab slightly
        
        # Style Combobox (dropdown) for beautiful appearance
        style.configure('TCombobox',
                       fieldbackground='#2a2a2a',
                       background='#3a3a3a',
                       foreground='#ffffff',
                       borderwidth=2,
                       relief='solid',
                       padding=8,
                       insertcolor='#ffffff',
                       arrowsize=12)
        
        style.map('TCombobox',
                 fieldbackground=[('readonly', '#2a2a2a'), ('active', '#353535')],
                 background=[('readonly', '#3a3a3a'), ('active', '#444444')],
                 foreground=[('readonly', '#ffffff'), ('active', '#ffffff')],
                 bordercolor=[('focus', '#00d4ff'), ('!focus', '#555555'), ('active', '#00aaff')],
                 lightcolor=[('focus', '#00d4ff'), ('!focus', '#555555')],
                 darkcolor=[('focus', '#00d4ff'), ('!focus', '#555555')],
                 arrowcolor=[('readonly', '#00d4ff'), ('!readonly', '#00d4ff'), ('active', '#00ffff')],
                 selectbackground=[('readonly', '#2a2a2a')],
                 selectforeground=[('readonly', '#ffffff')])
        
        # Style the dropdown listbox (popup window)
        try:
            style.configure('TCombobox.Listbox',
                          background='#2a2a2a',
                          foreground='#ffffff',
                          selectbackground='#00d4ff',
                          selectforeground='#000000',
                          borderwidth=2,
                          relief='solid',
                          font=('Segoe UI', 10))
        except:
            pass  # Listbox styling may not be available in all themes
        
        # Create notebook for tabs with scrollable tabs if needed
        notebook = ttk.Notebook(settings_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Screen Capture Tab - very short label
        screen_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(screen_frame, text="📸 Screen")
        self._create_screen_capture_settings(screen_frame)
        
        # Audio Tab
        audio_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(audio_frame, text="🔊 Audio")
        self._create_audio_settings(audio_frame)
        
        # AI/LLM Tab
        ai_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(ai_frame, text="🤖 AI")
        self._create_ai_settings(ai_frame)
        
        # Pattern Recognition Tab
        pattern_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(pattern_frame, text="🔍 Pattern")
        self._create_pattern_recognition_settings(pattern_frame)
        
        # Automation Tab
        automation_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(automation_frame, text="⚙️ Auto")
        self._create_automation_settings(automation_frame)
        
        # Workflow Settings Tab
        workflow_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(workflow_frame, text="📋 Workflows")
        self._create_workflow_settings(workflow_frame)
        
        # Storage Tab
        storage_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(storage_frame, text="💾 Storage")
        self._create_storage_settings(storage_frame)
        
        # Privacy Tab
        privacy_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(privacy_frame, text="🔒 Privacy")
        self._create_privacy_settings(privacy_frame)
        
        # UI Tab
        ui_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(ui_frame, text="🎨 UI")
        self._create_ui_settings(ui_frame)
        
        # Advanced Tab
        advanced_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(advanced_frame, text="🔧 Advanced")
        self._create_advanced_settings(advanced_frame)
        
        # Buttons
        button_frame = tk.Frame(settings_window, bg="#1a1a1a")
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        save_button = RoundedButton(
            button_frame,
            text="💾 Save Settings",
            command=lambda: self._save_settings_and_close(settings_window),
            width=165,
            height=40,
            gradient_colors=["#0ea5e9", "#3b82f6"],
            hover_gradient=["#38bdf8", "#60a5fa"],
            text_color="#ffffff",
            font=("Segoe UI", 10, "bold"),
            corner_radius=10,
            shadow=True
        )
        save_button.pack(side=tk.LEFT, padx=6)
        
        cancel_button = RoundedButton(
            button_frame,
            text="❌ Cancel",
            command=settings_window.destroy,
            width=125,
            height=40,
            gradient_colors=["#64748b", "#475569"],
            hover_gradient=["#94a3b8", "#64748b"],
            text_color="#ffffff",
            font=("Segoe UI", 10),
            corner_radius=10,
            shadow=True
        )
        cancel_button.pack(side=tk.LEFT, padx=6)
        
        reset_button = RoundedButton(
            button_frame,
            text="🔄 Reset to Defaults",
            command=self._reset_settings,
            width=175,
            height=40,
            gradient_colors=["#f59e0b", "#d97706"],
            hover_gradient=["#fbbf24", "#f59e0b"],
            text_color="#ffffff",
            font=("Segoe UI", 10),
            corner_radius=10,
            shadow=True
        )
        reset_button.pack(side=tk.RIGHT, padx=6)
    
    def _create_execution_settings(self, parent):
        """Create execution settings panel"""
        # Execution Speed
        speed_frame = tk.LabelFrame(parent, text="Execution Speed", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        speed_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.speed_var = tk.DoubleVar(value=self.settings_manager.get("execution_speed", 1.0))
        speed_label = tk.Label(speed_frame, text="Speed Factor:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        speed_label.pack(side=tk.LEFT, padx=10, pady=10)
        speed_scale = tk.Scale(speed_frame, from_=0.1, to=3.0, resolution=0.1, orient=tk.HORIZONTAL,
                               variable=self.speed_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        speed_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        self.speed_value_label = tk.Label(speed_frame, text=f"{self.speed_var.get():.1f}x", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        self.speed_value_label.pack(side=tk.LEFT, padx=10)
        speed_scale.config(command=lambda v: self.speed_value_label.config(text=f"{float(v):.1f}x"))
        
        # Delay Between Actions
        delay_frame = tk.LabelFrame(parent, text="Action Delay", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        delay_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.delay_var = tk.DoubleVar(value=self.settings_manager.get("delay_between_actions", 0.3))
        delay_label = tk.Label(delay_frame, text="Delay (seconds):", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        delay_label.pack(side=tk.LEFT, padx=10, pady=10)
        delay_scale = tk.Scale(delay_frame, from_=0.0, to=2.0, resolution=0.1, orient=tk.HORIZONTAL,
                               variable=self.delay_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        delay_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        self.delay_value_label = tk.Label(delay_frame, text=f"{self.delay_var.get():.1f}s", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        self.delay_value_label.pack(side=tk.LEFT, padx=10)
        delay_scale.config(command=lambda v: self.delay_value_label.config(text=f"{float(v):.1f}s"))
        
        # Countdown
        countdown_frame = tk.LabelFrame(parent, text="Start Countdown", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        countdown_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.countdown_var = tk.IntVar(value=self.settings_manager.get("countdown_before_start", 3))
        countdown_label = tk.Label(countdown_frame, text="Countdown (seconds):", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        countdown_label.pack(side=tk.LEFT, padx=10, pady=10)
        countdown_scale = tk.Scale(countdown_frame, from_=0, to=10, orient=tk.HORIZONTAL,
                                   variable=self.countdown_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        countdown_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        self.countdown_value_label = tk.Label(countdown_frame, text=f"{self.countdown_var.get()}s", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        self.countdown_value_label.pack(side=tk.LEFT, padx=10)
        countdown_scale.config(command=lambda v: self.countdown_value_label.config(text=f"{int(v)}s"))
    
    def _create_safety_settings(self, parent):
        """Create safety settings panel"""
        # Safety Toggles
        self.block_dangerous_var = tk.BooleanVar(value=self.settings_manager.get("block_dangerous_actions", True))
        block_dangerous_cb = tk.Checkbutton(parent, text="Block Dangerous Actions", variable=self.block_dangerous_var,
                                            fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        block_dangerous_cb.pack(anchor=tk.W, padx=20, pady=10, fill=tk.X)
        
        self.block_close_var = tk.BooleanVar(value=self.settings_manager.get("block_close_button_clicks", True))
        block_close_cb = tk.Checkbutton(parent, text="Block Close Button Clicks", variable=self.block_close_var,
                                        fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        block_close_cb.pack(anchor=tk.W, padx=20, pady=10, fill=tk.X)
        
        self.block_ctrl_c_var = tk.BooleanVar(value=self.settings_manager.get("block_ctrl_c", True))
        block_ctrl_cb = tk.Checkbutton(parent, text="Block Ctrl+C (Terminal Close)", variable=self.block_ctrl_c_var,
                                      fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        block_ctrl_cb.pack(anchor=tk.W, padx=20, pady=10, fill=tk.X)
        
        self.block_escape_var = tk.BooleanVar(value=self.settings_manager.get("block_escape", True))
        block_escape_cb = tk.Checkbutton(parent, text="Block ESC Key", variable=self.block_escape_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        block_escape_cb.pack(anchor=tk.W, padx=20, pady=10, fill=tk.X)
        
        self.require_confirmation_var = tk.BooleanVar(value=self.settings_manager.get("require_confirmation", True))
        require_conf_cb = tk.Checkbutton(parent, text="Require Confirmation Before Execution", variable=self.require_confirmation_var,
                                        fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        require_conf_cb.pack(anchor=tk.W, padx=20, pady=10, fill=tk.X)
        
        # Coordinate Validation
        coord_frame = tk.LabelFrame(parent, text="Coordinate Validation", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        coord_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.coord_validation_var = tk.BooleanVar(value=self.settings_manager.get("coordinate_validation", True))
        coord_validation_cb = tk.Checkbutton(coord_frame, text="Validate Click Coordinates", variable=self.coord_validation_var,
                                             fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        coord_validation_cb.pack(anchor=tk.W, padx=10, pady=5, fill=tk.X)
        
        self.screen_bounds_var = tk.BooleanVar(value=self.settings_manager.get("screen_bounds_check", True))
        screen_bounds_cb = tk.Checkbutton(coord_frame, text="Check Screen Bounds", variable=self.screen_bounds_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10), anchor="w", justify="left")
        screen_bounds_cb.pack(anchor=tk.W, padx=10, pady=5, fill=tk.X)
    
    def _create_ui_settings(self, parent):
        """Create UI settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.auto_refresh_var = tk.BooleanVar(value=self.settings_manager.get("auto_refresh_workflows", True))
        auto_refresh_cb = tk.Checkbutton(scrollable_frame, text="Auto-Refresh Workflows", variable=self.auto_refresh_var,
                                        fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        auto_refresh_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        refresh_interval_frame = tk.LabelFrame(scrollable_frame, text="Refresh Interval", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        refresh_interval_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.refresh_interval_var = tk.IntVar(value=self.settings_manager.get("refresh_interval", 5))
        refresh_label = tk.Label(refresh_interval_frame, text="Interval (seconds):", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        refresh_label.pack(side=tk.LEFT, padx=10, pady=10)
        refresh_scale = tk.Scale(refresh_interval_frame, from_=1, to=60, orient=tk.HORIZONTAL,
                               variable=self.refresh_interval_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        refresh_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        refresh_value_label = tk.Label(refresh_interval_frame, text=f"{self.refresh_interval_var.get()}s", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        refresh_value_label.pack(side=tk.LEFT, padx=10)
        refresh_scale.config(command=lambda v: refresh_value_label.config(text=f"{int(v)}s"))
        
        self.show_progress_var = tk.BooleanVar(value=self.settings_manager.get("show_progress_details", True))
        show_progress_cb = tk.Checkbutton(scrollable_frame, text="Show Detailed Progress", variable=self.show_progress_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        show_progress_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_workflow_settings(self, parent):
        """Create workflow settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        max_workflows_frame = tk.LabelFrame(scrollable_frame, text="Workflow Loading", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        max_workflows_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.max_workflows_var = tk.IntVar(value=self.settings_manager.get("max_workflows_to_load", 10))
        max_label = tk.Label(max_workflows_frame, text="Max Workflows to Load:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        max_label.pack(side=tk.LEFT, padx=10, pady=10)
        max_scale = tk.Scale(max_workflows_frame, from_=1, to=50, orient=tk.HORIZONTAL,
                            variable=self.max_workflows_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        max_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        max_value_label = tk.Label(max_workflows_frame, text=str(self.max_workflows_var.get()), fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        max_value_label.pack(side=tk.LEFT, padx=10)
        max_scale.config(command=lambda v: max_value_label.config(text=str(int(v))))
        
        self.filter_empty_var = tk.BooleanVar(value=self.settings_manager.get("filter_empty_workflows", True))
        filter_empty_cb = tk.Checkbutton(scrollable_frame, text="Filter Empty Workflows", variable=self.filter_empty_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        filter_empty_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        self.auto_save_log_var = tk.BooleanVar(value=self.settings_manager.get("auto_save_execution_log", True))
        auto_save_log_cb = tk.Checkbutton(scrollable_frame, text="Auto-Save Execution Log", variable=self.auto_save_log_var,
                                          fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        auto_save_log_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_screen_capture_settings(self, parent):
        """Create screen capture settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Settings content
        self.auto_screenshot_var = tk.BooleanVar(value=self.settings_manager.get("auto_screenshot", True))
        auto_screenshot_cb = tk.Checkbutton(scrollable_frame, text="Automatic Screenshots (when observing)", variable=self.auto_screenshot_var,
                                            fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        auto_screenshot_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        quality_frame = tk.LabelFrame(scrollable_frame, text="Screenshot Quality", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        quality_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.screenshot_quality_var = tk.IntVar(value=self.settings_manager.get("screenshot_quality", 90))
        quality_label = tk.Label(quality_frame, text="Quality:", fg="#ffffff", bg="#1a1a1a")
        quality_label.pack(side=tk.LEFT, padx=10, pady=10)
        quality_scale = tk.Scale(quality_frame, from_=50, to=100, orient=tk.HORIZONTAL,
                                variable=self.screenshot_quality_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        quality_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        quality_value_label = tk.Label(quality_frame, text=f"{self.screenshot_quality_var.get()}%", fg="#00ff88", bg="#1a1a1a")
        quality_value_label.pack(side=tk.LEFT, padx=10)
        quality_scale.config(command=lambda v: quality_value_label.config(text=f"{int(v)}%"))
        
        format_frame = tk.LabelFrame(scrollable_frame, text="Format", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        format_frame.pack(fill=tk.X, padx=10, pady=5)
        
        format_label = tk.Label(format_frame, text="Format:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        format_label.pack(side=tk.LEFT, padx=10, pady=10)
        self.screenshot_format_var = tk.StringVar(value=self.settings_manager.get("screenshot_format", "PNG"))
        format_combo = ttk.Combobox(format_frame, textvariable=self.screenshot_format_var, values=["PNG", "JPEG"],
                                   state="readonly", width=18, font=("Segoe UI", 10))
        format_combo.pack(side=tk.LEFT, padx=10, pady=10)
        format_combo.configure(style='TCombobox')
        
        # Bind events for better visual feedback
        format_combo.bind('<FocusIn>', lambda e: format_combo.configure(style='TCombobox'))
        format_combo.bind('<FocusOut>', lambda e: format_combo.configure(style='TCombobox'))
        format_combo['postcommand'] = lambda: self._style_combobox_popup(format_combo)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_audio_settings(self, parent):
        """Create audio settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        device_frame = tk.LabelFrame(scrollable_frame, text="Microphone Device", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        device_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.microphone_device_var = tk.StringVar(value=self.settings_manager.get("microphone_device", "default"))
        device_label = tk.Label(device_frame, text="Device:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        device_label.pack(side=tk.LEFT, padx=10, pady=10)
        device_entry = tk.Entry(device_frame, textvariable=self.microphone_device_var, bg="#2a2a2a", fg="#ffffff", width=30, font=("Segoe UI", 10))
        device_entry.pack(side=tk.LEFT, padx=10, pady=10)
        
        threshold_frame = tk.LabelFrame(scrollable_frame, text="Audio Energy Threshold", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        threshold_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.audio_energy_threshold_var = tk.IntVar(value=self.settings_manager.get("audio_energy_threshold", 300))
        threshold_label = tk.Label(threshold_frame, text="Threshold:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        threshold_label.pack(side=tk.LEFT, padx=10, pady=10)
        threshold_scale = tk.Scale(threshold_frame, from_=100, to=500, orient=tk.HORIZONTAL,
                                   variable=self.audio_energy_threshold_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        threshold_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        threshold_value_label = tk.Label(threshold_frame, text=str(self.audio_energy_threshold_var.get()), fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        threshold_value_label.pack(side=tk.LEFT, padx=10)
        threshold_scale.config(command=lambda v: threshold_value_label.config(text=str(int(v))))
        
        tts_frame = tk.LabelFrame(scrollable_frame, text="Text-to-Speech", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        tts_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.tts_enabled_var = tk.BooleanVar(value=self.settings_manager.get("tts_enabled", True))
        tts_enabled_cb = tk.Checkbutton(tts_frame, text="Enable TTS", variable=self.tts_enabled_var,
                                        fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        tts_enabled_cb.pack(anchor=tk.W, padx=10, pady=5)
        
        self.tts_rate_var = tk.IntVar(value=self.settings_manager.get("tts_rate", 150))
        rate_label = tk.Label(tts_frame, text="Speech Rate:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        rate_label.pack(side=tk.LEFT, padx=10, pady=10)
        rate_scale = tk.Scale(tts_frame, from_=50, to=300, orient=tk.HORIZONTAL,
                             variable=self.tts_rate_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        rate_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        rate_value_label = tk.Label(tts_frame, text=str(self.tts_rate_var.get()), fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        rate_value_label.pack(side=tk.LEFT, padx=10)
        rate_scale.config(command=lambda v: rate_value_label.config(text=str(int(v))))
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_ai_settings(self, parent):
        """Create AI/LLM settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        provider_frame = tk.LabelFrame(scrollable_frame, text="AI Provider", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        provider_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.ai_provider_var = tk.StringVar(value=self.settings_manager.get("ai_provider", "gemini"))
        provider_label = tk.Label(provider_frame, text="Provider:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        provider_label.pack(side=tk.LEFT, padx=10, pady=10)
        provider_combo = ttk.Combobox(provider_frame, textvariable=self.ai_provider_var, values=["gemini", "openai", "local"],
                                     state="readonly", width=22, font=("Segoe UI", 10))
        provider_combo.pack(side=tk.LEFT, padx=10, pady=10)
        provider_combo.configure(style='TCombobox')
        
        # Bind events for better visual feedback
        provider_combo.bind('<FocusIn>', lambda e: provider_combo.configure(style='TCombobox'))
        provider_combo.bind('<FocusOut>', lambda e: provider_combo.configure(style='TCombobox'))
        provider_combo['postcommand'] = lambda: self._style_combobox_popup(provider_combo)
        
        api_key_frame = tk.LabelFrame(scrollable_frame, text="API Key", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        api_key_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.ai_api_key_var = tk.StringVar(value=self.settings_manager.get("ai_api_key", ""))
        api_key_label = tk.Label(api_key_frame, text="API Key:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        api_key_label.pack(side=tk.LEFT, padx=10, pady=10)
        api_key_entry = tk.Entry(api_key_frame, textvariable=self.ai_api_key_var, bg="#2a2a2a", fg="#ffffff", width=40, show="*", font=("Segoe UI", 10))
        api_key_entry.pack(side=tk.LEFT, padx=10, pady=10)
        
        model_frame = tk.LabelFrame(scrollable_frame, text="Model Parameters", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        model_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.ai_temperature_var = tk.DoubleVar(value=self.settings_manager.get("ai_temperature", 0.7))
        temp_label = tk.Label(model_frame, text="Temperature:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        temp_label.pack(side=tk.LEFT, padx=10, pady=10)
        temp_scale = tk.Scale(model_frame, from_=0.0, to=2.0, resolution=0.1, orient=tk.HORIZONTAL,
                             variable=self.ai_temperature_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        temp_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        temp_value_label = tk.Label(model_frame, text=f"{self.ai_temperature_var.get():.1f}", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        temp_value_label.pack(side=tk.LEFT, padx=10)
        temp_scale.config(command=lambda v: temp_value_label.config(text=f"{float(v):.1f}"))
        
        tokens_frame = tk.LabelFrame(scrollable_frame, text="Max Tokens", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        tokens_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.ai_max_tokens_var = tk.IntVar(value=self.settings_manager.get("ai_max_tokens", 1000))
        tokens_label = tk.Label(tokens_frame, text="Max Tokens:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        tokens_label.pack(side=tk.LEFT, padx=10, pady=10)
        tokens_entry = tk.Entry(tokens_frame, textvariable=self.ai_max_tokens_var, bg="#2a2a2a", fg="#ffffff", width=15, font=("Segoe UI", 10))
        tokens_entry.pack(side=tk.LEFT, padx=10, pady=10)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_pattern_recognition_settings(self, parent):
        """Create pattern recognition settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.pattern_detection_enabled_var = tk.BooleanVar(value=self.settings_manager.get("pattern_detection_enabled", True))
        pattern_enabled_cb = tk.Checkbutton(scrollable_frame, text="Enable Pattern Detection", variable=self.pattern_detection_enabled_var,
                                            fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        pattern_enabled_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        sensitivity_frame = tk.LabelFrame(scrollable_frame, text="Pattern Sensitivity", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        sensitivity_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.pattern_sensitivity_var = tk.DoubleVar(value=self.settings_manager.get("pattern_sensitivity", 0.8))
        sensitivity_label = tk.Label(sensitivity_frame, text="Sensitivity:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        sensitivity_label.pack(side=tk.LEFT, padx=10, pady=10)
        sensitivity_scale = tk.Scale(sensitivity_frame, from_=0.0, to=1.0, resolution=0.1, orient=tk.HORIZONTAL,
                                     variable=self.pattern_sensitivity_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        sensitivity_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        sensitivity_value_label = tk.Label(sensitivity_frame, text=f"{self.pattern_sensitivity_var.get():.1f}", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        sensitivity_value_label.pack(side=tk.LEFT, padx=10)
        sensitivity_scale.config(command=lambda v: sensitivity_value_label.config(text=f"{float(v):.1f}"))
        
        ocr_frame = tk.LabelFrame(scrollable_frame, text="OCR Settings", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        ocr_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.ocr_enabled_var = tk.BooleanVar(value=self.settings_manager.get("ocr_enabled", True))
        ocr_enabled_cb = tk.Checkbutton(ocr_frame, text="Enable OCR", variable=self.ocr_enabled_var,
                                        fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        ocr_enabled_cb.pack(anchor=tk.W, padx=10, pady=5)
        
        self.ocr_confidence_var = tk.DoubleVar(value=self.settings_manager.get("ocr_confidence", 0.7))
        confidence_label = tk.Label(ocr_frame, text="Confidence:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        confidence_label.pack(side=tk.LEFT, padx=10, pady=10)
        confidence_scale = tk.Scale(ocr_frame, from_=0.0, to=1.0, resolution=0.1, orient=tk.HORIZONTAL,
                                    variable=self.ocr_confidence_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        confidence_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        confidence_value_label = tk.Label(ocr_frame, text=f"{self.ocr_confidence_var.get():.1f}", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        confidence_value_label.pack(side=tk.LEFT, padx=10)
        confidence_scale.config(command=lambda v: confidence_value_label.config(text=f"{float(v):.1f}"))
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_automation_settings(self, parent):
        """Create automation settings panel (includes execution and safety)"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Execution settings
        self._create_execution_settings(scrollable_frame)
        
        # Safety settings
        self._create_safety_settings(scrollable_frame)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_storage_settings(self, parent):
        """Create storage settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        data_dir_frame = tk.LabelFrame(scrollable_frame, text="Data Directory", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        data_dir_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.data_dir_var = tk.StringVar(value=self.settings_manager.get("data_directory", "neuralink_data"))
        data_dir_label = tk.Label(data_dir_frame, text="Directory:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        data_dir_label.pack(side=tk.LEFT, padx=10, pady=10)
        data_dir_entry = tk.Entry(data_dir_frame, textvariable=self.data_dir_var, bg="#2a2a2a", fg="#ffffff", width=40, font=("Segoe UI", 10))
        data_dir_entry.pack(side=tk.LEFT, padx=10, pady=10)
        
        storage_frame = tk.LabelFrame(scrollable_frame, text="Storage Limits", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        storage_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.max_storage_size_var = tk.IntVar(value=self.settings_manager.get("max_storage_size_mb", 1000))
        max_storage_label = tk.Label(storage_frame, text="Max Size (MB):", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        max_storage_label.pack(side=tk.LEFT, padx=10, pady=10)
        max_storage_scale = tk.Scale(storage_frame, from_=100, to=10000, orient=tk.HORIZONTAL,
                                     variable=self.max_storage_size_var, bg="#2a2a2a", fg="#ffffff", troughcolor="#0d0d0d", length=400)
        max_storage_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)
        max_storage_value_label = tk.Label(storage_frame, text=f"{self.max_storage_size_var.get()} MB", fg="#00ff88", bg="#1a1a1a", font=("Segoe UI", 10))
        max_storage_value_label.pack(side=tk.LEFT, padx=10)
        max_storage_scale.config(command=lambda v: max_storage_value_label.config(text=f"{int(v)} MB"))
        
        self.auto_cleanup_var = tk.BooleanVar(value=self.settings_manager.get("auto_cleanup", True))
        auto_cleanup_cb = tk.Checkbutton(scrollable_frame, text="Auto-Cleanup Old Files", variable=self.auto_cleanup_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        auto_cleanup_cb.pack(anchor=tk.W, padx=20, pady=10)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_privacy_settings(self, parent):
        """Create privacy settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        recording_frame = tk.LabelFrame(scrollable_frame, text="Recording Settings", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        recording_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.record_audio_var = tk.BooleanVar(value=self.settings_manager.get("record_audio", False))
        record_audio_cb = tk.Checkbutton(recording_frame, text="Record Audio (when observing)", variable=self.record_audio_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        record_audio_cb.pack(anchor=tk.W, padx=10, pady=5)
        
        self.record_screen_var = tk.BooleanVar(value=self.settings_manager.get("record_screen", False))
        record_screen_cb = tk.Checkbutton(recording_frame, text="Record Screen (when observing)", variable=self.record_screen_var,
                                          fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        record_screen_cb.pack(anchor=tk.W, padx=10, pady=5)
        
        data_frame = tk.LabelFrame(scrollable_frame, text="Data Privacy", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        data_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.send_data_to_cloud_var = tk.BooleanVar(value=self.settings_manager.get("send_data_to_cloud", False))
        send_data_cb = tk.Checkbutton(data_frame, text="Send Data to Cloud", variable=self.send_data_to_cloud_var,
                                      fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        send_data_cb.pack(anchor=tk.W, padx=10, pady=5)
        
        self.encrypt_data_var = tk.BooleanVar(value=self.settings_manager.get("encrypt_data", True))
        encrypt_data_cb = tk.Checkbutton(data_frame, text="Encrypt Stored Data", variable=self.encrypt_data_var,
                                         fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        encrypt_data_cb.pack(anchor=tk.W, padx=10, pady=5)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _create_advanced_settings(self, parent):
        """Create advanced settings panel"""
        # Create scrollable frame for settings
        canvas = tk.Canvas(parent, bg="#1a1a1a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1a1a1a")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Close Button Area
        close_area_frame = tk.LabelFrame(scrollable_frame, text="Close Button Detection", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        close_area_frame.pack(fill=tk.X, padx=10, pady=5)
        
        margin_label = tk.Label(close_area_frame, text="Right Margin (pixels):", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        margin_label.pack(side=tk.LEFT, padx=10, pady=5)
        self.close_margin_var = tk.IntVar(value=self.settings_manager.get("close_button_area_margin", 100))
        margin_entry = tk.Entry(close_area_frame, textvariable=self.close_margin_var, bg="#2a2a2a", fg="#ffffff", width=12, font=("Segoe UI", 10))
        margin_entry.pack(side=tk.LEFT, padx=5, pady=5)
        
        top_label = tk.Label(close_area_frame, text="Top Margin (pixels):", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        top_label.pack(side=tk.LEFT, padx=10, pady=5)
        self.close_top_var = tk.IntVar(value=self.settings_manager.get("close_button_area_top", 50))
        top_entry = tk.Entry(close_area_frame, textvariable=self.close_top_var, bg="#2a2a2a", fg="#ffffff", width=12, font=("Segoe UI", 10))
        top_entry.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Logging
        log_frame = tk.LabelFrame(scrollable_frame, text="Logging", fg="#00d4ff", bg="#1a1a1a", font=("Segoe UI", 10, "bold"))
        log_frame.pack(fill=tk.X, padx=10, pady=5)
        
        log_level_label = tk.Label(log_frame, text="Log Level:", fg="#ffffff", bg="#1a1a1a", font=("Segoe UI", 10))
        log_level_label.pack(side=tk.LEFT, padx=10, pady=5)
        self.log_level_var = tk.StringVar(value=self.settings_manager.get("log_level", "info"))
        log_level_combo = ttk.Combobox(log_frame, textvariable=self.log_level_var, values=["debug", "info", "warning", "error"],
                                       state="readonly", width=18, font=("Segoe UI", 10))
        log_level_combo.pack(side=tk.LEFT, padx=10, pady=5)
        log_level_combo.configure(style='TCombobox')
        
        # Bind events for better visual feedback
        log_level_combo.bind('<FocusIn>', lambda e: log_level_combo.configure(style='TCombobox'))
        log_level_combo.bind('<FocusOut>', lambda e: log_level_combo.configure(style='TCombobox'))
        log_level_combo['postcommand'] = lambda: self._style_combobox_popup(log_level_combo)
        
        self.log_to_file_var = tk.BooleanVar(value=self.settings_manager.get("log_to_file", True))
        log_to_file_cb = tk.Checkbutton(log_frame, text="Log to File", variable=self.log_to_file_var,
                                        fg="#ffffff", bg="#1a1a1a", selectcolor="#0d0d0d", font=("Segoe UI", 10))
        log_to_file_cb.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Update canvas scroll region when content changes
        def update_scroll_region(event=None):
            canvas.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind('<Configure>', update_scroll_region)
    
    def _style_combobox_popup(self, combobox):
        """Style the combobox popup listbox for better appearance"""
        try:
            # Try to find and style the popup listbox after a short delay
            def style_popup():
                try:
                    # Get all windows
                    for widget in combobox.winfo_children():
                        if isinstance(widget, tk.Listbox):
                            widget.configure(
                                bg='#2a2a2a',
                                fg='#ffffff',
                                selectbackground='#00d4ff',
                                selectforeground='#000000',
                                borderwidth=2,
                                relief='solid',
                                font=('Segoe UI', 10),
                                highlightthickness=0,
                                activestyle='none',
                                selectborderwidth=0
                            )
                    
                    # Try to find popup window using tkinter's internal structure
                    popup_window = combobox.tk.call('tk::Combobox::PopdownWindow', combobox)
                    if popup_window:
                        # Configure popup window background
                        combobox.tk.call(popup_window, 'configure', '-bg', '#2a2a2a')
                except:
                    pass
            
            # Schedule styling after popup appears
            combobox.after(10, style_popup)
        except:
            pass  # Silently fail if styling not possible
    
    def _save_settings_and_close(self, window):
        """Save all settings and close window"""
        settings = {
            # Execution/Automation Settings
            "execution_speed": self.speed_var.get(),
            "delay_between_actions": self.delay_var.get(),
            "countdown_before_start": self.countdown_var.get(),
            
            # Safety Settings
            "block_dangerous_actions": self.block_dangerous_var.get(),
            "block_close_button_clicks": self.block_close_var.get(),
            "block_ctrl_c": self.block_ctrl_c_var.get(),
            "block_escape": self.block_escape_var.get(),
            "require_confirmation": self.require_confirmation_var.get(),
            
            # Screen Capture Settings
            "auto_screenshot": getattr(self, 'auto_screenshot_var', tk.BooleanVar(value=True)).get(),
            "screenshot_quality": getattr(self, 'screenshot_quality_var', tk.IntVar(value=90)).get(),
            "screenshot_format": getattr(self, 'screenshot_format_var', tk.StringVar(value="PNG")).get(),
            
            # Audio Settings
            "microphone_device": getattr(self, 'microphone_device_var', tk.StringVar(value="default")).get(),
            "audio_energy_threshold": getattr(self, 'audio_energy_threshold_var', tk.IntVar(value=300)).get(),
            "tts_enabled": getattr(self, 'tts_enabled_var', tk.BooleanVar(value=True)).get(),
            "tts_rate": getattr(self, 'tts_rate_var', tk.IntVar(value=150)).get(),
            
            # AI/LLM Settings
            "ai_provider": getattr(self, 'ai_provider_var', tk.StringVar(value="gemini")).get(),
            "ai_api_key": getattr(self, 'ai_api_key_var', tk.StringVar(value="")).get(),
            "ai_temperature": getattr(self, 'ai_temperature_var', tk.DoubleVar(value=0.7)).get(),
            "ai_max_tokens": getattr(self, 'ai_max_tokens_var', tk.IntVar(value=1000)).get(),
            
            # Pattern Recognition Settings
            "pattern_detection_enabled": getattr(self, 'pattern_detection_enabled_var', tk.BooleanVar(value=True)).get(),
            "pattern_sensitivity": getattr(self, 'pattern_sensitivity_var', tk.DoubleVar(value=0.8)).get(),
            "ocr_enabled": getattr(self, 'ocr_enabled_var', tk.BooleanVar(value=True)).get(),
            "ocr_confidence": getattr(self, 'ocr_confidence_var', tk.DoubleVar(value=0.7)).get(),
            
            # Storage Settings
            "data_directory": getattr(self, 'data_dir_var', tk.StringVar(value="neuralink_data")).get(),
            "max_storage_size_mb": getattr(self, 'max_storage_size_var', tk.IntVar(value=1000)).get(),
            "auto_cleanup": getattr(self, 'auto_cleanup_var', tk.BooleanVar(value=True)).get(),
            
            # Privacy Settings
            "record_audio": getattr(self, 'record_audio_var', tk.BooleanVar(value=False)).get(),
            "record_screen": getattr(self, 'record_screen_var', tk.BooleanVar(value=False)).get(),
            "send_data_to_cloud": getattr(self, 'send_data_to_cloud_var', tk.BooleanVar(value=False)).get(),
            "encrypt_data": getattr(self, 'encrypt_data_var', tk.BooleanVar(value=True)).get(),
            
            # UI Settings
            "auto_refresh_workflows": self.auto_refresh_var.get(),
            "refresh_interval": self.refresh_interval_var.get(),
            "show_progress_details": self.show_progress_var.get(),
            
            # Workflow Settings
            "max_workflows_to_load": self.max_workflows_var.get(),
            "filter_empty_workflows": self.filter_empty_var.get(),
            "auto_save_execution_log": self.auto_save_log_var.get(),
            
            # Advanced Settings
            "coordinate_validation": getattr(self, 'coord_validation_var', tk.BooleanVar(value=True)).get(),
            "screen_bounds_check": getattr(self, 'screen_bounds_var', tk.BooleanVar(value=True)).get(),
            "close_button_area_margin": self.close_margin_var.get(),
            "close_button_area_top": self.close_top_var.get(),
            "log_level": self.log_level_var.get(),
            "log_to_file": self.log_to_file_var.get()
        }
        
        self.settings_manager.save_settings(settings)
        messagebox.showinfo("Settings Saved", "Settings have been saved successfully!")
        window.destroy()
        
        # Reload workflows if max changed
        if self.settings_manager.get("max_workflows_to_load") != len(self.workflows):
            self._load_workflows(show_notification=True)
        
        # Update auto-refresh indicator
        if hasattr(self, 'auto_refresh_indicator'):
            if self.settings_manager.get("auto_refresh_workflows", True):
                self.auto_refresh_indicator.config(text="🔄 Auto-refresh: ON", fg="#00ff88")
            else:
                self.auto_refresh_indicator.config(text="⏸ Auto-refresh: OFF", fg="#888888")
        
        # Restart auto-refresh if needed
        if self.settings_manager.get("auto_refresh_workflows", True):
            self._start_auto_refresh()
        else:
            # Clear known files to force refresh on next enable
            self.known_workflow_files.clear()
    
    def _reset_settings(self):
        """Reset all settings to defaults"""
        if messagebox.askyesno("Reset Settings", "Are you sure you want to reset all settings to defaults?"):
            self.settings_manager.save_settings(self.settings_manager.default_settings.copy())
            messagebox.showinfo("Settings Reset", "Settings have been reset to defaults. Please reopen settings to see changes.")
    
    def _start_auto_refresh(self):
        """Start auto-refresh timer"""
        if self.settings_manager.get("auto_refresh_workflows", True):
            # Check more frequently when observing, less frequently when not
            base_interval = self.settings_manager.get("refresh_interval", 5)
            interval = (base_interval * 1000) if not self.is_observing else (3000)  # 3 seconds when observing, settings-based when not
            self.root.after(interval, self._auto_refresh_workflows)
    
    def _auto_refresh_workflows(self):
        """Auto-refresh workflows with new workflow detection (YAML and JSON)"""
        if self.settings_manager.get("auto_refresh_workflows", True):
            # Check for new files before loading (both YAML and JSON)
            current_files = set()
            data_dir = self.executor.data_dir
            
            # Check YAML files (primary format) - both .yaml and .element_based.yaml
            yaml_files_list = (
                list(data_dir.glob("learned_actions_*.yaml")) + 
                list(data_dir.glob("learned_actions_*.element_based.yaml"))
            )
            for yaml_file in yaml_files_list:
                current_files.add(yaml_file.name)
            
            # Check JSON files (only if YAML doesn't exist)
            json_files = list(data_dir.glob("learned_actions_*.json"))
            for json_file in json_files:
                yaml_version = json_file.with_suffix('.yaml')
                element_based_yaml = json_file.with_suffix('.element_based.yaml')
                if not yaml_version.exists() and not element_based_yaml.exists():
                    current_files.add(json_file.name)
            
            # Detect changes - compare with known_workflow_files
            new_files = current_files - self.known_workflow_files
            file_count_changed = len(current_files) != len(self.known_workflow_files)
            
            # Also check database for new workflows
            db_changed = self._check_database_changes()
            
            # Reload if there are changes
            if new_files:
                print(f"🔄 [Auto-refresh] Detected {len(new_files)} new workflow file(s): {list(new_files)[:3]}")
                self._load_workflows(show_notification=True)
            elif file_count_changed or db_changed:
                print(f"🔄 [Auto-refresh] File count changed or database changed, reloading workflows")
                self._load_workflows(show_notification=False)
            # Don't reload if nothing changed (to avoid unnecessary work)
            
            self._start_auto_refresh()  # Schedule next refresh
    
    def _check_database_changes(self):
        """Check if database has new workflows"""
        try:
            db_path = self.executor.data_dir / "neuralink.db"
            if not db_path.exists():
                return False
            
            # Check modification time
            current_mtime = db_path.stat().st_mtime
            
            # Store last known mtime
            if self.last_db_mtime is None:
                self.last_db_mtime = current_mtime
                return False
            
            if current_mtime > self.last_db_mtime:
                self.last_db_mtime = current_mtime
                return True
            
            return False
        except:
            return False
    
    def _show_workflow_details(self):
        """Show details of selected workflow"""
        selection = self.workflows_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a workflow to view details.")
            return
        
        try:
            workflow = self.workflows[selection[0]]
            
            # Safely get actions list
            actions = workflow.get('actions', [])
            if not isinstance(actions, list):
                actions = []
            
            actions_count = len(actions)
            
            details = f"""Workflow Details
{'=' * 50}

Name: {workflow.get('name', 'N/A')}
Description: {workflow.get('description', 'N/A')}
Actions: {actions_count}
Pattern Type: {workflow.get('pattern_type', 'N/A')}
Success Rate: {workflow.get('success_rate', 0) * 100:.1f}%
Executions: {workflow.get('execution_count', 0)}
Created: {workflow.get('created_at', 'N/A')}

First 5 Actions:
"""
            for i, action in enumerate(actions[:5], 1):
                try:
                    action_desc = self.executor._format_action_description(action)
                    details += f"  {i}. {action_desc}\n"
                except Exception as e:
                    details += f"  {i}. [Error formatting action: {e}]\n"
            
            if actions_count > 5:
                details += f"  ... and {actions_count - 5} more actions\n"
            
            messagebox.showinfo("Workflow Details", details)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to show workflow details:\n{e}")
            import traceback
            traceback.print_exc()
    
    def run(self):
        """Run the application"""
        self.root.mainloop()


if __name__ == "__main__":
    print("🚀 Launching The AGI Assistant - Desktop AI Dashcam")
    print("=" * 60)
    
    app = ModernAGIAssistant()
    app.run()

