# CloudDesk API Reference (Summary)

## Authentication

All API requests require a personal access token, generated under **Profile Settings → API Tokens**. Include it as a Bearer token:

```
Authorization: Bearer <your-token>
```

Tokens do not expire automatically but can be revoked anytime from the same settings page.

## Base URL

```
https://api.clouddesk.example.com/v1
```

## Rate Limits

- Free plan: 60 requests/hour per token
- Pro and Business plans: 1,000 requests/hour per token

Exceeding the limit returns HTTP 429 with a `Retry-After` header (in seconds).

## Key Endpoints

- `GET /projects` — list all projects (boards) you have access to
- `GET /projects/{id}/cards` — list all cards on a board
- `POST /projects/{id}/cards` — create a new card (requires `title`; optional `description`, `due_date`, `assignee_id`, `priority`)
- `PATCH /cards/{id}` — update a card's fields
- `DELETE /cards/{id}` — delete a card (moves to Trash, recoverable for 30 days)
- `GET /members` — list workspace members and their roles

## Webhooks

Business plan workspaces can register webhooks under **Workspace Settings → Webhooks** to receive real-time events (`card.created`, `card.moved`, `card.completed`, `member.added`). Webhook payloads are signed with an HMAC-SHA256 signature in the `X-CloudDesk-Signature` header for verification.

## SDKs

Official SDKs are available for JavaScript/TypeScript and Python (`pip install clouddesk-sdk`). Community-maintained SDKs exist for Ruby and Go but are not officially supported.

## Sandbox Environment

A sandbox workspace with fake data is available for testing integrations without touching production data. Contact developer-support@clouddesk.example.com to request sandbox access — it's free and available on all plans.
