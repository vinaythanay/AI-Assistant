#!/usr/bin/env python3
"""
🔄 Auto-Convert Workflow to Element-Based YAML
==============================================
Automatically converts newly created JSON workflows to element-based YAML format.
This module can be imported and used in workflow learning systems.
"""

from pathlib import Path
from convert_workflows_to_element_based import WorkflowConverter


def auto_convert_workflow(json_file_path: Path) -> bool:
    """
    Automatically convert a JSON workflow file to element-based YAML format
    
    Args:
        json_file_path: Path to the JSON workflow file
        
    Returns:
        True if conversion was successful, False otherwise
    """
    try:
        converter = WorkflowConverter()
        return converter.convert_single_workflow(json_file_path)
    except Exception as e:
        print(f"⚠️ Auto-conversion failed for {json_file_path.name}: {e}")
        return False


def auto_convert_new_workflows(data_dir: Path = None) -> dict:
    """
    Automatically convert all new JSON workflows that don't have YAML versions
    
    Args:
        data_dir: Directory containing workflow files (default: neuralink_data)
        
    Returns:
        Dictionary with conversion results
    """
    try:
        converter = WorkflowConverter(data_dir)
        return converter.convert_new_workflows()
    except Exception as e:
        print(f"⚠️ Auto-conversion failed: {e}")
        return {"converted": 0, "failed": 1, "skipped": 0}


if __name__ == "__main__":
    """Run auto-conversion for new workflows"""
    import sys
    
    data_dir = Path("neuralink_data")
    if len(sys.argv) > 1:
        data_dir = Path(sys.argv[1])
    
    result = auto_convert_new_workflows(data_dir)
    
    if result["converted"] > 0:
        print(f"✅ Auto-converted {result['converted']} new workflow(s)")
    elif result.get("skipped", 0) > 0:
        print(f"✅ All workflows already converted ({result['skipped']} skipped)")
    else:
        print("ℹ️ No new workflows to convert")






