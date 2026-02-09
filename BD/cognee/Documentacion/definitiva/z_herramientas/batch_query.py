import os
from pathlib import Path
from typing import List, Tuple, Dict

# Handle import based on execution context
try:
    # When running as part of the package
    from .query_documentation import get_section_content
    from .utils import load_index, find_file_in_index
except ImportError:
    # When running directly or from outside the package
    from query_documentation import get_section_content
    from utils import load_index, find_file_in_index

def get_multiple_sections(sections_list: List[Tuple[str, str]], index_path: str = None) -> List[str]:
    """
    Get content of multiple sections from different files in a single operation.
    
    Args:
        sections_list: List of tuples (file_path, section_addr) to retrieve
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of strings containing the content of each requested section
    """
    results = []
    for file_path, section_addr in sections_list:
        try:
            content = get_section_content(file_path, section_addr, index_path=index_path)
            results.append(content)
        except Exception as e:
            results.append(f"Error retrieving {file_path} section {section_addr}: {str(e)}")
    
    return results

def get_sections_with_metadata(sections_list: List[Tuple[str, str]], index_path: str = None) -> List[Dict]:
    """
    Get content of multiple sections with metadata.
    
    Args:
        sections_list: List of tuples (file_path, section_addr) to retrieve
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of dictionaries containing content and metadata for each requested section
    """
    results = []
    index_data = load_index(index_path)
    
    for file_path, section_addr in sections_list:
        try:
            # Find the section in the index to get metadata
            file_entry = find_file_in_index(index_data, file_path)
            section_info = None
            
            if file_entry and "sections" in file_entry:
                for section in file_entry["sections"]:
                    if section["addr"] == section_addr:
                        section_info = section
                        break
            
            content = get_section_content(file_path, section_addr, index_path=index_path)
            
            result = {
                "file_path": file_path,
                "section_addr": section_addr,
                "content": content,
                "title": section_info["title"] if section_info else "Unknown",
                "line": section_info["line"] if section_info else None
            }
            
            results.append(result)
        except Exception as e:
            results.append({
                "file_path": file_path,
                "section_addr": section_addr,
                "error": str(e),
                "content": "",
                "title": "",
                "line": None
            })
    
    return results

def get_all_sections_by_level(file_path: str, level: int, index_path: str = None) -> List[str]:
    """
    Get all sections of a specific level from a file.
    
    Args:
        file_path: Path to the markdown file relative to documentation root
        level: Header level to extract (1 for H1, 2 for H2, etc.)
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of strings containing the content of each section of the specified level
    """
    index_data = load_index(index_path)
    file_entry = find_file_in_index(index_data, file_path)
    
    if not file_entry or "sections" not in file_entry:
        return []
    
    sections_of_level = []
    for section in file_entry["sections"]:
        section_level = int(section["addr"].split(".")[0])
        if section_level == level:
            sections_of_level.append(section["addr"])
    
    # Now get the content for each section of the specified level
    results = []
    for section_addr in sections_of_level:
        try:
            content = get_section_content(file_path, section_addr, index_path=index_path)
            results.append(content)
        except Exception as e:
            results.append(f"Error retrieving section {section_addr}: {str(e)}")
    
    return results

def get_combined_content(sections_list: List[Tuple[str, str]], 
                       separator: str = "\n---\n", 
                       include_headers: bool = True,
                       index_path: str = None) -> str:
    """
    Get combined content of multiple sections with optional headers.
    
    Args:
        sections_list: List of tuples (file_path, section_addr) to retrieve
        separator: String to use as separator between sections
        include_headers: Whether to include file and section info as headers
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        Single string containing all requested sections combined
    """
    results = []
    index_data = load_index(index_path)
    
    for file_path, section_addr in sections_list:
        try:
            # Get the section content
            content = get_section_content(file_path, section_addr, index_path=index_path)
            
            # Get the section title for the header
            file_entry = find_file_in_index(index_data, file_path)
            title = "Unknown"
            
            if file_entry and "sections" in file_entry:
                for section in file_entry["sections"]:
                    if section["addr"] == section_addr:
                        title = section["title"]
                        break
            
            # Format the section with optional header
            if include_headers:
                header = f"FILE: {file_path}\nSECTION: {section_addr} - {title}\n" + "="*50 + "\n"
                formatted_content = header + content
            else:
                formatted_content = content
            
            results.append(formatted_content)
        except Exception as e:
            error_msg = f"Error retrieving {file_path} section {section_addr}: {str(e)}"
            results.append(error_msg)
    
    return separator.join(results)

def search_and_extract(query: str, index_path: str = None) -> List[Dict]:
    """
    Search for a query term across all documentation and return matching sections.
    
    Args:
        query: Term to search for in section titles
        index_path: Path to the enhanced_index.json file. If None, uses default.
    
    Returns:
        List of dictionaries containing file path, section info, and content for matches
    """
    index_data = load_index(index_path)
    results = []
    
    def search_recursive(node, query):
        if node["type"] == "file" and "sections" in node:
            for section in node["sections"]:
                if query.lower() in section["title"].lower():
                    try:
                        content = get_section_content(node["path"], section["addr"], index_path=index_path)
                        results.append({
                            "file_path": node["path"],
                            "section_addr": section["addr"],
                            "title": section["title"],
                            "line": section["line"],
                            "content": content
                        })
                    except Exception as e:
                        results.append({
                            "file_path": node["path"],
                            "section_addr": section["addr"],
                            "title": section["title"],
                            "line": section["line"],
                            "error": str(e),
                            "content": ""
                        })
        elif node["type"] == "directory":
            for child in node.get("children", []):
                search_recursive(child, query)
    
    search_recursive(index_data, query)
    return results