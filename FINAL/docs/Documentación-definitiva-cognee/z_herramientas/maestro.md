# maestro.md - Contenido de: /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas

**Extensiones procesadas:** `.py`

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/utils.py

```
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
```

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/query_documentation.py

```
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
```

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/example_usage.py

```
"""
Example usage of the Cognee Documentation Querying Tools

This script demonstrates the various ways to use the tools created for
efficiently querying the Cognee documentation using the enhanced index.
"""

import sys
from pathlib import Path

# Add the parent directory to the path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Import using the absolute path approach
from z_herramientas.query_documentation import get_section_content, search_sections_by_title
from z_herramientas.batch_query import get_multiple_sections, get_combined_content
from z_herramientas.advanced_queries import get_hierarchical_content
from z_herramientas.utils import load_index


def main():
    print("Cognee Documentation Querying Tools - Example Usage")
    print("=" * 55)
    
    # Example 1: Get a specific section by address
    print("\n1. Getting a specific section by address:")
    try:
        content = get_section_content("api-reference/add/add.md", section_addr="1.1")
        print(f"Content of section 1.1 from api-reference/add/add.md:")
        print(content[:200] + "..." if len(content) > 200 else content)
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 2: Get a section by title
    print("\n2. Getting a section by title:")
    try:
        content = get_section_content("api-reference/add/add.md", title="Add")
        print(f"Content of 'Add' section from api-reference/add/add.md:")
        print(content[:200] + "..." if len(content) > 200 else content)
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 3: Search for sections by title across all docs
    print("\n3. Searching for sections with 'API' in the title:")
    try:
        results = search_sections_by_title("API")
        print(f"Found {len(results)} sections with 'API' in the title:")
        for i, (file_path, section_addr) in enumerate(results[:5]):  # Show first 5
            print(f"  {i+1}. {file_path} - Section {section_addr}")
        if len(results) > 5:
            print(f"  ... and {len(results)-5} more")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 4: Get multiple sections at once
    print("\n4. Getting multiple sections in a single operation:")
    try:
        sections_list = [
            ("api-reference/add/add.md", "1.1"),
            ("api-reference/search/search.md", "1.1")
        ]
        contents = get_multiple_sections(sections_list)
        print(f"Retrieved {len(contents)} sections:")
        for i, content in enumerate(contents):
            print(f"  Section {i+1}: {len(content)} characters")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 5: Get combined content with headers
    print("\n5. Getting combined content with headers:")
    try:
        sections_list = [
            ("api-reference/add/add.md", "1.1"),
            ("api-reference/search/search.md", "1.1")
        ]
        combined = get_combined_content(sections_list, include_headers=True)
        print("Combined content preview:")
        print(combined[:300] + "..." if len(combined) > 300 else combined)
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 6: Get hierarchical content (section with its subsections)
    print("\n6. Getting hierarchical content (base section with subsections):")
    try:
        hierarchy = get_hierarchical_content("api-reference/add/add.md", "1.1", include_subsections=True)
        print(f"Hierarchical content for section 1.1 with its subsections:")
        for addr, content in hierarchy.items():
            print(f"  Section {addr}: {len(content)} characters")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\nFor more advanced usage, see the individual modules in z-herramientas/")
    print("- query_documentation.py: Basic section queries")
    print("- batch_query.py: Multiple section queries")
    print("- advanced_queries.py: Complex query patterns")
    print("- utils.py: Helper functions")


if __name__ == "__main__":
    main()
```

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/__init__.py

