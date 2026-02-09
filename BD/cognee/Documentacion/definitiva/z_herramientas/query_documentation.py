import os
from pathlib import Path
from typing import List, Tuple, Union

# Handle import based on execution context
try:
    # When running as part of the package
    from .utils import load_index, find_file_in_index, extract_lines_from_file, get_section_range, get_section_by_title
except ImportError:
    # When running directly or from outside the package
    from utils import load_index, find_file_in_index, extract_lines_from_file, get_section_range, get_section_by_title

def get_section_content(file_path: str, section_addr: str = None, title: str = None, index_path: str = None) -> str:
    """
    Get content of a specific section from a documentation file.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        section_addr: Section address in format "X.Y" (e.g., "2.1"). 
                     If None, tries to find by title.
        title: Title of the section to find. Used if section_addr is None.
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        String containing the content of the requested section
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry:
        raise FileNotFoundError(f"File {file_path} not found in the index")
    
    if "sections" not in file_entry:
        # If the file has no sections, return the entire file content
        abs_file_path = Path(__file__).parent.parent / file_path
        with open(abs_file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    # Determine the section address
    if section_addr is None:
        if title is None:
            raise ValueError("Either section_addr or title must be provided")
        section_addr = get_section_by_title(file_entry, title)
        if section_addr is None:
            raise ValueError(f"Section with title '{title}' not found in {file_path}")
    
    # Get the line range for the section
    start_line, end_line = get_section_range(file_entry, section_addr)
    
    # Extract the content
    return extract_lines_from_file(file_path, start_line, end_line)

def get_full_documentation(file_path: str, index_path: str = None) -> str:
    """
    Get the full content of a documentation file.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        String containing the full content of the file
    """
    abs_file_path = Path(__file__).parent.parent / file_path
    with open(abs_file_path, 'r', encoding='utf-8') as f:
        return f.read()

def search_sections_by_title(title: str, index_path: str = None) -> List[Tuple[str, str]]:
    """
    Search for sections with a specific title across all documentation files.
    
    Args:
        title: Title to search for
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of tuples (file_path, section_addr) for all matching sections
    """
    index_data = load_index(index_path)
    results = []
    
    def search_recursive(node, title):
        if node["type"] == "file" and "sections" in node:
            for section in node["sections"]:
                if title.lower() in section["title"].lower():
                    results.append((node["path"], section["addr"]))
        elif node["type"] == "directory":
            for child in node.get("children", []):
                search_recursive(child, title)
    
    search_recursive(index_data, title)
    return results

def get_all_sections_in_file(file_path: str, index_path: str = None) -> List[dict]:
    """
    Get all sections in a specific file.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of section dictionaries with addr, title, and line info
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry or "sections" not in file_entry:
        return []
    
    return file_entry["sections"]

def get_toc_for_file(file_path: str, index_path: str = None) -> str:
    """
    Generate a table of contents for a specific file.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        String containing the table of contents for the file
    """
    sections = get_all_sections_in_file(file_path, index_path)
    if not sections:
        return f"No sections found in {file_path}"
    
    toc = f"Table of Contents for {file_path}\n"
    toc += "=" * len(toc) + "\n\n"
    
    for section in sections:
        indent = "  " * (int(section["addr"].split(".")[0]) - 1)
        toc += f"{indent}- {section['addr']}: {section['title']} (line {section['line']})\n"
    
    return toc