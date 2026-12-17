# Product Requirements

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start narrative -->
## Summary

### REQ-STACK-001 · approved · source: requirements:technology-stack

Product owner approved a fixed technology stack: React 19 + TypeScript frontend, FastAPI 0.115 backend, PostgreSQL 16 database, deployed on AWS. Teams must design against exactly these, not substitute.

- Backend: FastAPI 0.115 — fits recording purchases/consumption/waste/adjustments inside database transactions, rejecting invalid quantities and preventing negative stock; request validation catches bad quantities at the edge; auto-generated REST API docs help frontend/backend integration and testing.
- Cloud: AWS — default platform; runs a container for the FastAPI backend, static hosting for the React frontend, and managed PostgreSQL (RDS) with backups; low cost for single-user home use with headroom to grow.
- Database: PostgreSQL 16 — strong transactional guarantees enforce correct stock balances, prevent negative stock, and ensure shopping-list purchases update inventory exactly once; relational tables cleanly model items, batches, stock transactions and shopping-list entries.
- Frontend: React 19 — matches the build prompt's call for React with TypeScript; component model suits compact desktop tables, mobile lists, light/dark modes, and empty/loading/error/success states across the five screens.

### REQ-SCOPE-001 · approved · source: requirements:scope

Delivery scope is 'lightweight', v1. In scope: full private per-user inventory, stock, expiry, shopping list and dashboard functionality. Out of scope: any shared/multi-user household collaboration.

In scope: private per-user accounts with email/password login; add/edit inventory items with full detail fields; record purchases, consumption, waste and adjustments; negative-stock prevention and quantity validation; batch-level expiry tracking with earliest-expiring-first suggestion; expired/expiring-within-7-days highlighting; shopping list with low-stock suggestions and mark-as-purchased; dashboard of totals, low stock, expiring soon and expired; predefined category/unit/location lists with custom values; search and filter inventory; light and dark mode, responsive tables/mobile lists; empty/loading/error/success states; database migrations, sample data and local-setup README; email/password login only (no SSO); no payments or subscriptions (per-item cost is informational only); dates and currency follow user locale, no fixed currency; shopping-list purchase records one stock purchase updating inventory once; no bulk import/export in v1.
Out of scope: shared household groups / multi-user collaboration on one inventory — the product is strictly per-user with no group sharing.

### REQ-FEAT-001 · approved · source: requirements:sign-in-accounts

Covers account registration, sign in/out, and strict per-user data isolation across all inventory, stock, batch and shopping-list screens and endpoints.

- Register a new account: create a private account with email + password meeting stated strength rules; duplicate email or invalid email/password is refused with a clear message and no account created; on success user is signed in to an empty inventory.
- Sign in and sign out: correct email/password signs the user into their dashboard; incorrect credentials are refused with a generic message that does not reveal which field was wrong; sign out ends the session, requiring sign-in again.
- Keep each user's data private: every screen/endpoint shows only the signed-in user's own records; requests for another account's record are refused; unauthenticated or expired users are redirected to sign in before any data is shown.

### REQ-FEAT-002 · approved · source: requirements:inventory-items

Covers adding/editing inventory items with full detail fields, predefined/custom list values, search and filter, and archive/restore.

- Add an inventory item: name, category, quantity, unit, minimum stock, storage location required; optional purchase date, expiry date, cost; missing required fields or negative quantity/minimum stock block saving with field-level errors.
- Edit an inventory item: any field can be changed and saved if valid; invalid values (e.g. negative minimum stock) are rejected and flagged.
- Choose or add list values: category, unit, storage location picked from predefined options (storage location includes at least Fridge, Freezer, Pantry); custom values can be added, saved to the account, and offered on future items.
- Search and filter inventory: search by part of item name; filter by category, storage location, or stock status (e.g. low stock); no-match searches/filters show a clear empty state.
- Archive and restore items: archiving hides an item from the active list while retaining its stock history; archived items can be viewed and restored with details and history intact.

### REQ-FEAT-003 · approved · source: requirements:stock-activity

Covers recording stock transactions (purchase, consumption, waste, adjustment), rejecting impossible changes, and viewing transaction history.

