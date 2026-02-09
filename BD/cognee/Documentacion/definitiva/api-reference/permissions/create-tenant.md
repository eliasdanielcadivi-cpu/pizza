> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Create Tenant

> Create a new tenant.

This endpoint creates a new tenant with the specified name. Tenants are used
to organize users and resources in multi-tenant environments, providing
isolation and access control between different groups or organizations.

## Request Parameters
- **tenant_name** (str): The name of the tenant to create

## Response
Returns a success message indicating the tenant was created.

## Error Codes
- **400 Bad Request**: Invalid tenant name or tenant already exists
- **500 Internal Server Error**: Error creating the tenant



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/permissions/tenants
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
  /api/v1/permissions/tenants:
    post:
      tags:
        - permissions
      summary: Create Tenant
      description: >-
        Create a new tenant.


        This endpoint creates a new tenant with the specified name. Tenants are
        used

        to organize users and resources in multi-tenant environments, providing

        isolation and access control between different groups or organizations.


        ## Request Parameters

        - **tenant_name** (str): The name of the tenant to create


        ## Response

        Returns a success message indicating the tenant was created.


        ## Error Codes

        - **400 Bad Request**: Invalid tenant name or tenant already exists

        - **500 Internal Server Error**: Error creating the tenant
      operationId: create_tenant_api_v1_permissions_tenants_post
      parameters:
        - name: tenant_name
          in: query
          required: true
          schema:
            type: string
            title: Tenant Name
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