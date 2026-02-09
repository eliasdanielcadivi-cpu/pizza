> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Add User To Tenant

> Add a user to a tenant.

This endpoint assigns a user to a specific tenant, allowing them to access
resources and data associated with that tenant. The authenticated user must
be the owner of the tenant or have appropriate administrative permissions.

## Path Parameters
- **user_id** (UUID): The UUID of the user to add to the tenant

## Request Parameters
- **tenant_id** (UUID): The UUID of the tenant to assign the user to

## Response
Returns a success message indicating the user was added to the tenant.

## Error Codes
- **400 Bad Request**: Invalid user or tenant ID
- **403 Forbidden**: User doesn't have permission to assign tenants
- **404 Not Found**: User or tenant doesn't exist
- **500 Internal Server Error**: Error adding user to tenant



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/permissions/users/{user_id}/tenants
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
  /api/v1/permissions/users/{user_id}/tenants:
    post:
      tags:
        - permissions
      summary: Add User To Tenant
      description: >-
        Add a user to a tenant.


        This endpoint assigns a user to a specific tenant, allowing them to
        access

        resources and data associated with that tenant. The authenticated user
        must

        be the owner of the tenant or have appropriate administrative
        permissions.


        ## Path Parameters

        - **user_id** (UUID): The UUID of the user to add to the tenant


        ## Request Parameters

        - **tenant_id** (UUID): The UUID of the tenant to assign the user to


        ## Response

        Returns a success message indicating the user was added to the tenant.


        ## Error Codes

        - **400 Bad Request**: Invalid user or tenant ID

        - **403 Forbidden**: User doesn't have permission to assign tenants

        - **404 Not Found**: User or tenant doesn't exist

        - **500 Internal Server Error**: Error adding user to tenant
      operationId: add_user_to_tenant_api_v1_permissions_users__user_id__tenants_post
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
            format: uuid
            title: User Id
        - name: tenant_id
          in: query
          required: true
          schema:
            type: string
            format: uuid
            title: Tenant Id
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