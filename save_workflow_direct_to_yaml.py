#!/usr/bin/env python3
"""
💾 Save Workflow Directly to YAML Format
========================================
Helper functions to save workflows directly in element-based YAML format,
avoiding the need for JSON intermediate files.
"""

import yaml
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any
from convert_workflows_to_element_based import WorkflowConverter


def save_workflow_to_yaml(
    actions: List[str],
    data_dir: Path = None,
    save_json_backup: bool = False,
    workflow_name: str = None
) -> Path:
    """
    Save workflow directly to element-based YAML format
    
    Args:
        actions: List of action strings (e.g., ["Click left at (100, 200)", "Type 'text'"])
        data_dir: Directory to save workflow files
        save_json_backup: Whether to also save JSON format for backward compatibility
        workflow_name: Optional custom workflow name
        
    Returns:
        Path to the created YAML file
    """
    if data_dir is None:
        data_dir = Path("neuralink_data")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate filename with consistent timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if workflow_name:
        # Sanitize workflow name for filename
        safe_name = "".join(c for c in workflow_name if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_name = safe_name.replace(' ', '_')[:50]  # Limit length
        filename_base = f"learned_actions_{safe_name}_{timestamp}"
    else:
        filename_base = f"learned_actions_{timestamp}"
    
    # Use .yaml extension (primary format)
    yaml_file = data_dir / f"{filename_base}.yaml"
    
    # Convert actions to YAML format
    converter = WorkflowConverter(data_dir)
    
    # Parse actions
    parsed_actions = [converter.parse_action_string(a) for a in actions]
    
    # Group typing actions
    grouped_actions = converter.group_typing_actions(parsed_actions)
    
    # Identify UI elements
    element_actions = converter.identify_ui_elements(grouped_actions)
    
    # Convert to YAML steps
    if not workflow_name:
        workflow_name = filename_base
    steps = converter.convert_to_yaml_steps(element_actions, workflow_name)
    
    # Create YAML content
    yaml_content = {
        "name": workflow_name,
        "description": f"Element-based workflow with {len(actions)} actions",
        "created_at": datetime.now().isoformat(),
        "steps": steps
    }
    
    # Write YAML file with proper formatting
    with open(yaml_file, 'w', encoding='utf-8') as f:
        # Write header comments
        f.write("# Element-based workflow\n")
        f.write("# Uses OCR/text recognition instead of fixed (x,y) clicks\n")
        f.write("# More stable across screen sizes, window positions, resolutions\n")
        f.write(f"# Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"# Actions: {len(actions)}\n")
        f.write("\n")
        
        # Write YAML content
        f.write("steps:\n")
        for step in steps:
            f.write("  - ")
            if len(step) == 1:
                key = list(step.keys())[0]
                value = step[key]
                
                if isinstance(value, str):
                    f.write(f'{key}: "{value}"\n')
                elif isinstance(value, dict):
                    f.write(f"{key}:\n")
                    for sub_key, sub_value in value.items():
                        if isinstance(sub_value, str):
                            f.write(f'      {sub_key}: "{sub_value}"\n')
                        else:
                            f.write(f"      {sub_key}: {sub_value}\n")
                else:
                    f.write(f"{key}: {value}\n")
            else:
                yaml.dump([step], f, default_flow_style=False, sort_keys=False, allow_unicode=True)
            f.write("\n")  # Blank line between steps
    
    print(f"💾 Workflow saved directly to YAML: {yaml_file.name}")
    
    # Optionally save JSON backup for backward compatibility
    if save_json_backup:
        json_file = data_dir / f"{filename_base}.json"
        import json
        with open(json_file, 'w') as f:
            json.dump(actions, f, indent=2)
        print(f"📄 JSON backup saved: {json_file.name}")
    
    return yaml_file


def save_workflow_dual_format(
    actions: List[str],
    data_dir: Path = None,
    workflow_name: str = None
) -> Dict[str, Path]:
    """
    Save workflow in both YAML (primary) and JSON (backup) formats
    
    Args:
        actions: List of action strings
        data_dir: Directory to save workflow files
        workflow_name: Optional custom workflow name
        
    Returns:
        Dictionary with 'yaml' and 'json' keys pointing to file paths
    """
    if data_dir is None:
        data_dir = Path("neuralink_data")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate consistent filename base for both files
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if workflow_name:
        safe_name = "".join(c for c in workflow_name if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_name = safe_name.replace(' ', '_')[:50]
        filename_base = f"learned_actions_{safe_name}_{timestamp}"
    else:
        filename_base = f"learned_actions_{timestamp}"
    
    # Save YAML (primary format) - use the same filename base
    yaml_file = save_workflow_to_yaml(
        actions, 
        data_dir=data_dir, 
        save_json_backup=False, 
        workflow_name=workflow_name
    )
    
    # If YAML save created a different filename, extract the base
    # Otherwise use our generated base
    yaml_stem = yaml_file.stem
    if yaml_stem.startswith("learned_actions_"):
        filename_base = yaml_stem  # Use the same base as YAML file
    
    # Save JSON (backup/compatibility format) with matching filename
    json_file = data_dir / f"{filename_base}.json"
    import json
    with open(json_file, 'w') as f:
        json.dump(actions, f, indent=2)
    
    print(f"📄 JSON backup saved: {json_file.name}")
    
    return {
        "yaml": yaml_file,
        "json": json_file,
        "primary": yaml_file  # YAML is the primary format
    }

