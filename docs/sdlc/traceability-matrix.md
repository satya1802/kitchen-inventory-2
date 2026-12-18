# Traceability Matrix

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start legend -->
Built from recorded links, not written by a model: requirement key → plan item (`source_stable_key`) → development ticket (`stable_key`) → the ticket's test steps → the last live deployment that started after the work finished. **AC tests** counts the story's acceptance criteria that have a test case, and those whose test cases all passed in the latest finished E2E run. **Tests** counts the tests written for the story, and **Result** how many last passed, how many failed and when, as of this page's generation; the Documentation tab shows them live.
<!-- sdlc:auto:end legend -->

<!-- sdlc:auto:start matrix -->
| Requirement | Epic | Title | Plan items | Sprint | Design | Code | Commits | Ticket | Test step | Tests | Result | AC tests | Deployed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| US-001 | EPIC-001 | Register a new account | US-001 | 1 | POST /auth/register, api, db, users | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-002 | EPIC-001 | Sign in and sign out | US-002 | 1 | GET /auth/me, POST /auth/login, POST /auth/logout, api, db, sessions, users | — | — | not started | not run | 0 | No tests | 0/4 tested · 0/4 passing | — |
| US-003 | EPIC-001 | Keep each user's data isolated | US-003 | 1 | api, batches, db, items, sessions, shopping_list_entries, stock_transactions, users | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-004 | EPIC-002 | Add an inventory item | US-004 | 2 | GET /items, POST /items, api, db, items, web | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-005 | EPIC-002 | Edit an inventory item | US-005 | 2 | PATCH /items/{id}, api, db, items, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-006 | EPIC-002 | Choose from predefined lists or add custom values | US-006 | 2 | GET /list-values, POST /list-values, api, db, list_values, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-007 | EPIC-002 | Search and filter inventory | US-007 | 2 | GET /items, api, items, web | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-008 | EPIC-002 | Archive and restore items | US-008 | 2 | POST /items/{id}/archive, api, db, items, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-009 | EPIC-003 | Record a stock transaction | US-009 | 3 | POST /items/{id}/transactions, api, batches, db, items, stock_transactions | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-010 | EPIC-003 | Prevent negative stock and invalid quantities | US-010 | 3 | POST /items/{id}/transactions, api, db, items, stock_transactions | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-011 | EPIC-003 | View stock activity history | US-011 | 3 | GET /transactions, api, stock_transactions, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-012 | EPIC-004 | Track stock in batches with expiry dates | US-012 | 4 | GET /items/{id}, POST /items/{id}/transactions, api, batches, db, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-013 | EPIC-004 | Suggest earliest-expiring batch first | US-013 | 4 | GET /items/{id}/consumption-suggestion, api, batches | — | — | not started | not run | 0 | No tests | 0/1 tested · 0/1 passing | — |
| US-014 | EPIC-004 | Highlight expired and soon-to-expire items | US-014 | 4 | GET /dashboard, GET /items/{id}, api, batches, items, web | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-015 | EPIC-005 | See suggested items below minimum stock | US-015 | 5 | GET /shopping-list, api, items, shopping_list_entries, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-016 | EPIC-005 | Add and adjust shopping-list entries | US-016 | 5 | PATCH /shopping-list/{id}, POST /shopping-list, api, db, shopping_list_entries, web | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-017 | EPIC-005 | Mark a shopping-list item as purchased | US-017 | 5 | POST /shopping-list/{id}/purchase, api, db, items, shopping_list_entries, stock_transactions | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-018 | EPIC-006 | View kitchen summary metrics | US-018 | 5 | GET /dashboard, api, batches, items, stock_transactions, web | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-019 | EPIC-007 | Switch between light and dark mode | US-019 | 5 | PATCH /settings, api, users, web | — | — | not started | not run | 0 | No tests | 0/1 tested · 0/1 passing | — |
| US-020 | EPIC-007 | Use the app across devices | US-020 | 6 | web | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-021 | EPIC-007 | See clear empty, loading, error and success states | US-021 | 6 | web | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-022 | EPIC-008 | Set up and run the app locally | US-022, US-022-T1, US-022-T2, US-022-T3, US-022-T4 | 6 | api, batches, db, items, list_values, shopping_list_entries, stock_transactions, users | — | — | not started | not run | 0 | No tests | 0/3 tested · 0/3 passing | — |
| US-023 | EPIC-008 | Confirm the technology and commercial assumptions | US-023 | 6 | — | — | — | not started | not run | 0 | No tests | 0/2 tested · 0/2 passing | — |
| US-024 | EPIC-008 | Automated tests for critical workflows | US-024 | 6 | api, db, items, shopping_list_entries, stock_transactions | — | — | not started | not run | 0 | No tests | 0/1 tested · 0/1 passing | — |
<!-- sdlc:auto:end matrix -->
