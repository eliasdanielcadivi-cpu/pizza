"""
Context-Aware Retrieval System for Cognee Documentation Search
Intelligently retrieves content including examples, configuration, and tutorials based on query context
"""

import os
import json
from pathlib import Path
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

class ContentType(Enum):
    """Types of content that should be prioritized in retrieval"""
    EXAMPLE = "example"
    CONFIGURATION = "configuration"
    TUTORIAL = "tutorial"
    CORE_CONCEPT = "core_concept"
    API_REFERENCE = "api_reference"
    GUIDE = "guide"
    TROUBLESHOOTING = "troubleshooting"
    BEST_PRACTICES = "best_practices"

@dataclass
class RetrievedChunk:
    """Represents a chunk of retrieved content"""
    file_path: str
    section_id: Optional[str]
    title: str
    content: str
    content_type: ContentType
    relevance_score: float
    line_number: Optional[int] = None

class ContextAwareRetriever:
    def __init__(self, docs_root: str = None, index_path: str = None):
        """
        Initialize the context-aware retrieval system
        
        Args:
            docs_root: Root directory of documentation
            index_path: Path to enhanced_index.json
        """
        if docs_root is None:
            self.docs_root = "/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee"
        else:
            self.docs_root = docs_root
            
        if index_path is None:
            self.index_path = os.path.join(self.docs_root, "enhanced_index.json")
        else:
            self.index_path = index_path
            
        # Load the enhanced index
        self.full_index = self._load_index()
        
        # Get all file paths for search
        self.all_files = []
        self._get_all_file_paths(self.full_index, self.all_files)
        
        # Define content type patterns
        self.content_type_patterns = {
            ContentType.EXAMPLE: [
                "example", "getting-started", "tutorial", "demo", 
                "sample", "quickstart", "use-case", "scenario"
            ],
            ContentType.CONFIGURATION: [
                "config", "setup", "installation", "environment", 
                "settings", "configuration", "deploy", "initialize"
            ],
            ContentType.API_REFERENCE: [
                "api-reference", "method", "function", "class", 
                "parameter", "response", "endpoint", "request"
            ],
            ContentType.CORE_CONCEPT: [
                "overview", "concepts", "architecture", "design", 
                "principles", "building-blocks", "main-operations"
            ],
            ContentType.GUIDE: [
                "guide", "how-to", "walkthrough", "procedure", 
                "instructions", "tips", "approach"
            ],
            ContentType.TROUBLESHOOTING: [
                "troubleshoot", "debug", "error", "issue", 
                "problem", "solution", "fix", "common"
            ],
            ContentType.BEST_PRACTICES: [
                "best", "practice", "recommend", "optimize", 
                "performance", "efficiency", "pattern", "approach"
            ]
        }
        
        # Define importance weights for different content types
        self.content_importance = {
            ContentType.EXAMPLE: 1.0,
            ContentType.CONFIGURATION: 0.9,
            ContentType.TUTORIAL: 1.0,
            ContentType.CORE_CONCEPT: 0.8,
            ContentType.API_REFERENCE: 0.7,
            ContentType.GUIDE: 0.9,
            ContentType.TROUBLESHOOTING: 0.8,
            ContentType.BEST_PRACTICES: 0.7
        }

    def _load_index(self) -> dict:
        """Load the enhanced index from JSON file"""
        try:
            with open(self.index_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading index: {e}")
            return {}

    def _get_all_file_paths(self, node: dict, paths_list: List[str]):
        """Recursively collect all file paths from the index"""
        if node.get("type") == "file": 
            paths_list.append(node["path"])
        if "children" in node:
            for child in node["children"]:
                if "cognee-cloud" in child["path"]: 
                    continue  # Skip cloud docs as per existing rules
                self._get_all_file_paths(child, paths_list)

    def _find_node_by_path(self, node: dict, target_path: str) -> Optional[dict]:
        """Find a node by its path"""
        if node.get("path") == target_path: 
            return node
        if "children" in node:
            for child in node["children"]:
                found = self._find_node_by_path(child, target_path)
                if found: 
                    return found
        return None

    def _extract_fragment(self, ruta_archivo: str, id_seccion: str = None) -> str:
        """Extract a specific fragment from a file"""
        full_path = os.path.join(self.docs_root, ruta_archivo)
        if not os.path.exists(full_path): 
            return f"[ERROR: File does not exist {ruta_archivo}]"

        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            if not id_seccion:
                return f"\n--- DOCUMENT: {ruta_archivo} (Initial Summary) ---\n" + "".join(lines[:25]) + "\n... [No section specified, showing beginning]"

            node = self._find_node_by_path(self.full_index, ruta_archivo)
            if not node or "sections" not in node:
                return "".join(lines[:50])

            target_sec = next((s for s in node["sections"] if s["addr"] == id_seccion), None)
            if not target_sec: 
                return f"[ERROR: Section {id_seccion} not found]"

            start_line = target_sec["line"] - 1
            sorted_sections = sorted(node["sections"], key=lambda x: x["line"])
            current_idx = sorted_sections.index(target_sec)

            end_line = sorted_sections[current_idx + 1]["line"] - 1 if current_idx + 1 < len(sorted_sections) else len(lines)

            content = "".join(lines[start_line:end_line])
            return f"\n>>> SOURCE: {ruta_archivo} | SECTION: {id_seccion} ({target_sec['title']})\n{content}\n"

        except Exception as e:
            return f"[ERROR READING: {str(e)}]"

    def _classify_content_type(self, file_path: str, section_title: str = "") -> ContentType:
        """Classify the content type of a file or section"""
        file_lower = file_path.lower()
        title_lower = section_title.lower()
        
        # Check each content type against file path and title
        for content_type, patterns in self.content_type_patterns.items():
            for pattern in patterns:
                if pattern in file_lower or pattern in title_lower:
                    return content_type
        
        # Default to core concept if nothing matches
        return ContentType.CORE_CONCEPT

    def _calculate_relevance_score(self, query: str, file_path: str, section_title: str = "", 
                                 content_type: ContentType = ContentType.CORE_CONCEPT) -> float:
        """Calculate relevance score based on query and content characteristics"""
        query_lower = query.lower()
        file_lower = file_path.lower()
        title_lower = section_title.lower()
        
        score = 0.0
        
        # Boost score if query terms appear in file path
        for term in query_lower.split():
            if len(term) > 2:  # Only consider meaningful terms
                if term in file_lower:
                    score += 0.3
                if term in title_lower:
                    score += 0.4
        
        # Apply content type importance weight
        score *= self.content_importance[content_type]
        
        # Additional boosts for important content types in certain contexts
        if content_type == ContentType.EXAMPLE and any(word in query_lower for word in ["how", "example", "show", "use"]):
            score *= 1.2
        elif content_type == ContentType.CONFIGURATION and any(word in query_lower for word in ["configure", "setup", "config", "install"]):
            score *= 1.2
        elif content_type == ContentType.TROUBLESHOOTING and any(word in query_lower for word in ["error", "fix", "debug", "issue"]):
            score *= 1.2
        
        return min(score, 1.0)  # Cap at 1.0

    def retrieve_contextual_content(self, query: str, candidate_files: List[str], 
                                  max_results: int = 10) -> List[RetrievedChunk]:
        """
        Retrieve content with context awareness, prioritizing examples, config, etc.
        
        Args:
            query: The search query
            candidate_files: List of candidate files to retrieve from
            max_results: Maximum number of results to return
            
        Returns:
            List of RetrievedChunk objects with context-aware ranking
        """
        chunks = []
        
        for file_path in candidate_files:
            node = self._find_node_by_path(self.full_index, file_path)
            
            if not node:
                continue
                
            # Determine content type for the whole file
            content_type = self._classify_content_type(file_path)
            
            if "sections" in node:
                # Process each section separately
                for section in node["sections"]:
                    relevance_score = self._calculate_relevance_score(
                        query, file_path, section["title"], content_type
                    )
                    
                    # Extract the section content
                    section_content = self._extract_fragment(file_path, section["addr"])
                    
                    chunk = RetrievedChunk(
                        file_path=file_path,
                        section_id=section["addr"],
                        title=section["title"],
                        content=section_content,
                        content_type=content_type,
                        relevance_score=relevance_score,
                        line_number=section["line"]
                    )
                    
                    chunks.append(chunk)
            else:
                # File has no sections, treat as whole document
                relevance_score = self._calculate_relevance_score(
                    query, file_path, "", content_type
                )
                
                # Extract first part of the file
                content = self._extract_fragment(file_path)
                
                chunk = RetrievedChunk(
                    file_path=file_path,
                    section_id=None,
                    title=file_path.split('/')[-1],  # Use filename as title
                    content=content,
                    content_type=content_type,
                    relevance_score=relevance_score
                )
                
                chunks.append(chunk)
        
        # Sort by relevance score (descending)
        sorted_chunks = sorted(chunks, key=lambda x: x.relevance_score, reverse=True)
        
        # Apply diversity algorithm to ensure different content types are represented
        diverse_chunks = self._ensure_diversity(sorted_chunks, max_results)
        
        return diverse_chunks

    def _ensure_diversity(self, chunks: List[RetrievedChunk], max_results: int) -> List[RetrievedChunk]:
        """Ensure diversity in results by content type"""
        # Group chunks by content type
        type_groups = {}
        for chunk in chunks:
            content_type = chunk.content_type.value
            if content_type not in type_groups:
                type_groups[content_type] = []
            type_groups[content_type].append(chunk)
        
        # Select from each group to ensure diversity
        selected = []
        remaining_slots = max_results
        
        # Prioritize certain content types first
        priority_order = [
            ContentType.EXAMPLE.value,
            ContentType.TUTORIAL.value,
            ContentType.GUIDE.value,
            ContentType.CONFIGURATION.value,
            ContentType.BEST_PRACTICES.value,
            ContentType.TROUBLESHOOTING.value,
            ContentType.API_REFERENCE.value,
            ContentType.CORE_CONCEPT.value
        ]
        
        for content_type in priority_order:
            if remaining_slots <= 0:
                break
                
            if content_type in type_groups:
                # Take up to 2 items from each type, or remaining slots, whichever is smaller
                take_count = min(2, remaining_slots, len(type_groups[content_type]))
                selected.extend(type_groups[content_type][:take_count])
                remaining_slots -= take_count
        
        # Fill remaining slots with highest scoring items from any type
        if remaining_slots > 0:
            all_remaining = []
            for group in type_groups.values():
                for chunk in group:
                    if chunk not in selected:
                        all_remaining.append(chunk)
            
            # Sort remaining by score and add to selection
            all_remaining.sort(key=lambda x: x.relevance_score, reverse=True)
            selected.extend(all_remaining[:remaining_slots])
        
        return selected[:max_results]

    def get_contextually_relevant_files(self, query: str, base_candidates: List[str]) -> List[str]:
        """
        Get files that are contextually relevant beyond the base candidates
        
        Args:
            query: The search query
            base_candidates: Initial list of candidate files
            
        Returns:
            Extended list of contextually relevant files
        """
        query_lower = query.lower()
        extended_files = set(base_candidates)
        
        # Add example files if query suggests need for examples
        if any(word in query_lower for word in ["example", "how to", "show me", "usage", "demo", "sample"]):
            example_files = [f for f in self.all_files if 
                           any(pattern in f.lower() for pattern in 
                               self.content_type_patterns[ContentType.EXAMPLE])]
            extended_files.update(example_files[:5])  # Add top 5 example files
        
        # Add configuration files if query suggests need for config
        if any(word in query_lower for word in ["configure", "setup", "config", "install", "settings", "environment"]):
            config_files = [f for f in self.all_files if 
                          any(pattern in f.lower() for pattern in 
                              self.content_type_patterns[ContentType.CONFIGURATION])]
            extended_files.update(config_files[:5])  # Add top 5 config files
        
        # Add guide files if query suggests need for guidance
        if any(word in query_lower for word in ["guide", "how", "tutorial", "walkthrough", "instructions"]):
            guide_files = [f for f in self.all_files if 
                         any(pattern in f.lower() for pattern in 
                             self.content_type_patterns[ContentType.GUIDE])]
            extended_files.update(guide_files[:5])  # Add top 5 guide files
        
        # Add troubleshooting files if query suggests problems
        if any(word in query_lower for word in ["error", "fix", "debug", "issue", "problem", "troubleshoot"]):
            troubleshoot_files = [f for f in self.all_files if 
                                any(pattern in f.lower() for pattern in 
                                    self.content_type_patterns[ContentType.TROUBLESHOOTING])]
            extended_files.update(troubleshoot_files[:3])  # Add top 3 troubleshoot files
        
        return list(extended_files)

    def retrieve_with_context_awareness(self, query: str, initial_candidates: List[str], 
                                      max_results: int = 10) -> Dict:
        """
        Main method to retrieve content with full context awareness
        
        Args:
            query: The search query
            initial_candidates: Initial list of candidate files
            max_results: Maximum number of results to return
            
        Returns:
            Dictionary with retrieved content and metadata
        """
        # Expand candidates based on context
        expanded_candidates = self.get_contextually_relevant_files(query, initial_candidates)
        
        # Retrieve contextual content
        retrieved_chunks = self.retrieve_contextual_content(query, expanded_candidates, max_results)
        
        # Prepare results
        results = {
            "query": query,
            "total_candidates": len(expanded_candidates),
            "retrieved_chunks": retrieved_chunks,
            "content_type_distribution": self._get_content_type_distribution(retrieved_chunks),
            "contextual_enrichment": len(expanded_candidates) > len(initial_candidates),
            "diversity_score": self._calculate_diversity_score(retrieved_chunks)
        }
        
        return results

    def _get_content_type_distribution(self, chunks: List[RetrievedChunk]) -> Dict[str, int]:
        """Get distribution of content types in results"""
        distribution = {}
        for chunk in chunks:
            content_type = chunk.content_type.value
            distribution[content_type] = distribution.get(content_type, 0) + 1
        return distribution

    def _calculate_diversity_score(self, chunks: List[RetrievedChunk]) -> float:
        """Calculate how diverse the content types are in results"""
        if not chunks:
            return 0.0
        
        unique_types = len(set(chunk.content_type.value for chunk in chunks))
        total_types = len(chunks)
        
        return unique_types / total_types if total_types > 0 else 0.0