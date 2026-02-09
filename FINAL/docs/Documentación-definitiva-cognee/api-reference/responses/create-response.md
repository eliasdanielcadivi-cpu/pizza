> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Create Response

> OpenAI-compatible responses endpoint with function calling support.

This endpoint provides OpenAI-compatible API responses with integrated
function calling capabilities for Cognee operations.

## Request Parameters
- **input** (str): The input text to process
- **model** (str): The model to use for processing
- **tools** (Optional[List[Dict]]): Available tools for function calling
- **tool_choice** (Any): Tool selection strategy (default: "auto")
- **temperature** (float): Response randomness (default: 1.0)

## Response
Returns an OpenAI-compatible response body with function call results.

## Error Codes
- **400 Bad Request**: Invalid request parameters
- **500 Internal Server Error**: Error processing request

## Notes
- Compatible with OpenAI API format
- Supports function calling with Cognee tools
- Uses default tools if none provided



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/responses/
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
  /api/v1/responses/:
    post:
      tags:
        - responses
      summary: Create Response
      description: |-
        OpenAI-compatible responses endpoint with function calling support.

        This endpoint provides OpenAI-compatible API responses with integrated
        function calling capabilities for Cognee operations.

        ## Request Parameters
        - **input** (str): The input text to process
        - **model** (str): The model to use for processing
        - **tools** (Optional[List[Dict]]): Available tools for function calling
        - **tool_choice** (Any): Tool selection strategy (default: "auto")
        - **temperature** (float): Response randomness (default: 1.0)

        ## Response
        Returns an OpenAI-compatible response body with function call results.

        ## Error Codes
        - **400 Bad Request**: Invalid request parameters
        - **500 Internal Server Error**: Error processing request

        ## Notes
        - Compatible with OpenAI API format
        - Supports function calling with Cognee tools
        - Uses default tools if none provided
      operationId: create_response_api_v1_responses__post
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ResponseRequest'
        required: true
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResponseBody'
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
    ResponseRequest:
      properties:
        model:
          $ref: '#/components/schemas/CogneeModel'
          default: cognee-v1
        input:
          type: string
          title: Input
        tools:
          anyOf:
            - items:
                $ref: '#/components/schemas/ToolFunction'
              type: array
            - type: 'null'
          title: Tools
        toolChoice:
          anyOf:
            - type: string
            - additionalProperties: true
              type: object
            - type: 'null'
          title: Toolchoice
          default: auto
        user:
          anyOf:
            - type: string
            - type: 'null'
          title: User
        temperature:
          anyOf:
            - type: number
            - type: 'null'
          title: Temperature
          default: 1
        maxTokens:
          anyOf:
            - type: integer
            - type: 'null'
          title: Maxtokens
      type: object
      required:
        - input
      title: ResponseRequest
      description: >-
        Request body for the new responses endpoint (OpenAI Responses API
        format)
    ResponseBody:
      properties:
        id:
          type: string
          title: Id
        created:
          type: integer
          title: Created
        model:
          type: string
          title: Model
        object:
          type: string
          title: Object
          default: response
        status:
          type: string
          title: Status
          default: completed
        toolCalls:
          items:
            $ref: '#/components/schemas/ResponseToolCall'
          type: array
          title: Toolcalls
        usage:
          anyOf:
            - $ref: '#/components/schemas/ChatUsage'
            - type: 'null'
        metadata:
          additionalProperties: true
          type: object
          title: Metadata
      type: object
      required:
        - model
        - toolCalls
      title: ResponseBody
      description: Response body for the new responses endpoint
    HTTPValidationError:
      properties:
        detail:
          items:
            $ref: '#/components/schemas/ValidationError'
          type: array
          title: Detail
      type: object
      title: HTTPValidationError
    CogneeModel:
      type: string
      enum:
        - cognee-v1
      title: CogneeModel
      description: Enum for supported model types
    ToolFunction:
      properties:
        type:
          type: string
          title: Type
          default: function
        function:
          $ref: '#/components/schemas/Function'
      type: object
      required:
        - function
      title: ToolFunction
      description: Tool function wrapper (for OpenAI compatibility)
    ResponseToolCall:
      properties:
        id:
          type: string
          title: Id
        type:
          type: string
          title: Type
          default: function
        function:
          $ref: '#/components/schemas/FunctionCall'
        output:
          anyOf:
            - $ref: '#/components/schemas/ToolCallOutput'
            - type: 'null'
      type: object
      required:
        - function
      title: ResponseToolCall
      description: Tool call in a response
    ChatUsage:
      properties:
        prompt_tokens:
          type: integer
          title: Prompt Tokens
          default: 0
        completion_tokens:
          type: integer
          title: Completion Tokens
          default: 0
        total_tokens:
          type: integer
          title: Total Tokens
          default: 0
      type: object
      title: ChatUsage
      description: Token usage information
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
    Function:
      properties:
        name:
          type: string
          title: Name
        description:
          type: string
          title: Description
        parameters:
          $ref: '#/components/schemas/FunctionParameters'
      type: object
      required:
        - name
        - description
        - parameters
      title: Function
      description: Function definition compatible with OpenAI's format
    FunctionCall:
      properties:
        name:
          type: string
          title: Name
        arguments:
          type: string
          title: Arguments
      type: object
      required:
        - name
        - arguments
      title: FunctionCall
      description: Function call made by the assistant
    ToolCallOutput:
      properties:
        status:
          type: string
          title: Status
          default: success
        data:
          anyOf:
            - additionalProperties: true
              type: object
            - type: 'null'
          title: Data
      type: object
      title: ToolCallOutput
      description: Output of a tool call in the responses API
    FunctionParameters:
      properties:
        type:
          type: string
          title: Type
          default: object
        properties:
          additionalProperties:
            additionalProperties: true
            type: object
          type: object
          title: Properties
        required:
          anyOf:
            - items:
                type: string
              type: array
            - type: 'null'
          title: Required
      type: object
      required:
        - properties
      title: FunctionParameters
      description: JSON Schema for function parameters
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
    CookieAuth:
      type: apiKey
      in: cookie
      name: auth_token

````