- Record a stock transaction: purchases, consumption, waste and adjustments change on-hand quantity accordingly and save a transaction of that type; each change is written inside a single database transaction so balance and history entry are both saved or neither is.
- Reject impossible stock changes: consumption/waste exceeding on-hand quantity is rejected with an insufficient-stock message and the balance unchanged; zero, negative or non-numeric quantity is rejected with a validation message and nothing saved.
- View stock activity history: Stock Activity screen lists each transaction (item, type, quantity, date), most recent first; a clear empty state is shown when no transactions exist.

### REQ-FEAT-004 · approved · source: requirements:expiry-batches

Covers batch-level expiry tracking, earliest-expiring-first consumption suggestions, and expired/expiring-soon highlighting.

- Track stock in batches: items hold stock in separate batches each with its own expiry date; recording a purchase with an expiry date creates or increases the matching batch; item view shows batches with individual quantities and expiry dates.
- Suggest earliest-expiring batch: when more than one valid unexpired batch exists, consumption suggests drawing from the batch expiring soonest.
- Highlight expired and expiring items: items with a passed-expiry batch are highlighted as expired; items with a batch expiring within 7 days are highlighted as expiring soon, on both item view and dashboard; highlights reflect the current date on each view, with no email/push notifications.

### REQ-FEAT-005 · approved · source: requirements:shopping-list

Covers shopping list suggestions for items below minimum stock, manual entry/adjustment, and marking items purchased exactly once.

- Suggest items below minimum stock: shopping list suggests any item whose on-hand quantity is below minimum stock; clear empty state shown when nothing is below minimum and nothing added manually.
- Add and adjust shopping entries: items can be added manually with a quantity; quantities can be changed to valid values; zero or negative quantity is rejected.
- Mark an item as purchased: marking purchased and confirming records a single stock purchase transaction, increases on-hand quantity by the purchased amount exactly once, and clears the entry from the active list; re-submitting the same confirmation does not update inventory again or create a duplicate transaction.

### REQ-FEAT-006 · approved · source: requirements:dashboard

Covers the dashboard summary of total items, low stock, expiring soon, expired, and recent stock activity.

View kitchen summary metrics: dashboard shows total active items, count below minimum stock, count expiring within 7 days, count of expired items, and a recent stock activity summary, all reflecting current data; with no items yet, a clear empty state invites the user to add their first item.

### REQ-FEAT-007 · approved · source: requirements:appearance-settings

Covers light/dark mode switching, cross-device navigation and responsive layout, and clear screen states throughout.

- Switch light and dark mode: in Settings, user switches themes; the teal-and-neutral theme updates immediately and the preference persists on next visit.
- Navigate across devices: navigation reaches Dashboard, Inventory, Stock Activity, Shopping List and Settings; desktop-width screens show compact tables, mobile-width screens show readable lists for the same data.
- Show clear screen states: every screen shows a loading state while fetching, a success/confirmation on completed actions, and a clear error state on failure (e.g. rejected quantity, network error) without losing entered data.

### NFR-001 · approved · source: requirements:NFR-001

[security] Passwords must be stored only as a hash, never in plain text.

User passwords must be stored only as a hash and never in plain text, so that account credentials cannot be read from the stored data.

### NFR-002 · approved · source: requirements:NFR-002

[security] Sessions must end on sign-out and expire automatically after their lifetime elapses.

A signed-in session must end when the user signs out and must expire on its own once its lifetime elapses without renewal, after which the user has to sign in again before reaching any inventory screen.

### NFR-003 · approved · source: requirements:NFR-003

[security] Sign-in failures must show one generic message regardless of which field was wrong.

An incorrect email or password must be refused with a single generic message that does not reveal which field was wrong.

### NFR-004 · approved · source: requirements:NFR-004

[security] Any screen besides registration/sign-in requires a valid session.

When a user is not signed in or the session has expired, any screen other than registration or sign-in must redirect to sign in and show no account data.

### NFR-005 · approved · source: requirements:NFR-005

[privacy] Inventory, stock history, batches and shopping list must be visible/changeable only by their owner; no household/group sharing.

