# Architecture

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start narrative -->
## Overview

### ARCH-OVERVIEW · approved · source: architecture:summary

Kitchen Inventory Management is a lightweight full-stack app (React 19 + TypeScript SPA, FastAPI 0.115, PostgreSQL 16) deployed on AWS, built exactly on the product owner's approved stack.

Frontend: React 19 + TypeScript SPA on AWS static hosting. Backend: FastAPI 0.115 REST API in an AWS container. Database: PostgreSQL 16 on managed RDS. Auth is email/password with server-side opaque-token sessions sent as Authorization: Bearer headers because the SPA and API are on separate origins. Core domain logic -- transactional stock changes, negative-stock prevention, batch-level FEFO expiry suggestions, idempotent shopping-list purchases, and strict per-user data isolation -- is enforced in the backend against relational tables for users, items, batches, stock transactions and shopping-list entries. Version 1, status approved.

### ARCH-COMP-WEB · approved · source: architecture:component:web

Web Frontend is a responsive React 19 + TypeScript single-page app serving the five core screens with light/dark teal theming.

Renders Dashboard, Inventory, Stock Activity, Shopping List and Settings. Compact tables on desktop, readable lists on mobile. Implements empty/loading/error/success states. Stores the session token client-side and attaches it as Authorization: Bearer on every API call.

### ARCH-COMP-API · approved · source: architecture:component:api

REST API Backend is a FastAPI 0.115 service exposing all auth, inventory, batch, stock-transaction, shopping-list and dashboard endpoints.

Validates input, hashes passwords, issues and revokes opaque session tokens, enforces per-user data isolation on every query, runs stock changes inside DB transactions with negative-stock prevention, computes expiry status and FEFO batch suggestions, and makes shopping-list purchases idempotent.

### ARCH-COMP-DB · approved · source: architecture:component:db

PostgreSQL Database is the durable relational store for users, sessions, items, list values, batches, stock transactions and shopping-list entries.

Provides the transactional guarantees that keep stock balances correct and ensure shopping-list purchases are applied exactly once.

### ARCH-PATH-STOCK-TX · approved · source: architecture:critical_path:record-stock-transaction

Recording a purchase, consumption, waste or adjustment is validated and applied atomically with negative-stock prevention.

API validates the quantity, opens a DB transaction, re-reads current on-hand within the transaction, rejects changes that would go negative, writes the transaction row and updates item/batch balances atomically. Purchases with an expiry date create or increase a batch; consumption draws from the earliest-expiring valid batch (FEFO).

### ARCH-PATH-SHOPPING-PURCHASE · approved · source: architecture:critical_path:mark-shopping-list-purchased

Confirming a shopping-list purchase applies exactly once even if the user double-submits.

Within one DB transaction: locks the entry, checks it has not already been fulfilled, records a single stock purchase transaction, increases on-hand once, and marks the entry purchased. A duplicate submit finds the entry already fulfilled and does nothing further.

### ARCH-PATH-AUTH-ISOLATION · approved · source: architecture:critical_path:authenticated-request-isolation

Every protected request is scoped to the owning user via an opaque bearer token; cross-user access is blocked.

API resolves the bearer token to an active, unexpired session, loads the owning user, and scopes every query to that user_id. A request for a record owned by another user returns not-found/forbidden with no data. Sign-out and deactivation revoke the token server-side.

### ARCH-DATA-MODEL · approved · source: architecture:entities

Seven relational tables model users, sessions, configurable list values, items, batches, stock transactions and shopping-list entries, all scoped per user.

users: id, email, password_hash, locale, theme_preference, created_at. sessions: id, user_id, token_hash, expires_at, revoked_at, created_at. list_values: id, user_id, kind, value, is_custom. items: id, user_id, name, category, unit, storage_location, on_hand_quantity, minimum_stock, purchase_date, expiry_date, cost, is_archived, created_at, updated_at. batches: id, user_id, item_id, quantity, expiry_date, created_at. stock_transactions: id, user_id, item_id, batch_id, type, quantity, resulting_on_hand, occurred_at. shopping_list_entries: id, user_id, item_id, name, quantity, source, status, purchased_at, created_at.

### ARCH-API-AUTH-SETTINGS · approved · source: architecture:endpoints:auth-settings

Auth and settings endpoints cover registration, login, logout, session check and theme/locale preferences.

POST /auth/register: create account, enforce password strength and unique email, returns opaque token and signs in. POST /auth/login: sign in with a generic error on failure, returns opaque token. POST /auth/logout: revokes the current session token server-side. GET /auth/me: returns signed-in user's profile and theme/locale, used to guard protected screens. PATCH /settings: updates theme (light/dark) and locale, persists across visits.

