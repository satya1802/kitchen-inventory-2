# Architecture

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start narrative -->
## Overview

### ARCH-001 · approved · source: architecture:summary

Kitchen Inventory Management is a lightweight, responsive full-stack app for households to track ingredients, stock levels, batch expiry and shopping needs, approved as version 1 of the architecture.

Built on the product owner's approved stack exactly: React 19 + TypeScript SPA frontend, FastAPI 0.115 REST backend, PostgreSQL 16 database, deployed to AWS (static hosting for the SPA, a container for the API, managed RDS for the database). Authentication is email/password with server-side opaque-token sessions carried as Authorization: Bearer headers because the SPA and API live on separate origins. Core domain logic -- stock transactions that run inside PostgreSQL transactions, negative-stock prevention, batch-level FEFO expiry suggestions, idempotent shopping-list purchases, and strict per-user data isolation -- is enforced in the backend against relational tables for users, items, batches, stock transactions and shopping-list entries.

### ARCH-002 · approved · source: architecture:components.web

The Web Frontend is a responsive React 19 + TypeScript single-page app covering all five user-facing screens.

Serves Dashboard, Inventory, Stock Activity, Shopping List and Settings. Renders compact tables on desktop and lists on mobile, with a light/dark teal theme and explicit empty/loading/error/success states. Stores the session token and sends it as Authorization: Bearer on every API call.

### ARCH-003 · approved · source: architecture:components.api

The REST API Backend is a FastAPI 0.115 service exposing all auth, inventory, batch, stock, shopping-list and dashboard endpoints.

Validates input, hashes passwords, issues and revokes opaque session tokens, enforces per-user data isolation, runs stock changes inside DB transactions with negative-stock prevention, computes expiry status and FEFO batch suggestions, and makes shopping-list purchases idempotent.

### ARCH-004 · approved · source: architecture:components.db

PostgreSQL 16 is the durable relational store for all application data.

Stores users, sessions, items, custom list values, batches, stock transactions and shopping-list entries. Provides transactional guarantees that keep stock balances correct and shopping-list purchases applied exactly once.

### ARCH-005 · approved · source: architecture:critical_paths.record_stock_transaction

Recording a stock transaction (purchase, consumption, waste or adjustment) enforces negative-stock prevention and batch-aware FEFO logic atomically.

The API validates the quantity, opens a DB transaction, re-reads current on-hand within the transaction, rejects changes that would go negative, writes the transaction row and updates item/batch balances atomically. Purchases with an expiry date create or increase a batch; consumption draws from the earliest-expiring valid batch.

### ARCH-006 · approved · source: architecture:critical_paths.shopping_list_purchase

Marking a shopping-list item purchased is idempotent so a duplicate submit cannot double-apply stock.

Within one DB transaction the API locks the entry, checks it has not already been fulfilled, records a single stock purchase transaction, increases on-hand once, and marks the entry purchased. A duplicate submit finds the entry already fulfilled and does nothing further.

### ARCH-007 · approved · source: architecture:critical_paths.authenticated_request

Every protected request is authenticated via an opaque bearer token and scoped to the owning user, enforcing per-user data isolation.

The API resolves the token to an active, unexpired session, loads the owning user, and scopes every query to that user_id. A request for a record owned by another user returns not-found/forbidden with no data. Sign-out and deactivation revoke the token server-side.

### ARCH-008 · approved · source: architecture:entities

The relational data model covers users, sessions, list values, items, batches, stock transactions and shopping-list entries.

users: id, email, password_hash, locale, theme_preference, created_at. sessions: id, user_id, token_hash, expires_at, revoked_at, created_at. list_values: id, user_id, kind, value, is_custom. items: id, user_id, name, category, unit, storage_location, on_hand_quantity, minimum_stock, purchase_date, expiry_date, cost, is_archived, created_at, updated_at. batches: id, user_id, item_id, quantity, expiry_date, created_at. stock_transactions: id, user_id, item_id, batch_id, type, quantity, resulting_on_hand, occurred_at. shopping_list_entries: id, user_id, item_id, name, quantity, source, status, purchased_at, created_at.

