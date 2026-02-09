"""
Core Search Engine for Cognee Documentation
Combines token-efficient indexed search with cognitive semantic understanding
Priority Level 1: Token-efficient (indexed) search
Priority Level 10: Native cognitive (semantic) search
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import re
from collections import defaultdict

class CoreSearchEngine:
    def __init__(self, docs_root: str = None, index_path: str = None):
        """
        Initialize the core search engine
        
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
        
        # Cognitive rules for relationship mapping
        self.cognitive_rules = {
            "api-reference": ["examples", "guides", "setup-configuration"],
            "core-concepts": ["examples", "api-reference"],
            "integrations": ["setup-configuration", "examples"],
            "dataset": ["api-reference/datasets", "core-concepts/building-blocks"],
            "vector": ["setup-configuration/vector-stores.md", "setup-configuration/community-maintained"],
            "qdrant": ["setup-configuration/community-maintained/qdrant.md"],
            "redis": ["setup-configuration/community-maintained/redis.md"],
            "graph": ["setup-configuration/graph-stores.md"],
            "search": ["examples", "api-reference/search", "guides"],
            "cognify": ["core-concepts/main-operations", "examples"],
            "add": ["core-concepts/main-operations", "examples"],
            "memify": ["core-concepts/main-operations", "examples"],
            "retriever": ["api-reference/search", "core-concepts/main-operations"],
            "llm": ["setup-configuration/llm-providers", "examples"],
            "configuration": ["setup-configuration", "examples"],
            "ingest": ["core-concepts/main-operations", "api-reference/add"],
            "ingestion": ["core-concepts/main-operations", "api-reference/add"],
            "output": ["api-reference/responses", "examples"],
            "capture": ["api-reference", "examples"]
        }
        
        # Contextual keywords that indicate need for examples, config, etc.
        self.context_keywords = {
            "examples": ["example", "how to", "tutorial", "sample", "demo", "usage", "show me"],
            "configuration": ["configure", "setup", "install", "settings", "config", "environment"],
            "troubleshooting": ["error", "fix", "debug", "issue", "problem", "solution"],
            "best_practices": ["best", "practice", "recommend", "optimal", "performance"]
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

    def _token_efficient_search(self, query: str) -> List[str]:
        """
        Priority Level 1: Token-efficient indexed search
        Uses fuzzy matching on file paths and section titles
        """
        stop_words = {"en", "el", "la", "los", "las", "de", "del", "contexto", 
                     "sobre", "y", "o", "para", "como", "the", "a", "an", "and", 
                     "or", "in", "on", "at", "to", "for", "of", "with", "by"}
        
        # Extract search terms
        palabras = [p.lower() for p in query.split() if p.lower() not in stop_words and len(p) > 2]
        
        if not palabras: 
            return []

        results = set()
        
        # Search in file paths
        for path in self.all_files:
            path_lower = path.lower()
            for p in palabras:
                if p in path_lower:
                    results.add(path)
        
        # Also search in section titles if we have an index
        if self.full_index:
            def search_sections_recursive(node, palabras, results):
                if node["type"] == "file" and "sections" in node:
                    for section in node["sections"]:
                        section_title = section["title"].lower()
                        for p in palabras:
                            if p in section_title:
                                results.add(f"{node['path']}#{section['addr']}")
                elif node["type"] == "directory":
                    for child in node.get("children", []):
                        search_sections_recursive(child, palabras, results)
            
            search_sections_recursive(self.full_index, palabras, results)
        
        return list(results)[:15]

    def _semantic_search(self, query: str) -> List[str]:
        """
        Priority Level 10: Semantic search with deeper understanding
        Uses cognitive rules and contextual analysis
        """
        results = set()
        
        # Apply cognitive rules to find related files
        for key, targets in self.cognitive_rules.items():
            if key in query.lower():
                for t in targets:
                    matches = [f for f in self.all_files if t in f]
                    results.update(matches[:2])
        
        # Find files based on base name similarity
        base_terms = [term for term in query.lower().split() if len(term) > 3]
        for term in base_terms:
            matches = [f for f in self.all_files if term in f.lower()]
            results.update(matches[:3])
        
        # Add contextually relevant files based on query intent
        query_lower = query.lower()
        for category, keywords in self.context_keywords.items():
            for keyword in keywords:
                if keyword in query_lower:
                    # Add example files
                    if category == "examples":
                        example_matches = [f for f in self.all_files if "example" in f.lower() or "getting-started" in f.lower()]
                        results.update(example_matches[:3])
                    # Add configuration files
                    elif category == "configuration":
                        config_matches = [f for f in self.all_files if "config" in f.lower() or "setup" in f.lower()]
                        results.update(config_matches[:3])
                    # Add guide files
                    elif category == "best_practices":
                        guide_matches = [f for f in self.all_files if "guide" in f.lower() or "overview" in f.lower()]
                        results.update(guide_matches[:3])
        
        return list(results)[:15]

    def search(self, query: str, priority_level: int = 1) -> Dict:
        """
        Main search method that combines both approaches based on priority
        
        Args:
            query: Search query string
            priority_level: 1 for token-efficient, 10 for semantic
            
        Returns:
            Dictionary with search results and metadata
        """
        results = {
            "query": query,
            "priority_level": priority_level,
            "token_efficient_results": [],
            "semantic_results": [],
            "combined_results": [],
            "contextual_recommendations": [],
            "search_metadata": {}
        }
        
        # Perform token-efficient search (always done)
        token_results = self._token_efficient_search(query)
        results["token_efficient_results"] = token_results
        
        # Perform semantic search based on priority
        if priority_level >= 5:  # Higher priority levels include semantic search
            semantic_results = self._semantic_search(query)
            results["semantic_results"] = semantic_results
            
            # Combine results with deduplication
            all_results = list(set(token_results + semantic_results))
        else:
            all_results = token_results
        
        results["combined_results"] = all_results
        
        # Add contextual recommendations based on query analysis
        results["contextual_recommendations"] = self._generate_contextual_recommendations(query, all_results)
        
        # Add search metadata
        results["search_metadata"] = {
            "total_results": len(all_results),
            "token_results_count": len(token_results),
            "semantic_results_count": len(results["semantic_results"]),
            "query_analysis": self._analyze_query(query)
        }
        
        return results

    def _analyze_query(self, query: str) -> Dict:
        """Analyze the query to understand intent and context"""
        query_lower = query.lower()
        
        analysis = {
            "has_examples_intent": any(keyword in query_lower for keyword in self.context_keywords["examples"]),
            "has_config_intent": any(keyword in query_lower for keyword in self.context_keywords["configuration"]),
            "has_troubleshooting_intent": any(keyword in query_lower for keyword in self.context_keywords["troubleshooting"]),
            "has_best_practices_intent": any(keyword in query_lower for keyword in self.context_keywords["best_practices"]),
            "key_terms": [term for term in query_lower.split() if len(term) > 3],
            "is_specific_request": len(query.split()) <= 3,  # Likely looking for specific term
            "is_broad_request": len(query.split()) > 5  # Likely looking for comprehensive info
        }
        
        return analysis

    def _generate_contextual_recommendations(self, query: str, found_results: List[str]) -> List[str]:
        """Generate contextual recommendations based on query and found results"""
        recommendations = []
        query_analysis = self._analyze_query(query)
        
        # If query suggests need for examples, recommend example files
        if query_analysis["has_examples_intent"]:
            example_files = [f for f in self.all_files if "example" in f.lower() or "getting-started" in f.lower()]
            recommendations.extend(example_files[:3])
        
        # If query suggests need for configuration, recommend config files
        if query_analysis["has_config_intent"]:
            config_files = [f for f in self.all_files if "config" in f.lower() or "setup" in f.lower()]
            recommendations.extend(config_files[:3])
        
        # If query suggests troubleshooting, recommend guides
        if query_analysis["has_troubleshooting_intent"]:
            guide_files = [f for f in self.all_files if "guide" in f.lower() or "troubleshooting" in f.lower()]
            recommendations.extend(guide_files[:2])
        
        # Add cognitive rule-based recommendations
        for key, targets in self.cognitive_rules.items():
            if key in query.lower():
                for t in targets:
                    matches = [f for f in self.all_files if t in f]
                    recommendations.extend(matches[:1])
        
        # Remove duplicates and items already in results
        recommendations = list(set(recommendations))
        recommendations = [r for r in recommendations if r not in found_results]
        
        return recommendations[:5]  # Return top 5 recommendations

    def read_batch_surgical(self, objetivos_json: str) -> str:
        """
        Read batch of documents surgically based on JSON specification
        Input: JSON string with list of objects specifying files and sections
        """
        try:
            lista = json.loads(objetivos_json)
        except:
            return "Error: Input must be a valid JSON string. Example: '[{\"archivo\": \"...\"}]'"

        resultado = ""
        for item in lista:
            archivo = item.get("archivo")
            seccion = item.get("seccion")
            if archivo:
                resultado += self._extract_fragment(archivo, seccion)
                resultado += "\n" + ("-"*40) + "\n"

        return resultado