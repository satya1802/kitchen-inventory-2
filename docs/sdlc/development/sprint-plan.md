# Sprint Plan

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start sprints -->
## Sprint 1: Sprint 1

EPIC-001 Account Access and Data Isolation

Capacity: 30 points · Committed: 11

| Key | Type | Title | Points | Role | Depends on |
|---|---|---|---|---|---|
| US-001 | Story | Register a new account | 3 | backend-agent | — |
| US-002 | Story | Sign in and sign out | 3 | backend-agent | US-001 |
| US-003 | Story | Keep each user's data isolated | 5 | security-agent | US-002 |

## Sprint 2: Sprint 2

EPIC-002 Inventory Management

Capacity: 30 points · Committed: 13

| Key | Type | Title | Points | Role | Depends on |
|---|---|---|---|---|---|
| US-004 | Story | Add an inventory item | 3 | backend-agent | US-002 |
| US-005 | Story | Edit an inventory item | 2 | backend-agent | US-004 |
| US-006 | Story | Choose from predefined lists or add custom values | 3 | backend-agent | US-004 |
| US-007 | Story | Search and filter inventory | 3 | backend-agent | US-004 |
| US-008 | Story | Archive and restore items | 2 | backend-agent | US-004 |

## Sprint 3: Sprint 3

EPIC-003 Stock Transactions and History

Capacity: 30 points · Committed: 10

| Key | Type | Title | Points | Role | Depends on |
|---|---|---|---|---|---|
| US-009 | Story | Record a stock transaction | 5 | backend-agent | US-004 |
| US-010 | Story | Prevent negative stock and invalid quantities | 3 | backend-agent | US-009 |
| US-011 | Story | View stock activity history | 2 | backend-agent | US-009 |

## Sprint 4: Sprint 4

EPIC-004 Batch-Level Expiry Tracking

Capacity: 30 points · Committed: 11

| Key | Type | Title | Points | Role | Depends on |
|---|---|---|---|---|---|
| US-012 | Story | Track stock in batches with expiry dates | 5 | backend-agent | US-009 |
| US-013 | Story | Suggest earliest-expiring batch first | 3 | backend-agent | US-012 |
| US-014 | Story | Highlight expired and soon-to-expire items | 3 | frontend-agent | US-012 |

## Sprint 5: Sprint 5

EPIC-005 Shopping List + EPIC-006 Dashboard Overview + EPIC-007 User Interface and Experience

Capacity: 30 points · Committed: 17

| Key | Type | Title | Points | Role | Depends on |
|---|---|---|---|---|---|
| US-015 | Story | See suggested items below minimum stock | 3 | backend-agent | US-004 |
| US-018 | Story | View kitchen summary metrics | 5 | backend-agent | US-004, US-009, US-014 |
| US-016 | Story | Add and adjust shopping-list entries | 2 | backend-agent | US-015 |
| US-017 | Story | Mark a shopping-list item as purchased | 5 | backend-agent | US-016, US-009 |
| US-019 | Story | Switch between light and dark mode | 2 | frontend-agent | US-002 |

## Sprint 6: Sprint 6

Non-functional requirements and validation

Capacity: 30 points · Committed: 24

| Key | Type | Title | Points | Role | Depends on |
|---|---|---|---|---|---|
| US-020 | Story | Use the app across devices | 5 | frontend-agent | US-002, US-004, US-011, US-015, US-018 |
| US-022 | Story | Set up and run the app locally | 8 | devops-agent | — |
| ↳ US-022-T1 | Task | Write database migrations for all entities | — | devops-agent | — |
| ↳ US-022-T2 | Task | Create sample data seed script | — | devops-agent | — |
| ↳ US-022-T3 | Task | Write local-setup README | — | devops-agent | — |
| ↳ US-022-T4 | Task | Add environment variable example file | — | devops-agent | — |
| US-024 | Story | Automated tests for critical workflows | 5 | qa-agent | US-003, US-009, US-010, US-017 |
| US-021 | Story | See clear empty, loading, error and success states | 5 | frontend-agent | US-002, US-004, US-009, US-011, US-015, US-018 |
| US-023 | Story | Confirm the technology and commercial assumptions | 1 | devops-agent | — |

## Unscheduled

_Nothing unscheduled._
<!-- sdlc:auto:end sprints -->
