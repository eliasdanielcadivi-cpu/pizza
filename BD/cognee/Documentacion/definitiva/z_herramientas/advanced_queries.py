import os
from pathlib import Path
from typing import List, Tuple, Dict, Optional

# Handle import based on execution context
try:
    # When running as part of the package
    from .query_documentation import get_section_content
    from .utils import load_index, find_file_in_index, extract_lines_from_file
except ImportError:
    # When running directly or from outside the package
    from query_documentation import get_section_content
    from utils import load_index, find_file_in_index, extract_lines_from_file

def get_section_by_range(file_path: str, start_addr: str, end_addr: str, index_path: str = None) -> str:
    """
    Get content spanning multiple sections from start_addr to end_addr.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        start_addr: Starting section address in format "X.Y"
        end_addr: Ending section address in format "X.Y"
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        String containing the content from start to end section
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry or "sections" not in file_entry:
        raise ValueError(f"File {file_path} not found in index or has no sections")
    
    sections = file_entry["sections"]
    
    # Find start and end positions
    start_idx = None
    end_idx = None
    
    for i, section in enumerate(sections):
        if section["addr"] == start_addr:
            start_idx = i
        if section["addr"] == end_addr:
            end_idx = i
    
    if start_idx is None or end_idx is None:
        raise ValueError(f"One of the addresses ({start_addr}, {end_addr}) not found in {file_path}")
    
    if start_idx > end_idx:
        raise ValueError("Start address must come before end address")
    
    # Get the start line of the first section and end line of the last section
    start_line = sections[start_idx]["line"]
    end_line = sections[end_idx]["line"] - 1  # -1 to not include the next section's header
    
    # If this is the last section, get to the end of the file
    if end_idx == len(sections) - 1:
        doc_path = Path(__file__).parent.parent / file_path
        with open(doc_path, 'r', encoding='utf-8') as f:
            total_lines = len(f.readlines())
        end_line = total_lines
    
    return extract_lines_from_file(file_path, start_line, end_line)

def get_adjacent_sections(file_path: str, section_addr: str, before: int = 0, after: int = 0, index_path: str = None) -> Dict[str, str]:
    """
    Get content of adjacent sections relative to a given section.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        section_addr: Reference section address in format "X.Y"
        before: Number of previous sections to include
        after: Number of following sections to include
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        Dictionary mapping section addresses to their content
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry or "sections" not in file_entry:
        raise ValueError(f"File {file_path} not found in index or has no sections")
    
    sections = file_entry["sections"]
    
    # Find the reference section
    ref_idx = None
    for i, section in enumerate(sections):
        if section["addr"] == section_addr:
            ref_idx = i
            break
    
    if ref_idx is None:
        raise ValueError(f"Section {section_addr} not found in {file_path}")
    
    # Determine the range of sections to retrieve
    start_idx = max(0, ref_idx - before)
    end_idx = min(len(sections) - 1, ref_idx + after)
    
    results = {}
    for i in range(start_idx, end_idx + 1):
        sec_addr = sections[i]["addr"]
        try:
            content = get_section_content(file_path, sec_addr, index_path=index_path)
            results[sec_addr] = content
        except Exception as e:
            results[sec_addr] = f"Error retrieving section {sec_addr}: {str(e)}"
    
    return results

