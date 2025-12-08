# API Documentation
## Task creation endpoint
POST /api/createtask

This creates a new task and sends it to the postgres database

## Request JSON text
```json
  {
    "title": "Example",
    "description": "Example of JSON",
    "status": "Pending",
    "due_datetime": "2025-01-01T10:00"
  }
```

## Field requirements
`title` - Required, Cannot be empty


`description` - This is optional


`status` - Required, must be "Pending", "In Progress" or "Completed"


`due_datetime` - Required, cannot be empty

## Successful task creation 201
This is what a successfull response will show

```json
  {
    "message": "Task created successfully",
    "task": {
      "title": "Example",
      "description": "Example of JSON",
      "status": "Pending",
      "due_datetime": "2025-01-01T10:00"
    }
  }
```

## Bad request error 400
### Missing required fields

```json
  {"error": "title is required"}
  {"error": "status is required"}
  {"error": "due date/time is required"}
```

### Invalid status

```json
  {"error": "Status must be Pending, In Progress or Completed"}
```

## Error in server 500

``` json
  {"error": "<database or server error>"}
```
