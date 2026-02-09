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