"""
UI Element Recognition System
Replaces coordinate-based clicks with intelligent element detection
"""

import pyautogui
import cv2
import numpy as np
from typing import Dict, List, Tuple, Optional, Any
from pathlib import Path
import json
import time
from PIL import Image
import pytesseract
import re
import os

# Configure Tesseract path for Windows (auto-detect)
if os.name == 'nt':  # Windows
    tesseract_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for path in tesseract_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            break


class UIElementRecognizer:
    """🔍 Intelligent UI Element Recognition System"""
    
    def __init__(self, data_dir: Path = None):
        self.data_dir = data_dir or Path("neuralink_data")
        self.elements_dir = self.data_dir / "ui_elements"
        self.elements_dir.mkdir(parents=True, exist_ok=True)
        
        # Element cache
        self.element_cache = {}
        self.load_element_cache()
        
        # OCR settings
        self.use_ocr = True
        try:
            pytesseract.get_tesseract_version()
        except:
            self.use_ocr = False
            print("⚠️ Tesseract OCR not available - text recognition disabled")
    
    def load_element_cache(self):
        """Load cached element definitions"""
        cache_file = self.elements_dir / "element_cache.json"
        if cache_file.exists():
            try:
                with open(cache_file, 'r') as f:
                    self.element_cache = json.load(f)
            except:
                self.element_cache = {}
    
    def save_element_cache(self):
        """Save element definitions to cache"""
        cache_file = self.elements_dir / "element_cache.json"
        with open(cache_file, 'w') as f:
            json.dump(self.element_cache, f, indent=2)
    
    def capture_element_screenshot(self, x: int, y: int, width: int = 100, height: int = 30, 
                                   element_name: str = None) -> Optional[Path]:
        """Capture screenshot of a UI element for template matching"""
        try:
            # Capture region around the click point
            screenshot = pyautogui.screenshot(region=(x - width//2, y - height//2, width, height))
            
            # Save as template
            if element_name:
                filename = f"{element_name}_{int(time.time())}.png"
            else:
                filename = f"element_{x}_{y}_{int(time.time())}.png"
            
            filepath = self.elements_dir / filename
            screenshot.save(filepath)
            return filepath
        except Exception as e:
            print(f"⚠️ Failed to capture element screenshot: {e}")
            return None
    
    def find_element_by_text(self, text: str, region: Tuple[int, int, int, int] = None) -> Optional[Tuple[int, int]]:
        """Find UI element by text content using OCR"""
        if not self.use_ocr:
            return None
        
        try:
            # Capture screen or region
            if region:
                screenshot = pyautogui.screenshot(region=region)
            else:
                screenshot = pyautogui.screenshot()
            
            # Convert to numpy array for OCR
            img_array = np.array(screenshot)
            
            # Use OCR to find text
            ocr_data = pytesseract.image_to_data(img_array, output_type=pytesseract.Output.DICT)
            
            # Search for matching text
            text_lower = text.lower()
            for i, word in enumerate(ocr_data['text']):
                if text_lower in word.lower():
                    x = ocr_data['left'][i] + ocr_data['width'][i] // 2
                    y = ocr_data['top'][i] + ocr_data['height'][i] // 2
                    return (x, y)
            
            return None
        except Exception as e:
            print(f"⚠️ Text search failed: {e}")
            return None
    
    def find_element_by_image(self, template_path: Path, confidence: float = 0.8) -> Optional[Tuple[int, int]]:
        """Find UI element by image template matching"""
        try:
            if not template_path.exists():
                return None
            
            # Load template
            template = cv2.imread(str(template_path))
            if template is None:
                return None
            
            # Capture current screen
            screenshot = pyautogui.screenshot()
            screenshot_cv = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
            
            # Template matching
            result = cv2.matchTemplate(screenshot_cv, template, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            
            if max_val >= confidence:
                # Return center of matched region
                h, w = template.shape[:2]
                x = max_loc[0] + w // 2
                y = max_loc[1] + h // 2
                return (x, y)
            
            return None
        except Exception as e:
            print(f"⚠️ Image matching failed: {e}")
            return None
    
    def find_element_by_pattern(self, pattern: Dict[str, Any]) -> Optional[Tuple[int, int]]:
        """
        Find element using multiple strategies
        
        Pattern format:
        {
            "text": "Button Text",
            "image": "path/to/template.png",
            "relative_to": {"x": 100, "y": 200},
            "offset": {"x": 50, "y": 10},
            "fallback_coords": {"x": 500, "y": 300}
        }
        """
        # Try text matching first
        if "text" in pattern:
            coords = self.find_element_by_text(pattern["text"])
            if coords:
                return coords
        
        # Try image matching
        if "image" in pattern:
            image_path = Path(pattern["image"])
            if not image_path.is_absolute():
                image_path = self.elements_dir / image_path
            coords = self.find_element_by_image(image_path)
            if coords:
                return coords
        
        # Try relative positioning
        if "relative_to" in pattern:
            rel_coords = pattern["relative_to"]
            offset = pattern.get("offset", {"x": 0, "y": 0})
            x = rel_coords["x"] + offset["x"]
            y = rel_coords["y"] + offset["y"]
            return (x, y)
        
        # Fallback to coordinates
        if "fallback_coords" in pattern:
            coords = pattern["fallback_coords"]
            return (coords["x"], coords["y"])
        
        return None
    
    def learn_element(self, x: int, y: int, element_name: str, 
                     capture_image: bool = True, extract_text: bool = True) -> Dict[str, Any]:
        """Learn a UI element and create a recognition pattern"""
        element_data = {
            "name": element_name,
            "learned_at": time.time(),
            "original_coords": {"x": x, "y": y}
        }
        
        # Capture element screenshot
        if capture_image:
            img_path = self.capture_element_screenshot(x, y, element_name=element_name)
            if img_path:
                element_data["image_template"] = str(img_path.relative_to(self.data_dir))
        
        # Extract text from element
        if extract_text and self.use_ocr:
            try:
                screenshot = pyautogui.screenshot(region=(x - 50, y - 15, 100, 30))
                text = pytesseract.image_to_string(screenshot).strip()
                if text:
                    element_data["text"] = text
            except:
                pass
        
        # Store in cache
        self.element_cache[element_name] = element_data
        self.save_element_cache()
        
        return element_data
    
    def recognize_and_click(self, element_name: str, button: str = "left") -> bool:
        """Recognize element and click it"""
        if element_name not in self.element_cache:
            print(f"⚠️ Element '{element_name}' not found in cache")
            return False
        
        element_data = self.element_cache[element_name]
        pattern = {
            "text": element_data.get("text"),
            "image": element_data.get("image_template"),
            "fallback_coords": element_data.get("original_coords")
        }
        
        coords = self.find_element_by_pattern(pattern)
        if coords:
            pyautogui.click(coords[0], coords[1], button=button)
            return True
        else:
            print(f"⚠️ Could not find element '{element_name}'")
            return False
    
    def convert_coordinate_action_to_element(self, action: Dict[str, Any], 
                                           element_name: str = None) -> Dict[str, Any]:
        """Convert coordinate-based action to element-based action"""
        if action.get("type") != "click":
            return action
        
        x = action.get("x", 0)
        y = action.get("y", 0)
        
        # Generate element name if not provided
        if not element_name:
            element_name = f"element_{x}_{y}"
        
        # Learn the element
        element_data = self.learn_element(x, y, element_name)
        
        # Convert action
        element_action = {
            "type": "click_element",
            "element_name": element_name,
            "button": action.get("button", "left"),
            "fallback_coords": {"x": x, "y": y},
            "element_data": element_data
        }
        
        return element_action
    
    def execute_element_action(self, action: Dict[str, Any]) -> bool:
        """Execute an element-based action"""
        if action.get("type") == "click_element":
            element_name = action.get("element_name")
            button = action.get("button", "left")
            
            # Try to find and click element
            success = self.recognize_and_click(element_name, button)
            
            # Fallback to coordinates if element not found
            if not success and "fallback_coords" in action:
                coords = action["fallback_coords"]
                pyautogui.click(coords["x"], coords["y"], button=button)
                return True
            
            return success
        
        return False


class SmartWorkflowConverter:
    """🔄 Converts coordinate-based workflows to element-based workflows"""
    
    def __init__(self, recognizer: UIElementRecognizer):
        self.recognizer = recognizer
    
    def analyze_workflow_for_elements(self, workflow: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze workflow and identify elements that can be converted"""
        converted_actions = []
        element_count = 0
        
        for i, action in enumerate(workflow.get("actions", [])):
            if action.get("type") == "click":
                x = action.get("x", 0)
                y = action.get("y", 0)
                
                # Check if this click is part of a pattern (repeated coordinates)
                # or if it's a significant UI element
                is_significant = self._is_significant_element(action, workflow.get("actions", []))
                
                if is_significant:
                    element_name = f"{workflow.get('name', 'workflow')}_element_{element_count}"
                    converted_action = self.recognizer.convert_coordinate_action_to_element(
                        action, element_name
                    )
                    converted_actions.append(converted_action)
                    element_count += 1
                else:
                    # Keep as coordinate-based for now
                    converted_actions.append(action)
            else:
                converted_actions.append(action)
        
        return {
            "name": workflow.get("name", "") + " (Element-Based)",
            "actions": converted_actions,
            "converted_elements": element_count,
            "original_workflow": workflow.get("name", "")
        }
    
    def _is_significant_element(self, action: Dict[str, Any], all_actions: List[Dict]) -> bool:
        """Determine if an action represents a significant UI element"""
        x = action.get("x", 0)
        y = action.get("y", 0)
        
        # Check if coordinates are in common UI areas (not random clicks)
        screen_width, screen_height = pyautogui.size()
        
        # Top menu bar area
        if y < 50:
            return True
        
        # Bottom taskbar area
        if y > screen_height - 50:
            return True
        
        # Left/right edges (sidebars)
        if x < 50 or x > screen_width - 50:
            return True
        
        # Check if this coordinate appears multiple times (likely a button)
        same_coord_count = sum(1 for a in all_actions 
                              if a.get("type") == "click" 
                              and abs(a.get("x", 0) - x) < 10 
                              and abs(a.get("y", 0) - y) < 10)
        
        if same_coord_count > 1:
            return True
        
        return False