### ARCH-API-ITEMS-LISTVALUES · approved · source: architecture:endpoints:items-listvalues

Items and list-value endpoints provide CRUD for inventory items and user/predefined option lists.

GET /items: list active items with search, filters (category, storage_location, stock status), archived toggle, scoped to user. POST /items: add item with required name/category/quantity/unit/minimum stock/storage location, optional purchase date/expiry/cost; rejects negative quantity or minimum stock. GET /items/{id}: fetch one item with batches and expiry status, refuses other users' ids. PATCH /items/{id}: edit with validation, rejects invalid values like negative minimum stock. POST /items/{id}/archive: archive or restore, keeps transaction history. GET /list-values: returns predefined + custom category/unit/storage options (storage includes at least Fridge, Freezer, Pantry). POST /list-values: save a custom value for reuse.

### ARCH-API-STOCK-TRANSACTIONS · approved · source: architecture:endpoints:stock-transactions

Stock-transaction endpoints record movements and expose activity history and FEFO consumption suggestions.

POST /items/{id}/transactions: records purchase/consumption/waste/adjustment inside a DB transaction, rejects zero/negative/non-numeric quantities and would-be-negative stock; purchases with an expiry date create or increase a batch. GET /transactions: lists stock activity most-recent-first with item, type, quantity, date; empty state when none exist. GET /items/{id}/consumption-suggestion: suggests the earliest-expiring valid batch to draw from.

**Related:** ARCH-PATH-STOCK-TX

### ARCH-API-SHOPPING-LIST · approved · source: architecture:endpoints:shopping-list

Shopping-list endpoints manage auto-suggested and manual entries and confirm purchases exactly once.

GET /shopping-list: returns entries including auto-suggested below-minimum items and manual additions; empty state when nothing applies. POST /shopping-list: add a manual entry with a quantity. PATCH /shopping-list/{id}: change quantity to a valid value, rejects zero or negative. POST /shopping-list/{id}/purchase: marks entry purchased, records exactly one stock purchase transaction, increases on-hand once, clears the entry; idempotent against repeat submits.

**Related:** ARCH-PATH-SHOPPING-PURCHASE

### ARCH-API-DASHBOARD · approved · source: architecture:endpoints:dashboard

Dashboard endpoint returns the summary metrics shown on the home screen.

GET /dashboard: returns total active items, count below minimum stock, count expiring within 7 days, count expired, and a recent stock-activity summary, plus an empty-state flag when the user has no items.

### ARCH-DEPLOY-TOPOLOGY · approved · source: architecture:deployment_nodes

Three AWS deployment nodes host the SPA, API and database.

SPA Static Hosting: Amazon S3 + CloudFront serving the static React 19 (Vite) build. API Service: AWS App Runner container running Python 3.12 / FastAPI 0.115 on Uvicorn. Database: Amazon RDS for PostgreSQL 16.

### ARCH-TECH-FRONTEND · approved · source: architecture:technology:frontend

React 19 was selected as named in the approved stack (alternatives considered: Vue, Svelte).

Built as a React 19 + TypeScript SPA (Vite) whose component model makes repeated pieces -- inventory rows, dashboard metric cards, stock-activity history, shopping-list items -- reusable across the five screens, with light/dark teal theming and clear empty/loading/error/success states.

### ARCH-TECH-BACKEND · approved · source: architecture:technology:backend

FastAPI 0.115 was selected as named in the approved stack (alternatives considered: Django REST Framework, Flask).

Pydantic request validation rejects zero/negative/non-numeric quantities at the edge before they reach the data layer, and it generates REST docs automatically to help wire and test the frontend. Stock changes run inside explicit PostgreSQL transactions in the service layer to prevent negative stock.

### ARCH-TECH-DATABASE · approved · source: architecture:technology:database

PostgreSQL 16 was selected as named in the approved stack (alternatives considered: MySQL, SQLite).

Strong transactional guarantees enforce correct stock balances, non-negative stock, and exactly-once shopping-list purchases; relational tables cleanly model users, items, batches, stock transactions and shopping-list entries. SELECT ... FOR UPDATE provides the row locking the stock paths need.

### ARCH-TECH-CLOUD · approved · source: architecture:technology:cloud

AWS was selected as named in the approved stack (alternatives considered: Azure, GCP).

Runs the app comfortably with a container for the FastAPI backend (App Runner), static hosting for the React SPA (S3 + CloudFront) and managed PostgreSQL (RDS). The footprint and cost stay tiny for single-user home use with headroom to grow.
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