Each user's inventory, stock history, batches and shopping list must be visible and changeable only by that user; a request for a record owned by another account must be refused and return none of its data. The product is strictly per-user with no household or group sharing.

### NFR-006 · approved · source: requirements:NFR-006

[scalability] Sized for single-user home use; tens to low-hundreds of items per account.

The app is sized for single-user home use of tens to low-hundreds of items per account, and search and filtering must stay usable across that range. Not optimised for commercial kitchens or heavy daily transaction volume. Target: tens to low-hundreds of items per account.

### NFR-007 · approved · source: requirements:NFR-007

[usability] Every screen must show loading, success/confirmation, and clear error states without losing entered data.

Every screen must show a loading state while data is being fetched, a success or confirmation when an action completes, and a clear error state when an action fails, and a failed action must not lose the user's already-entered data.

### NFR-008 · approved · source: requirements:NFR-008

[compatibility] Responsive layout: compact tables on desktop, readable lists on mobile.

The layout must be responsive, showing data in compact tables on desktop-width screens and as readable lists on mobile-width screens, so the app is usable on both.

### NFR-009 · approved · source: requirements:NFR-009

[usability] Dates and informational cost values follow the user's locale; no fixed currency.

Dates and the informational cost value must follow the user's locale number and date format, with no fixed currency enforced.

### NFR-010 · approved · source: requirements:NFR-010

[maintainability] Ship migrations, sample data and a local-setup README.

The project must ship with database migrations that create the schema for users, items, batches, stock transactions and shopping-list entries, loadable sample data, and a README with local setup instructions so a developer can run and verify the app from a fresh checkout.

### NFR-011 · approved · source: requirements:NFR-011

[maintainability] Automated tests must cover negative-stock prevention, per-user isolation, and single-update purchase marking.

The project must include automated tests covering the critical workflows: recording stock changes with negative-stock prevention, per-user data isolation, and marking a shopping-list item purchased updating inventory exactly once.

### NFR-012 · approved · source: requirements:NFR-012

[security] Environment variable examples must use angle-bracket placeholders only, never real credentials.

The environment variable example file must list every required variable with placeholder values in angle brackets such as <database-password> and contain no real credentials.

### NFR-013 · approved · source: requirements:NFR-013

[usability] (accepted risk) Expiry/low-stock warnings are in-app only; no email or push notifications in this version.

Expiry and low-stock warnings are surfaced in-app through dashboard indicators and highlights only; no email or push notifications are sent in this version. This is recorded as an accepted risk.
<!-- sdlc:auto:end narrative -->

<!-- sdlc:auto:start summary -->
**Requirements version:** v1  
**Delivery scope:** lightweight  
**Approved:** 2026-12-17

**Capabilities in scope:** Private per-user accounts with email/password login, Add and edit inventory items with full detail fields, Record purchases, consumption, waste and adjustments, Negative-stock prevention and quantity validation, Batch-level expiry tracking with earliest-expiring-first suggestion, Expired and expiring-within-7-days highlighting, Shopping list with low-stock suggestions and mark-as-purchased, Dashboard of totals, low stock, expiring soon and expired, Predefined category, unit and location lists with custom values, Search and filter the inventory, Light and dark mode, responsive tables and mobile lists, Empty, loading, error and success states, Database migrations, sample data and local-setup README, Email/password login only — no third-party single sign-on, No payments or subscriptions; per-item cost is informational only, Dates and currency follow the user's locale, no fixed currency, Shopping-list purchase records one stock purchase, updating once, No bulk import or export in v1

**Approved technology stack:**

