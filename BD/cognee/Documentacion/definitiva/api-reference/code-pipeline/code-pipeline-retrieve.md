> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Code Pipeline Retrieve

> Retrieve context from the code knowledge graph.

This endpoint searches the indexed code repository to find relevant
context based on the provided query.

## Request Parameters
- **query** (str): Search query for code context
- **full_input** (str): Full input text for processing

## Response
Returns a list of relevant code files and context as JSON.

## Error Codes
- **409 Conflict**: Error during retrieval process



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/code-pipeline/retrieve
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
  /api/v1/code-pipeline/retrieve:
    post:
      tags:
        - code-pipeline
      summary: Code Pipeline Retrieve
      description: |-
        Retrieve context from the code knowledge graph.

        This endpoint searches the indexed code repository to find relevant
        context based on the provided query.

        ## Request Parameters
        - **query** (str): Search query for code context
        - **full_input** (str): Full input text for processing

        ## Response
        Returns a list of relevant code files and context as JSON.

        ## Error Codes
        - **409 Conflict**: Error during retrieval process
      operationId: code_pipeline_retrieve_api_v1_code_pipeline_retrieve_post
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CodePipelineRetrievePayloadDTO'
        required: true
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema:
                items:
                  additionalProperties: true
                  type: object
                type: array
                title: >-
                  Response Code Pipeline Retrieve Api V1 Code Pipeline Retrieve
                  Post
        '422':
          description: Validation Error
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HTTPValidationError'
components:
  schemas:
    CodePipelineRetrievePayloadDTO:
      properties:
        query:
          type: string
          title: Query
        fullInput:
          type: string
          title: Fullinput
      type: object
      required:
        - query
        - fullInput
      title: CodePipelineRetrievePayloadDTO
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