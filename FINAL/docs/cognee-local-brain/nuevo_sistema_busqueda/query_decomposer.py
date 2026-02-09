"""
Query Decomposition Engine for Cognee Documentation Search
Analyzes search queries to extract key concepts and map to documentation structure
"""

import re
from typing import List, Dict, Tuple
from enum import Enum

class QueryIntent(Enum):
    """Enumeration of possible query intents"""
    INFORMATIONAL = "informational"
    HOW_TO = "how_to"
    TROUBLESHOOTING = "troubleshooting"
    CONFIGURATION = "configuration"
    EXAMPLE = "example"
    REFERENCE = "reference"
    CONCEPTUAL = "conceptual"

class QueryDecomposer:
    def __init__(self):
        # Define patterns for different types of queries
        self.intent_patterns = {
            QueryIntent.HOW_TO: [
                r'\bhow to\b', r'\bhow do i\b', r'\bhow can i\b', 
                r'\bhow\b.*\b(?:use|implement|configure|set up)\b',
                r'\b(?:steps|process|procedure)\b.*\bfor\b'
            ],
            QueryIntent.TROUBLESHOOTING: [
                r'\bfix\b', r'\bsolve\b', r'\berror\b', r'\bproblem\b',
                r'\bdebug\b', r'\bissue\b', r'\btroubleshoot\b',
                r'\bwhy.*\bisn\'?t\b', r'\bnot working\b'
            ],
            QueryIntent.CONFIGURATION: [
                r'\bconfigure\b', r'\bsetup\b', r'\binstall\b', r'\bconfig\b',
                r'\bsettings\b', r'\benvironment\b', r'\b(?:change|modify).*\bsettings\b'
            ],
            QueryIntent.EXAMPLE: [
                r'\bexample\b', r'\bsample\b', r'\bdemo\b', r'\bshow me\b',
                r'\b(?:code|usage).*\bexample\b', r'\bhow.*\bit work\b'
            ],
            QueryIntent.REFERENCE: [
                r'\bwhat is\b', r'\bdefine\b', r'\bmeaning of\b',
                r'\b(?:api|method|function|class).*\b(?:definition|reference)\b'
            ],
            QueryIntent.CONCEPTUAL: [
                r'\b(?:what|how|why).*\bcognee\b', r'\bconcept of\b',
                r'\b(?:architecture|design|principle).*\bcognee\b'
            ]
        }
        
        # Key technical terms and concepts in Cognee
        self.technical_terms = {
            'cognee', 'ingest', 'ingestion', 'add', 'cognify', 'search', 'retrieve',
            'dataset', 'node_set', 'graph', 'vector', 'embedding', 'llm', 'api',
            'configuration', 'setup', 'qdrant', 'redis', 'lancedb', 'kuzu',
            'graph_database', 'vector_store', 'memify', 'prune', 'pipeline',
            'task', 'datapoint', 'ontology', 'session', 'cache', 'permission',
            'multi-user', 'authentication', 'authorization', 'tenant', 'role'
        }
        
        # Documentation section types
        self.section_types = {
            'api': ['api-reference', 'api'],
            'core': ['core-concepts', 'concepts', 'overview'],
            'guide': ['guides', 'tutorial', 'getting-started'],
            'config': ['setup-configuration', 'configuration', 'config'],
            'example': ['examples', 'example'],
            'integration': ['integrations', 'integration']
        }

    def decompose_query(self, query: str) -> Dict:
        """
        Decompose a query into its components and identify intent
        
        Args:
            query: The search query string
            
        Returns:
            Dictionary containing query analysis and decomposition
        """
        query_lower = query.lower().strip()
        
        analysis = {
            "original_query": query,
            "normalized_query": query_lower,
            "intent": self._identify_intent(query_lower),
            "key_terms": self._extract_key_terms(query_lower),
            "technical_concepts": self._identify_technical_concepts(query_lower),
            "section_preferences": self._identify_section_preferences(query_lower),
            "contextual_elements": self._identify_contextual_elements(query_lower),
            "decomposition_tree": self._build_decomposition_tree(query_lower),
            "recommended_search_strategy": self._recommend_search_strategy(query_lower)
        }
        
        return analysis

    def _identify_intent(self, query: str) -> QueryIntent:
        """Identify the primary intent of the query"""
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    return intent
        return QueryIntent.INFORMATIONAL

    def _extract_key_terms(self, query: str) -> List[str]:
        """Extract key terms from the query, filtering out common words"""
        # Remove punctuation and split into words
        words = re.findall(r'\b\w+\b', query.lower())
        
        # Common stop words to filter out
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
        
        # Filter out stop words and keep meaningful terms
        key_terms = [word for word in words if word not in stop_words and len(word) > 2]
        
        # Prioritize technical terms
        technical_first = []
        others = []
        for term in key_terms:
            if term in self.technical_terms:
                technical_first.append(term)
            else:
                others.append(term)
        
        return technical_first + others

    def _identify_technical_concepts(self, query: str) -> List[str]:
        """Identify technical concepts mentioned in the query"""
        found_concepts = []
        query_lower = query.lower()
        
        for concept in self.technical_terms:
            if concept in query_lower:
                found_concepts.append(concept)
        
        return found_concepts

    def _identify_section_preferences(self, query: str) -> List[str]:
        """Identify preferred section types based on query"""
        preferred_sections = []
        
        for section_type, keywords in self.section_types.items():
            for keyword in keywords:
                if keyword in query:
                    preferred_sections.append(section_type)
                    break
        
        return preferred_sections

    def _identify_contextual_elements(self, query: str) -> Dict[str, List[str]]:
        """Identify contextual elements like examples, configuration, etc."""
        contextual_elements = {
            "examples": [],
            "configuration": [],
            "troubleshooting": [],
            "best_practices": []
        }
        
        # Look for example-related terms
        if any(term in query for term in ['example', 'sample', 'demo', 'show me', 'how to']):
            contextual_elements["examples"].append("requesting examples")
        
        # Look for configuration-related terms
        if any(term in query for term in ['configure', 'setup', 'config', 'settings', 'environment']):
            contextual_elements["configuration"].append("requesting configuration")
        
        # Look for troubleshooting-related terms
        if any(term in query for term in ['fix', 'error', 'problem', 'debug', 'issue', 'troubleshoot']):
            contextual_elements["troubleshooting"].append("requesting troubleshooting")
        
        # Look for best practices-related terms
        if any(term in query for term in ['best', 'practice', 'recommend', 'optimal', 'performance']):
            contextual_elements["best_practices"].append("requesting best practices")
        
        return contextual_elements

    def _build_decomposition_tree(self, query: str) -> Dict:
        """Build a hierarchical decomposition tree of the query"""
        key_terms = self._extract_key_terms(query)
        technical_concepts = self._identify_technical_concepts(query)
        
        # Create a simple tree structure
        tree = {
            "root": query,
            "primary_concepts": technical_concepts[:3],  # Top 3 technical concepts
            "secondary_terms": [term for term in key_terms if term not in technical_concepts][:5],
            "intent_based_grouping": {
                "action": [],  # Verbs indicating actions
                "entity": [],  # Technical entities
                "modifier": []  # Qualifiers and modifiers
            }
        }
        
        # Categorize terms
        action_verbs = ['configure', 'setup', 'install', 'use', 'implement', 'create', 
                       'delete', 'update', 'get', 'set', 'run', 'execute', 'call',
                       'apply', 'enable', 'disable', 'start', 'stop', 'restart']
        
        for term in key_terms:
            if term in action_verbs:
                tree["intent_based_grouping"]["action"].append(term)
            elif term in self.technical_terms:
                tree["intent_based_grouping"]["entity"].append(term)
            else:
                tree["intent_based_grouping"]["modifier"].append(term)
        
        return tree

    def _recommend_search_strategy(self, query: str) -> Dict:
        """Recommend a search strategy based on query analysis"""
        intent = self._identify_intent(query)
        technical_concepts = self._identify_technical_concepts(query)
        contextual_elements = self._identify_contextual_elements(query)
        
        strategy = {
            "priority": "high" if technical_concepts else "medium",
            "search_approach": "exact" if len(technical_concepts) > 1 else "fuzzy",
            "include_examples": bool(contextual_elements["examples"]) or intent == QueryIntent.EXAMPLE,
            "include_configuration": bool(contextual_elements["configuration"]) or intent == QueryIntent.CONFIGURATION,
            "include_troubleshooting": bool(contextual_elements["troubleshooting"]) or intent == QueryIntent.TROUBLESHOOTING,
            "focus_areas": [],
            "recommended_terms": self._extract_key_terms(query)[:5]
        }
        
        # Determine focus areas based on intent
        if intent in [QueryIntent.HOW_TO, QueryIntent.EXAMPLE]:
            strategy["focus_areas"] = ["examples", "guides", "api-reference"]
        elif intent == QueryIntent.CONFIGURATION:
            strategy["focus_areas"] = ["setup-configuration", "examples"]
        elif intent == QueryIntent.TROUBLESHOOTING:
            strategy["focus_areas"] = ["guides", "api-reference", "examples"]
        elif intent == QueryIntent.REFERENCE:
            strategy["focus_areas"] = ["api-reference", "core-concepts"]
        else:
            strategy["focus_areas"] = ["core-concepts", "api-reference", "examples"]
        
        return strategy

    def generate_search_queries(self, query: str) -> List[str]:
        """
        Generate multiple search queries from a single input based on decomposition
        
        Args:
            query: Original search query
            
        Returns:
            List of related search queries to try
        """
        analysis = self.decompose_query(query)
        queries = [query]  # Start with original query
        
        # Add technical concept queries
        for concept in analysis["technical_concepts"]:
            queries.append(concept)
        
        # Add combined queries
        key_terms = analysis["key_terms"][:3]  # Take top 3 key terms
        if len(key_terms) >= 2:
            queries.append(" ".join(key_terms[:2]))
            if len(key_terms) >= 3:
                queries.append(" ".join(key_terms[1:3]))
        
        # Add intent-specific variations
        intent = analysis["intent"]
        if intent == QueryIntent.HOW_TO:
            for term in key_terms[:2]:
                queries.append(f"how to {term}")
        elif intent == QueryIntent.CONFIGURATION:
            for term in key_terms[:2]:
                queries.append(f"configure {term}")
        
        # Remove duplicates while preserving order
        unique_queries = []
        seen = set()
        for q in queries:
            if q.lower() not in seen:
                seen.add(q.lower())
                unique_queries.append(q)
        
        return unique_queries[:10]  # Return top 10 queries