| Layer | Choice | Rationale |
|---|---|---|
| backend | FastAPI | Your prompt specifies Python FastAPI, and it fits the core requirement well: recording purchases, consumption, waste and adjustments inside database transactions, rejecting invalid quantities and preventing negative stock. FastAPI's request validation catches bad quantities at the edge before they reach your data, and it generates REST API docs automatically, which helps when the frontend and backend are wired together and tested. |
| cloud | AWS | AWS is the default and comfortably runs this app: a container for the FastAPI backend, static hosting for the React frontend, and a managed PostgreSQL database (RDS) that handles backups for you. For single-user home use the footprint is tiny and costs stay low, while leaving plenty of headroom if the app grows beyond one household. |
| database | PostgreSQL | Your prompt names PostgreSQL, and this app is fundamentally about data integrity: stock balances that must stay correct, transactions that must not produce negative stock, and shopping-list purchases that must update inventory exactly once. PostgreSQL's strong transactional guarantees are exactly what enforce those rules reliably, and its relational tables cleanly model the items, batches, stock transactions and shopping-list entries you described. |
| frontend | React | Your build prompt names React with TypeScript directly, and it suits what you described: a responsive interface that shows compact tables on desktop and readable lists on mobile, with light and dark modes and clear empty/loading/error/success states. React's component model makes the repeated pieces (inventory rows, dashboard metric cards, stock-activity history, shopping-list items) straightforward to build once and reuse across the five screens. |
<!-- sdlc:auto:end summary -->

<!-- sdlc:auto:start epics -->
## EPIC-001: Account Access and Data Isolation

Private per-user accounts secured by email/password authentication, with strict data isolation so no user can see or change another user's inventory. Assumption: authentication is email/password with token/session-based sessions and no third-party single sign-on (SSO); this is a starting position for the stack/auth screen. Sessions are stated as outcomes (they expire, signing out ends them) without prescribing a cookie or transport mechanism, because the web app and API run on separate web addresses.

### US-001: Register a new account

**Priority:** critical

> As a home cook, I want to create an account with my email and a password, so that I have a private space to manage my own kitchen inventory.

| ID | Given | When | Then |
|---|---|---|---|
| AC-001 | I am on the registration screen and no account exists for my email | I submit a valid email and a password that meets the stated strength rules | my account is created, my password is stored only as a hash (never in plain text), and I am signed in to my own empty inventory |
| AC-002 | I am on the registration screen | I submit an email that already has an account | registration is rejected with a clear message and no duplicate account is created |
| AC-003 | I am on the registration screen | I submit an invalid email or a password that fails the strength rules | the form shows a validation error and no account is created |

### US-002: Sign in and sign out

**Priority:** critical

> As a registered user, I want to sign in with my email and password and sign out when done, so that only I can reach my inventory and I can end my session on shared devices.

| ID | Given | When | Then |
|---|---|---|---|
| AC-004 | I have a registered account | I submit my correct email and password | I am signed in and taken to my dashboard |
| AC-005 | I am on the sign-in screen | I submit an incorrect email or password | sign-in is refused with a generic error that does not reveal which field was wrong |
| AC-006 | I am signed in | I choose sign out | my session ends and I must sign in again to reach any inventory screen |
| AC-007 | I have an active session | the session's lifetime elapses without renewal | the session expires and I am required to sign in again before continuing |

### US-003: Keep each user's data isolated

**Priority:** critical

> As a user, I want my inventory, stock history and shopping list visible only to me, so that my data stays private and no one else can view or change it.

| ID | Given | When | Then |
|---|---|---|---|
| AC-008 | I am signed in | I view any inventory, stock, batch or shopping-list screen or call any API endpoint | I see only records that belong to my own account |
| AC-009 | I am signed in as one user | I request a record identified by an id that belongs to another user | the request is refused and no data from the other account is returned |
| AC-010 | I am not signed in or my session has expired | I try to open any screen other than registration or sign-in | I am redirected to sign in and no account data is shown |

## EPIC-002: Inventory Management

Add, edit, search, filter and archive inventory items capturing name, category, quantity, unit, minimum stock, storage location, purchase date, optional expiry date and cost. Category, unit and storage location come from predefined lists (e.g. Fridge/Freezer/Pantry) with the ability to add custom values. Assumptions: the per-item cost is informational only (no payments); archived items are hidden from active views but retained in history rather than deleted; dates and currency follow the user's locale with no fixed currency enforced; no bulk import/export in v1.

### US-004: Add an inventory item

**Priority:** critical

> As a home cook, I want to add an item with its full details, so that my kitchen stock is recorded accurately.

