> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Auth:Cookie.Logout



## OpenAPI

````yaml cognee_openapi_spec.json post /api/v1/auth/logout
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
  /api/v1/auth/logout:
    post:
      tags:
        - auth
      summary: Auth:Cookie.Logout
      operationId: auth_cookie_logout_api_v1_auth_logout_post
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema: {}
        '204':
          description: No Content
        '401':
          description: Missing token or inactive user.
      security:
        - OAuth2PasswordBearer: []
        - APIKeyCookie: []
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
    CookieAuth:
      type: apiKey
      in: cookie
      name: auth_token

````