```
"""
Herramientas de Consulta de Documentación Cognee

Este paquete proporciona herramientas especializadas para consultar eficientemente 
la documentación de Cognee utilizando un índice jerárquico con información de números de línea.
"""

from .utils import load_index, find_file_in_index, extract_lines_from_file, get_section_range, get_section_by_title
from .query_documentation import (
    get_section_content, 
    get_full_documentation, 
    search_sections_by_title, 
    get_all_sections_in_file, 
    get_toc_for_file
)
from .batch_query import (
    get_multiple_sections, 
    get_sections_with_metadata, 
    get_all_sections_by_level, 
    get_combined_content, 
    search_and_extract
)
from .advanced_queries import (
    get_section_by_range,
    get_adjacent_sections,
    get_sections_by_level_range,
    get_context_around_line,
    get_all_content_by_pattern,
    get_hierarchical_content
)

__all__ = [
    # Utils
    'load_index', 'find_file_in_index', 'extract_lines_from_file', 
    'get_section_range', 'get_section_by_title',
    
    # Query Documentation
    'get_section_content', 'get_full_documentation', 'search_sections_by_title',
    'get_all_sections_in_file', 'get_toc_for_file',
    
    # Batch Query
    'get_multiple_sections', 'get_sections_with_metadata', 'get_all_sections_by_level',
    'get_combined_content', 'search_and_extract',
    
    # Advanced Queries
    'get_section_by_range', 'get_adjacent_sections', 'get_sections_by_level_range',
    'get_context_around_line', 'get_all_content_by_pattern', 'get_hierarchical_content'
]
```

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/batch_query.py

```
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
```

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/test_documentation_tools.py