| ID | Given | When | Then |
|---|---|---|---|
| AC-011 | I am on the add-item form | I enter a name, category, quantity, unit, minimum stock and storage location, optionally a purchase date, expiry date and cost, and save | the item is created in my inventory with the values I entered and appears in my active inventory list |
| AC-012 | I am on the add-item form | I leave a required field (name, category, quantity, unit, minimum stock or storage location) empty or enter a negative quantity or minimum stock | the item is not saved and the form shows which fields need correction |
| AC-013 | I enter a cost value | I save the item | the cost is stored as informational data in my locale's number format and is not treated as a payment or charge |

### US-005: Edit an inventory item

**Priority:** high

> As a user, I want to change an item's details, so that my records stay correct as things change.

| ID | Given | When | Then |
|---|---|---|---|
| AC-014 | an item exists in my inventory | I edit any of its fields with valid values and save | the updated values are stored and shown in my inventory list |
| AC-015 | I am editing an item | I enter an invalid value such as a negative minimum stock | the change is rejected and the field is flagged |

### US-006: Choose from predefined lists or add custom values

**Priority:** high

> As a user, I want to pick category, unit and storage location from sensible defaults or add my own, so that data entry is fast but still flexible for my kitchen.

| ID | Given | When | Then |
|---|---|---|---|
| AC-016 | I am setting category, unit or storage location | I open the selector | I see sensible predefined options (for storage location at least Fridge, Freezer and Pantry) |
| AC-017 | none of the predefined options fit | I add a custom value | the custom value is saved to my account and becomes available for selection on future items |

### US-007: Search and filter inventory

**Priority:** high

> As a user, I want to search by name and filter my inventory, so that I can find items quickly even with low-hundreds of items.

| ID | Given | When | Then |
|---|---|---|---|
| AC-018 | I have items in my inventory | I type part of an item name into the search box | the list narrows to items whose name matches the search text |
| AC-019 | I have items in my inventory | I filter by category, storage location or stock status (such as low stock) | only items matching the selected filter are shown |
| AC-020 | a search or filter returns no matches | the results are displayed | a clear empty state explains that nothing matched |

### US-008: Archive and restore items

**Priority:** medium

> As a user, I want to archive items I no longer stock without losing their history, so that my active views stay clean while past records remain.

| ID | Given | When | Then |
|---|---|---|---|
| AC-021 | an active item exists | I archive it | it is hidden from the active inventory list but its stock transaction history is retained and not deleted |
| AC-022 | an item is archived | I view the archived items and restore one | it returns to my active inventory with its details and history intact |

## EPIC-003: Stock Transactions and History

Record purchases, consumption, waste and adjustments against items. Stock changes run inside database transactions, prevent negative stock and reject invalid quantities, and a full transaction history is kept and viewable on the Stock Activity screen.

### US-009: Record a stock transaction

**Priority:** critical

> As a user, I want to record purchases, consumption, waste and adjustments, so that my on-hand stock balance stays accurate.

| ID | Given | When | Then |
|---|---|---|---|
| AC-023 | an item exists in my inventory | I record a purchase of a valid quantity | the item's on-hand quantity increases by that amount and the change is saved as a single transaction |
| AC-024 | an item has stock on hand | I record a consumption, waste or adjustment with a valid quantity | the on-hand quantity changes accordingly and a transaction is recorded with its type |
| AC-025 | I record any stock change | it is saved | it is written inside a database transaction so the balance and the history entry are both saved or neither is |

### US-010: Prevent negative stock and invalid quantities

**Priority:** critical

> As a user, I want the app to reject impossible stock changes, so that my balances can never go negative or be corrupted by bad input.

| ID | Given | When | Then |
|---|---|---|---|
| AC-026 | an item has a given on-hand quantity | I try to record a consumption or waste larger than what is on hand | the change is rejected, the balance is unchanged and I am told there is not enough stock |
| AC-027 | I am recording any stock change | I enter a zero, negative or non-numeric quantity | the change is rejected with a validation message and nothing is saved |

### US-011: View stock activity history

**Priority:** high

> As a user, I want to see a full history of stock changes, so that I can understand how my balances got to where they are.

| ID | Given | When | Then |
|---|---|---|---|
| AC-028 | I have recorded stock transactions | I open the Stock Activity screen | I see each transaction with its item, type, quantity and date, most recent first |
| AC-029 | I have never recorded a stock transaction | I open the Stock Activity screen | a clear empty state is shown instead of a blank table |

