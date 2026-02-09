> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Code Pipeline Index

> Run indexation on a code repository.

This endpoint processes a code repository to create a knowledge graph
of the codebase structure, dependencies, and relationships.

## Request Parameters
- **repo_path** (str): Path to the code repository
- **include_docs** (bool): Whether to include documentation files (default: false)

## Response
No content returned. Processing results are logged.

## Error Codes
- **409 Conflict**: Error during indexation process



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/code-pipeline/index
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
  /api/v1/code-pipeline/index:
    post:
      tags:
        - code-pipeline
      summary: Code Pipeline Index
      description: >-
        Run indexation on a code repository.


        This endpoint processes a code repository to create a knowledge graph

        of the codebase structure, dependencies, and relationships.


        ## Request Parameters

        - **repo_path** (str): Path to the code repository

        - **include_docs** (bool): Whether to include documentation files
        (default: false)


        ## Response

        No content returned. Processing results are logged.


        ## Error Codes

        - **409 Conflict**: Error during indexation process
      operationId: code_pipeline_index_api_v1_code_pipeline_index_post
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CodePipelineIndexPayloadDTO'
        required: true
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
components:
  schemas:
    CodePipelineIndexPayloadDTO:
      properties:
        repoPath:
          type: string
          title: Repopath
        includeDocs:
          type: boolean
          title: Includedocs
          default: false
      type: object
      required:
        - repoPath
      title: CodePipelineIndexPayloadDTO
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