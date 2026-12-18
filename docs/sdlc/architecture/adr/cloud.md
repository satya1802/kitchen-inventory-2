<!-- sdlc:auto:start adr -->
# ADR-0004: Use AWS for Cloud

Status: Accepted  
Date: 2026-12-18

## Context and Problem Statement

Which Cloud technology does the project use? Decided in architecture v1.

## Considered Options

- AWS
- Azure
- GCP

## Decision Outcome

Chosen option: AWS, because Named in the approved stack. Runs this app comfortably with a container for the FastAPI backend (App Runner), static hosting for the React SPA (S3 + CloudFront) and managed PostgreSQL (RDS). The footprint and cost stay tiny for single-user home use with headroom to grow.

## Consequences

Managed services add a small baseline cost versus a single box, but remove backup and TLS-termination operational burden. The two-origin model (SPA and API on separate hosts) is intentional and shapes the token-based auth.
<!-- sdlc:auto:end adr -->