### ARCH-009 · approved · source: architecture:endpoints.auth_settings

Auth and settings endpoints cover registration, login, logout, profile fetch and theme/locale preference updates.

POST /auth/register creates an account (rejects duplicate email/invalid input, returns an opaque session token). POST /auth/login signs in with a generic failure error, returns an opaque token. POST /auth/logout revokes the current session token server-side. GET /auth/me returns the signed-in user's profile and preferences for guarding protected screens. PATCH /settings updates theme (light/dark) and locale, persisted across visits.

### ARCH-010 · approved · source: architecture:endpoints.inventory

Inventory endpoints support listing, creating, fetching, editing and archiving items, plus category/unit/storage list-value management.

GET /items lists active items with search, filters (category, storage_location, stock status) and archived toggle, scoped to the user. POST /items adds an item with required name, category, quantity, unit, minimum stock, storage location and optional purchase date, expiry date, cost; rejects negative quantity/minimum stock. GET /items/{id} fetches one item with batches and expiry status, refusing other users' ids. PATCH /items/{id} edits with validation. POST /items/{id}/archive archives/restores while keeping transaction history. GET /list-values returns predefined and user-added category/unit/storage-location options (storage includes at least Fridge, Freezer, Pantry). POST /list-values saves a custom value for reuse.

### ARCH-011 · approved · source: architecture:endpoints.stock

Stock endpoints record transactions inside DB transactions and expose activity history and FEFO consumption suggestions.

POST /items/{id}/transactions records a purchase, consumption, waste or adjustment inside a DB transaction; rejects zero/negative/non-numeric quantities and changes that would make stock negative; purchases with an expiry date create or increase a batch. GET /transactions lists stock activity most-recent-first with item, type, quantity and date, with an empty state. GET /items/{id}/consumption-suggestion suggests the earliest-expiring valid batch to draw from.

### ARCH-012 · approved · source: architecture:endpoints.shopping_list

Shopping-list endpoints cover auto-suggested and manual entries, quantity edits and idempotent purchase confirmation.

GET /shopping-list returns entries including auto-suggested items below minimum stock and manual additions, with an empty state. POST /shopping-list adds a manual entry with a quantity. PATCH /shopping-list/{id} changes quantity, rejecting zero or negative values. POST /shopping-list/{id}/purchase marks an entry purchased, recording exactly one stock purchase, increasing on-hand once and clearing the entry; idempotent against repeat submits.

### ARCH-013 · approved · source: architecture:endpoints.dashboard

The dashboard endpoint returns aggregate inventory health metrics for the signed-in user.

GET /dashboard returns total active items, count below minimum stock, count expiring within 7 days, count expired and a recent stock-activity summary, with an empty-state flag when the user has no items.

### ARCH-014 · approved · source: architecture:deployment_nodes

The system deploys as a static SPA, a containerized API, and a managed PostgreSQL database, all on AWS.

SPA Static Hosting: Amazon S3 + CloudFront serving a static React 19 (Vite) build. API Service: AWS App Runner running Python 3.12 FastAPI 0.115 on Uvicorn in a container. Database: Amazon RDS for PostgreSQL 16.

### ARCH-015 · approved · source: architecture:technology_decisions.frontend

React 19 was selected for the frontend as named in the approved stack, over Vue or Svelte.

Built as a React 19 + TypeScript SPA (Vite) whose component model makes repeated pieces -- inventory rows, dashboard metric cards, stock-activity history and shopping-list items -- reusable across the five screens, with light/dark teal theming and clear empty/loading/error/success states.

### ARCH-016 · approved · source: architecture:technology_decisions.backend

FastAPI 0.115 was selected for the backend as named in the approved stack, over Django REST Framework or Flask.

Its Pydantic request validation rejects zero/negative/non-numeric quantities at the edge before they reach the data, and it generates REST docs automatically to help wire and test the frontend. Stock changes run inside explicit PostgreSQL transactions in the service layer to prevent negative stock.

