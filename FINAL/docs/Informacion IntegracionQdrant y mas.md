---
title: "Cognee"
description: Cognee ships a Qdrant adapter and documents Qdrant as a preferred, built-in vector database option. That means you configure one URI and key, and Cognee's pipelines will read/write embeddings directly to Qdrant while building and querying the graph.
---

# Cognee

Embeddings make it easy to retrieve similar chunks of information — but most agent tasks require more: structure, temporal context, and cross-document reasoning. That's where Cognee comes in: it turns raw data sources into AI memory —a semantic data layer based on a modular, queryable knowledge graph backed by embeddings, so agents can retrieve, reason, and remember with structure.

## Why Qdrant For The Memory Layer

At runtime, [Cognee](https://www.cognee.ai/)'s semantic memory layer requires fast and predictable lookups to surface candidates for graph reasoning, as well as tight control over metadata to ground multi-hop traversals. Qdrant's design aligns with those needs with its:

- Nearest-neighbor search for fast candidate recall.
- Expressive payload filtering to constrain by factors like timestamp windows, document type, or source tags.
- Operational simplicity so teams can keep focus on the memory layer.

This integration brings Qdrant's vector search and Cognee's graph reasoning into the same loop. A user's query doesn't just hit a single store — it's embedded, searched, mapped, and fused into evidence before final generation.

1. Embed the query → send to Qdrant for nearest-neighbor retrieval.
2. Identify entities/relations → Cognee's graph layer maps candidates to the knowledge graph.
3. Fuse and rank → Cognee combines vector candidates with graph context and ranks the evidence.
4. Generate → final answer grounded by both vector breadth and graph precision.

The result is breadth from vectors and precision from the graph — useful when questions hinge on who-connected-to-what and how those ties changed over time.

## Native Integration

Cognee ships a Qdrant adapter and documents Qdrant as a preferred, built-in vector database option. That means you configure one URI and key, and Cognee's pipelines will read/write embeddings directly to Qdrant while building and querying the graph.

```bash
pip install Cognee-community-vector-adapter-qdrant
```

## A Minimal Setup

The below example comes from Cognee-community repo and mirrors the structure many teams start with: SQLite for small relational metadata, Qdrant for vectors, and Kùzu for the graph. The register import is enough for Cognee to discover and use the Qdrant adapter.

```python
import asyncio, os, pathlib
from os import path
from cognee_community_vector_adapter_qdrant import register

async def main():
    from Cognee import SearchType, add, cognify, config, prune, search

    system_path = pathlib.Path(__file__).parent
    config.system_root_directory(path.join(system_path, ".cognee_system"))
    config.data_root_directory(path.join(system_path, ".data_storage"))

    config.set_relational_db_config({"db_provider": "sqlite"})
    config.set_vector_db_config({
        "vector_db_provider": "qdrant",
        "vector_dataset_database_handler": "qdrant",
        "vector_db_url": os.getenv("QDRANT_API_URL", "http://localhost:6333"),
        "vector_db_key": os.getenv("QDRANT_API_KEY", ""),
    })
    config.set_graph_db_config({"graph_database_provider": "kuzu"})

    await prune.prune_data(); await prune.prune_system(metadata=True)
    await add("Natural language processing (NLP) ...")
    await cognify()

    for txt in await search(query_type=SearchType.GRAPH_COMPLETION,
                            query_text="Tell me about NLP"):
        print(txt)

if __name__ == "__main__":
    asyncio.run(main())
```

> Note: You can specify `vector_dataset_database_handler` in the config if it is not defined in the `.env` file.

Example `.env` usage file for Cognee with Qdrant adapter

```bash
LLM_API_KEY=your-openai-api-key
VECTOR_DB_PROVIDER=qdrant
VECTOR_DB_URL=http://localhost:6333
VECTOR_DB_KEY=
VECTOR_DATASET_DATABASE_HANDLER=qdrant
```

## How It Works

Cognee's memory pipelines move content through extraction → embedding → graph construction → retrieval, with consistent configuration across laptops, distributed jobs, and hosted runs. The graph-aware semantic layer is where retrieval becomes reasoning.

Here's what stands out in production:

- **Temporal context / as-of queries** — analyze how entities and relationships evolve over time.
- **Feedback-driven refinement** — routines to consolidate duplicates and refine edges.
- **Ongoing experiments** — testing graph embeddings so similarity can operate over subgraphs, not only text.
- **Ontology** — domain ontologies (finance, clinical, customer ops) support consistency, enrichment, and control

These capabilities are designed to enhance multi-hop performance; for example, Cognee reports 92.5% in recent evaluations, noting that its open-source chain-of-thought retriever helped connect concepts across contexts, especially in multi-hop scenarios.

A note on evaluation:

> The Cognee team ran 45 evaluation cycles on 24 questions in HotPotQA, a benchmark that requires answers that combine information from multiple parts of a text. It's still a narrow context compared to real-world memory systems, but it's a useful baseline. The metrics used were Exact Match (EM), F1, DeepEval Correctness (LLM-based), and Human-like Correctness (LLM-based approximation of human eval).

If you prefer not to run infrastructure, Cognee's hosted option — [cogwit](https://platform.Cognee.ai/) — is in beta. It exposes Cognee's API as a managed service so teams can load data and query the memory layer without maintaining clusters.

## Further Reading

- [Cognee Documentation](https://docs.Cognee.ai/getting-started/introduction)
- [Cognee Source](https://github.com/topoteretes/Cognee)
- [Cognee Website](https://www.cognee.ai/)

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Cognee Walkthrough

> From Data to Interactive Memory: End-to-end tutorial with nodesets, ontologies, memify, graph visualization, and feedback system using a coding assistant example

Cognee gives you the tools to **build smarter AI agents** with context-aware memory.

Use it to create a **queryable knowledge graph** powered by embeddings from your data. When retrieving data, your agent can reach up to **92.5% accuracy**.

## What You'll Learn

In this tutorial, you'll:

* **Organize memory** with [nodesets](/core-concepts/further-concepts/node-sets) and apply filters during retrieval
* **Define your data model** using [ontology support](/guides/ontology-support)
* **Enhance memory** with contextual enrichment layers
* **Visualize your graph** with [graph visualization](/guides/graph-visualization) to explore stored knowledge
* **Search smarter** by combining vector similarity with graph traversal
* **Refine results** through interactive search and [feedback](/guides/feedback-system)

## Example Use Case

In this example, you will use a **Cognee-powered [Coding Assistant](/examples/code-assistants)** to get context-aware coding help.

You can open [this example on a Google Colab Notebook](https://colab.research.google.com/drive/12Vi9zID-M3fpKpKiaqDBvkk98ElkRPWy?usp=sharing) and run the steps shown below to build your cognee memory interactively.

## Prerequisites

* OpenAI API key (or another supported LLM provider)

> Cognee uses OpenAI's GPT-5 model as default. Note that the OpenAI free tier does not satisfy the rate limit requirements. Please refer to our [LLM providers documentation](https://docs.cognee.ai/setup-configuration/llm-providers) to use another provider.

## Setup

First, let's set up the environment and import necessary modules.

<Accordion title="Utility Functions Setup">
  Create a utility class to handle file downloads and visualization helpers:

  ```python  theme={null}
  class NotebookUtils:
      """Utility class for cognee demo - helper methods to keep the main notebook clean and focused."""
      
      def __init__(self):
          """Initialize the NotebookUtils with default configurations."""
          self.artifacts_dir = None
          self.assets_config = self._initialize_assets_config()
      
      def _initialize_assets_config(self) -> Dict[str, Tuple[str, str]]:
          """Initialize configuration mapping for remote assets to download from cognee repository."""
          return {
              "human_agent_conversations": (
                  "/content/copilot_conversations.json",
                  "https://raw.githubusercontent.com/topoteretes/cognee/main/notebooks/data/copilot_conversations.json",
              ),
              "python_zen_principles": (
                  "/content/zen_principles.md",
                  "https://raw.githubusercontent.com/topoteretes/cognee/main/notebooks/data/zen_principles.md",
              ),
              "ontology": (
                  "/content/basic_ontology.owl",
                  "https://raw.githubusercontent.com/topoteretes/cognee/main/examples/python/ontology_input_example/basic_ontology.owl",
              ),
          }
      
      def download_remote_file_if_not_exists(self, local_path: str, remote_url: str) -> str:
          """Download remote file if it doesn't exist locally to avoid unnecessary re-downloads."""
          file_path = Path(local_path)
          if not file_path.exists():
              file_path.parent.mkdir(parents=True, exist_ok=True)
              urllib.request.urlretrieve(remote_url, file_path)
              print(f"Downloaded: {file_path.name}")
          else:
              print(f"File already exists: {file_path.name}")
          return str(file_path)
      
      def load_json_file_content(self, file_path: str) -> Dict[str, Any]:
          """Load and parse JSON file content into a Python dictionary."""
          with open(file_path, "r", encoding="utf-8") as file:
              return json.load(file)
      
      def load_text_file_content(self, file_path: str) -> str:
          """Load and return raw text content from a text file."""
          with open(file_path, "r", encoding="utf-8") as file:
              return file.read()
      
      def preview_json_structure(self, json_data: Dict[str, Any], max_keys: int = 3) -> None:
          """Display formatted preview of JSON data structure and sample content."""
          print("JSON Structure Preview:")
          pprint.pp(list(json_data.keys())[:max_keys])
          if "conversations" in json_data and json_data["conversations"]:
              print("Sample conversation:")
              pprint.pp(json_data["conversations"][0])
      
      def preview_text_content(self, text_content: str, max_chars: int = 200) -> None:
          """Display formatted preview of text content to show its format."""
          print("Text Content Preview:")
          print(text_content[:max_chars])
          if len(text_content) > max_chars:
              print(f"... (truncated, total length: {len(text_content)} characters)")
      
      def create_notebook_artifacts_directory(self, dir_name: str = "artifacts") -> Path:
          """Create and return artifacts directory for storing notebook outputs like graph visualizations."""
          notebook_dir = Path.cwd()
          self.artifacts_dir = notebook_dir / dir_name
          self.artifacts_dir.mkdir(exist_ok=True)
          print(f"Artifacts directory created/verified at: {self.artifacts_dir}")
          return self.artifacts_dir
      
      def download_remote_assets(self) -> Dict[str, str]:
          """Download all remote assets from cognee repository and return their local file paths."""
          downloaded_assets = {}
          
          print("Downloading remote assets...")
          print("-" * 40)
          
          for asset_name, (local_path, remote_url) in self.assets_config.items():
              downloaded_assets[asset_name] = self.download_remote_file_if_not_exists(
                  local_path, remote_url
              )
          
          print("-" * 40)
          print(f"Successfully processed {len(downloaded_assets)} assets")
          return downloaded_assets
      
      def preview_downloaded_assets(self, asset_paths: Dict[str, str]) -> None:
          """Display comprehensive preview of all downloaded assets."""
          print("=== ASSET PREVIEWS ===\n")
          
          # Preview JSON files
          for asset_name, file_path in asset_paths.items():
              if file_path.endswith('.json'):
                  print(f"--- {asset_name.upper()} ---")
                  json_data = self.load_json_file_content(file_path)
                  self.preview_json_structure(json_data)
                  print()
          
          # Preview text files
          for asset_name, file_path in asset_paths.items():
              if file_path.endswith(('.md', '.txt')):
                  print(f"--- {asset_name.upper()} ---")
                  text_content = self.load_text_file_content(file_path)
                  self.preview_text_content(text_content)
                  print()
          
          # Preview OWL files
          for asset_name, file_path in asset_paths.items():
              if file_path.endswith('.owl'):
                  print(f"--- {asset_name.upper()} ---")
                  print(f"OWL ontology file: {Path(file_path).name}")
                  text_content = self.load_text_file_content(file_path)
                  self.preview_text_content(text_content, max_chars=300)
                  print()

  # Initialize the utility class
  utils = NotebookUtils()
  ```
</Accordion>

Install Cognee using pip:

```bash  theme={null}
!pip install cognee==0.3.4

# Create artifacts directory for storing visualization outputs
artifacts_path = utils.create_notebook_artifacts_directory()

import cognee
```

## Create Sample Data to Ingest into Memory

In this example, we'll use a **Python developer** scenario. The data sources we'll ingest into Cognee include:

* A short introduction about the developer (`developer_intro`)
* A conversation between the developer and a coding agent (`human_agent_conversations`)
* The Zen of Python principles (`python_zen_principles`)
* A basic ontology file with structured data about common technologies (`ontology`)

### Prepare the Sample Data

```python  theme={null}
# Define the developer introduction to simulate personal context
developer_intro = (
    "Hi, I'm an AI/Backend engineer. "
    "I build FastAPI services with Pydantic, heavy asyncio/aiohttp pipelines, "
    "and production testing via pytest-asyncio. "
    "I've shipped low-latency APIs on AWS, Azure, and GoogleCloud."
)

# Download additional datasets from the Cognee repository
asset_paths = utils.download_remote_assets()
human_agent_conversations = asset_paths["human_agent_conversations"]
python_zen_principles = asset_paths["python_zen_principles"]
ontology_path = asset_paths["ontology"]
```

The `download_remote_assets()` function:

* Handles multiple file types (JSON, Markdown, ontology)
* Creates the required folders automatically
* Prevents redundant downloads

## Review the Structure and Content of Downloaded Data

Next, let’s inspect the data we just downloaded.\
Use `preview_downloaded_assets()` to quickly summarize and preview each file’s structure and contents before Cognee processes them.

```python  theme={null}
# Preview each file's structure and contents
utils.preview_downloaded_assets(asset_paths)
```

## Reset Memory and Add Structured Data

Start by resetting Cognee's memory using `prune()` to ensure a clean, reproducible run.\
Then, use [`add()`](/core-concepts/main-operations/add) to load your data into dedicated node sets for organized memory management.

```python  theme={null}
await cognee.prune.prune_data()
await cognee.prune.prune_system(metadata=True)

await cognee.add(developer_intro, node_set=["developer_data"])
await cognee.add(human_agent_conversations, node_set=["developer_data"])
await cognee.add(python_zen_principles, node_set=["principles_data"])
```

## Configure the Ontology and Build a Knowledge Graph

Set the ontology file path, then run [`cognify()`](/core-concepts/main-operations/cognify) to transform all data into a **knowledge graph** backed by embeddings.\
Cognee automatically loads the ontology configuration from the `ONTOLOGY_FILE_PATH` environment variable.

```python  theme={null}
# Configure ontology file path for structured data processing
os.environ["ONTOLOGY_FILE_PATH"] = ontology_path

# Transform all data into a knowledge graph backed by embeddings
await cognee.cognify()
```

## Visualize and Inspect the Graph Before and After Enrichment

Generate HTML visualizations of your knowledge graph to see how Cognee processed the data.

First, visualize the initial graph structure. Then, use [`memify()`](/core-concepts/main-operations/memify) to enhance the knowledge graph adding deeper semantic connections and improves relationships between concepts. Finally, generate a second visualization to compare the enriched graph.

```python  theme={null}
# Generate initial graph visualization showing nodesets and ontology structure
initial_graph_visualization_path = str(artifacts_path / "graph_visualization_nodesets_and_ontology.html")
await cognee.visualize_graph(initial_graph_visualization_path)

# Enhance the knowledge graph with memory consolidation for improved connections
await cognee.memify()

# Generate second graph visualization after memory enhancement
enhanced_graph_visualization_path = str(artifacts_path / "graph_visualization_after_memify.html")
await cognee.visualize_graph(enhanced_graph_visualization_path)
```

The generated HTML files can be opened in your browser to explore and inspect the graph structure.

## Query Cognee Memory with Natural Language

Run cross-document [searches](/core-concepts/main-operations/search) to connect information across multiple data sources.\
Then, perform filtered searches within specific node sets to focus on targeted context.

```python  theme={null}
# Cross-document knowledge retrieval from multiple data sources
results = await cognee.search(
    query_text="How does my AsyncWebScraper implementation align with Python's design principles?",
    query_type=cognee.SearchType.GRAPH_COMPLETION,
)
print("Python Pattern Analysis:", results)

# Filtered search using NodeSet to query only specific subsets of memory
from cognee.modules.engine.models.node_set import NodeSet

results = await cognee.search(
    query_text="How should variables be named?",
    query_type=cognee.SearchType.GRAPH_COMPLETION,
    node_type=NodeSet,
    node_name=["principles_data"],
)
print("Filtered search result:", results)
```

## Provide Interactive Feedback for Continuous Learning

Run a search with `save_interaction=True` to capture user feedback.\
Then, use the `FEEDBACK` query type to refine future retrievals and improve Cognee’s performance over time.

```python  theme={null}
# Interactive search with feedback mechanism for continuous improvement
answer = await cognee.search(
    query_type=cognee.SearchType.GRAPH_COMPLETION,
    query_text="What is the most zen thing about Python?",
    save_interaction=True,
)
print("Initial answer:", answer)

# Provide feedback on the previous search result
# The last_k parameter specifies which previous answer to give feedback about
feedback = await cognee.search(
    query_type=cognee.SearchType.FEEDBACK,
    query_text="Last result was useful, I like code that complies with best practices.",
    last_k=1,
)
```

## Visualize the Graph After Feedback

Generate a final visualization to see how the feedback mechanism improved the knowledge graph.

```python  theme={null}
feedback_enhanced_graph_visualization_path = str(
    artifacts_path / "graph_visualization_after_feedback.html"
)

await cognee.visualize_graph(feedback_enhanced_graph_visualization_path)
```

This view highlights the enhanced connections and learning captured from user feedback.

## Next Steps

<CardGroup cols={2}>
  <Card title="Join the Community" href="https://discord.gg/cqF6RhDYWz" icon="discord">
    **Cognee Discord**

    Join over 1,000 builders to ask questions and share insights.
  </Card>

  <Card title="Explore Examples" href="https://github.com/topoteretes/cognee" icon="github">
    **GitHub Repository**

    Star our repo ⭐ and try additional examples to deepen your knowledge.
  </Card>
</CardGroup>


> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Resources

# **Resources on Cognee, Semantic Memory, and GraphRAG**

This document provides a structured overview of key resources covering **cognee**, **semantic memory**, and **GraphRAG**, categorized by **beginner, intermediate, and advanced** levels. These resources include documentation, research papers, blog posts, community discussions, and industry reports.

## **📌 Beginner Resources**

### **1. Cognee Documentation**

📄 *Entry point to understand how cognee works with quick tutorials, core concepts, how-to guides, and integration guidelines.*

🔗 [Read here](https://docs.cognee.ai/)

### **2. Sample Use Cases**

📄 *Introduction to real-world examples of how cognee is used.*

🔗 [Read here](https://docs.cognee.ai/use-cases)

### **3. Case Study with Dynamo.fyi**

📝 *A real-life example showcasing how cognee significantly improved answer relevancy.*

🔗 [Read here](https://www.cognee.ai/blog/case-studies/cognee-case-study-with-dynamo)

### **4. Intro to LLM Memory**

📝 *Explaining what AI memory is and how it is used with LLMs.*

🔗 [Read here](https://www.cognee.ai/blog/fundamentals/llm-memory-cognitive-architectures-with-ai)

### **5. AI Memory in Claude Desktop**

🎥 *Showing how cognee is used as a memory system in the Claude Desktop App.*

🔗 [Watch here](https://www.youtube.com/watch?v=fI4hDzguN5k)

### **6. Cognee GraphRAG in 4 Minutes + Visualization**

🎥 *Quick guide to building a GraphRAG solution with cognee.*

🔗 [Watch here](https://www.youtube.com/watch?v=1bezuvLwJmw)

### **7. Interactive Notebooks for Hands-on Learning**

📓 *Hands-on resources for working with cognee’s tasks, building code graphs, and querying with advanced techniques.*

* [Cognee Notebooks Collection](https://docs.cognee.ai/reference/colab-notebooks)
* [Code Graph Pipeline Colab Notebook](https://colab.research.google.com/drive/1ByJshVC1h6Unn4bdVHUfr0JCNHbd0rFe#scrollTo=5aVmMId12Hzj)
* [Demo with Cognee Tasks Colab Notebook](https://colab.research.google.com/drive/1g-Qnx6l_ecHZi0IOw23rg0qC4TYvEvWZ?usp=sharing)
* [Cognee GraphRAG Simple Example](https://colab.research.google.com/drive/18mvLcMi687GNsO7rDoglouW0-QTWNfUz)

***

## **📌 Intermediate Resources**

### **8. Cognitive Architectures for Language Agents**

📝 *Defining cognitive architecture based on an impactful paper (CoALA) and how cognee builds on it.*

🔗 [Read here](https://www.cognee.ai/blog/fundamentals/cognitive-architectures-for-language-agents-explained)

### **9. Cognee GraphRAG**

📝 *Explaining cognee’s GraphRAG approach where it merges graph and vector stores for advanced retrieval and querying.*

🔗 [Read here](https://www.cognee.ai/blog/deep-dives/cognee-graphrag-supercharging-search-with-knowledge-graphs-and-vector-magic)

### **10. Building Knowledge Graphs & Deploying**

🎥 *Explanation of how graphs are connected to LLMs and deployed.*

🔗 [Watch here](https://www.youtube.com/watch?v=86SWVdI5K0Y\&t=299s)

### **11. Memory as a Key Component of LLM-Powered Autonomous Agents**

📝 *Developer-friendly yet conceptually rigorous insights into semantic memory and long-term AI memory structures.*

🔗 [Read here](https://lilianweng.github.io/posts/2023-06-23-agent/)

### **12. Microsoft GraphRAG Project**

📚 *Overview of GraphRAG by Microsoft, detailing its benefits and implementation.*

🔗 [Read here](https://www.microsoft.com/en-us/research/project/graphrag/)

### **13. Descriptive Graph Metrics**

🎥 *Exploration of cognee’s graph metrics for evaluating generated knowledge graphs.*

🔗 [Watch here](https://www.youtube.com/watch?v=gNvfdzukd7w\&t=190s)

### **14. Cognee Evaluation Framework**

📄 *Overview of how evaluation is structured at cognee, including sample results.*

🔗 [Read here](https://docs.cognee.ai/how-to-guides/optimization/evaluation-framework)

### **15. Community & Industry Discussions on GraphRAG**

💬 *Conversations from Hacker News and Reddit showcasing industry and developer interest in GraphRAG.*

* [Hacker News Discussion on GraphRAG](https://news.ycombinator.com/item?id=40857174)
* [GraphRAG Discussion on Reddit](https://www.reddit.com/r/LangChain/comments/1e66e9r/graphrag/)

***

## **📌 Advanced Resources**

### **16. Knowledge Graphs with Ontology**

📝 *Showing how ontology integration enhances knowledge graphs and their retrieval capabilities.*

🔗 [Read here](https://www.cognee.ai/blog/deep-dives/ontology-ai-memory)

### **17. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks**

📄 *The foundational NeurIPS 2020 paper introducing the RAG paradigm.*

🔗 [Read here](https://proceedings.neurips.cc/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf)

### **18. From Local to Global: A GraphRAG Approach to Query-Focused Summarization**

📄 *Microsoft’s primary research paper underpinning GraphRAG and its applications.*

🔗 [Read here](https://arxiv.org/html/2404.16130v1)

### **19. Long-Term Memory: The Foundation of AI Self-Evolution**

📄 *Exploring how AI models could develop cognitive abilities and build internal representations.*

🔗 [Read here](https://arxiv.org/pdf/2410.15665)

### **20. Personalized Graph-Based Retrieval for Large Language Models**

📄 *Demonstrates the real-world advantages of graph-based retrieval over purely vector-based solutions.*

🔗 [Read here](https://arxiv.org/pdf/2501.02157)

### **21. Memory, Consciousness, and Large Language Models**

📄 *Proposing a “duality” between Tulving’s theory of human memory and the memory mechanisms of LLMs.*

🔗 [Read here](https://arxiv.org/html/2401.02509v2)

### **22. Hugging Face GraphRAG Paper Collection**

📚 *A collection of research papers on GraphRAG curated by Hugging Face.*

🔗 [Read here](https://huggingface.co/collections/graphrag/graphrag-papers-667566a057208377a1489c82)