def get_sections_by_level_range(file_path: str, min_level: int, max_level: int, index_path: str = None) -> Dict[str, str]:
    """
    Get all sections within a level range from a file.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        min_level: Minimum header level to include (1 for H1, 2 for H2, etc.)
        max_level: Maximum header level to include
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        Dictionary mapping section addresses to their content
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry or "sections" not in file_entry:
        return {}
    
    results = {}
    for section in file_entry["sections"]:
        section_level = int(section["addr"].split(".")[0])
        if min_level <= section_level <= max_level:
            try:
                content = get_section_content(file_path, section["addr"], index_path=index_path)
                results[section["addr"]] = content
            except Exception as e:
                results[section["addr"]] = f"Error retrieving section {section['addr']}: {str(e)}"
    
    return results

def get_context_around_line(file_path: str, line_number: int, context_lines: int = 5, index_path: str = None) -> str:
    """
    Get content around a specific line number.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        line_number: Line number to center the context around
        context_lines: Number of lines before and after to include
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        String containing the content around the specified line
    """
    abs_file_path = Path(__file__).parent.parent / file_path
    
    if not os.path.exists(abs_file_path):
        raise FileNotFoundError(f"Documentation file not found: {abs_file_path}")
    
    with open(abs_file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Calculate the range of lines to extract
    start_line = max(1, line_number - context_lines)
    end_line = min(len(lines), line_number + context_lines)
    
    # Extract the lines (adjusting for 0-indexed list)
    context_lines_list = lines[start_line - 1:end_line]
    
    # Add line numbers to each line
    numbered_context = []
    for i, line in enumerate(context_lines_list, start=start_line):
        numbered_context.append(f"{i:4d}: {line.rstrip()}")
    
    return "\n".join(numbered_context)

def get_all_content_by_pattern(pattern_func, index_path: str = None) -> List[Dict[str, str]]:
    """
    Get content based on a custom pattern function.
    
    Args:
        pattern_func: Function that takes (file_path, section_addr, title) and returns True if matches
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of dictionaries containing file path, section info, and content for matches
    """
    index_data = load_index(index_path)
    results = []
    
    def search_recursive(node):
        if node["type"] == "file" and "sections" in node:
            for section in node["sections"]:
                if pattern_func(node["path"], section["addr"], section["title"]):
                    try:
                        content = get_section_content(node["path"], section["addr"], index_path=index_path)
                        results.append({
                            "file_path": node["path"],
                            "section_addr": section["addr"],
                            "title": section["title"],
                            "content": content
                        })
                    except Exception as e:
                        results.append({
                            "file_path": node["path"],
                            "section_addr": section["addr"],
                            "title": section["title"],
                            "error": str(e),
                            "content": ""
                        })
        elif node["type"] == "directory":
            for child in node.get("children", []):
                search_recursive(child)
    
    search_recursive(index_data)
    return results

def get_hierarchical_content(file_path: str, base_addr: str, include_subsections: bool = True, index_path: str = None) -> Dict[str, str]:
    """
    Get content of a section and optionally all its subsections.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        base_addr: Base section address in format "X.Y"
        include_subsections: Whether to include subsections of the base section
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        Dictionary mapping section addresses to their content
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry or "sections" not in file_entry:
        return {}
    
    base_level = int(base_addr.split('.')[0])
    results = {}
    
    # Add the base section
    try:
        content = get_section_content(file_path, base_addr, index_path=index_path)
        results[base_addr] = content
    except Exception as e:
        results[base_addr] = f"Error retrieving section {base_addr}: {str(e)}"
        return results  # If base section fails, return with error
    
    if not include_subsections:
        return results
    
    # Add all subsections (sections with higher level that appear after base section
    # and before the next same-level section)
    sections = file_entry["sections"]
    base_idx = None
    
    for i, section in enumerate(sections):
        if section["addr"] == base_addr:
            base_idx = i
            break
    
    if base_idx is None:
        return results
    
    # Look for subsections after the base section
    for i in range(base_idx + 1, len(sections)):
        section_addr = sections[i]["addr"]
        section_level = int(section_addr.split('.')[0])
        
        # If we reach a section at the same or higher level than base, stop
        if section_level <= base_level:
            break
        
        # This is a subsection, add it
        try:
            content = get_section_content(file_path, section_addr, index_path=index_path)
            results[section_addr] = content
        except Exception as e:
            results[section_addr] = f"Error retrieving section {section_addr}: {str(e)}"
    
    return results