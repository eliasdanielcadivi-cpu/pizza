> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Create New Dataset

> Create a new dataset or return existing dataset with the same name.

This endpoint creates a new dataset with the specified name. If a dataset
with the same name already exists for the user, it returns the existing
dataset instead of creating a duplicate. The user is automatically granted
all permissions (read, write, share, delete) on the created dataset.

## Request Parameters
- **dataset_data** (DatasetCreationPayload): Dataset creation parameters containing:
  - **name**: The name for the new dataset

## Response
Returns the created or existing dataset object containing:
- **id**: Unique dataset identifier
- **name**: Dataset name
- **created_at**: When the dataset was created
- **updated_at**: When the dataset was last updated
- **owner_id**: ID of the dataset owner

## Error Codes
- **418 I'm a teapot**: Error creating dataset



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/datasets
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
  /api/v1/datasets:
    post:
      tags:
        - datasets
      summary: Create New Dataset
      description: >-
        Create a new dataset or return existing dataset with the same name.


        This endpoint creates a new dataset with the specified name. If a
        dataset

        with the same name already exists for the user, it returns the existing

        dataset instead of creating a duplicate. The user is automatically
        granted

        all permissions (read, write, share, delete) on the created dataset.


        ## Request Parameters

        - **dataset_data** (DatasetCreationPayload): Dataset creation parameters
        containing:
          - **name**: The name for the new dataset

        ## Response

        Returns the created or existing dataset object containing:

        - **id**: Unique dataset identifier

        - **name**: Dataset name

        - **created_at**: When the dataset was created

        - **updated_at**: When the dataset was last updated

        - **owner_id**: ID of the dataset owner


        ## Error Codes

        - **418 I'm a teapot**: Error creating dataset
      operationId: create_new_dataset_api_v1_datasets_post
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DatasetCreationPayload'
        required: true
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DatasetDTO'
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
    DatasetCreationPayload:
      properties:
        name:
          type: string
          title: Name
      type: object
      required:
        - name
      title: DatasetCreationPayload
    DatasetDTO:
      properties:
        id:
          type: string
          format: uuid
          title: Id
        name:
          type: string
          title: Name
        createdAt:
          type: string
          format: date-time
          title: Createdat
        updatedAt:
          anyOf:
            - type: string
              format: date-time
            - type: 'null'
          title: Updatedat
        ownerId:
          type: string
          format: uuid
          title: Ownerid
      type: object
      required:
        - id
        - name
        - createdAt
        - ownerId
      title: DatasetDTO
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