## EPIC-004: Batch-Level Expiry Tracking

Items support multiple batches with different expiry dates. The app highlights expired items and items expiring within 7 days and suggests using the earliest-expiring valid batch first. Assumption: expiry alerts are in-app only (dashboard/indicators), with no email or push notifications in v1.

### US-012: Track stock in batches with expiry dates

**Priority:** high

> As a user, I want to hold stock of an item in separate batches each with its own expiry date, so that I can track multiple purchases of the same item accurately.

| ID | Given | When | Then |
|---|---|---|---|
| AC-030 | an item exists | I record a purchase with an expiry date | a batch is created or increased for that item with that expiry date |
| AC-031 | an item has stock across several batches | I view the item | I see its batches with their individual quantities and expiry dates |

### US-013: Suggest earliest-expiring batch first

**Priority:** high

> As a user, I want the app to point me to the batch that expires soonest, so that I use food before it goes off and reduce waste.

| ID | Given | When | Then |
|---|---|---|---|
| AC-032 | an item has more than one valid (unexpired) batch | I record consumption of that item | the app suggests drawing from the earliest-expiring valid batch first |

### US-014: Highlight expired and soon-to-expire items

**Priority:** high

> As a user, I want clear in-app highlighting of expired items and items expiring within 7 days, so that I notice them before they are wasted.

| ID | Given | When | Then |
|---|---|---|---|
| AC-033 | an item has a batch whose expiry date has passed | I view that item or the dashboard | it is highlighted as expired |
| AC-034 | an item has a batch expiring within the next 7 days | I view that item or the dashboard | it is highlighted as expiring soon |
| AC-035 | expiry status changes as dates pass | I next view the app | the highlights reflect the current date without any email or push notification being sent |

## EPIC-005: Shopping List

Shopping list that suggests items below minimum stock, supports manual additions, quantity changes and marking items as purchased. Marking an item purchased updates inventory exactly once (no duplicate entries). Assumption: entering a shopping-list purchase creates a corresponding stock purchase transaction so inventory updates exactly once.

### US-015: See suggested items below minimum stock

**Priority:** high

> As a user, I want the shopping list to suggest items that are below their minimum stock, so that I know what to buy without checking every item.

| ID | Given | When | Then |
|---|---|---|---|
| AC-036 | an item's on-hand quantity is below its minimum stock | I open the shopping list | that item is suggested for purchase |
| AC-037 | no items are below minimum stock and I have added nothing manually | I open the shopping list | a clear empty state is shown |

### US-016: Add and adjust shopping-list entries

**Priority:** medium

> As a user, I want to add items manually and change their quantities, so that my shopping list reflects what I actually plan to buy.

| ID | Given | When | Then |
|---|---|---|---|
| AC-038 | I am on the shopping list | I add an item manually with a quantity | it appears on the list with that quantity |
| AC-039 | an entry is on my shopping list | I change its quantity to a valid value | the updated quantity is saved; a zero or negative quantity is rejected |

### US-017: Mark a shopping-list item as purchased

**Priority:** critical

> As a user, I want to mark an item purchased and have my inventory updated once, so that buying something adds stock without creating duplicate entries.

| ID | Given | When | Then |
|---|---|---|---|
| AC-040 | an item is on my shopping list | I mark it purchased and confirm | a single stock purchase transaction is recorded, the item's on-hand quantity increases by the purchased amount exactly once, and the entry is cleared from the active list |
| AC-041 | I have already confirmed a purchase for an entry | the confirmation is submitted again (for example a double-click or retry) | the inventory is not updated a second time and no duplicate stock transaction is created |

## EPIC-006: Dashboard Overview

Dashboard showing total items, low-stock items, items expiring soon, expired items and recent stock activity, so the user gets an at-a-glance view of their kitchen.

### US-018: View kitchen summary metrics

**Priority:** high

> As a user, I want a dashboard summarising my inventory status, so that I can see at a glance what needs attention.

