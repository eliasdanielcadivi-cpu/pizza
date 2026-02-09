#!/usr/bin/env python3
"""
Enhanced script to parse Cognee documentation structure and generate a hierarchical JSON index.
This version includes:
- Horizontal data structure with position tracking
- YAML configuration for exclusions
- Line numbers for titles
- More efficient data representation
"""

import os
import json
import re
import yaml
from pathlib import Path


def load_config(config_path):
    """
    Load configuration from YAML file.
    
    Args:
        config_path (str): Path to the configuration file
        
    Returns:
        dict: Configuration dictionary
    """
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def is_excluded(path, config, base_path):
    """
    Check if a file or directory should be excluded based on configuration.

    Args:
        path (str): Path to check
        config (dict): Configuration dictionary
        base_path (str): Base path for calculating relative paths

    Returns:
        bool: True if path should be excluded
    """
    path_obj = Path(path)
    basename = path_obj.name

    try:
        rel_path = str(path_obj.relative_to(Path(base_path)))
    except ValueError:
        # If path is not relative to base_path, use the absolute path for comparison
        rel_path = str(path_obj)

    # Check if it's a specific file to exclude
    if basename in config.get('exclusions', {}).get('files', []):
        return True

    # Check if it's a directory to exclude
    if path_obj.is_dir():
        for excl_dir in config.get('exclusions', {}).get('directories', []):
            # Check if the path ends with the excluded directory
            if str(path_obj).endswith(excl_dir) or rel_path.endswith(excl_dir):
                return True

    # Check if it's a specific path to exclude
    for excl_path in config.get('exclusions', {}).get('paths', []):
        # Normalize paths for comparison
        normalized_path = str(path_obj).rstrip('/')
        normalized_excl = excl_path.rstrip('/')
        if normalized_path == normalized_excl or rel_path == excl_path.lstrip('/'):
            return True

    return False


