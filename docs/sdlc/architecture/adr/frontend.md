<!-- sdlc:auto:start adr -->
# ADR-0001: Use React 19 for Frontend

Status: Accepted  
Date: 2026-12-18

## Context and Problem Statement

Which Frontend technology does the project use? Decided in architecture v1.

## Considered Options

- React 19
- Vue
- Svelte

## Decision Outcome

Chosen option: React 19, because Named in the approved stack. Built as a React 19 + TypeScript SPA (Vite) whose component model makes the repeated pieces -- inventory rows, dashboard metric cards, stock-activity history and shopping-list items -- reusable across the five screens, with light/dark teal theming and clear empty/loading/error/success states.

## Consequences

A SPA needs its own auth-guard and token handling since it is a separate origin from the API; this is handled with an Authorization: Bearer token read from VITE_API_BASE_URL-configured calls. Responsive table-to-list switching is done with CSS/layout rather than a heavy grid library.
<!-- sdlc:auto:end adr -->