| ID | Given | When | Then |
|---|---|---|---|
| AC-042 | I have inventory items | I open the dashboard | I see the total number of active items, the count below minimum stock, the count expiring within 7 days and the count of expired items, each reflecting my current data |
| AC-043 | I have recorded stock transactions | I open the dashboard | I see a recent stock activity summary of my latest transactions |
| AC-044 | my account has no items yet | I open the dashboard | a clear empty state invites me to add my first item instead of showing zero-filled widgets with no guidance |

## EPIC-007: User Interface and Experience

Clean, minimal teal-and-neutral palette with light and dark modes; navigation for Dashboard, Inventory, Stock Activity, Shopping List and Settings; compact tables on desktop and readable lists on mobile; clear empty, loading, error and success states throughout.

### US-019: Switch between light and dark mode

**Priority:** medium

> As a user, I want to use the app in light or dark mode, so that it is comfortable to read in different lighting.

| ID | Given | When | Then |
|---|---|---|---|
| AC-045 | I am using the app | I switch between light and dark mode in Settings | the teal-and-neutral theme updates immediately and my preference persists on my next visit |

### US-020: Use the app across devices

**Priority:** high

> As a user, I want a responsive layout, so that the app is usable on both desktop and mobile.

| ID | Given | When | Then |
|---|---|---|---|
| AC-046 | I am on a desktop-width screen | I view inventory or stock activity | data is shown in compact tables |
| AC-047 | I am on a mobile-width screen | I view the same data | it is shown as readable lists rather than cramped tables |
| AC-048 | I open the app | I navigate | I can reach Dashboard, Inventory, Stock Activity, Shopping List and Settings |

### US-021: See clear empty, loading, error and success states

**Priority:** medium

> As a user, I want clear feedback for every state of a screen, so that I always know what is happening.

| ID | Given | When | Then |
|---|---|---|---|
| AC-049 | a screen is fetching data | the data has not yet arrived | a loading state is shown |
| AC-050 | an action succeeds, such as saving an item or recording a transaction | it completes | a success state or confirmation is shown |
| AC-051 | an action fails, such as a rejected quantity or a network error | it fails | a clear error state explains what went wrong without losing my entered data |

## EPIC-008: Platform, Data Setup and Delivery

Non-functional delivery requirements. Assumption (starting position for the stack screen): React + TypeScript frontend, FastAPI backend, PostgreSQL database and REST APIs. Deliverables include database migrations, sample data, automated tests for critical workflows, environment variable examples and a README with local setup instructions. Assumptions: scale target is single-user home use (tens to low-hundreds of items) with no bulk import/export in v1; no payments or subscriptions.

### US-022: Set up and run the app locally

**Priority:** high

> As a developer setting up the project, I want migrations, sample data, environment variable examples and a README, so that I can run the app locally and verify it works.

| ID | Given | When | Then |
|---|---|---|---|
| AC-052 | a fresh checkout of the project | I follow the README and run the database migrations | the schema for users, items, batches, stock transactions and shopping-list entries is created |
| AC-053 | the database is migrated | I load the provided sample data | a representative inventory with batches, transactions and shopping-list entries is available to explore |
| AC-054 | I need configuration values | I read the environment variable example file | every required variable is listed with placeholder values in angle brackets (such as <database-password>) and no real credentials |

### US-023: Confirm the technology and commercial assumptions

**Priority:** medium

> As a stakeholder reviewing requirements, I want the stack, auth and no-payment assumptions stated explicitly, so that I can confirm or correct them before build.

| ID | Given | When | Then |
|---|---|---|---|
| AC-055 | I review the requirements | I read the platform assumptions | it states React + TypeScript, FastAPI, PostgreSQL and REST APIs as a starting position open to change |
| AC-056 | I review the requirements | I read the commercial assumptions | it states there are no payments, billing or subscriptions and that the per-item cost field is informational only |

### US-024: Automated tests for critical workflows

**Priority:** high

> As a developer, I want automated tests covering the critical workflows, so that stock accuracy, isolation and single-update purchases stay correct as the code changes.

| ID | Given | When | Then |
|---|---|---|---|
| AC-057 | the test suite is run | it executes | it covers recording stock changes with negative-stock prevention, per-user data isolation and marking a shopping-list item purchased updating inventory exactly once |
<!-- sdlc:auto:end epics -->
