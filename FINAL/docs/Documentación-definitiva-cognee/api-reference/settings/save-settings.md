> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Save Settings

> Save or update system settings.

This endpoint allows updating the system configuration settings. You can
update either the LLM configuration, vector database configuration, or both.
Only provided settings will be updated; others remain unchanged.

## Request Parameters
- **llm** (Optional[LLMConfigInputDTO]): LLM configuration (provider, model, API key)
- **vector_db** (Optional[VectorDBConfigInputDTO]): Vector database configuration (provider, URL, API key)

## Response
No content returned on successful save.

## Error Codes
- **400 Bad Request**: Invalid settings provided
- **500 Internal Server Error**: Error saving settings



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/settings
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
  /api/v1/settings:
    post:
      tags:
        - settings
      summary: Save Settings
      description: >-
        Save or update system settings.


        This endpoint allows updating the system configuration settings. You can

        update either the LLM configuration, vector database configuration, or
        both.

        Only provided settings will be updated; others remain unchanged.


        ## Request Parameters

        - **llm** (Optional[LLMConfigInputDTO]): LLM configuration (provider,
        model, API key)

        - **vector_db** (Optional[VectorDBConfigInputDTO]): Vector database
        configuration (provider, URL, API key)


        ## Response

        No content returned on successful save.


        ## Error Codes

        - **400 Bad Request**: Invalid settings provided

        - **500 Internal Server Error**: Error saving settings
      operationId: save_settings_api_v1_settings_post
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SettingsPayloadDTO'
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
      security:
        - OAuth2PasswordBearer: []
        - APIKeyCookie: []
components:
  schemas:
    SettingsPayloadDTO:
      properties:
        llm:
          anyOf:
            - $ref: '#/components/schemas/LLMConfigInputDTO'
            - type: 'null'
        vectorDb:
          anyOf:
            - $ref: '#/components/schemas/VectorDBConfigInputDTO'
            - type: 'null'
      type: object
      title: SettingsPayloadDTO
    HTTPValidationError:
      properties:
        detail:
          items:
            $ref: '#/components/schemas/ValidationError'
          type: array
          title: Detail
      type: object
      title: HTTPValidationError
    LLMConfigInputDTO:
      properties:
        provider:
          anyOf:
            - type: string
              const: openai
            - type: string
              const: ollama
            - type: string
              const: anthropic
            - type: string
              const: gemini
          title: Provider
        model:
          type: string
          title: Model
        apiKey:
          type: string
          title: Apikey
      type: object
      required:
        - provider
        - model
        - apiKey
      title: LLMConfigInputDTO
    VectorDBConfigInputDTO:
      properties:
        provider:
          anyOf:
            - type: string
              const: lancedb
            - type: string
              const: chromadb
            - type: string
              const: pgvector
          title: Provider
        url:
          type: string
          title: Url
        apiKey:
          type: string
          title: Apikey
      type: object
      required:
        - provider
        - url
        - apiKey
      title: VectorDBConfigInputDTO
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