#!/usr/bin/env python3
"""
Script to parse Cognee documentation structure and generate a hierarchical JSON index.
The script reads folder structure and markdown titles (h1-h4) to create a programmable
database-like structure in index.json.
"""

import os
import json
import re
from pathlib import Path


def extract_titles_from_md(file_path):
    """
    Extract h1-h4 titles from a markdown file.
    
    Args:
        file_path (str): Path to the markdown file
        
    Returns:
        list: List of dictionaries containing title level and text
    """
    titles = []
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Regular expression to match markdown headers (#, ##, ###, ####)
    header_pattern = r'^(#{1,4})\s+(.+)$'
    
    for line in content.splitlines():
        match = re.match(header_pattern, line.strip())
        if match:
            level = len(match.group(1))  # Number of # symbols indicates level
            title_text = match.group(2).strip()
            
            # Skip if title looks like it's part of a special syntax (like > ## Documentation Index)
            if not line.startswith('>'):
                titles.append({
                    'level': level,
                    'title': title_text,
                    'raw': line.strip()
                })
                
    return titles


def build_directory_tree(directory_path, base_path=None):
    """
    Recursively build a tree structure representing the directory and its files.
    
    Args:
        directory_path (str): Path to the directory to scan
        base_path (str): Base path to remove from file paths (for cleaner representation)
        
    Returns:
        dict: Hierarchical structure of the directory with titles from markdown files
    """
    if base_path is None:
        base_path = directory_path
    
    tree = {
        'name': os.path.basename(directory_path),
        'path': os.path.relpath(directory_path, base_path),
        'type': 'directory',
        'children': []
    }
    
    # Get all items in the directory
    items = os.listdir(directory_path)
    items.sort()  # Sort for consistent ordering
    
    for item in items:
        item_path = os.path.join(directory_path, item)
        rel_path = os.path.relpath(item_path, base_path)
        
        if os.path.isdir(item_path):
            # Recursive call for subdirectories
            subtree = build_directory_tree(item_path, base_path)
            tree['children'].append(subtree)
        elif os.path.isfile(item_path) and item.endswith('.md'):
            # Process markdown files
            child = {
                'name': item,
                'path': rel_path,
                'type': 'file',
                'titles': extract_titles_from_md(item_path)
            }
            tree['children'].append(child)
        elif os.path.isfile(item_path):
            # Add other file types without processing titles
            child = {
                'name': item,
                'path': rel_path,
                'type': 'file',
                'titles': []  # No titles for non-md files
            }
            tree['children'].append(child)
    
    return tree


def main():
    """
    Main function to build the documentation index.
    """
    # Get the current directory (where this script is located)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Build the tree structure starting from the current directory
    documentation_tree = build_directory_tree(current_dir)
    
    # Write the tree structure to index.json
    output_file = os.path.join(current_dir, 'index.json')
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(documentation_tree, f, indent=2, ensure_ascii=False)
    
    print(f"Documentation index generated successfully: {output_file}")
    
    # Print a summary
    def count_items(tree, counts=None):
        if counts is None:
            counts = {'directories': 0, 'files': 0, 'titles': 0}
        
        if tree['type'] == 'directory':
            counts['directories'] += 1
            for child in tree['children']:
                count_items(child, counts)
        else:  # file
            counts['files'] += 1
            counts['titles'] += len(tree.get('titles', []))
        
        return counts
    
    summary = count_items(documentation_tree)
    print(f"Summary: {summary['directories']} directories, {summary['files']} files, {summary['titles']} titles")


if __name__ == "__main__":
    main()