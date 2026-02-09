> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# API Reference

> Complete API documentation for Cognee's knowledge graph platform

# Cognee API Reference

Welcome to the Cognee API documentation. This comprehensive reference covers all endpoints for building, managing, and querying your memory using Cognee's powerful platform.

## Getting Started

Before using the API, you need to choose how to run Cognee. You have two main options:

<CardGroup cols={2}>
  <Card title="Cognee Cloud" href="/how-to-guides/cognee-cloud/index" icon="cloud">
    **Managed Cloud Platform**

    Production-ready, fully managed service with automatic scaling and enterprise features.
  </Card>

  <Card title="Local Docker Setup" icon="docker">
    **Self-Hosted Development**

    Run Cognee locally using Docker for development, testing, and custom deployments.
  </Card>
</CardGroup>

## Setup Options

<Tabs>
  <Tab title="Cognee Cloud">
    **Managed Service - Recommended for Production**

    1. **Sign up** at [platform.cognee.ai](https://platform.cognee.ai/)
    2. **Create API Key** in your dashboard
    3. **Start using** the API immediately

    ```bash  theme={null}
    # Base URL for Cognee Cloud
    BASE_URL="https://api.cognee.ai"

    # Authentication
    curl -H "X-Api-Key: YOUR-API-KEY" \
         -H "Content-Type: application/json" \
         $BASE_URL/api/health
    ```

    <Info>
      Cognee Cloud provides enterprise-grade infrastructure with automatic scaling, managed databases, and 24/7 monitoring.
    </Info>
  </Tab>

  <Tab title="Local Docker">
    **Self-Hosted - Perfect for Development**

    Quick start with Docker (single command):

    ```bash  theme={null}
    # Create environment file
    echo 'LLM_API_KEY="your_openai_api_key"' > .env

    # Run Cognee container
    docker run --env-file ./.env -p 8000:8000 --rm -it cognee/cognee:main
    ```

    Or use Docker Compose from the [Cognee repository](https://github.com/topoteretes/cognee):

    ```bash  theme={null}
    # Clone repository
    git clone https://github.com/topoteretes/cognee.git
    cd cognee

    # Set up environment
    cp .env.template .env
    # Edit .env with your API keys

    # Start with Docker Compose
    docker-compose up -d
    ```

    <Note>
      Local setup uses embedded databases by default (SQLite, LanceDB, NetworkX) for easy development.
    </Note>
  </Tab>
</Tabs>

## API Base URLs

<AccordionGroup>
  <Accordion title="Production (Cognee Cloud)" defaultOpen>
    ```
    https://api.cognee.ai
    ```

    **Authentication**: X-Api-Key header
    **Rate Limits**: Based on your subscription plan
    **Availability**: 99.9% uptime SLA
  </Accordion>

  <Accordion title="Local Development">
    ```
    http://localhost:8000
    ```

    **Authentication**: Optional (can be disabled for local development)
    **Rate Limits**: None
    **Availability**: Depends on your local setup
  </Accordion>
</AccordionGroup>

## Authentication

<Tabs>
  <Tab title="Cognee Cloud">
    **API Key Authentication**

    All requests require an API key in the header:

    ```http  theme={null}
    X-Api-Key: YOUR-API-KEY
    Content-Type: application/json
    ```

    Get your API key from the [Cognee Cloud dashboard](https://platform.cognee.ai/).
  </Tab>

  <Tab title="Local Docker">
    **Optional Authentication**

    Local development typically runs without authentication:

    ```http  theme={null}
    Content-Type: application/json
    ```

    To enable authentication locally, set `REQUIRE_AUTH=true` in your `.env` file.
  </Tab>
</Tabs>

## Core API Endpoints

The Cognee API provides endpoints for the complete knowledge graph lifecycle:

<CardGroup cols={2}>
  <Card title="Data Ingestion" icon="plus">
    **`POST /api/add`**

    Add text, documents, or structured data to your knowledge base.
  </Card>

  <Card title="Knowledge Processing" icon="brain">
    **`POST /api/cognify`**

    Transform raw data into structured knowledge graphs with entities and relationships.
  </Card>

  <Card title="Semantic Search" icon="search">
    **`POST /api/search`**

    Query your knowledge graph using natural language or structured queries.
  </Card>

  <Card title="Data Management" icon="trash">
    **`DELETE /api/delete`**

    Remove specific data items or entire datasets from your knowledge base.
  </Card>
</CardGroup>

## API Features

<AccordionGroup>
  <Accordion title="Multiple Search Types">
    Choose from different search modes based on your needs:

    * **`GRAPH_COMPLETION`**: LLM-powered responses with graph context
    * **`CHUNKS`**: Raw text segments matching your query
    * **`SUMMARIES`**: Pre-generated hierarchical summaries
    * **`INSIGHTS`**: Structured entity relationships
    * **`CODE`**: Code-specific search with syntax understanding
  </Accordion>

  <Accordion title="Flexible Data Formats">
    Support for various input formats locally and strings on Cognee Cloud:

    * **Text**: Raw text strings, documents, articles
    * **Structured**: JSON, CSV, XML data
    * **Code**: Source code files and repositories
    * **URLs**: Web pages and online content
  </Accordion>
</AccordionGroup>

## Quick Example

Here's a complete example using the API:

<CodeGroup>
  ```python Python theme={null}
  import requests

  # Configuration
  BASE_URL = "http://localhost:8000"  # or https://api.cognee.ai for Cognee Cloud
  API_KEY = "your-api-key"  # only for Cognee Cloud

  headers = {
      "Content-Type": "application/json",
      "X-Api-Key": API_KEY  # only for Cognee Cloud
  }

  # 1. Add data
  add_response = requests.post(
      f"{BASE_URL}/api/add",
      json={"data": "AI is transforming how we work and live."},
      headers=headers
  )

  # 2. Process into knowledge graph
  cognify_response = requests.post(
      f"{BASE_URL}/api/cognify",
      json={"datasets": ["main_dataset"]},
      headers=headers
  )

  # 3. Search the knowledge graph
  search_response = requests.post(
      f"{BASE_URL}/api/search",
      json={
          "query": "What is AI?",
          "search_type": "GRAPH_COMPLETION"
      },
      headers=headers
  )

  print(search_response.json())
  ```

  ```curl cURL theme={null}
  # 1. Add data
  curl -X POST "http://localhost:8000/api/add" \
    -H "Content-Type: application/json" \
    -d '{"data": "AI is transforming how we work and live."}'

  # 2. Process into knowledge graph
  curl -X POST "http://localhost:8000/api/cognify" \
    -H "Content-Type: application/json" \
    -d '{"datasets": ["main_dataset"]}'

  # 3. Search the knowledge graph
  curl -X POST "http://localhost:8000/api/search" \
    -H "Content-Type: application/json" \
    -d '{
      "query": "What is AI?",
      "search_type": "GRAPH_COMPLETION"
    }'
  ```
</CodeGroup>

## Interactive API Explorer

<Card title="OpenAPI Specification" icon="play">
  **Try the API interactively**

  All endpoints below are automatically generated from our OpenAPI specification, providing interactive examples and real-time testing capabilities.
</Card>

## Error Handling

All API endpoints return standard HTTP status codes:

* **200**: Success
* **400**: Bad Request - Invalid parameters
* **401**: Unauthorized - Invalid or missing API key
* **404**: Not Found - Resource doesn't exist
* **429**: Too Many Requests - Rate limit exceeded
* **500**: Internal Server Error - Server-side error

<Warning>
  Always implement proper error handling in your applications to gracefully handle API failures and rate limits.
</Warning>

## Next Steps

<CardGroup cols={2}>
  <Card title="Explore Endpoints" icon="list">
    **API Documentation**

    Browse all available endpoints with interactive examples below.
  </Card>

  <Card title="Community Support" href="https://discord.gg/m63hxKsp4p" icon="discord">
    **Get Help**

    Join our Discord community for support and discussions.
  </Card>
</CardGroup>
