> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Delete Dataset

> Delete a dataset by its ID.

This endpoint permanently deletes a dataset and all its associated data.
The user must have delete permissions on the dataset to perform this operation.

## Path Parameters
- **dataset_id** (UUID): The unique identifier of the dataset to delete

## Response
No content returned on successful deletion.

## Error Codes
- **404 Not Found**: Dataset doesn't exist or user doesn't have access
- **500 Internal Server Error**: Error during deletion



## OpenAPI

````yaml cognee_openapi_spec.json delete /api/v1/datasets/{dataset_id}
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
  /api/v1/datasets/{dataset_id}:
    delete:
      tags:
        - datasets
      summary: Delete Dataset
      description: >-
        Delete a dataset by its ID.


        This endpoint permanently deletes a dataset and all its associated data.

        The user must have delete permissions on the dataset to perform this
        operation.


        ## Path Parameters

        - **dataset_id** (UUID): The unique identifier of the dataset to delete


        ## Response

        No content returned on successful deletion.


        ## Error Codes

        - **404 Not Found**: Dataset doesn't exist or user doesn't have access

        - **500 Internal Server Error**: Error during deletion
      operationId: delete_dataset_api_v1_datasets__dataset_id__delete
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
              schema: {}
        '404':
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDTO'
          description: Not Found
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
    ErrorResponseDTO:
      properties:
        message:
          type: string
          title: Message
      type: object
      required:
        - message
      title: ErrorResponseDTO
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