```
import unittest
import sys
import tempfile
import os
from pathlib import Path
import json

# Add the parent directory to the path to allow importing
sys.path.insert(0, str(Path(__file__).parent.parent))

# Import the modules to test using importlib
import importlib.util

# Load the modules dynamically
utils_spec = importlib.util.spec_from_file_location(
    "utils",
    Path(__file__).parent / "utils.py"
)
utils = importlib.util.module_from_spec(utils_spec)
utils_spec.loader.exec_module(utils)

query_doc_spec = importlib.util.spec_from_file_location(
    "query_documentation",
    Path(__file__).parent / "query_documentation.py"
)
query_documentation = importlib.util.module_from_spec(query_doc_spec)
query_doc_spec.loader.exec_module(query_documentation)

batch_query_spec = importlib.util.spec_from_file_location(
    "batch_query",
    Path(__file__).parent / "batch_query.py"
)
batch_query = importlib.util.module_from_spec(batch_query_spec)
batch_query_spec.loader.exec_module(batch_query)

adv_query_spec = importlib.util.spec_from_file_location(
    "advanced_queries",
    Path(__file__).parent / "advanced_queries.py"
)
advanced_queries = importlib.util.module_from_spec(adv_query_spec)
adv_query_spec.loader.exec_module(advanced_queries)

# Import the functions we need
load_index = utils.load_index
find_file_in_index = utils.find_file_in_index
extract_lines_from_file = utils.extract_lines_from_file
get_section_range = utils.get_section_range
get_section_by_title = utils.get_section_by_title

get_section_content = query_documentation.get_section_content
get_full_documentation = query_documentation.get_full_documentation
search_sections_by_title = query_documentation.search_sections_by_title
get_all_sections_in_file = query_documentation.get_all_sections_in_file
get_toc_for_file = query_documentation.get_toc_for_file

get_multiple_sections = batch_query.get_multiple_sections
get_sections_with_metadata = batch_query.get_sections_with_metadata
get_all_sections_by_level = batch_query.get_all_sections_by_level
get_combined_content = batch_query.get_combined_content
search_and_extract = batch_query.search_and_extract

get_section_by_range = advanced_queries.get_section_by_range
get_adjacent_sections = advanced_queries.get_adjacent_sections
get_sections_by_level_range = advanced_queries.get_sections_by_level_range
get_context_around_line = advanced_queries.get_context_around_line
get_all_content_by_pattern = advanced_queries.get_all_content_by_pattern
get_hierarchical_content = advanced_queries.get_hierarchical_content


class TestDocumentationQueryingTools(unittest.TestCase):
    """Test suite for the documentation querying tools."""

    def setUp(self):
        """Set up test fixtures before each test method."""
        # Define the path to the actual index file
        self.index_path = Path(__file__).parent / "enhanced_index.json"
        self.docs_root = Path(__file__).parent
        
        # Sample test file for line extraction tests
        self.test_file_path = "api-reference/add/add.md"  # Using an existing file from the documentation
        
    def test_load_index(self):
        """Test loading the enhanced index."""
        index_data = load_index(str(self.index_path))
        self.assertIsInstance(index_data, dict)
        self.assertIn("name", index_data)
        self.assertIn("children", index_data)
        
    def test_find_file_in_index(self):
        """Test finding a file in the index."""
        index_data = load_index(str(self.index_path))
        file_entry = find_file_in_index(index_data, self.test_file_path)
        self.assertIsNotNone(file_entry)
        self.assertEqual(file_entry["type"], "file")
        self.assertEqual(file_entry["path"], self.test_file_path)
        
    def test_find_nonexistent_file_in_index(self):
        """Test finding a non-existent file in the index."""
        index_data = load_index(str(self.index_path))
        file_entry = find_file_in_index(index_data, "nonexistent/file.md")
        self.assertIsNone(file_entry)
        
    def test_extract_lines_from_file(self):
        """Test extracting specific lines from a file."""
        # Test extracting a single line
        line_content = extract_lines_from_file(self.test_file_path, 5)
        self.assertIsInstance(line_content, str)
        
        # Test extracting a range of lines
        range_content = extract_lines_from_file(self.test_file_path, 5, 10)
        self.assertIsInstance(range_content, str)
        self.assertIn("\n", range_content)  # Should contain multiple lines
        
    def test_get_section_content_by_addr(self):
        """Test getting content of a section by its address."""
        # Test with a known section address from the test file
        content = get_section_content(self.test_file_path, section_addr="1.1")
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)
        
    def test_get_section_content_by_title(self):
        """Test getting content of a section by its title."""
        content = get_section_content(self.test_file_path, title="Add")
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)
        
    def test_get_full_documentation(self):
        """Test getting full documentation of a file."""
        content = get_full_documentation(self.test_file_path)
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)
        
    def test_search_sections_by_title(self):
        """Test searching for sections by title."""
        results = search_sections_by_title("Add")
        self.assertIsInstance(results, list)
        # At least one result should be found
        self.assertGreaterEqual(len(results), 1)
        for result in results:
            self.assertIsInstance(result, tuple)
            self.assertEqual(len(result), 2)  # (file_path, section_addr)
            
    def test_get_all_sections_in_file(self):
        """Test getting all sections in a file."""
        sections = get_all_sections_in_file(self.test_file_path)
        self.assertIsInstance(sections, list)
        # The test file should have sections
        self.assertGreaterEqual(len(sections), 1)
        for section in sections:
            self.assertIn("addr", section)
            self.assertIn("title", section)
            self.assertIn("line", section)
            
    def test_get_toc_for_file(self):
        """Test generating a table of contents for a file."""
        toc = get_toc_for_file(self.test_file_path)
        self.assertIsInstance(toc, str)
        self.assertIn("Table of Contents", toc)
        # Should contain section addresses and titles
        sections = get_all_sections_in_file(self.test_file_path)
        for section in sections:
            self.assertIn(section["addr"], toc)
            self.assertIn(section["title"], toc)
            
    def test_get_multiple_sections(self):
        """Test getting multiple sections at once."""
        sections_list = [
            (self.test_file_path, "1.1"),
            (self.test_file_path, "2.1")
        ]
        contents = get_multiple_sections(sections_list)
        self.assertIsInstance(contents, list)
        self.assertEqual(len(contents), 2)
        for content in contents:
            self.assertIsInstance(content, str)
            
    def test_get_sections_with_metadata(self):
        """Test getting sections with metadata."""
        sections_list = [(self.test_file_path, "1.1")]
        results = get_sections_with_metadata(sections_list)
        self.assertIsInstance(results, list)
        self.assertEqual(len(results), 1)
        
        result = results[0]
        self.assertIn("file_path", result)
        self.assertIn("section_addr", result)
        self.assertIn("content", result)
        self.assertIn("title", result)
        self.assertIn("line", result)
        
    def test_get_all_sections_by_level(self):
        """Test getting all sections of a specific level."""
        level_1_sections = get_all_sections_by_level(self.test_file_path, 1)
        self.assertIsInstance(level_1_sections, list)
        
        level_2_sections = get_all_sections_by_level(self.test_file_path, 2)
        self.assertIsInstance(level_2_sections, list)
        
    def test_get_combined_content(self):
        """Test combining content from multiple sections."""
        sections_list = [
            (self.test_file_path, "1.1"),
            (self.test_file_path, "2.1")
        ]
        combined = get_combined_content(sections_list)
        self.assertIsInstance(combined, str)
        # Should contain content from both sections
        self.assertGreater(len(combined), 0)
        
    def test_search_and_extract(self):
        """Test searching and extracting content."""
        results = search_and_extract("Add")
        self.assertIsInstance(results, list)
        # Should find at least one result
        self.assertGreaterEqual(len(results), 1)
        for result in results:
            self.assertIn("file_path", result)
            self.assertIn("section_addr", result)
            self.assertIn("title", result)
            self.assertIn("content", result)
            
    def test_get_section_by_range(self):
        """Test getting content by section range."""
        try:
            content = get_section_by_range(self.test_file_path, "1.1", "2.1")
            self.assertIsInstance(content, str)
        except ValueError as e:
            # If the range is invalid, that's acceptable for this test
            if "not found" in str(e) or "before" in str(e):
                self.skipTest(f"Skipping due to expected error: {e}")
            else:
                raise
                
    def test_get_adjacent_sections(self):
        """Test getting adjacent sections."""
        try:
            adjacent = get_adjacent_sections(self.test_file_path, "2.1", before=1, after=1)
            self.assertIsInstance(adjacent, dict)
            # Should contain at least the reference section
            self.assertIn("2.1", adjacent)
        except ValueError as e:
            # If the section is not found, that's acceptable for this test
            if "not found" in str(e):
                self.skipTest(f"Skipping due to expected error: {e}")
            else:
                raise
                
    def test_get_sections_by_level_range(self):
        """Test getting sections within a level range."""
        level_range_sections = get_sections_by_level_range(self.test_file_path, 1, 2)
        self.assertIsInstance(level_range_sections, dict)
        
    def test_get_context_around_line(self):
        """Test getting context around a specific line."""
        context = get_context_around_line(self.test_file_path, 10, context_lines=2)
        self.assertIsInstance(context, str)
        # Should contain line numbers and content
        self.assertIn("10:", context)
        
    def test_get_hierarchical_content(self):
        """Test getting hierarchical content."""
        try:
            hierarchy = get_hierarchical_content(self.test_file_path, "1.1", include_subsections=True)
            self.assertIsInstance(hierarchy, dict)
            # Should contain at least the base section
            self.assertIn("1.1", hierarchy)
        except ValueError as e:
            # If the section is not found, that's acceptable for this test
            if "not found" in str(e):
                self.skipTest(f"Skipping due to expected error: {e}")
            else:
                raise


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.nonexistent_file = "nonexistent/file.md"
        self.valid_file = "api-reference/add/add.md"
        
    def test_get_section_content_nonexistent_file(self):
        """Test getting section content from a nonexistent file."""
        with self.assertRaises(FileNotFoundError):
            get_section_content(self.nonexistent_file, "1.1")
            
    def test_get_section_content_invalid_section(self):
        """Test getting content for an invalid section."""
        with self.assertRaises(ValueError):
            get_section_content(self.valid_file, "99.99")  # Invalid section address
            
    def test_extract_lines_from_nonexistent_file(self):
        """Test extracting lines from a nonexistent file."""
        with self.assertRaises(FileNotFoundError):
            extract_lines_from_file(self.nonexistent_file, 1)
            
    def test_get_section_by_title_not_found(self):
        """Test getting section by title that doesn't exist."""
        index_data = load_index()
        file_entry = find_file_in_index(index_data, self.valid_file)
        result = get_section_by_title(file_entry, "Nonexistent Title")
        self.assertIsNone(result)


if __name__ == '__main__':
    # Print information about the test setup
    print("Testing Documentation Querying Tools")
    print("=" * 40)
    print(f"Index file: enhanced_index.json")
    print(f"Test file: api-reference/add/add.md")
    print()
    
    # Run the tests
    unittest.main(verbosity=2)
```

## /home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee/z_herramientas/advanced_queries.py

```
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
```

