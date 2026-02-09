"""
Integrated Cognitive Search System for Cognee Documentation
Combines all components: core search, query decomposition, relationship learning, 
context-aware retrieval, and search history management
"""

import json
import os
from typing import List, Dict, Optional
from datetime import datetime

# Import all components
from core_search_engine import CoreSearchEngine
from query_decomposer import QueryDecomposer
from relationship_learner import RelationshipLearner
from context_aware_retriever import ContextAwareRetriever, ContentType
from search_history_manager import SearchHistoryManager


class IntegratedCognitiveSearch:
    def __init__(self, docs_root: str = None):
        """
        Initialize the integrated cognitive search system
        
        Args:
            docs_root: Root directory of documentation
        """
        self.docs_root = docs_root or "/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee"
        
        # Initialize all components
        self.search_engine = CoreSearchEngine(docs_root=self.docs_root)
        self.query_decomposer = QueryDecomposer()
        self.relationship_learner = RelationshipLearner()
        self.context_retriever = ContextAwareRetriever(docs_root=self.docs_root)
        self.history_manager = SearchHistoryManager()
        
        print("Integrated Cognitive Search System initialized successfully!")

    def search(self, query: str, priority_level: int = 1, include_context: bool = True) -> Dict:
        """
        Perform a comprehensive search using all system components
        
        Args:
            query: Search query string
            priority_level: 1 for token-efficient, 10 for semantic
            include_context: Whether to include context-aware retrieval
            
        Returns:
            Comprehensive search results dictionary
        """
        start_time = datetime.now()
        
        # Step 1: Decompose the query
        query_analysis = self.query_decomposer.decompose_query(query)
        
        # Step 2: Generate additional search queries based on decomposition
        search_queries = self.query_decomposer.generate_search_queries(query)
        
        # Step 3: Perform core search for each query
        all_results = []
        for search_query in search_queries:
            search_result = self.search_engine.search(search_query, priority_level=priority_level)
            all_results.extend(search_result["combined_results"])
        
        # Remove duplicates while preserving order
        unique_results = list(dict.fromkeys(all_results))
        
        # Step 4: If context-aware retrieval is enabled, enhance results
        if include_context:
            context_results = self.context_retriever.retrieve_with_context_awareness(
                query, unique_results, max_results=15
            )
            final_results = [chunk.file_path for chunk in context_results["retrieved_chunks"]]
            # Combine with original results
            unique_results = list(dict.fromkeys(final_results + unique_results))
        
        # Step 5: Apply relationship learning to enhance results
        expansion_terms = self.relationship_learner.suggest_expansion_terms(query)
        for term in expansion_terms[:3]:  # Use top 3 expansion terms
            expansion_query = f"{query} {term}"
            expansion_result = self.search_engine.search(expansion_query, priority_level=priority_level)
            unique_results.extend(expansion_result["combined_results"])
            unique_results = list(dict.fromkeys(unique_results))  # Remove duplicates
        
        # Step 6: Apply personalized ranking based on history
        ranked_results = self.history_manager.get_personalized_ranking(query, unique_results[:20])
        
        # Step 7: Prepare comprehensive results
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # Calculate relevance score based on various factors
        relevance_score = self._calculate_overall_relevance(query, ranked_results)
        
        # Record the search in history
        search_id = self.history_manager.record_search(
            query=query,
            results=ranked_results,
            strategy_used="integrated_cognitive",
            search_duration=duration,
            relevance_score=relevance_score
        )
        
        # Learn from this search interaction
        self.relationship_learner.learn_from_search(query, ranked_results)
        
        # Prepare final results
        comprehensive_results = {
            "search_id": search_id,
            "query": query,
            "query_analysis": query_analysis,
            "expansion_terms": expansion_terms,
            "results": ranked_results[:15],  # Limit to top 15
            "total_results": len(ranked_results),
            "search_duration": duration,
            "relevance_score": relevance_score,
            "components_used": {
                "query_decomposition": True,
                "core_search_engine": True,
                "context_aware_retrieval": include_context,
                "relationship_learning": True,
                "search_history": True
            },
            "content_type_distribution": context_results.get("content_type_distribution", {}) if include_context else {},
            "contextual_enrichment": context_results.get("contextual_enrichment", False) if include_context else False
        }
        
        return comprehensive_results

    def _calculate_overall_relevance(self, query: str, results: List[str]) -> float:
        """Calculate an overall relevance score for the results"""
        if not results:
            return 0.0
        
        query_lower = query.lower()
        score = 0.0
        
        # Boost score based on presence of query terms in results
        for result in results[:5]:  # Focus on top 5 results
            result_lower = result.lower()
            for term in query_lower.split():
                if len(term) > 2 and term in result_lower:
                    score += 0.2
        
        # Normalize score based on number of results
        normalized_score = min(score / len(results[:5]), 1.0)
        
        return normalized_score

    def get_detailed_content(self, file_paths: List[str], sections: List[str] = None) -> str:
        """
        Get detailed content from specific files and sections
        
        Args:
            file_paths: List of file paths to retrieve
            sections: Optional list of specific sections to retrieve
            
        Returns:
            Detailed content string
        """
        if sections is None:
            sections = [None] * len(file_paths)
        
        # Create objectives JSON for surgical reading
        objectives = []
        for i, file_path in enumerate(file_paths):
            objective = {
                "archivo": file_path,
                "seccion": sections[i] if i < len(sections) else None
            }
            objectives.append(objective)
        
        return self.search_engine.read_batch_surgical(json.dumps(objectives))

    def get_search_insights(self) -> Dict:
        """Get insights about the search system performance"""
        return {
            "system_status": "operational",
            "components": {
                "search_engine": "loaded",
                "query_decomposer": "loaded", 
                "relationship_learner": "loaded",
                "context_retriever": "loaded",
                "history_manager": "loaded"
            },
            "statistics": self.history_manager.get_search_effectiveness_stats(),
            "learning_summary": self.relationship_learner.get_learning_summary()
        }

    def handle_user_feedback(self, search_id: str, selected_result: str, feedback: str = "positive"):
        """
        Handle user feedback to improve future searches
        
        Args:
            search_id: ID of the search to provide feedback for
            selected_result: Result that user selected
            feedback: Type of feedback ("positive", "negative", "irrelevant")
        """
        # Find the search record
        search_record = None
        for record in self.history_manager.search_history:
            if record["id"] == search_id:
                search_record = record
                break
        
        if search_record:
            # Record feedback in history
            self.history_manager.record_search(
                query=search_record["query"],
                results=search_record["results"],
                strategy_used=search_record["strategy_used"],
                search_duration=search_record["search_duration"],
                user_feedback=feedback,
                selected_result=selected_result,
                relevance_score=search_record["relevance_score"]
            )
            
            # Update relationship learner with feedback
            self.relationship_learner.record_feedback(
                query=search_record["query"],
                results=search_record["results"],
                selected_result=selected_result,
                feedback=feedback
            )

