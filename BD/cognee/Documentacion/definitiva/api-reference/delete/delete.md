> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Delete

> Delete data by its ID from the specified dataset.

Args:
    data_id: The UUID of the data to delete
    dataset_id: The UUID of the dataset containing the data
    mode: "soft" (default) or "hard" - hard mode also deletes degree-one entity nodes
    user: Authenticated user

Returns:
    JSON response indicating success or failure



## OpenAPI

````yaml cognee_openapi_spec.json delete /api/v1/delete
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
  /api/v1/delete:
    delete:
      tags:
        - delete
      summary: Delete
      description: |-
        Delete data by its ID from the specified dataset.

        Args:
            data_id: The UUID of the data to delete
            dataset_id: The UUID of the dataset containing the data
            mode: "soft" (default) or "hard" - hard mode also deletes degree-one entity nodes
            user: Authenticated user

        Returns:
            JSON response indicating success or failure
      operationId: delete_api_v1_delete_delete
      parameters:
        - name: data_id
          in: query
          required: true
          schema:
            type: string
            format: uuid
            title: Data Id
        - name: dataset_id
          in: query
          required: true
          schema:
            type: string
            format: uuid
            title: Dataset Id
        - name: mode
          in: query
          required: false
          schema:
            type: string
            default: soft
            title: Mode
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