> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Get Search History

> Get search history for the authenticated user.

This endpoint retrieves the search history for the authenticated user,
returning a list of previously executed searches with their timestamps.

## Response
Returns a list of search history items containing:
- **id**: Unique identifier for the search
- **text**: The search query text
- **user**: User who performed the search
- **created_at**: When the search was performed

## Error Codes
- **500 Internal Server Error**: Error retrieving search history



## OpenAPI

````yaml cognee_openapi_spec.json get /api/v1/search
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
  /api/v1/search:
    get:
      tags:
        - search
      summary: Get Search History
      description: |-
        Get search history for the authenticated user.

        This endpoint retrieves the search history for the authenticated user,
        returning a list of previously executed searches with their timestamps.

        ## Response
        Returns a list of search history items containing:
        - **id**: Unique identifier for the search
        - **text**: The search query text
        - **user**: User who performed the search
        - **created_at**: When the search was performed

        ## Error Codes
        - **500 Internal Server Error**: Error retrieving search history
      operationId: get_search_history_api_v1_search_get
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema:
                items:
                  $ref: '#/components/schemas/SearchHistoryItem'
                type: array
                title: Response Get Search History Api V1 Search Get
      security:
        - OAuth2PasswordBearer: []
        - APIKeyCookie: []
components:
  schemas:
    SearchHistoryItem:
      properties:
        id:
          type: string
          format: uuid
          title: Id
        text:
          type: string
          title: Text
        user:
          type: string
          title: User
        createdAt:
          type: string
          format: date-time
          title: Createdat
      type: object
      required:
        - id
        - text
        - user
        - createdAt
      title: SearchHistoryItem
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
    CookieAuth:
      type: apiKey
      in: cookie
      name: auth_token

````