# Test the system with the specific query about capturing Cognee output to LLM
def test_specific_query():
    """Test the system with the specific query about capturing Cognee output to LLM"""
    print("Initializing Integrated Cognitive Search System...")
    search_system = IntegratedCognitiveSearch()
    
    print("\nTesting with specific query: 'si cognee primero realiza una ingesta con un modelo local y esos datos los guarda en una base o varias bases de datos, luego cuando viene el retriver, como capturamos lo que sale hacia el llm, es decir que sale y como un json con la pregunta , el mapa y las colecciones o que sale, como lo capturamos?'")
    
    query = "si cognee primero realiza una ingesta con un modelo local y esos datos los guarda en una base o varias bases de datos, luego cuando viene el retriver, como capturamos lo que sale hacia el llm, es decir que sale y como un json con la pregunta , el mapa y las colecciones o que sale, como lo capturamos?"
    
    results = search_system.search(query, priority_level=1, include_context=True)
    
    print(f"\nSearch completed in {results['search_duration']:.2f} seconds")
    print(f"Found {results['total_results']} total results, showing top {len(results['results'])}")
    print(f"Relevance score: {results['relevance_score']:.2f}")
    
    print("\nTop results:")
    for i, result in enumerate(results['results'], 1):
        print(f"{i}. {result}")
    
    print(f"\nContent type distribution: {results['content_type_distribution']}")
    print(f"Contextual enrichment applied: {results['contextual_enrichment']}")
    
    print(f"\nQuery analysis insights:")
    print(f"  Intent: {results['query_analysis']['intent'].value}")
    print(f"  Key terms: {results['query_analysis']['key_terms'][:5]}")
    print(f"  Technical concepts: {results['query_analysis']['technical_concepts']}")
    print(f"  Recommended search strategy: {results['query_analysis']['recommended_search_strategy']['focus_areas']}")
    
    print(f"\nSuggested expansion terms: {results['expansion_terms']}")
    
    # Get detailed content for top results
    if results['results']:
        print(f"\nRetrieving detailed content for top 3 results...")
        detailed_content = search_system.get_detailed_content(results['results'][:3])
        print(detailed_content)
    
    return search_system, results

if __name__ == "__main__":
    test_specific_query()