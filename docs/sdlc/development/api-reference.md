# API Reference

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start endpoints -->
| Method | Path | Handler | Source | Summary |
|---|---|---|---|---|
| POST | /auth/login | login | `backend/app/auth.py:130` | — |
| GET | /auth/me | me | `backend/app/auth.py:138` | — |
| GET | /health | health | `backend/app/main.py:87` | Liveness probe, and the only route here that is not a stub. |
<!-- sdlc:auto:end endpoints -->

<!-- sdlc:auto:start drift -->
**Designed but missing:**

- GET /dashboard
- GET /items
- GET /items/{id}
- GET /items/{id}/consumption-suggestion
- GET /list-values
- GET /shopping-list
- GET /transactions
- PATCH /items/{id}
- PATCH /settings
- PATCH /shopping-list/{id}
- POST /auth/logout
- POST /auth/register
- POST /items
- POST /items/{id}/archive
- POST /items/{id}/transactions
- POST /list-values
- POST /shopping-list
- POST /shopping-list/{id}/purchase
<!-- sdlc:auto:end drift -->

<!-- sdlc:auto:start source -->
Generated from commit `5d674b0`
<!-- sdlc:auto:end source -->
