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