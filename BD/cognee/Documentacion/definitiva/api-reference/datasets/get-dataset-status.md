> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Get Dataset Status

> Get the processing status of datasets.

This endpoint retrieves the current processing status of one or more datasets,
indicating whether they are being processed, have completed processing, or
encountered errors during pipeline execution.

## Query Parameters
- **dataset** (List[UUID]): List of dataset UUIDs to check status for

## Response
Returns a dictionary mapping dataset IDs to their processing status:
- **pending**: Dataset is queued for processing
- **running**: Dataset is currently being processed
- **completed**: Dataset processing completed successfully
- **failed**: Dataset processing encountered an error

## Error Codes
- **500 Internal Server Error**: Error retrieving status information



## OpenAPI

````yaml cognee_openapi_spec.json get /api/v1/datasets/status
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
  /api/v1/datasets/status:
    get:
      tags:
        - datasets
      summary: Get Dataset Status
      description: >-
        Get the processing status of datasets.


        This endpoint retrieves the current processing status of one or more
        datasets,

        indicating whether they are being processed, have completed processing,
        or

        encountered errors during pipeline execution.


        ## Query Parameters

        - **dataset** (List[UUID]): List of dataset UUIDs to check status for


        ## Response

        Returns a dictionary mapping dataset IDs to their processing status:

        - **pending**: Dataset is queued for processing

        - **running**: Dataset is currently being processed

        - **completed**: Dataset processing completed successfully

        - **failed**: Dataset processing encountered an error


        ## Error Codes

        - **500 Internal Server Error**: Error retrieving status information
      operationId: get_dataset_status_api_v1_datasets_status_get
      parameters:
        - name: dataset
          in: query
          required: false
          schema:
            type: array
            items:
              type: string
              format: uuid
            default: []
            title: Dataset
      responses:
        '200':
          description: Successful Response
          content:
            application/json:
              schema:
                type: object
                additionalProperties:
                  $ref: '#/components/schemas/PipelineRunStatus'
                title: Response Get Dataset Status Api V1 Datasets Status Get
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
    PipelineRunStatus:
      type: string
      enum:
        - DATASET_PROCESSING_INITIATED
        - DATASET_PROCESSING_STARTED
        - DATASET_PROCESSING_COMPLETED
        - DATASET_PROCESSING_ERRORED
      title: PipelineRunStatus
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