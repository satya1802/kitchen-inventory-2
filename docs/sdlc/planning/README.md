# Planning

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start narrative -->
### EPIC-001 · approved · source: planning:EPIC-001

Private per-user accounts secured by email/password authentication, with strict data isolation so no user can see or change another user's inventory.

Assumption: authentication is email/password with token/session-based sessions and no third-party SSO, as a starting position for the stack/auth screen. Sessions are stated as outcomes (expire, end on sign-out) without prescribing cookie/transport mechanism, since the web app and API run on separate addresses.

**Related:** US-001, US-002, US-003

### EPIC-002 · approved · source: planning:EPIC-002

Add, edit, search, filter and archive inventory items with full detail fields, using predefined category/unit/storage-location lists plus custom values.

Assumptions: per-item cost is informational only (no payments); archived items are hidden from active views but retained in history rather than deleted; dates and currency follow the user's locale with no fixed currency; no bulk import/export in v1.

**Related:** US-004, US-005, US-006, US-007, US-008

### EPIC-003 · approved · source: planning:EPIC-003

Record purchases, consumption, waste and adjustments against items, with stock changes run inside database transactions, negative-stock prevention, and a full viewable transaction history.

Stock changes must prevent negative stock and reject invalid quantities, with history kept and viewable on the Stock Activity screen.

**Related:** US-009, US-010, US-011

### EPIC-004 · approved · source: planning:EPIC-004

Items support multiple expiry batches; the app highlights expired and soon-to-expire items and suggests the earliest-expiring valid batch first.

Assumption: expiry alerts are in-app only (dashboard/indicators), with no email or push notifications in v1.

**Related:** US-012, US-013, US-014

### EPIC-005 · approved · source: planning:EPIC-005

Shopping list suggests items below minimum stock, supports manual additions and quantity changes, and marks items purchased to update inventory exactly once.

Assumption: entering a shopping-list purchase creates a corresponding stock purchase transaction so inventory updates exactly once, with no duplicate entries.

**Related:** US-015, US-016, US-017

### EPIC-006 · approved · source: planning:EPIC-006

Dashboard showing total items, low-stock items, items expiring soon, expired items and recent stock activity for an at-a-glance view of the kitchen.

**Related:** US-018

### EPIC-007 · approved · source: planning:EPIC-007

Clean, minimal teal-and-neutral palette with light and dark modes; navigation for Dashboard, Inventory, Stock Activity, Shopping List and Settings; compact desktop tables and readable mobile lists; clear empty/loading/error/success states throughout.

**Related:** US-019, US-020, US-021

### EPIC-008 · approved · source: planning:EPIC-008

Non-functional delivery requirements: migrations, sample data, automated tests for critical workflows, environment variable examples, and a README with local setup instructions.

Assumption (starting position for the stack screen): React + TypeScript frontend, FastAPI backend, PostgreSQL database and REST APIs. Assumptions: scale target is single-user home use (tens to low-hundreds of items) with no bulk import/export in v1; no payments or subscriptions.

**Related:** US-022, US-023, US-024
<!-- sdlc:auto:end narrative -->
