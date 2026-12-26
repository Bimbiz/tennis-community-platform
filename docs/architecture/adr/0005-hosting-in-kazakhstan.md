# ADR 0005: Hosting on one server in Kazakhstan

**Status:** Proposed, December 2026. The provider has to be chosen before the pilot (milestone 5)  
**Drivers:** Law of the Republic of Kazakhstan No. 94-V (see `docs/requirements/standards-check.md`), NFR-01, NFR-05, NFR-15, risks 8 and 17

## Context

For the pilot the system will store names, emails, contacts and match history of real people. According to our standards check, databases with personal data have to be located in Kazakhstan. The budget is small: we pay ourselves. The load is low: 30 concurrent users.

## Options

| Option | For | Against |
|---|---|---|
| **Virtual server in a Kazakhstan data centre, Docker Compose** | Meets the storage rule; the same containers as in development; fixed monthly price | We install updates, HTTPS and backups ourselves |
| Managed platform abroad (for example an EU region) | Least work, automatic backups | Conflicts with the storage rule for personal data |
| University server or our own computer | Free | No guarantee of access and power; a public address may not be available |

## Decision

One virtual server in Kazakhstan with three containers: reverse proxy with HTTPS, backend, PostgreSQL. Backups stay in the same country. Until it is rented, we work only locally and with generated data.

**Requirements for the provider:** data centre in Kazakhstan confirmed in writing, at least 2 CPU cores, 4 GB of memory and 40 GB of disk, monthly payment, snapshots or space for backups.

## Consequences

- Good: no personal data leaves the country, and the deployment is the same as the local setup.
- Bad: administration takes our time (included in task E21).
- Bad: push notifications go through Google and Apple, so they must not contain personal data.
- Cost: catalogue prices for 4 GB servers in Kazakhstan are about 14,300 to 31,200 tenge a month (December 2026), see risk 17. The price is checked with the provider before ordering.

**Open question for the supervisor:** may a small pilot start before the project is entered in any register of personal data processors?

**Links:** `../deployment-diagram.md`, `docs/project-management/project-risks-and-dependencies.md`
