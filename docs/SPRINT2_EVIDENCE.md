# Sprint II execution and capture guide

No screenshots have been taken for Sprint II. The report is a separate working report; add execution pictures beside its matching subsections before Moodle submission. Source-code pictures do not count.

## Start the existing project

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
python tools/configure.py
docker compose up -d --build --wait
docker compose exec users python manage.py seed-demo
```

If `.env` exists, keep it. `configure.py --rotate` replaces the signing key and invalidates old tokens after services restart. Never photograph or commit its contents. Demonstrate only `APP_ENV`, variable names, the safe error for a missing key and old/new token status. Production uses `FAULT_DEMOS=0`. To demonstrate controlled 500/503 failures locally, set `FAULT_DEMOS=1` in `.env` and run `docker compose up -d --wait`; bind ports remain local-only.

Import `postman/Sprint_II.postman_collection.json` and `Sprint_II.postman_environment.json`. Select **Sprint II Local Containers**, execute **00 Login first**, then the nine service folders. These use direct service ports 5101-5109, not the old gateway URL. The complete collection has 81 requests. If login returns 429, wait for Retry-After before retrying.

## Requirements 1-5 for every service

Use the service-specific sections below. Capture each command and actual output, not just the configuration. Include the generated build/package files and their contents; inspect a package with `python -m zipfile -l target/<service>.zip`. After cleanup, rebuild before opening a generated file. Display tests with passed, failed and skipped counts. The report's data tables are already based on real runs, but new screenshots should match the run being described.

### Users - Khaled Kanawati

1. From `services/users`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_users.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build users`; `docker compose up -d users`; `docker compose ps users`; `docker compose logs --tail=10 users`; `docker compose stop users`; `docker compose start users`. Show image, running state, mapping `127.0.0.1:5101 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service users --rows 500 --repeats 10`. Open `artifacts/profiles/users_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `users.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/users.py`. Use the same workload settings before and after.
5. In Postman, capture the **Users** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Khaled Kanawati - Users - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Assets - Hasan Zuelghina

1. From `services/assets`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_assets.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build assets`; `docker compose up -d assets`; `docker compose ps assets`; `docker compose logs --tail=10 assets`; `docker compose stop assets`; `docker compose start assets`. Show image, running state, mapping `127.0.0.1:5102 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service assets --rows 500 --repeats 10`. Open `artifacts/profiles/assets_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `assets.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/assets.py`. Use the same workload settings before and after.
5. In Postman, capture the **Assets** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Hasan Zuelghina - Assets - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Incidents - Mohamad Zuelghina

1. From `services/incidents`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_incidents.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build incidents`; `docker compose up -d incidents`; `docker compose ps incidents`; `docker compose logs --tail=10 incidents`; `docker compose stop incidents`; `docker compose start incidents`. Show image, running state, mapping `127.0.0.1:5103 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service incidents --rows 500 --repeats 10`. Open `artifacts/profiles/incidents_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `incidents.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/incidents.py`. Use the same workload settings before and after.
5. In Postman, capture the **Incidents** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Mohamad Zuelghina - Incidents - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Threats - Khaled Kanawati

1. From `services/threats`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_threats.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build threats`; `docker compose up -d threats`; `docker compose ps threats`; `docker compose logs --tail=10 threats`; `docker compose stop threats`; `docker compose start threats`. Show image, running state, mapping `127.0.0.1:5104 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service threats --rows 500 --repeats 10`. Open `artifacts/profiles/threats_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `threats.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/threats.py`. Use the same workload settings before and after.
5. In Postman, capture the **Threats** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Khaled Kanawati - Threats - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Logs - Hasan Zuelghina

1. From `services/logs`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_logs.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build logs`; `docker compose up -d logs`; `docker compose ps logs`; `docker compose logs --tail=10 logs`; `docker compose stop logs`; `docker compose start logs`. Show image, running state, mapping `127.0.0.1:5105 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service logs --rows 500 --repeats 10`. Open `artifacts/profiles/logs_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `logs.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/logs.py`. Use the same workload settings before and after.
5. In Postman, capture the **Logs** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Hasan Zuelghina - Logs - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Reports - Mohamad Zuelghina

1. From `services/reports`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_reports.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build reports`; `docker compose up -d reports`; `docker compose ps reports`; `docker compose logs --tail=10 reports`; `docker compose stop reports`; `docker compose start reports`. Show image, running state, mapping `127.0.0.1:5106 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service reports --rows 500 --repeats 10`. Open `artifacts/profiles/reports_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `reports.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/reports.py`. Use the same workload settings before and after.
5. In Postman, capture the **Reports** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Mohamad Zuelghina - Reports - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Vulnerabilities - Khaled Kanawati

1. From `services/vulnerabilities`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_vulnerabilities.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build vulnerabilities`; `docker compose up -d vulnerabilities`; `docker compose ps vulnerabilities`; `docker compose logs --tail=10 vulnerabilities`; `docker compose stop vulnerabilities`; `docker compose start vulnerabilities`. Show image, running state, mapping `127.0.0.1:5107 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service vulnerabilities --rows 500 --repeats 10`. Open `artifacts/profiles/vulnerabilities_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `vulnerabilities.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/vulnerabilities.py`. Use the same workload settings before and after.
5. In Postman, capture the **Vulnerabilities** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Khaled Kanawati - Vulnerabilities - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Notifications - Hasan Zuelghina

1. From `services/notifications`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_notifications.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build notifications`; `docker compose up -d notifications`; `docker compose ps notifications`; `docker compose logs --tail=10 notifications`; `docker compose stop notifications`; `docker compose start notifications`. Show image, running state, mapping `127.0.0.1:5108 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service notifications --rows 500 --repeats 10`. Open `artifacts/profiles/notifications_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `notifications.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/notifications.py`. Use the same workload settings before and after.
5. In Postman, capture the **Notifications** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Hasan Zuelghina - Notifications - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

### Playbooks - Mohamad Zuelghina

1. From `services/playbooks`: `pyb --no-venvs build test package`, then `make build test package`. Windows without GNU Make: from the root, build `Dockerfile.tools`, then run `python tools/build_all.py --make` in that container. Show `build.py`, Makefile target names and `target/build.txt`/package contents alongside actual execution output. `install` installs requirements, `build` checks syntax, `test` runs that service's tests, `package` builds its runtime ZIP, and `clean` removes only its generated target directory.
2. From the root: `python -m pytest tests/engineering/test_playbooks.py -v`. Show the controlled fixture, one normal case and one rejected/boundary case. Full suite: `python -m pytest --cov=services --cov=common --cov=db --cov=engineering --cov=app --cov-report=html`.
3. `docker compose build playbooks`; `docker compose up -d playbooks`; `docker compose ps playbooks`; `docker compose logs --tail=10 playbooks`; `docker compose stop playbooks`; `docker compose start playbooks`. Show image, running state, mapping `127.0.0.1:5109 -> 8000`, network and persistent volume. For data persistence, get a record, restart, and get the same record again.
4. `python tools/profile_services.py --service playbooks --rows 500 --repeats 10`. Open `artifacts/profiles/playbooks_before_cpu.txt`, `_after_cpu.txt`, `_before_lines.txt`, `_after_lines.txt` and `playbooks.json`; capture CPU hot functions, expensive lines, RSS measurements and the coverage HTML for `services/playbooks.py`. Use the same workload settings before and after.
5. In Postman, capture the **Playbooks** folder's success, 400, 401, 403, 404, 500 and 503 responses. For 500/503, the `_demo/failure/...` routes are controlled admin-only failures, enabled only for the local demonstration. Do not describe them as accidental production faults. Also show the actual dependency-outage 503 for Reports.

Caption pattern: **Mohamad Zuelghina - Playbooks - Requirement N - operation and observed result**. Show method, full URL, status and response body for API pictures. Hide bearer tokens, passwords and the signing key.

## Requirement 6: nine selected enhancements

### Khaled Kanawati

- **Users / rate limiting:** run repeated login attempts up to LOGIN_LIMIT, capture a permitted login, 429 with Retry-After and a permitted attempt after that wait. Change LOGIN_LIMIT/LOGIN_WINDOW in the users environment and recreate users to demonstrate configurability. A single in-memory limiter protects one process; this is not a distributed quota.
- **Threats / cache:** GET twice and show X-Cache MISS then HIT; create/update/delete a threat and show the next GET is MISS with fresh results. `python tools/benchmark_enhancements.py` generates the measured cache comparison. Cache invalidation uses database triggers and a shared revision counter, while stored cache entries stay process-local.
- **Vulnerabilities / saved items:** POST `/Khaled_Kanawati/vulnerabilities/saved/<id>` as Analyst; GET `/saved`; GET as a different account and show separate results; Employee POST must be 403; DELETE `/saved/<id>` then GET again. Missing IDs return 404 and repeated saves do not duplicate rows.

### Hasan Zuelghina

- **Assets / secure configuration:** show a production start without SECRET_KEY is rejected; generate a key without displaying it. Log in, call Assets, run `python tools/configure.py --rotate`, recreate containers, show the old token is 401, then log in again and show 200. `APP_ENV=production` requires a key of at least 32 characters. Rotation requires coordinated restart; it does not provide a grace period.
- **Logs / database indexing:** `python tools/benchmark_enhancements.py`; show the actual `logs WHERE user_id=? ORDER BY id DESC` query, before/after EXPLAIN plans, 50,000 rows and timings. Open `artifacts/enhancement_benchmarks.json`. Explain selective lookups versus full-list scans and write/storage overhead.
- **Notifications / health and readiness:** GET `/health/live` and `/health/ready` on port 5108. Show the failing-database readiness test: `python -m pytest tests/engineering/test_notifications.py::test_readiness_when_database_fails -v`. This is explicit controlled dependency injection; it is not a claim that the live database failed. The live Reports readiness also demonstrates a real stopped dependency: stop incidents, GET Reports `/health/ready` (503), `/health/live` (200), restart incidents and GET readiness (200).

### Mohamad Zuelghina

- **Reports / circuit breaker:** GET `/Mohamad_Zuelghina/reports/incidents`, then `/reports/dependencies` (closed). Stop incidents, send three failing report calls, view open state, and send one further request to show fail-fast 503. Restart incidents; after BREAKER_COOLDOWN, view half-open, execute a successful report call, view closed. Test suite covers failed half-open and single-probe behavior where applicable. Timeout is DEPENDENCY_TIMEOUT; no stale fallback data is returned.
- **Incidents / API versioning:** GET `/Mohamad_Zuelghina/incidents` and `/v2/Mohamad_Zuelghina/incidents` using the same role. Compare the old array with `{version:2, items:[...]}`. Show missing token 401 on V2 and account scope. Only this read operation has a V2 route; original routes remain supported with no removal date.
- **Playbooks / response recommendations:** create two playbooks with the incident's category, one matching severity. Assign the incident to an Analyst, GET `/Mohamad_Zuelghina/playbooks/recommendations/<incident_id>` and show ranked scores/reasons. Show 403 for an Employee or unassigned Analyst, 404 for an unknown incident, and an empty list for an unmatched category. The rules recommend; they never execute actions automatically.

## Git and report completion

`git show sprint1-final --no-patch`; `git log --graph --oneline --decorate sprint1-final..sprint2`; `git diff --stat sprint1-final..sprint2`. Capture GitHub Sprint I history and Sprint II history. Place both images inside the separate Sprint II report's Git section, with the three full names in shared captions. Do not edit the original Sprint I report.

The brief requests separate Moodle uploads: a text file with all full names and repository link, Sprint II Word report, the original Sprint I Word report, Sprint I Git history image and Sprint II Git history image. The professor's clarification also requires the Git images inside the Sprint II report. Do not upload one ZIP as the whole Moodle submission. The existing Sprint I submission folder currently contains a PDF; locate the exact original Word report for this upload rather than changing its contents.
