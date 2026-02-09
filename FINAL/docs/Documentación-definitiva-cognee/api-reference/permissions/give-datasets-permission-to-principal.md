> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Give Datasets Permission To Principal

> Grant permission on datasets to a principal (user or role).

This endpoint allows granting specific permissions on one or more datasets
to a principal (which can be a user or role). The authenticated user must
have appropriate permissions to grant access to the specified datasets.

## Path Parameters
- **principal_id** (UUID): The UUID of the principal (user or role) to grant permission to

## Request Parameters
- **permission_name** (str): The name of the permission to grant (e.g., "read", "write", "delete")
- **dataset_ids** (List[UUID]): List of dataset UUIDs to grant permission on

## Response
Returns a success message indicating permission was assigned.

## Error Codes
- **400 Bad Request**: Invalid request parameters
- **403 Forbidden**: User doesn't have permission to grant access
- **500 Internal Server Error**: Error granting permission



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/permissions/datasets/{principal_id}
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
  /api/v1/permissions/datasets/{principal_id}:
    post:
      tags:
        - permissions
      summary: Give Datasets Permission To Principal
      description: >-
        Grant permission on datasets to a principal (user or role).


        This endpoint allows granting specific permissions on one or more
        datasets

        to a principal (which can be a user or role). The authenticated user
        must

        have appropriate permissions to grant access to the specified datasets.


        ## Path Parameters

        - **principal_id** (UUID): The UUID of the principal (user or role) to
        grant permission to


        ## Request Parameters

        - **permission_name** (str): The name of the permission to grant (e.g.,
        "read", "write", "delete")

        - **dataset_ids** (List[UUID]): List of dataset UUIDs to grant
        permission on


        ## Response

        Returns a success message indicating permission was assigned.


        ## Error Codes

        - **400 Bad Request**: Invalid request parameters

        - **403 Forbidden**: User doesn't have permission to grant access

        - **500 Internal Server Error**: Error granting permission
      operationId: >-
        give_datasets_permission_to_principal_api_v1_permissions_datasets__principal_id__post
      parameters:
        - name: principal_id
          in: path
          required: true
          schema:
            type: string
            format: uuid
            title: Principal Id
        - name: permission_name
          in: query
          required: true
          schema:
            type: string
            title: Permission Name
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: array
              items:
                type: string
                format: uuid
              title: Dataset Ids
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