"""
AI-Powered Workflow Analyzer
Uses LLM (OpenAI/ChatGPT or Google Gemini) to analyze workflows and provide intelligent suggestions
"""

import json
import os
import re
from typing import List, Dict, Optional
from datetime import datetime

# Try to load .env file if python-dotenv is available
try:
    from dotenv import load_dotenv
    load_dotenv()  # Load .env file if it exists
except ImportError:
    pass  # python-dotenv not installed, use environment variables only


class WorkflowAnalyzer:
    """🧠 AI-Powered Workflow Analyzer"""
    
    def __init__(self):
        # Load from .env file or environment variables
        self.api_key_openai = os.getenv("OPENAI_API_KEY")
        self.api_key_gemini = os.getenv("GEMINI_API_KEY")
        self.preferred_provider = os.getenv("AI_PROVIDER", "gemini")  # "openai" or "gemini"
    
    def analyze_workflow(self, workflow_actions: List[str], workflow_name: str = "") -> Dict:
        """
        Analyze a workflow using AI and provide intelligent suggestions
        
        Args:
            workflow_actions: List of action strings like ["Click left at (100, 200)", "Type 'hello'"]
            workflow_name: Optional workflow name
        
        Returns:
            Dict with analysis, description, suggestions, and insights
        """
        if not workflow_actions:
            return {
                "description": "Empty workflow - no actions detected",
                "suggestions": [],
                "insights": [],
                "confidence": 0.0
            }
        
        # Try to use AI API, fallback to local analysis
        try:
            if self.preferred_provider == "gemini" and self.api_key_gemini:
                return self._analyze_with_gemini(workflow_actions, workflow_name)
            elif self.preferred_provider == "openai" and self.api_key_openai:
                return self._analyze_with_openai(workflow_actions, workflow_name)
            else:
                return self._analyze_locally(workflow_actions, workflow_name)
        except Exception as e:
            print(f"⚠️ AI analysis error: {e}, using local analysis")
            return self._analyze_locally(workflow_actions, workflow_name)
    
    def _analyze_with_gemini(self, workflow_actions: List[str], workflow_name: str) -> Dict:
        """Analyze workflow using Google Gemini API"""
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=self.api_key_gemini)
            # Try gemini-2.5-flash first (faster), fallback to gemini-pro
            try:
                model = genai.GenerativeModel('gemini-2.5-flash')
            except:
                model = genai.GenerativeModel('gemini-pro')
            
            # Create prompt
            actions_text = "\n".join([f"{i+1}. {action}" for i, action in enumerate(workflow_actions)])
            prompt = f"""Analyze this workflow and provide concise, actionable feedback.

Workflow: {workflow_name}
Actions:
{actions_text}

Return ONLY valid JSON (no markdown, no explanations):
{{
    "description": "One sentence describing what this workflow does",
    "suggestions": ["Short suggestion 1 (max 80 chars)", "Short suggestion 2", "Short suggestion 3"],
    "insights": ["Brief insight 1 (max 60 chars)", "Brief insight 2"],
    "workflow_type": "Type name",
    "confidence": 0.85
}}

Rules:
- Suggestions: 3 maximum, each under 80 characters, no emojis, actionable and unique
- Insights: 2 maximum, each under 60 characters, factual only
- Description: One clear sentence under 120 characters
- No repetition between suggestions
- Focus on practical improvements only"""
            
            response = model.generate_content(prompt)
            result_text = response.text
            
            # Try to extract JSON from response
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0].strip()
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0].strip()
            elif "{" in result_text:
                # Extract just the JSON part
                start = result_text.find("{")
                end = result_text.rfind("}") + 1
                if start >= 0 and end > start:
                    result_text = result_text[start:end]
            
            result = json.loads(result_text)
            # Clean and normalize the result
            result = self._clean_analysis_result(result)
            return result
            
        except ImportError:
            print("⚠️ google-generativeai not installed. Install with: pip install google-generativeai")
            return self._analyze_locally(workflow_actions, workflow_name)
        except Exception as e:
            print(f"⚠️ Gemini API error: {e}")
            return self._analyze_locally(workflow_actions, workflow_name)
    
    def _analyze_with_openai(self, workflow_actions: List[str], workflow_name: str) -> Dict:
        """Analyze workflow using OpenAI API"""
        try:
            import openai
            
            openai.api_key = self.api_key_openai
            
            # Create prompt
            actions_text = "\n".join([f"{i+1}. {action}" for i, action in enumerate(workflow_actions)])
            prompt = f"""Analyze this workflow and provide concise, actionable feedback.

Workflow: {workflow_name}
Actions:
{actions_text}

Return ONLY valid JSON (no markdown, no explanations):
{{
    "description": "One sentence describing what this workflow does",
    "suggestions": ["Short suggestion 1 (max 80 chars)", "Short suggestion 2", "Short suggestion 3"],
    "insights": ["Brief insight 1 (max 60 chars)", "Brief insight 2"],
    "workflow_type": "Type name",
    "confidence": 0.85
}}

Rules:
- Suggestions: 3 maximum, each under 80 characters, no emojis, actionable and unique
- Insights: 2 maximum, each under 60 characters, factual only
- Description: One clear sentence under 120 characters
- No repetition between suggestions
- Focus on practical improvements only"""
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert workflow automation analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            result_text = response.choices[0].message.content
            
            # Try to extract JSON from response
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0].strip()
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0].strip()
            elif "{" in result_text:
                # Extract just the JSON part
                start = result_text.find("{")
                end = result_text.rfind("}") + 1
                if start >= 0 and end > start:
                    result_text = result_text[start:end]
            
            result = json.loads(result_text)
            # Clean and normalize the result
            result = self._clean_analysis_result(result)
            return result
            
        except ImportError:
            print("⚠️ openai not installed. Install with: pip install openai")
            return self._analyze_locally(workflow_actions, workflow_name)
        except Exception as e:
            print(f"⚠️ OpenAI API error: {e}")
            return self._analyze_locally(workflow_actions, workflow_name)
    
    def _analyze_locally(self, workflow_actions: List[str], workflow_name: str) -> Dict:
        """Local intelligent analysis without API"""
        # Analyze action patterns
        click_count = sum(1 for a in workflow_actions if "Click" in a)
        type_count = sum(1 for a in workflow_actions if "Type" in a)
        scroll_count = sum(1 for a in workflow_actions if "Scroll" in a)
        press_count = sum(1 for a in workflow_actions if "Press" in a)
        
        # Determine workflow type
        workflow_type = self._detect_workflow_type(workflow_actions)
        
        # Generate description
        description = self._generate_description(workflow_actions, workflow_type, click_count, type_count)
        
        # Generate suggestions
        suggestions = self._generate_suggestions(workflow_actions, click_count, type_count, scroll_count)
        
        # Generate insights
        insights = self._generate_insights(workflow_actions, workflow_type)
        
        return {
            "description": description,
            "suggestions": suggestions,
            "insights": insights,
            "workflow_type": workflow_type,
            "confidence": 0.75  # Local analysis confidence
        }
    
    def _detect_workflow_type(self, actions: List[str]) -> str:
        """Detect the type of workflow"""
        action_text = " ".join(actions).lower()
        
        if "chrome" in action_text or "browser" in action_text or "google" in action_text:
            return "Web Navigation"
        elif any("Type" in a and len(a) > 10 for a in actions):
            return "Data Entry"
        elif click_count := sum(1 for a in actions if "Click" in a) > 5:
            return "UI Navigation"
        elif scroll_count := sum(1 for a in actions if "Scroll" in a) > 3:
            return "Content Browsing"
        else:
            return "General Automation"
    
    def _generate_description(self, actions: List[str], workflow_type: str, clicks: int, types: int) -> str:
        """Generate workflow description"""
        if workflow_type == "Web Navigation":
            return f"This workflow appears to navigate a web browser with {clicks} clicks and {types} text inputs. It likely opens websites, clicks links, or fills forms."
        elif workflow_type == "Data Entry":
            return f"This workflow performs data entry with {types} text inputs and {clicks} clicks. It may be filling forms or entering information."
        elif workflow_type == "UI Navigation":
            return f"This workflow navigates through a user interface with {clicks} clicks. It may be opening applications or navigating menus."
        elif workflow_type == "Content Browsing":
            return f"This workflow browses content with scrolling and clicking actions. It may be reading documents or browsing lists."
        else:
            return f"This workflow contains {len(actions)} actions including {clicks} clicks and {types} text inputs."
    
    def _generate_suggestions(self, actions: List[str], clicks: int, types: int, scrolls: int) -> List[str]:
        """Generate intelligent suggestions - concise and non-repetitive"""
        suggestions = []
        seen = set()
        
        # Check for coordinate-based clicks (highest priority)
        coord_clicks = [a for a in actions if "Click" in a and ("at (" in a or "x=" in a.lower())]
        if len(coord_clicks) > 2:
            key = "coordinate"
            if key not in seen:
                suggestions.append("Convert to element-based clicks for better stability")
                seen.add(key)
        
        # Check for many clicks
        if clicks > 5 and "keyboard" not in seen:
            suggestions.append("Use keyboard shortcuts to reduce clicks")
            seen.add("keyboard")
        
        # Check for repeated typing
        if types > 3 and "template" not in seen:
            suggestions.append("Use text templates for repeated input")
            seen.add("template")
        
        # Check for excessive scrolling
        if scrolls > 2 and "scroll" not in seen and len(suggestions) < 3:
            suggestions.append("Use search instead of scrolling")
            seen.add("scroll")
        
        # Limit to 3 suggestions max
        return suggestions[:3]
    
    def _generate_insights(self, actions: List[str], workflow_type: str) -> List[str]:
        """Generate insights about the workflow"""
        insights = []
        
        insights.append(f"Type: {workflow_type}")
        insights.append(f"Actions: {len(actions)}")
        
        # Action distribution (only if meaningful)
        if len(actions) > 0:
            click_pct = (sum(1 for a in actions if "Click" in a) / len(actions)) * 100
            type_pct = (sum(1 for a in actions if "Type" in a) / len(actions)) * 100
            
            if click_pct > 50:
                insights.append(f"Clicks: {int(click_pct)}%")
            if type_pct > 20:
                insights.append(f"Text Input: {int(type_pct)}%")
        
        # Limit to 2-3 insights max
        return insights[:3]
    
    def _clean_analysis_result(self, result: Dict) -> Dict:
        """Clean and normalize AI analysis result"""
        # Clean description
        description = result.get("description", "")
        if len(description) > 150:
            description = description[:147] + "..."
        result["description"] = description.strip()
        
        # Clean and deduplicate suggestions
        suggestions = result.get("suggestions", [])
        cleaned_suggestions = []
        seen_suggestions = set()
        
        for suggestion in suggestions:
            if not suggestion:
                continue
            
            # Remove emojis and clean text
            cleaned = re.sub(r'[💡⚠️✅🔍📊📈🖱️⌨️⚡🔧]', '', suggestion).strip()
            
            # Remove common prefixes
            cleaned = re.sub(r'^(Utilize|Implement|Define|Add|Streamline|Consider|Use|Try):?\s*', '', cleaned, flags=re.IGNORECASE)
            
            # Limit length
            if len(cleaned) > 100:
                cleaned = cleaned[:97] + "..."
            
            # Create a key for deduplication (lowercase, no punctuation)
            key = re.sub(r'[^\w\s]', '', cleaned.lower()).strip()
            
            # Skip if too similar to existing suggestions
            if key and len(key) > 10:
                is_duplicate = False
                for seen in seen_suggestions:
                    # Check similarity (simple word overlap)
                    words = set(key.split())
                    seen_words = set(seen.split())
                    if len(words & seen_words) / max(len(words), len(seen_words)) > 0.6:
                        is_duplicate = True
                        break
                
                if not is_duplicate:
                    cleaned_suggestions.append(cleaned)
                    seen_suggestions.add(key)
        
        # Limit to 3 suggestions
        result["suggestions"] = cleaned_suggestions[:3]
        
        # Clean insights
        insights = result.get("insights", [])
        cleaned_insights = []
        for insight in insights:
            if not insight:
                continue
            # Remove emojis
            cleaned = re.sub(r'[💡⚠️✅🔍📊📈🖱️⌨️⚡🔧]', '', insight).strip()
            if len(cleaned) > 80:
                cleaned = cleaned[:77] + "..."
            cleaned_insights.append(cleaned)
        
        # Limit to 2 insights
        result["insights"] = cleaned_insights[:2]
        
        return result

