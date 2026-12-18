<!-- sdlc:auto:start adr -->
# ADR-0002: Use FastAPI 0.115 for Backend

Status: Accepted  
Date: 2026-12-18

## Context and Problem Statement

Which Backend technology does the project use? Decided in architecture v1.

## Considered Options

- FastAPI 0.115
- Django REST Framework
- Flask

## Decision Outcome

Chosen option: FastAPI 0.115, because Named in the approved stack. Its Pydantic request validation rejects zero/negative/non-numeric quantities at the edge before they reach the data, and it generates REST docs automatically to help wire and test the frontend. Stock changes run inside explicit PostgreSQL transactions in the service layer to prevent negative stock.

## Consequences

Being async-first, blocking DB work must use proper session handling; the single-user-home scale keeps this simple. Auth and session revocation are implemented in-app as opaque tokens rather than relying on a framework-provided cookie session.
<!-- sdlc:auto:end adr -->