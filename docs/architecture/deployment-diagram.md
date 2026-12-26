# Deployment Diagram

**Task:** ATC-40 (PA2)  
**Source format:** Mermaid (editable source below). Export: `deployment-diagram.png`.  
**Status:** target deployment for the pilot and the final version. The hosting provider is chosen in the hosting ADR; the diagram shows the constraint from the standards check that personal data are stored in Kazakhstan.

## Purpose

Shows where each part of the system runs, how the parts communicate and where personal data are stored. It supports the privacy and response-time concerns (NFR-01, NFR-05, NFR-08, NFR-15) and the national storage requirement in `docs/requirements/standards-check.md`.

```mermaid
flowchart TB
    subgraph Phone["Player or organizer phone (Android, iOS)"]
        App["Flutter app"]
        Secure["Secure storage<br/>(Keychain / Keystore): tokens"]
        Cache["Drift cache (optional):<br/>no tokens or passwords"]
        App --- Secure
        App --- Cache
    end

    subgraph KZ["Server in a Kazakhstan data centre"]
        Proxy["Reverse proxy<br/>(TLS termination)"]
        API["Backend container<br/>FastAPI modular monolith"]
        DB[("PostgreSQL container<br/>personal data, ratings")]
        Backup[("Daily backups<br/>same country")]
        Proxy --> API
        API --> DB
        DB -. backup .-> Backup
    end

    subgraph Ext["External services"]
        Push["Push notification service<br/>(FCM / APNs)"]
        Mail["Email service<br/>(SMTP)"]
    end

    subgraph Dev["Development"]
        GH["GitHub repository"]
        CI["GitHub Actions CI:<br/>tests on every pull request"]
        GH --> CI
    end

    App -- "HTTPS, REST/JSON, JWT" --> Proxy
    API -- "HTTPS: event only,<br/>no profile data" --> Push
    API -- "SMTP over TLS:<br/>verification, reset" --> Mail
    Push -. notification .-> App
    CI -. "build and deploy<br/>(M6)" .-> API
```

## Elements

| Node | Runs | Notes |
|---|---|---|
| Phone | Flutter app | Tokens only in platform secure storage (NFR-20); optional Drift cache never holds secrets |
| Reverse proxy | Nginx or the provider's load balancer | Terminates HTTPS (NFR-05) |
| Backend container | FastAPI application with all modules | One process, so a confirmed result and the rating update share one transaction |
| PostgreSQL container | Database | Holds all personal data; located in Kazakhstan with its backups (standards check) |
| Backups | Daily dump | Used in the restore rehearsal (NFR-15) |
| Push and email services | External providers | Receive only the minimum needed: a device token and a short message, or an email address for verification and reset |
| GitHub Actions | CI | Runs the automated tests on each pull request (NFR-17); deployment is added in milestone 6 |

During development, both members run the backend and the database locally with Docker Compose; no real personal data are used outside the Kazakhstan server.

## Alternatives considered

| Option | Why not chosen |
|---|---|
| Managed cloud in another country (for example an EU region) | Conflicts with the national storage requirement for personal data |
| Serverless functions | Splits the transaction between confirmation and rating update; adds cold-start delay against NFR-01 |
| Separate database server | Not needed for 30 concurrent users; one VPS with two containers is enough and cheaper |

## Link to implementation

A `docker-compose.yml` file (task E5 of the plan) will define the backend and database containers used both locally and on the server. The CI workflow (ATC-49) is in `.github/workflows/`. The hosting provider and the exact server size are recorded in the hosting ADR.
