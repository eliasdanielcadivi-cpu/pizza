> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Visualize

> Generate an HTML visualization of the dataset's knowledge graph.

This endpoint creates an interactive HTML visualization of the knowledge graph
for a specific dataset. The visualization displays nodes and edges representing
entities and their relationships, allowing users to explore the graph structure
visually.

## Query Parameters
- **dataset_id** (UUID): The unique identifier of the dataset to visualize

## Response
Returns an HTML page containing the interactive graph visualization.

## Error Codes
- **404 Not Found**: Dataset doesn't exist
- **403 Forbidden**: User doesn't have permission to read the dataset
- **500 Internal Server Error**: Error generating visualization

## Notes
- User must have read permissions on the dataset
- Visualization is interactive and allows graph exploration



## OpenAPI

````yaml cognee_openapi_spec.json get /api/v1/visualize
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
  /api/v1/visualize:
    get:
      tags:
        - visualize
      summary: Visualize
      description: >-
        Generate an HTML visualization of the dataset's knowledge graph.


        This endpoint creates an interactive HTML visualization of the knowledge
        graph

        for a specific dataset. The visualization displays nodes and edges
        representing

        entities and their relationships, allowing users to explore the graph
        structure

        visually.


        ## Query Parameters

        - **dataset_id** (UUID): The unique identifier of the dataset to
        visualize


        ## Response

        Returns an HTML page containing the interactive graph visualization.


        ## Error Codes

        - **404 Not Found**: Dataset doesn't exist

        - **403 Forbidden**: User doesn't have permission to read the dataset

        - **500 Internal Server Error**: Error generating visualization


        ## Notes

        - User must have read permissions on the dataset

        - Visualization is interactive and allows graph exploration
      operationId: visualize_api_v1_visualize_get
      parameters:
        - name: dataset_id
          in: query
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
              schema: {}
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
    HTTPValidationError:
      properties:
        detail:
          items:
            $ref: '#/components/schemas/ValidationError'
          type: array
          title: Detail
      type: object
      title: HTTPValidationError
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