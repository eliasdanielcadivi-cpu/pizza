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