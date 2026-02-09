"""
Search History and Learning Mechanism for Cognee Documentation Search
Tracks search patterns and improves future searches based on user interactions
"""

import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
from collections import defaultdict, deque
import pickle

class SearchHistoryManager:
    def __init__(self, storage_path: str = None, max_history: int = 1000):
        """
        Initialize the search history and learning manager
        
        Args:
            storage_path: Path to store search history
            max_history: Maximum number of search records to keep
        """
        if storage_path is None:
            self.storage_path = "/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/cognee-local-brain/nuevo_sistema_busqueda/search_history.json"
        else:
            self.storage_path = storage_path
            
        self.max_history = max_history
        
        # Load existing history or initialize empty
        self.search_history = self._load_history()
        
        # Maintain recent history in memory for quick access
        self.recent_searches = deque(maxlen=50)  # Keep last 50 searches in memory
        
        # Track search patterns and trends
        self.search_patterns = defaultdict(list)
        self.term_frequency = defaultdict(int)
        self.query_improvements = defaultdict(list)
        
        # Track effectiveness of different search strategies
        self.strategy_effectiveness = {
            "token_efficient": {"success_count": 0, "total_count": 0, "avg_relevance": 0.0},
            "semantic": {"success_count": 0, "total_count": 0, "avg_relevance": 0.0},
            "hybrid": {"success_count": 0, "total_count": 0, "avg_relevance": 0.0}
        }

    def _load_history(self) -> List[Dict]:
        """Load search history from storage"""
        try:
            if os.path.exists(self.storage_path):
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return []
        except Exception as e:
            print(f"Error loading search history: {e}")
            return []

    def _save_history(self):
        """Save search history to storage"""
        try:
            # Keep only the most recent entries to prevent unlimited growth
            recent_history = self.search_history[-self.max_history:] if len(self.search_history) > self.max_history else self.search_history
            
            with open(self.storage_path, 'w', encoding='utf-8') as f:
                json.dump(recent_history, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving search history: {e}")

    def record_search(self, query: str, results: List[str], strategy_used: str = "hybrid", 
                     search_duration: float = 0.0, user_feedback: str = None, 
                     selected_result: str = None, relevance_score: float = 0.0) -> str:
        """
        Record a search interaction in history
        
        Args:
            query: The search query
            results: List of results returned
            strategy_used: Which search strategy was used
            search_duration: Time taken for search in seconds
            user_feedback: User feedback on results
            selected_result: Result that user selected/clicked
            relevance_score: Overall relevance score of results
            
        Returns:
            ID of the recorded search
        """
        search_id = f"search_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(self.search_history)}"
        
        search_record = {
            "id": search_id,
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "strategy_used": strategy_used,
            "results_count": len(results),
            "results": results[:20],  # Limit to prevent storage bloat
            "search_duration": search_duration,
            "user_feedback": user_feedback,
            "selected_result": selected_result,
            "relevance_score": relevance_score,
            "query_terms": self._extract_terms(query),
            "effective": user_feedback == "positive" if user_feedback else False
        }
        
        self.search_history.append(search_record)
        self.recent_searches.append(search_record)
        
        # Update search patterns and term frequency
        query_terms = search_record["query_terms"]
        for term in query_terms:
            self.term_frequency[term] += 1
            self.search_patterns[term].append(query)
        
        # Update strategy effectiveness
        if strategy_used in self.strategy_effectiveness:
            self.strategy_effectiveness[strategy_used]["total_count"] += 1
            if search_record["effective"]:
                self.strategy_effectiveness[strategy_used]["success_count"] += 1
            # Update average relevance
            current_avg = self.strategy_effectiveness[strategy_used]["avg_relevance"]
            new_avg = ((current_avg * (self.strategy_effectiveness[strategy_used]["total_count"] - 1) + relevance_score) / 
                      self.strategy_effectiveness[strategy_used]["total_count"])
            self.strategy_effectiveness[strategy_used]["avg_relevance"] = new_avg
        
        # Save to storage periodically
        if len(self.search_history) % 10 == 0:  # Save every 10 searches
            self._save_history()
        
        return search_id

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

    def get_search_suggestions(self, current_query: str) -> List[str]:
        """
        Get search suggestions based on history and patterns
        
        Args:
            current_query: Current query being typed
            
        Returns:
            List of suggested queries
        """
        suggestions = []
        current_lower = current_query.lower()
        
        # Find similar queries from history
        for record in reversed(self.search_history[-50:]):  # Check last 50 searches
            if current_lower in record["query"].lower() and record["query"] != current_query:
                suggestions.append(record["query"])
        
        # Add popular queries with similar terms
        query_terms = self._extract_terms(current_query)
        for record in reversed(self.search_history[-100:]):  # Check last 100 searches
            record_terms = set(self._extract_terms(record["query"]))
            common_terms = set(query_terms) & record_terms
            if len(common_terms) > 0 and record["query"] != current_query:
                # Score based on term overlap and effectiveness
                score = len(common_terms) * (2 if record["effective"] else 1)
                suggestions.append((record["query"], score))
        
        # Sort by score if we have scored suggestions
        if suggestions and isinstance(suggestions[0], tuple):
            suggestions = [query for query, score in sorted(suggestions, key=lambda x: x[1], reverse=True)[:10]]
        else:
            suggestions = list(dict.fromkeys(suggestions))[:10]  # Remove duplicates, keep order
        
        return suggestions

    def get_popular_terms(self, limit: int = 10) -> List[Tuple[str, int]]:
        """
        Get the most popular search terms
        
        Args:
            limit: Number of terms to return
            
        Returns:
            List of (term, frequency) tuples
        """
        sorted_terms = sorted(self.term_frequency.items(), key=lambda x: x[1], reverse=True)
        return sorted_terms[:limit]

    def get_similar_queries(self, query: str, limit: int = 5) -> List[str]:
        """
        Get queries similar to the given query from history
        
        Args:
            query: Query to find similarities for
            limit: Number of similar queries to return
            
        Returns:
            List of similar queries
        """
        query_terms = set(self._extract_terms(query))
        similar = []
        
        for record in reversed(self.search_history[-100:]):  # Check last 100 searches
            record_terms = set(self._extract_terms(record["query"]))
            if query_terms & record_terms:  # If there's any overlap
                # Calculate similarity score
                intersection = len(query_terms & record_terms)
                union = len(query_terms | record_terms)
                similarity = intersection / union if union > 0 else 0
                
                # Boost score if the search was effective
                boost = 1.5 if record["effective"] else 1.0
                score = similarity * boost
                
                if record["query"] != query:
                    similar.append((record["query"], score))
        
        # Sort by similarity score and return just the queries
        sorted_similar = sorted(similar, key=lambda x: x[1], reverse=True)
        return [query for query, score in sorted_similar[:limit]]

    def get_improved_query(self, original_query: str) -> str:
        """
        Suggest an improved version of the query based on history
        
        Args:
            original_query: Original query to improve
            
        Returns:
            Improved query string
        """
        # Look for patterns where similar queries led to good results
        query_terms = self._extract_terms(original_query)
        
        # Find successful patterns with similar terms
        successful_queries = []
        for record in self.search_history[-50:]:  # Check recent successful searches
            if record["effective"]:
                record_terms = set(self._extract_terms(record["query"]))
                common_terms = set(query_terms) & record_terms
                if len(common_terms) > 0:
                    successful_queries.append(record["query"])
        
        if successful_queries:
            # Return the most similar successful query
            best_match = max(successful_queries, 
                           key=lambda q: len(set(self._extract_terms(q)) & set(query_terms)))
            return best_match
        
        # If no similar successful queries, return original
        return original_query

    def get_trending_topics(self, days: int = 7) -> List[Tuple[str, int]]:
        """
        Get trending topics based on recent searches
        
        Args:
            days: Number of days to look back
            
        Returns:
            List of (topic, count) tuples
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        trending_terms = defaultdict(int)
        
        for record in self.search_history:
            record_time = datetime.fromisoformat(record["timestamp"].replace('Z', '+00:00'))
            if record_time >= cutoff_date:
                for term in record["query_terms"]:
                    trending_terms[term] += 1
        
        sorted_trending = sorted(trending_terms.items(), key=lambda x: x[1], reverse=True)
        return sorted_trending[:10]

    def get_strategy_recommendation(self, query: str) -> str:
        """
        Recommend the best search strategy based on query characteristics
        
        Args:
            query: Query to analyze
            
        Returns:
            Recommended strategy ("token_efficient", "semantic", or "hybrid")
        """
        query_lower = query.lower()
        
        # Use token-efficient for specific technical terms
        technical_indicators = ["api", "method", "function", "class", "parameter", "config", "setting"]
        if any(indicator in query_lower for indicator in technical_indicators):
            return "token_efficient"
        
        # Use semantic for conceptual or how-to queries
        conceptual_indicators = ["how to", "what is", "explain", "understand", "concept", "principle"]
        if any(indicator in query_lower for indicator in conceptual_indicators):
            return "semantic"
        
        # Use hybrid for mixed queries
        return "hybrid"

    def get_search_effectiveness_stats(self) -> Dict:
        """
        Get statistics about search effectiveness
        
        Returns:
            Dictionary with effectiveness metrics
        """
        total_searches = len(self.search_history)
        if total_searches == 0:
            return {"message": "No search history available"}
        
        effective_searches = sum(1 for record in self.search_history if record["effective"])
        avg_duration = sum(record["search_duration"] for record in self.search_history) / total_searches if total_searches > 0 else 0
        
        return {
            "total_searches": total_searches,
            "effective_searches": effective_searches,
            "effectiveness_rate": effective_searches / total_searches if total_searches > 0 else 0,
            "average_duration": avg_duration,
            "strategy_effectiveness": self.strategy_effectiveness,
            "most_common_queries": self.get_popular_terms(10)
        }

    def clear_old_history(self, days: int = 30):
        """
        Clear search history older than specified days
        
        Args:
            days: Number of days to keep history for
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        cutoff_str = cutoff_date.isoformat()
        
        self.search_history = [record for record in self.search_history 
                              if record["timestamp"] >= cutoff_str]
        
        # Update recent searches too
        self.recent_searches = deque([record for record in self.recent_searches 
                                    if record["timestamp"] >= cutoff_str], maxlen=50)
        
        self._save_history()

    def get_personalized_ranking(self, query: str, results: List[str]) -> List[str]:
        """
        Get a personalized ranking of results based on user history
        
        Args:
            query: Current query
            results: List of results to rank
            
        Returns:
            Re-ranked list of results
        """
        # Create a scoring system based on past interactions
        result_scores = {}
        
        for result in results:
            score = 0
            
            # Boost score if this result was selected in similar past searches
            for record in self.search_history[-20:]:  # Check recent history
                if record["selected_result"] == result:
                    score += 2 if record["effective"] else 0.5
            
            # Boost score based on how well it matched similar queries
            similar_queries = self.get_similar_queries(query, 5)
            for similar_query in similar_queries:
                for hist_record in self.search_history[-10:]:
                    if hist_record["query"] == similar_query and result in hist_record["results"]:
                        score += 1.5 if hist_record["effective"] else 0.3
            
            result_scores[result] = score
        
        # Sort results by score (descending)
        ranked_results = sorted(results, key=lambda x: result_scores.get(x, 0), reverse=True)
        return ranked_results

    def reset_history(self):
        """Reset all search history (for testing purposes)"""
        self.search_history = []
        self.recent_searches.clear()
        self.search_patterns.clear()
        self.term_frequency.clear()
        self.query_improvements.clear()
        
        # Reset strategy effectiveness
        for strategy in self.strategy_effectiveness:
            self.strategy_effectiveness[strategy] = {"success_count": 0, "total_count": 0, "avg_relevance": 0.0}
        
        # Clear the storage file
        if os.path.exists(self.storage_path):
            os.remove(self.storage_path)