### ARCH-017 · approved · source: architecture:technology_decisions.database

PostgreSQL 16 was selected for the database as named in the approved stack, over MySQL or SQLite.

Its strong transactional guarantees enforce correct stock balances, non-negative stock and exactly-once shopping-list purchases, and its relational tables cleanly model users, items, batches, stock transactions and shopping-list entries. SELECT ... FOR UPDATE provides the row locking the stock paths need.

### ARCH-018 · approved · source: architecture:technology_decisions.cloud

AWS was selected as the cloud provider as named in the approved stack, over Azure or GCP.

Runs this app comfortably with a container for the FastAPI backend (App Runner), static hosting for the React SPA (S3 + CloudFront) and managed PostgreSQL (RDS). The footprint and cost stay tiny for single-user home use with headroom to grow.
<!-- sdlc:auto:end narrative -->

<!-- sdlc:auto:start building-blocks -->
## Building Block View

| ID | Name | Technology | Responsibility | Depends on |
|---|---|---|---|---|
| web | Web Frontend (SPA) | React 19 | Responsive React + TypeScript single-page app serving Dashboard, Inventory, Stock Activity, Shopping List and Settings. Renders compact tables on desktop and lists on mobile, light/dark teal theme, empty/loading/error/success states, stores the session token and sends it as Authorization: Bearer on every API call. | api |
| api | REST API Backend | FastAPI 0.115 | FastAPI service exposing REST endpoints for auth, inventory, batches, stock transactions, shopping list and dashboard. Validates input, hashes passwords, issues and revokes opaque session tokens, enforces per-user data isolation, runs stock changes inside DB transactions with negative-stock prevention, computes expiry status and FEFO batch suggestions, and makes shopping-list purchases idempotent. | db |
| db | PostgreSQL Database | PostgreSQL 16 | Durable relational store for users, sessions, items, custom list values, batches, stock transactions and shopping-list entries. Provides transactional guarantees that keep stock balances correct and shopping-list purchases applied exactly once. | — |

```mermaid
graph TD
  c_web["Web Frontend (SPA)"]
  c_api["REST API Backend"]
  c_db["PostgreSQL Database"]
  c_web --> c_api
  c_api --> c_db
```
<!-- sdlc:auto:end building-blocks -->

<!-- sdlc:auto:start runtime -->
## Runtime View

### Record a stock transaction with negative-stock prevention

User records a purchase, consumption, waste or adjustment. The API validates the quantity, opens a DB transaction, re-reads current on-hand within the transaction, rejects changes that would go negative, writes the transaction row and updates item/batch balances atomically. Purchases with an expiry date create or increase a batch; consumption draws from the earliest-expiring valid batch.

- **Components:** web, api, db
- **Modules:** routers/stock.py, services/stock_service.py, services/batch_service.py, repositories/item_repo.py
- **Key functions:** record_transaction(user_id, item_id, type, quantity, expiry_date), apply_balance_change(session, item, delta), assert_not_negative(current_on_hand, delta), allocate_from_earliest_batch(session, item, quantity)

```mermaid
sequenceDiagram
  participant W as Web
  participant A as API
  participant D as PostgreSQL
  W->>A: POST /items/{id}/transactions Bearer token
  A->>A: validate quantity greater than zero and numeric
  A->>D: BEGIN
  A->>D: SELECT item FOR UPDATE where user_id matches
  A->>A: check not enough stock for consumption or waste
  alt insufficient stock
    A->>D: ROLLBACK
    A-->>W: 409 not enough stock
  else valid
    A->>D: INSERT stock_transaction and UPDATE item on_hand and batch
    A->>D: COMMIT
    A-->>W: 201 transaction and new balance
  end
```

### Mark shopping-list item purchased exactly once

User confirms a purchase from the shopping list. The API applies the purchase idempotently: within one DB transaction it locks the entry, checks it has not already been fulfilled, records a single stock purchase transaction, increases on-hand once, and marks the entry purchased. A duplicate submit finds the entry already fulfilled and does nothing further.

