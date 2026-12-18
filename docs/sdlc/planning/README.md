# Planning

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start narrative -->
### EPIC-001 · approved · source: planning:EPIC-001

Private per-user accounts secured by email/password authentication, with strict data isolation so no user can see or change another user's inventory.

Assumption: authentication is email/password with token/session-based sessions and no third-party SSO; a starting position for the stack/auth screen. Sessions are described as outcomes (expiry, sign-out ends them) without prescribing cookie or transport mechanism, since the web app and API run on separate addresses.

**Related:** US-001, US-002, US-003

### EPIC-002 · approved · source: planning:EPIC-002

Add, edit, search, filter and archive inventory items capturing name, category, quantity, unit, minimum stock, storage location, purchase date, optional expiry date and cost.

Category, unit and storage location come from predefined lists (e.g. Fridge/Freezer/Pantry) with the ability to add custom values. Assumptions: per-item cost is informational only (no payments); archived items are hidden from active views but retained in history rather than deleted; dates and currency follow the user's locale with no fixed currency enforced; no bulk import/export in v1.

**Related:** US-004, US-005, US-006, US-007, US-008

### EPIC-003 · approved · source: planning:EPIC-003

Record purchases, consumption, waste and adjustments against items, with a full transaction history viewable on the Stock Activity screen.

Stock changes run inside database transactions, prevent negative stock and reject invalid quantities.

**Related:** US-009, US-010, US-011

### EPIC-004 · approved · source: planning:EPIC-004

Items support multiple batches with different expiry dates; the app highlights expired items and items expiring within 7 days and suggests using the earliest-expiring valid batch first.

Assumption: expiry alerts are in-app only (dashboard/indicators), with no email or push notifications in v1.

**Related:** US-012, US-013, US-014

### EPIC-005 · approved · source: planning:EPIC-005

Shopping list suggests items below minimum stock, supports manual additions and quantity changes, and lets users mark items purchased.

Marking an item purchased updates inventory exactly once (no duplicate entries). Assumption: entering a shopping-list purchase creates a corresponding stock purchase transaction so inventory updates exactly once.

**Related:** US-015, US-016, US-017

### EPIC-006 · approved · source: planning:EPIC-006

Dashboard shows total items, low-stock items, items expiring soon, expired items and recent stock activity for an at-a-glance view of kitchen status.

No further detail provided beyond the dashboard summary goal.

**Related:** US-018

### EPIC-007 · approved · source: planning:EPIC-007

Clean, minimal teal-and-neutral palette with light and dark modes; navigation for Dashboard, Inventory, Stock Activity, Shopping List and Settings.

Compact tables on desktop and readable lists on mobile; clear empty, loading, error and success states throughout.

**Related:** US-019, US-020, US-021

### EPIC-008 · approved · source: planning:EPIC-008

Non-functional delivery requirements covering local runnability, stated platform/commercial assumptions, and automated test coverage of critical workflows.

Assumption (starting position for the stack screen): React + TypeScript frontend, FastAPI backend, PostgreSQL database and REST APIs. Deliverables include database migrations, sample data, automated tests for critical workflows, environment variable examples and a README with local setup instructions. Assumptions: scale target is single-user home use (tens to low-hundreds of items) with no bulk import/export in v1; no payments or subscriptions.

**Related:** US-022, US-023, US-024, US-022-T1, US-022-T2, US-022-T3, US-022-T4

### SPRINT-1 · approved · source: plan:Sprint 1

Sprint 1 targets EPIC-001 (Account Access and Data Isolation) with a capacity of 30 points.

Items: EPIC-001 (epic, unassigned); US-001 Register a new account (3 pts, backend-agent); US-002 Sign in and sign out (3 pts, backend-agent); US-003 Keep each user's data isolated (5 pts, security-agent).

**Related:** EPIC-001, US-001, US-002, US-003

### SPRINT-2 · approved · source: plan:Sprint 2

Sprint 2 targets EPIC-002 (Inventory Management) with a capacity of 30 points.

Items: EPIC-002 (epic, unassigned); US-004 Add an inventory item (3 pts, backend-agent); US-005 Edit an inventory item (2 pts, backend-agent); US-006 Choose from predefined lists or add custom values (3 pts, backend-agent); US-007 Search and filter inventory (3 pts, backend-agent); US-008 Archive and restore items (2 pts, backend-agent).

**Related:** EPIC-002, US-004, US-005, US-006, US-007, US-008

### SPRINT-3 · approved · source: plan:Sprint 3

Sprint 3 targets EPIC-003 (Stock Transactions and History) with a capacity of 30 points.

Items: EPIC-003 (epic, unassigned); US-009 Record a stock transaction (5 pts, backend-agent); US-010 Prevent negative stock and invalid quantities (3 pts, backend-agent); US-011 View stock activity history (2 pts, backend-agent).

**Related:** EPIC-003, US-009, US-010, US-011

### SPRINT-4 · approved · source: plan:Sprint 4

Sprint 4 targets EPIC-004 (Batch-Level Expiry Tracking) with a capacity of 30 points.

Items: EPIC-004 (epic, unassigned); US-012 Track stock in batches with expiry dates (5 pts, backend-agent); US-013 Suggest earliest-expiring batch first (3 pts, backend-agent); US-014 Highlight expired and soon-to-expire items (3 pts, frontend-agent).

**Related:** EPIC-004, US-012, US-013, US-014

### SPRINT-5 · approved · source: plan:Sprint 5

Sprint 5 combines three goals -- EPIC-005 Shopping List, EPIC-006 Dashboard Overview and EPIC-007 User Interface and Experience -- with a capacity of 30 points.

Items: EPIC-005, EPIC-006, EPIC-007 (epics, unassigned); US-015 See suggested items below minimum stock (3 pts, backend-agent); US-016 Add and adjust shopping-list entries (2 pts, backend-agent); US-017 Mark a shopping-list item as purchased (5 pts, backend-agent); US-018 View kitchen summary metrics (5 pts, backend-agent); US-019 Switch between light and dark mode (2 pts, frontend-agent); US-020 Use the app across devices (5 pts, frontend-agent); US-021 See clear empty, loading, error and success states (5 pts, frontend-agent).

**Related:** EPIC-005, EPIC-006, EPIC-007, US-015, US-016, US-017, US-018, US-019, US-020, US-021

### SPRINT-6 · approved · source: plan:Sprint 6

Sprint 6 covers non-functional requirements and validation (platform setup, stated assumptions, automated test coverage) with a capacity of 30 points.

Items: US-022 Set up and run the app locally (8 pts, devops-agent) with sub-tasks US-022-T1 Write database migrations for all entities, US-022-T2 Create sample data seed script, US-022-T3 Write local-setup README, US-022-T4 Add environment variable example file (all devops-agent, unpointed); US-023 Confirm the technology and commercial assumptions (1 pt, devops-agent); US-024 Automated tests for critical workflows (5 pts, qa-agent).

**Related:** US-022, US-022-T1, US-022-T2, US-022-T3, US-022-T4, US-023, US-024
<!-- sdlc:auto:end narrative -->
