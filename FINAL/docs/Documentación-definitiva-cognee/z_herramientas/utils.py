import json
import os
from pathlib import Path
from typing import Dict, List, Tuple, Optional

def load_index(index_path: str = None) -> dict:
    """
    Load the enhanced index from JSON file.
    
    Args:
        index_path: Path to the enhanced_index.json file. 
                   If None, looks for it in the default location.
    
    Returns:
        Dictionary containing the enhanced index structure
    """
    if index_path is None:
        # Default location relative to this script
        script_dir = Path(__file__).parent
        index_path = script_dir.parent / "enhanced_index.json"
        
    if not os.path.exists(index_path):
        raise FileNotFoundError(f"Index file not found: {index_path}")
    
    with open(index_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def find_file_in_index(index_data: dict, file_path: str) -> Optional[dict]:
    """
    Find a file entry in the enhanced index by its path.
    
    Args:
        index_data: The loaded enhanced index dictionary
        file_path: Path to the file to find (relative to documentation root)
    
    Returns:
        File entry from the index or None if not found
    """
    def search_recursive(node, target_path):
        if node["type"] == "file" and node["path"] == target_path:
            return node
        elif node["type"] == "directory":
            for child in node.get("children", []):
                result = search_recursive(child, target_path)
                if result:
                    return result
        return None
    
    return search_recursive(index_data, file_path)

def extract_lines_from_file(file_path: str, start_line: int, end_line: int = None) -> str:
    """
    Extract specific lines from a markdown file.
    
    Args:
        file_path: Path to the markdown file
        start_line: Starting line number (1-indexed)
        end_line: Ending line number (1-indexed). If None, extracts just the start_line
    
    Returns:
        String containing the extracted lines
    """
    abs_file_path = Path(__file__).parent.parent / file_path
    
    if not os.path.exists(abs_file_path):
        raise FileNotFoundError(f"Documentation file not found: {abs_file_path}")
    
    with open(abs_file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Adjust for 0-indexed list
    start_idx = start_line - 1
    
    if end_line is None:
        # Extract just one line
        if 0 <= start_idx < len(lines):
            return lines[start_idx].rstrip('\n')
        else:
            return ""
    else:
        # Extract range of lines
        end_idx = end_line - 1
        
        # Ensure indices are within bounds
        start_idx = max(0, min(start_idx, len(lines) - 1))
        end_idx = max(start_idx, min(end_idx, len(lines) - 1))
        
        extracted_lines = lines[start_idx:end_idx + 1]
        return "".join(extracted_lines).rstrip('\n')

def get_section_range(index_entry: dict, section_addr: str) -> Tuple[int, int]:
    """
    Determine the line range for a section based on its address.
    
    Args:
        index_entry: The file entry from the index that contains sections
        section_addr: Section address in format "X.Y" (e.g., "2.1")
    
    Returns:
        Tuple of (start_line, end_line) for the section
    """
    sections = index_entry.get("sections", [])
    
    # Find the target section
    target_idx = None
    for i, section in enumerate(sections):
        if section["addr"] == section_addr:
            target_idx = i
            break
    
    if target_idx is None:
        raise ValueError(f"Section {section_addr} not found in file")
    
    start_line = sections[target_idx]["line"]
    
    # Determine end line - either the next section or end of file
    if target_idx + 1 < len(sections):
        end_line = sections[target_idx + 1]["line"] - 1
    else:
        # For the last section, we need to determine the end differently
        # For now, we'll return the start line as both start and end
        # In a real implementation, we might want to read the file to find the actual end
        # of the section by looking for the next header or end of file
        doc_path = Path(__file__).parent.parent / index_entry["path"]
        with open(doc_path, 'r', encoding='utf-8') as f:
            total_lines = len(f.readlines())
        end_line = total_lines
    
    return start_line, end_line

def get_section_by_title(index_entry: dict, title: str) -> Optional[str]:
    """
    Find a section address by its title.
    
    Args:
        index_entry: The file entry from the index that contains sections
        title: Title of the section to find
    
    Returns:
        Section address in format "X.Y" or None if not found
    """
    sections = index_entry.get("sections", [])
    
    for section in sections:
        if section["title"].lower() == title.lower():
            return section["addr"]
    
    return None