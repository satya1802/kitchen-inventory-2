<!-- sdlc:auto:start adr -->
# ADR-0003: Use PostgreSQL 16 for Database

Status: Accepted  
Date: 2026-12-18

## Context and Problem Statement

Which Database technology does the project use? Decided in architecture v1.

## Considered Options

- PostgreSQL 16
- MySQL
- SQLite

## Decision Outcome

Chosen option: PostgreSQL 16, because Named in the approved stack. Its strong transactional guarantees enforce correct stock balances, non-negative stock and exactly-once shopping-list purchases, and its relational tables cleanly model users, items, batches, stock transactions and shopping-list entries. SELECT ... FOR UPDATE provides the row locking the stock paths need.

## Consequences

A managed RDS instance costs more than SQLite for a single home user, but it provides backups and the concurrency/locking guarantees the stock rules depend on. citext is used for case-insensitive unique emails.
<!-- sdlc:auto:end adr -->