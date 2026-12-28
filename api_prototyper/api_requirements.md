# API Requirements – Expense Tracker API

## Domain
Personal and family finance: a REST API that lets users log daily expenses, organize them by category, set a monthly budget, and see how much they spent. It is the backend for the Expense Tracker mobile app (Dashboard, Add Expense and History screens).

## Target Users
- **Individual users**: log, edit and delete their own expenses, and compare their spending with a monthly budget
- **Family members**: share selected expenses with a family group to follow household spending together
- **Client developers**: build the mobile and web apps on top of the API and need predictable endpoints, errors and documentation

## Core Operations
| # | Operation | Method and path |
| --- | --- | --- |
| 1 | Register a user | `POST /api/v1/auth/register` |
| 2 | Log in and get an access token | `POST /api/v1/auth/login` |
| 3 | Create an expense | `POST /api/v1/expenses` |
| 4 | Get an expense by ID | `GET /api/v1/expenses/{id}` |
| 5 | List and search expenses (filters: category, date range, text; pagination) | `GET /api/v1/expenses` |
| 6 | Update an expense | `PUT /api/v1/expenses/{id}` |
| 7 | Delete an expense | `DELETE /api/v1/expenses/{id}` |
| 8 | List categories | `GET /api/v1/categories` |
| 9 | Create a custom category | `POST /api/v1/categories` |
| 10 | Set the monthly budget | `PUT /api/v1/budgets/{month}` |
| 11 | Get the monthly summary (total spent, budget, remaining, totals by category) | `GET /api/v1/summary/{month}` |
| 12 | Share or unshare an expense with the family group | `PATCH /api/v1/expenses/{id}/share` |

## Data Rules
- **Expense amount**: required, a number greater than 0 and at most 1,000,000, with at most 2 decimal places
- **Currency**: 3-letter ISO 4217 code (e.g. `USD`); defaults to `USD`
- **Expense date**: required, ISO 8601 date (`YYYY-MM-DD`), cannot be in the future
- **Category**: required; must be the ID of an existing default or user-created category
- **Description**: optional, 1 to 200 characters, leading and trailing spaces removed
- **Payment method**: one of `card` or `cash`
- **Category name**: 1 to 30 characters, unique per user (case-insensitive)
- **Budget**: a number greater than 0; `month` must use the `YYYY-MM` format
- **Email**: valid format and unique across all users; stored in lowercase
- **Password**: at least 8 characters with at least one letter and one number; stored only as a hash (bcrypt), never returned by the API
- **IDs**: UUID v4; an invalid ID format returns `400 Bad Request`
- **Pagination**: `limit` from 1 to 100 (default 20), `offset` of 0 or more
- **Ownership**: users can only read or change their own expenses, categories and budgets; another user's expense returns `404 Not Found`
- **Errors**: every error uses the same JSON format: `{"error": {"code": "VALIDATION_ERROR", "message": "...", "details": [...]}}`

## Non-Functional
- **Latency**: 95% of read requests answer in under 200 ms, and 95% of write requests in under 300 ms
- **Authentication**: JWT bearer token required on every endpoint except register and login; tokens expire after 1 hour
- **Rate limits**: 100 requests per minute per user and 10 login attempts per minute per IP address; above the limit the API returns `429 Too Many Requests` with a `Retry-After` header
- **Security**: HTTPS only; passwords hashed; no tokens, passwords or full card data in logs
- **Format**: JSON request and response bodies (`Content-Type: application/json`), dates in ISO 8601, amounts as numbers with 2 decimals
- **Versioning**: all routes start with `/api/v1`; breaking changes require a new version
- **Documentation**: OpenAPI 3 specification, with interactive Swagger UI at `/docs`
- **Availability**: 99.9% monthly uptime
- **Status codes**: `200` OK, `201` Created, `204` No Content (delete), `400` validation error, `401` missing or invalid token, `404` not found, `409` duplicate (email or category name), `429` rate limit