- **Components:** web, api, db
- **Modules:** routers/shopping.py, services/shopping_service.py, services/stock_service.py
- **Key functions:** mark_purchased(user_id, entry_id, idempotency_key), is_already_fulfilled(entry), record_purchase_transaction(session, item_id, quantity)

```mermaid
sequenceDiagram
  participant W as Web
  participant A as API
  participant D as PostgreSQL
  W->>A: POST /shopping-list/{id}/purchase Bearer token
  A->>D: BEGIN
  A->>D: SELECT entry FOR UPDATE where user_id matches
  alt already purchased
    A->>D: COMMIT
    A-->>W: 200 already applied - no duplicate
  else first time
    A->>D: INSERT purchase transaction and UPDATE item on_hand
    A->>D: UPDATE entry status purchased
    A->>D: COMMIT
    A-->>W: 200 inventory updated once
  end
```

### Authenticated request with per-user data isolation

Every protected request carries an opaque bearer token. The API resolves it to an active, unexpired session, loads the owning user, and scopes every query to that user_id. A request for a record owned by another user returns not-found/forbidden with no data. Sign-out and deactivation revoke the token server-side.

- **Components:** web, api, db
- **Modules:** routers/auth.py, deps/auth.py, services/session_service.py
- **Key functions:** create_session(user_id) -> opaque_token, resolve_current_user(authorization_header), revoke_session(token), scope_query_to_user(query, user_id)

```mermaid
sequenceDiagram
  participant W as Web
  participant A as API
  participant D as PostgreSQL
  W->>A: GET /items Authorization Bearer token
  A->>D: SELECT session by token hash where not expired
  alt missing or expired
    A-->>W: 401 sign in required
  else valid
    A->>D: SELECT items where user_id equals session user
    A-->>W: 200 only this user's items
  end
```
<!-- sdlc:auto:end runtime -->

<!-- sdlc:auto:start deployment-view -->
## Deployment View

| Name | Service | Runtime | Scaling | Environment |
|---|---|---|---|---|
| SPA Static Hosting | Amazon S3 + CloudFront | Static React 19 build (Vite) | CDN edge cache, no servers to scale | dev |
| API Service | AWS App Runner (container) | Python 3.12 FastAPI 0.115 on Uvicorn | 1 small instance, auto-scale to a few on CPU (single-user home scale) | dev |
| Database | Amazon RDS for PostgreSQL | PostgreSQL 16 | Single small instance with automated backups | dev |

| Source | Target | Protocol |
|---|---|---|
| SPA Static Hosting | API Service | HTTPS |
| API Service | Database | TLS/PostgreSQL wire protocol |

```mermaid
graph LR
  n_SPA_Static_Hosting["SPA Static Hosting<br/>Amazon S3 + CloudFront"]
  n_API_Service["API Service<br/>AWS App Runner (container)"]
  n_Database["Database<br/>Amazon RDS for PostgreSQL"]
  n_SPA_Static_Hosting -->|"HTTPS"| n_API_Service
  n_API_Service -->|"TLS/PostgreSQL wire protocol"| n_Database
```
<!-- sdlc:auto:end deployment-view -->

<!-- sdlc:auto:start decisions -->
## Architecture Decisions

| Layer | Choice | ADR |
|---|---|---|
| Frontend | React 19 | [ADR-0001](adr/frontend.md) |
| Backend | FastAPI 0.115 | [ADR-0002](adr/backend.md) |
| Database | PostgreSQL 16 | [ADR-0003](adr/database.md) |
| Cloud | AWS | [ADR-0004](adr/cloud.md) |
<!-- sdlc:auto:end decisions -->

<!-- sdlc:auto:start links -->
## Related Documents

- [Data Model](data-model.md)
- [API Specification](api/openapi.yaml)
- [Architecture Decision Records](adr/README.md)
<!-- sdlc:auto:end links -->
