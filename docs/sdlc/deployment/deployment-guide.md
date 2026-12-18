# Deployment Guide

> Maintained by QuorQ AI SDLC. Text between `sdlc:auto` markers is regenerated; anything outside them is yours and is kept.

<!-- sdlc:auto:start how-it-deploys -->
Pushes to `main` run `.github/workflows/deploy.yml`, which builds the API image (if there is a backend) and deploys the SPA to AWS Amplify. Commits touching only `docs/sdlc/**` don't deploy. Deployments can also be started from the platform's Deployment tab.
<!-- sdlc:auto:end how-it-deploys -->

<!-- sdlc:auto:start environments -->
| Name | Service | Runtime | Scaling | Environment |
|---|---|---|---|---|
| SPA Static Hosting | Amazon S3 + CloudFront | Static React 19 build (Vite) | CDN edge cache, no servers to scale | dev |
| API Service | AWS App Runner (container) | Python 3.12 FastAPI 0.115 on Uvicorn | 1 small instance, auto-scale to a few on CPU (single-user home scale) | dev |
| Database | Amazon RDS for PostgreSQL | PostgreSQL 16 | Single small instance with automated backups | dev |
<!-- sdlc:auto:end environments -->

<!-- sdlc:auto:start live -->
_Not deployed yet._
<!-- sdlc:auto:end live -->

<!-- sdlc:auto:start topology -->
```mermaid
graph LR
  n_SPA_Static_Hosting["SPA Static Hosting<br/>Amazon S3 + CloudFront"]
  n_API_Service["API Service<br/>AWS App Runner (container)"]
  n_Database["Database<br/>Amazon RDS for PostgreSQL"]
  n_SPA_Static_Hosting -->|"HTTPS"| n_API_Service
  n_API_Service -->|"TLS/PostgreSQL wire protocol"| n_Database
```
<!-- sdlc:auto:end topology -->