def extract_titles_from_md(file_path):
    """
    Extract h1-h4 titles from a markdown file with position tracking.
    
    Args:
        file_path (str): Path to the markdown file
        
    Returns:
        list: List of dictionaries containing title info with position tracking
    """
    titles = []
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Regular expression to match markdown headers (#, ##, ###, ####)
    header_pattern = r'^(#{1,4})\s+(.+)$'
    
    for line_num, line in enumerate(content.splitlines(), start=1):
        match = re.match(header_pattern, line.strip())
        if match:
            level = len(match.group(1))  # Number of # symbols indicates level
            title_text = match.group(2).strip()
            
            # Skip if title looks like it's part of a special syntax (like > ## Documentation Index)
            if not line.startswith('>'):
                titles.append({
                    'level': level,
                    'title': title_text,
                    'line_number': line_num
                })
                
    return titles


def build_position_tracker():
    """
    Creates a position tracker that maintains hierarchical positions like 1, 1.1, 1.2, etc.
    
    Returns:
        PositionTracker: A class instance to track positions
    """
    class PositionTracker:
        def __init__(self):
            self.counters = {}  # Maps level -> count
        
        def get_next_position(self, level):
            """Get the next position string for a given level."""
            # Reset counters for deeper levels
            for l in range(level + 1, 6):  # Assuming max level 5
                if l in self.counters:
                    del self.counters[l]
            
            # Increment current level counter
            self.counters[level] = self.counters.get(level, 0) + 1
            
            # Build position string like "1.1.2"
            position_parts = []
            for l in range(1, level + 1):
                if l in self.counters:
                    position_parts.append(str(self.counters[l]))
            
            return '.'.join(position_parts)
    
    return PositionTracker()


def build_directory_tree(directory_path, base_path=None, config=None, position_tracker=None):
    """
    Recursively build a tree structure representing the directory and its files.
    
    Args:
        directory_path (str): Path to the directory to scan
        base_path (str): Base path to remove from file paths (for cleaner representation)
        config (dict): Configuration with exclusions
        position_tracker (PositionTracker): Tracker for hierarchical positions
        
    Returns:
        dict: Hierarchical structure of the directory with titles from markdown files
    """
    if base_path is None:
        base_path = directory_path
    
    if position_tracker is None:
        position_tracker = build_position_tracker()
    
    # Check if this directory should be excluded
    if config and is_excluded(directory_path, config, base_path):
        return None
    
    tree = {
        'name': os.path.basename(directory_path),
        'path': os.path.relpath(directory_path, base_path),
        'type': 'directory',
        'position': position_tracker.get_next_position(0) if hasattr(position_tracker, 'get_next_position') else '0',
        'children': []
    }
    
    # Get all items in the directory
    items = os.listdir(directory_path)
    items.sort()  # Sort for consistent ordering
    
    # Track positions for files and subdirectories separately
    file_counter = 0
    dir_counter = 0
    
    for item in items:
        item_path = os.path.join(directory_path, item)
        rel_path = os.path.relpath(item_path, base_path)
        
        # Check if this item should be excluded
        if config and is_excluded(item_path, config, base_path):
            continue
        
        if os.path.isdir(item_path):
            # Create a temporary tracker for this subdirectory branch
            subdir_tracker = build_position_tracker()
            # Initialize the counters to match parent position
            parent_pos = tree['position']
            if parent_pos != '0' and parent_pos:
                # Copy parent counters to initialize subdir tracker
                parts = [p for p in parent_pos.split('.') if p]  # Filter out empty strings
                for i, part in enumerate(parts):
                    if part:  # Only process non-empty parts
                        level = i + 1
                        try:
                            subdir_tracker.counters[level] = int(part)
                        except ValueError:
                            # Handle cases where part is not a number
                            subdir_tracker.counters[level] = 0
            
            subtree = build_directory_tree(item_path, base_path, config, subdir_tracker)
            if subtree:  # Only add if not excluded
                subtree['position'] = subdir_tracker.get_next_position(len(parent_pos.split('.')) + 1)
                tree['children'].append(subtree)
        elif os.path.isfile(item_path) and item.endswith('.md'):
            # Process markdown files
            titles = extract_titles_from_md(item_path)
            
            # Process titles to add position tracking
            processed_titles = []
            title_trackers = {}
            
            for title in titles:
                level = title['level']
                
                # Initialize tracker for this level if not exists
                if level not in title_trackers:
                    title_trackers[level] = 0
                
                # Increment counter for this level
                title_trackers[level] += 1
                
                # Reset counters for deeper levels
                for l in range(level + 1, 6):
                    if l in title_trackers:
                        del title_trackers[l]
                
                # Calculate position for this title
                position_parts = []
                for l in range(1, level + 1):
                    if l in title_trackers:
                        position_parts.append(str(title_trackers[l]))
                
                title_position = '.'.join(position_parts)
                
                processed_titles.append({
                    'level': title['level'],
                    'title': title['title'],
                    'line_number': title['line_number'],
                    'position': title_position
                })
            
            file_counter += 1
            file_position = f"{tree['position']}.{file_counter}" if tree['position'] != '0' else str(file_counter)
            
            child = {
                'name': item,
                'path': rel_path,
                'type': 'file',
                'position': file_position,
                'titles': processed_titles
            }
            tree['children'].append(child)
        elif os.path.isfile(item_path):
            # Add other file types without processing titles
            file_counter += 1
            file_position = f"{tree['position']}.{file_counter}" if tree['position'] != '0' else str(file_counter)
            
            child = {
                'name': item,
                'path': rel_path,
                'type': 'file',
                'position': file_position,
                'titles': []  # No titles for non-md files
            }
            tree['children'].append(child)
    
    return tree


def main():
    """
    Main function to build the enhanced documentation index.
    """
    # Get the current directory (where this script is located)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the config file (relative to the script location)
    config_path = os.path.join(current_dir, 'config.yaml')
    
    # Load configuration
    config = load_config(config_path)
    
    # Build the tree structure starting from the parent directory
    parent_dir = os.path.dirname(current_dir)
    documentation_tree = build_directory_tree(parent_dir, parent_dir, config)
    
    # Write the tree structure to index.json in the parent directory
    output_file = os.path.join(parent_dir, 'enhanced_index.json')
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(documentation_tree, f, indent=2, ensure_ascii=False)
    
    print(f"Enhanced documentation index generated successfully: {output_file}")
    
    # Print a summary
    def count_items(tree, counts=None):
        if counts is None:
            counts = {'directories': 0, 'files': 0, 'titles': 0}
        
        if tree and tree['type'] == 'directory':
            counts['directories'] += 1
            for child in tree['children']:
                count_items(child, counts)
        elif tree:  # file
            counts['files'] += 1
            counts['titles'] += len(tree.get('titles', []))
        
        return counts
    
    if documentation_tree:
        summary = count_items(documentation_tree)
        print(f"Summary: {summary['directories']} directories, {summary['files']} files, {summary['titles']} titles")


if __name__ == "__main__":
    main()