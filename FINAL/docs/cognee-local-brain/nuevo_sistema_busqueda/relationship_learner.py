"""
Relationship Learning System for Cognee Documentation Search
Captures and learns connections between topics based on search queries and user interactions
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Set
from collections import defaultdict, Counter
import pickle

class RelationshipLearner:
    def __init__(self, storage_path: str = None):
        """
        Initialize the relationship learning system
        
        Args:
            storage_path: Path to store learned relationships
        """
        if storage_path is None:
            self.storage_path = "/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/cognee-local-brain/nuevo_sistema_busqueda/learned_relationships.json"
        else:
            self.storage_path = storage_path
            
        # Load existing relationships or initialize empty ones
        self.relationships = self._load_relationships()
        
        # Track search patterns
        self.search_patterns = defaultdict(list)
        
        # Track co-occurrence of terms
        self.term_cooccurrence = defaultdict(lambda: defaultdict(int))
        
        # Track document relationships
        self.document_relationships = defaultdict(lambda: defaultdict(int))
        
        # Track user feedback
        self.feedback_log = []

    def _load_relationships(self) -> Dict:
        """Load previously learned relationships from storage"""
        try:
            if os.path.exists(self.storage_path):
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # Initialize with default structure
                return {
                    "term_relationships": {},
                    "document_relationships": {},
                    "search_patterns": {},
                    "cooccurrence_matrix": {},
                    "feedback_history": []
                }
        except Exception as e:
            print(f"Error loading relationships: {e}")
            return {
                "term_relationships": {},
                "document_relationships": {},
                "search_patterns": {},
                "cooccurrence_matrix": {},
                "feedback_history": []
            }

    def _save_relationships(self):
        """Save learned relationships to storage"""
        try:
            with open(self.storage_path, 'w', encoding='utf-8') as f:
                json.dump(self.relationships, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving relationships: {e}")

    def learn_from_search(self, query: str, results: List[str], clicked_items: List[str] = None):
        """
        Learn from a search interaction
        
        Args:
            query: The search query
            results: List of results returned
            clicked_items: List of items the user clicked/engaged with
        """
        # Extract terms from query
        query_terms = self._extract_terms(query)
        
        # Update search patterns
        for term in query_terms:
            self.search_patterns[term].extend(results)
        
        # Update term co-occurrence if multiple terms in query
        if len(query_terms) > 1:
            for i, term1 in enumerate(query_terms):
                for j, term2 in enumerate(query_terms):
                    if i != j:
                        self.term_cooccurrence[term1][term2] += 1
        
        # Update document relationships based on results
        for result in results:
            for term in query_terms:
                if term not in self.document_relationships[result]:
                    self.document_relationships[result][term] = 0
                self.document_relationships[result][term] += 1
        
        # If user clicked on specific items, strengthen those relationships
        if clicked_items:
            for clicked_item in clicked_items:
                for term in query_terms:
                    # Increase weight for clicked items
                    if clicked_item in self.document_relationships:
                        if term in self.document_relationships[clicked_item]:
                            self.document_relationships[clicked_item][term] += 2
                        else:
                            self.document_relationships[clicked_item][term] = 2
        
        # Update the main relationships structure
        self._update_main_relationships()

    def _extract_terms(self, text: str) -> List[str]:
        """Extract meaningful terms from text"""
        import re
        
        # Remove punctuation and split into words
        words = re.findall(r'\b\w+\b', text.lower())
        
        # Filter out common stop words
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 
            'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 
            'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 
            'will', 'would', 'could', 'should', 'may', 'might', 'must', 
            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 
            'her', 'us', 'them', 'my', 'your', 'his', 'its', 'our', 'their',
            'this', 'that', 'these', 'those', 'am', 'can', 'how', 'what',
            'where', 'when', 'why', 'which', 'who', 'whose'
        }
        
        # Keep only meaningful terms (length > 2 and not stop words)
        terms = [word for word in words if word not in stop_words and len(word) > 2]
        
        return terms

    def _update_main_relationships(self):
        """Update the main relationships structure with current learning"""
        # Update term relationships
        for term, related_terms in self.term_cooccurrence.items():
            if term not in self.relationships["term_relationships"]:
                self.relationships["term_relationships"][term] = {}
            
            for related_term, count in related_terms.items():
                self.relationships["term_relationships"][term][related_term] = count
        
        # Update document relationships
        for doc, term_weights in self.document_relationships.items():
            if doc not in self.relationships["document_relationships"]:
                self.relationships["document_relationships"][doc] = {}
            
            for term, weight in term_weights.items():
                self.relationships["document_relationships"][doc][term] = weight
        
        # Update search patterns
        for term, patterns in self.search_patterns.items():
            if term not in self.relationships["search_patterns"]:
                self.relationships["search_patterns"][term] = []
            # Keep unique patterns
            unique_patterns = list(set(patterns))
            self.relationships["search_patterns"][term] = unique_patterns[:50]  # Limit to prevent growth

    def get_related_terms(self, term: str, threshold: int = 1) -> List[Tuple[str, int]]:
        """
        Get terms related to a given term based on learned relationships
        
        Args:
            term: The term to find relationships for
            threshold: Minimum co-occurrence count to consider related
            
        Returns:
            List of (related_term, strength) tuples
        """
        if term.lower() in self.relationships["term_relationships"]:
            related = [(rel_term, count) 
                      for rel_term, count in self.relationships["term_relationships"][term.lower()].items() 
                      if count >= threshold]
            return sorted(related, key=lambda x: x[1], reverse=True)
        return []

    def get_related_documents(self, term: str, threshold: int = 1) -> List[Tuple[str, int]]:
        """
        Get documents related to a given term based on learned relationships
        
        Args:
            term: The term to find related documents for
            threshold: Minimum relationship strength to consider
            
        Returns:
            List of (document_path, strength) tuples
        """
        related_docs = []
        for doc, term_weights in self.relationships["document_relationships"].items():
            if term.lower() in term_weights and term_weights[term.lower()] >= threshold:
                related_docs.append((doc, term_weights[term.lower()]))
        
        return sorted(related_docs, key=lambda x: x[1], reverse=True)

    def suggest_expansion_terms(self, query: str) -> List[str]:
        """
        Suggest additional terms to expand the search based on learned relationships
        
        Args:
            query: Original search query
            
        Returns:
            List of suggested expansion terms
        """
        query_terms = self._extract_terms(query)
        suggestions = set()
        
        for term in query_terms:
            related_terms = self.get_related_terms(term, threshold=1)
            # Add top 3 related terms for each query term
            for rel_term, _ in related_terms[:3]:
                suggestions.add(rel_term)
        
        # Remove original query terms from suggestions
        original_lower = set(term.lower() for term in query_terms)
        suggestions = [s for s in suggestions if s.lower() not in original_lower]
        
        return list(suggestions)[:10]  # Return top 10 suggestions

    def record_feedback(self, query: str, results: List[str], selected_result: str, feedback: str = "positive"):
        """
        Record user feedback to improve future searches
        
        Args:
            query: The original search query
            results: List of results shown
            selected_result: The result the user selected
            feedback: Type of feedback ("positive", "negative", "irrelevant")
        """
        feedback_record = {
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "results_shown": results,
            "selected_result": selected_result,
            "feedback_type": feedback
        }
        
        self.feedback_log.append(feedback_record)
        self.relationships["feedback_history"].append(feedback_record)
        
        # If positive feedback, strengthen the relationship
        if feedback == "positive":
            query_terms = self._extract_terms(query)
            for term in query_terms:
                if selected_result in self.document_relationships:
                    if term in self.document_relationships[selected_result]:
                        self.document_relationships[selected_result][term] += 3
                    else:
                        self.document_relationships[selected_result][term] = 3
                else:
                    self.document_relationships[selected_result] = {term: 3}
        
        # Save relationships after feedback
        self._save_relationships()

    def get_document_context(self, document_path: str) -> Dict:
        """
        Get the learned context for a specific document
        
        Args:
            document_path: Path to the document
            
        Returns:
            Dictionary with document context information
        """
        context = {
            "document_path": document_path,
            "related_terms": [],
            "search_patterns": [],
            "relationship_strength": 0
        }
        
        if document_path in self.relationships["document_relationships"]:
            term_weights = self.relationships["document_relationships"][document_path]
            context["related_terms"] = sorted(
                [(term, weight) for term, weight in term_weights.items()], 
                key=lambda x: x[1], reverse=True
            )
            context["relationship_strength"] = sum(term_weights.values())
        
        # Find search patterns associated with this document
        for term, patterns in self.relationships["search_patterns"].items():
            if document_path in patterns:
                context["search_patterns"].append(term)
        
        return context

    def get_learning_summary(self) -> Dict:
        """
        Get a summary of what the system has learned
        
        Returns:
            Dictionary with learning statistics
        """
        return {
            "total_terms_learned": len(self.relationships["term_relationships"]),
            "total_documents_tracked": len(self.relationships["document_relationships"]),
            "total_feedback_records": len(self.relationships["feedback_history"]),
            "most_common_relationships": self._get_most_common_relationships(),
            "top_search_patterns": self._get_top_search_patterns()
        }

    def _get_most_common_relationships(self) -> List[Tuple[str, int]]:
        """Get the most commonly occurring term relationships"""
        all_relationships = []
        for term, related in self.relationships["term_relationships"].items():
            for rel_term, count in related.items():
                all_relationships.append(((term, rel_term), count))
        
        sorted_rels = sorted(all_relationships, key=lambda x: x[1], reverse=True)
        return [(f"{pair[0]}-{pair[1]}", count) for pair, count in sorted_rels[:10]]

    def _get_top_search_patterns(self) -> List[Tuple[str, int]]:
        """Get the most common search patterns"""
        pattern_counts = Counter()
        for term, patterns in self.relationships["search_patterns"].items():
            pattern_counts[term] = len(patterns)
        
        return pattern_counts.most_common(10)

    def reset_learning(self):
        """Reset all learned relationships (for testing purposes)"""
        self.relationships = {
            "term_relationships": {},
            "document_relationships": {},
            "search_patterns": {},
            "cooccurrence_matrix": {},
            "feedback_history": []
        }
        self.search_patterns = defaultdict(list)
        self.term_cooccurrence = defaultdict(lambda: defaultdict(int))
        self.document_relationships = defaultdict(lambda: defaultdict(int))
        self.feedback_log = []
        
        # Clear the storage file
        if os.path.exists(self.storage_path):
            os.remove(self.storage_path)