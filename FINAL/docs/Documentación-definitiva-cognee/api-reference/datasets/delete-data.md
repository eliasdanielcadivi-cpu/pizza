> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Delete Data

> Delete a specific data item from a dataset.

This endpoint removes a specific data item from a dataset while keeping
the dataset itself intact. The user must have delete permissions on the
dataset to perform this operation.

## Path Parameters
- **dataset_id** (UUID): The unique identifier of the dataset containing the data
- **data_id** (UUID): The unique identifier of the data item to delete

## Response
No content returned on successful deletion.

## Error Codes
- **404 Not Found**: Dataset or data item doesn't exist, or user doesn't have access
- **500 Internal Server Error**: Error during deletion



## OpenAPI

````yaml cognee_openapi_spec.json delete /api/v1/datasets/{dataset_id}/data/{data_id}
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
  /api/v1/datasets/{dataset_id}/data/{data_id}:
    delete:
      tags:
        - datasets
      summary: Delete Data
      description: >-
        Delete a specific data item from a dataset.


        This endpoint removes a specific data item from a dataset while keeping

        the dataset itself intact. The user must have delete permissions on the

        dataset to perform this operation.


        ## Path Parameters

        - **dataset_id** (UUID): The unique identifier of the dataset containing
        the data

        - **data_id** (UUID): The unique identifier of the data item to delete


        ## Response

        No content returned on successful deletion.


        ## Error Codes

        - **404 Not Found**: Dataset or data item doesn't exist, or user doesn't
        have access

        - **500 Internal Server Error**: Error during deletion
      operationId: delete_data_api_v1_datasets__dataset_id__data__data_id__delete
      parameters:
        - name: dataset_id
          in: path
          required: true
          schema:
            type: string
            format: uuid
            title: Dataset Id
        - name: data_id
          in: path
          required: true
          schema:
            type: string
            format: uuid
            title: Data Id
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