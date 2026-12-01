# Orbitstack

Spacecraft computing reliability simulation and telemetry analysis workbench.

## Business problem

Engineering teams need to explore how mission assumptions and mitigation strategies affect modelled reliability before commissioning higher-fidelity studies.

## Intended users

Reliability engineers, scientific software developers and technical reviewers.

## Implemented capabilities

Mission planning, fault simulation, component and network models, telemetry ingestion and a Next.js dashboard.

## System architecture

```mermaid
flowchart LR
    UI[Next.js dashboard] --> API[FastAPI routers]
    API --> Mission[Mission and mitigation models]
    API --> Telemetry[Telemetry ingestion]
    API --> ML[Predictive modelling]
    Mission --> DB[(SQLite or PostgreSQL)]
    Telemetry --> DB
    ML --> DB
```

## Technology stack

Python, FastAPI, SQLAlchemy, NumPy, scikit-learn, Next.js, TypeScript and Docker.

## Repository structure

`backend/app/` separates routers, services and persistence. `backend/tests/` contains simulation and service tests. `frontend/src/` contains the dashboard and API client.

## Quick start

From a fresh clone, activate a Python virtual environment before installing dependencies. The terminal examples below use separate shell commands from the same start directory unless the snippet changes directory.

```bash
cd backend
python -m pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
# In a second terminal, from the repository root:
cd frontend
npm ci
npm run dev -- --hostname 127.0.0.1
```

## Reproducible demonstration

Run from the project directory containing the installed source. For the repositories with a nested app, follow the working directory shown in the command.

```bash
cd backend
python -m examples.reliability_demo
```

### Example input and output

The scenario compares Simplex and TMR for 12 nodes in a 90-day deep-space model, holding shielding and workload constant. The run emitted dose 0.300 krad for both variants and model survival values 23.1900 and 13.6300 respectively. The values reflect this model and configuration.

## Testing

Install pytest if your project requirements did not already install it.

```bash
cd backend && python -m pytest -q
# From frontend/ run npm ci && npm run build
```

## Security and privacy

Default CORS origins match the local dashboard. It is a browser policy, and the API accepts trusted local callers. Kernel fault endpoints numerically simulate effects on stored kernel profiles. They do not execute submitted GPU kernels. Keep the API on an isolated workstation because telemetry and simulation calls can change local application state.

## Deployment boundaries

Compose publishes ports on loopback. Set an alphanumeric deployment-local database password before starting it, for example `export ORBITSTACK_DB_PASSWORD="$(openssl rand -hex 24)"`. Set SEED_DEMO_DATA=false to skip initial records for a fresh database. Externally sourced records and independently provided telemetry should retain their own provenance.

## Known limitations

The terminal example is simulated. Startup examples are seeded. Ingested telemetry can be externally supplied. Model assumptions include a simplified environment and component response, and this project has no established mission validation.

## Roadmap

Document model calibration data, confidence intervals, end-to-end authentication and stronger execution isolation.

## License

No standalone license file was found in this checkout.
