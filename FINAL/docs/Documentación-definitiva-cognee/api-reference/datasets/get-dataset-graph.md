> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Get Dataset Graph

> Get the knowledge graph visualization for a dataset.

This endpoint retrieves the knowledge graph data for a specific dataset,
including nodes and edges that represent the relationships between entities
in the dataset. The graph data is formatted for visualization purposes.

## Path Parameters
- **dataset_id** (UUID): The unique identifier of the dataset

## Response
Returns the graph data containing:
- **nodes**: List of graph nodes with id, label, and properties
- **edges**: List of graph edges with source, target, and label

## Error Codes
- **404 Not Found**: Dataset doesn't exist or user doesn't have access
- **500 Internal Server Error**: Error retrieving graph data



## OpenAPI

````yaml cognee_openapi_spec.json get /api/v1/datasets/{dataset_id}/graph
openapi: 3.1.0
info:
  title: Cognee API
  description: Cognee API with Bearer token and Cookie auth
  version: 1.0.0
servers:
  - url: https://api.cognee.ai
    description: Production server (full functionality)
  - url: http://localhost:8000
    description: Local development server (requires local setup)
security:
  - BearerAuth: []
  - CookieAuth: []
paths:
  /api/v1/datasets/{dataset_id}/graph:
    get:
      tags:
        - datasets
      summary: Get Dataset Graph
      description: >-
        Get the knowledge graph visualization for a dataset.


        This endpoint retrieves the knowledge graph data for a specific dataset,

        including nodes and edges that represent the relationships between
        entities

        in the dataset. The graph data is formatted for visualization purposes.


        ## Path Parameters

        - **dataset_id** (UUID): The unique identifier of the dataset


        ## Response

        Returns the graph data containing:

        - **nodes**: List of graph nodes with id, label, and properties

        - **edges**: List of graph edges with source, target, and label


        ## Error Codes

        - **404 Not Found**: Dataset doesn't exist or user doesn't have access

        - **500 Internal Server Error**: Error retrieving graph data
      operationId: get_dataset_graph_api_v1_datasets__dataset_id__graph_get
      parameters:
        - name: dataset_id
          in: path
          required: true
          schema:
            type: string
            format: uuid
            title: Dataset Id
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GraphDTO'
        '422':
          description: Validation Error
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HTTPValidationError'
      security:
        - OAuth2PasswordBearer: []
        - APIKeyCookie: []
components:
  schemas:
    GraphDTO:
      properties:
        nodes:
          items:
            $ref: '#/components/schemas/GraphNodeDTO'
          type: array
          title: Nodes
        edges:
          items:
            $ref: '#/components/schemas/GraphEdgeDTO'
          type: array
          title: Edges
      type: object
      required:
        - nodes
        - edges
      title: GraphDTO
    HTTPValidationError:
      properties:
        detail:
          items:
            $ref: '#/components/schemas/ValidationError'
          type: array
          title: Detail
      type: object
      title: HTTPValidationError
    GraphNodeDTO:
      properties:
        id:
          type: string
          format: uuid
          title: Id
        label:
          type: string
          title: Label
        properties:
          additionalProperties: true
          type: object
          title: Properties
      type: object
      required:
        - id
        - label
        - properties
      title: GraphNodeDTO
    GraphEdgeDTO:
      properties:
        source:
          type: string
          format: uuid
          title: Source
        target:
          type: string
          format: uuid
          title: Target
        label:
          type: string
          title: Label
      type: object
      required:
        - source
        - target
        - label
      title: GraphEdgeDTO
    ValidationError:
      properties:
        loc:
          items:
            anyOf:
              - type: string
              - type: integer
          type: array
          title: Location
        msg:
          type: string
          title: Message
        type:
          type: string
          title: Error Type
      type: object
      required:
        - loc
        - msg
        - type
      title: ValidationError
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
    CookieAuth:
      type: apiKey
      in: cookie
      name: auth_token

````