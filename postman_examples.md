# Postman API Examples

Base URL:

```text
http://127.0.0.1:8000
```

## Create User

POST `/users`

```json
{
  "full_name": "Kreena Rajdeep",
  "email": "kreena@example.com",
  "role": "developer"
}
```

## Create Task

POST `/tasks`

```json
{
  "title": "Complete backend refactoring",
  "description": "Refactor task APIs and improve validation.",
  "priority": "HIGH",
  "status": "TODO",
  "deadline": "2026-05-30T18:00:00",
  "assigned_user_id": 1
}
```

## Get Tasks

GET `/tasks`

Optional filters:

```text
/tasks?status=TODO
/tasks?priority=HIGH
/tasks?assigned_user_id=1
```

## Update Task

PUT `/tasks/1`

```json
{
  "status": "IN_PROGRESS",
  "priority": "URGENT"
}
```

## Summary Report

GET `/tasks/reports/summary`
