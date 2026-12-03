# Security Incident Detection and Response Backend

## Sprint II

Work continues in the existing services on branch `sprint2`. Tag `sprint1-final` preserves the original source at `d90bcaf7c23370fb35c837344a5e4d27df54f253`. The original Sprint I report is separate and unchanged.

Repository: https://github.com/KhaledKanawati/KhaledKanawati_HasanZuelghina_MohamadZuelghina_435L

### Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
python tools/configure.py
docker compose up -d --build --wait
docker compose exec users python manage.py seed-demo
```

Keep an existing `.env`; use `--rotate` only when replacing the key deliberately. The seed accounts are admin, analyst, employee and auditor, with password `DemoPass123!`; they are local demonstration accounts. Secrets never belong in the image or Git. Ports 5101-5109 bind to localhost, in the service order below. Compose uses a shared persistent SQLite volume and a private Docker network. Stop containers using `docker compose down`; do not add `-v` unless deliberately removing demo data.

Stop Compose before a native run because both use ports 5101-5109. For a native run, set the same SECRET_KEY for all services and use `python serve.py`. The original gateway remains on 5000. `python app.py` runs the combined application. The containers use Waitress; the native multiprocess demonstration uses Flask's local server.

### Tests and profiling

```powershell
python -m pytest -q --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html
python tools/build_all.py
python tools/profile_services.py --rows 500 --repeats 10
python tools/benchmark_enhancements.py
```

Per-service build files are beside each module, e.g. `services/users/build.py`, `Makefile` and `Dockerfile`. From that directory run `pyb --no-venvs build test package` and `make build test package`. Install target adds development dependencies, build checks syntax, test runs that service suite, package produces a runnable runtime ZIP, clean removes its generated target. On Windows without GNU Make, `Dockerfile.tools` supplies the Make toolchain:

```powershell
docker build -f Dockerfile.tools -t security-build-tools:sprint2 .
docker run --rm --mount "type=bind,source=YOUR_ABSOLUTE_PROJECT_PATH,target=/app" security-build-tools:sprint2 python tools/build_all.py --make
```

### Service ownership and enhancements

| Port | Service | Owner | Enhancement |
| --- | --- | --- | --- |
| 5101 | Users | Khaled Kanawati | Login rate limiting |
| 5102 | Assets | Hasan Zuelghina | Secure configuration and key rotation |
| 5103 | Incidents | Mohamad Zuelghina | Compatible V2 read route |
| 5104 | Threats | Khaled Kanawati | Bounded cache with database revision invalidation |
| 5105 | Logs | Hasan Zuelghina | Query indexes and measured query plans |
| 5106 | Reports | Mohamad Zuelghina | Dependency circuit breaker |
| 5107 | Vulnerabilities | Khaled Kanawati | Private saved items |
| 5108 | Notifications | Hasan Zuelghina | Liveness and dependency readiness |
| 5109 | Playbooks | Mohamad Zuelghina | Explained response recommendations |

### Evidence and Postman

Import `postman/Sprint_II.postman_collection.json` and its matching environment. Run Login first. The 81 cases use direct service ports; the Sprint I collections continue using the gateway. For controlled admin-only 500/503 requests, set `FAULT_DEMOS=1` locally and recreate containers; leave it 0 in production. A normal dependency timeout also produces 503. Errors have `status` and `message`; unexpected 500 bodies exclude internal exception details.

`python tools/run_sprint2_http.py` records actual HTTP results with login tokens/passwords redacted. `python tools/demo_enhancements.py` demonstrates live cache changes, ownership, versioning, circuit transitions, persistence, key rotation and throttling; it stops/restarts local demo containers and rotates the demo key. It is for the isolated Compose dataset. Wait for Retry-After if the login quota was exhausted.

`artifacts/` holds regenerated build, profiling and coverage outputs and is ignored by Git. Reviewed text/JSON execution records are in `docs/sprint2_results/`. `docs/SPRINT2_EVIDENCE.md` provides the capture commands and required captions. No Sprint II screenshots are included yet. Add execution pictures next to their explanations in the separate Word report before submission. Do not replace them with code screenshots or transcripts alone.

### Structure

```text
app.py, common.py, db.py, engineering.py, runtime.py, serve.py
build_support.py, compose.yaml, Dockerfile.tools
services/<service>.py                  existing service code
services/<service>/{build.py,Makefile,Dockerfile}
services/{saved,recommendations}.py    small new features
postman/                              Sprint I and Sprint II imports
tests/engineering/test_<service>.py    isolated Sprint II suites
tools/                                builds, measurements and demonstrations
docs/                                 API reference, report and capture guide
data/schema.sql                       original tables plus Sprint II additions
```

Lists retain their original Sprint I response shape. Live roles are checked on every request, even when threats are cached. In-memory quotas and breakers are process-local. SQLite on a shared local volume suits this lab; it is not a distributed database. No unsupported scalability or universal speedup is claimed.

### Report capture layout

The separate report follows the earlier report format, with service route tables, full-size labelled image spaces and a linked capture index. `docs/Sprint_II_Capture_Plan.json` lists 486 reserved panels, including all 67 business operations and their relevant positive/error cases. See `docs/SPRINT2_CAPTURE_LAYOUT.md`. These are empty placeholders for fresh Sprint II screenshots, not completed evidence. The additional space does not change the original Sprint I report.
