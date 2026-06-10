# Deployment Guide

RAHI Fitness Centre is a self-contained CLI. "Deployment" therefore means **packaging and
distributing** the application, and optionally pointing it at a managed database.

## Option A — Install from source

```bash
git clone https://github.com/aashishbharti04/rahi-fitness-centre.git
cd rahi-fitness-centre
pip install .
fitness-centre
```

## Option B — Build and distribute a wheel

```bash
pip install build
python -m build              # creates dist/*.whl and dist/*.tar.gz
```

Distribute the wheel and install it anywhere:

```bash
pip install rahi_fitness_centre-1.0.0-py3-none-any.whl
fitness-centre
```

## Option C — Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir .
# SQLite data is stored in a mounted volume so it persists across runs.
VOLUME ["/data"]
ENV SQLITE_PATH=/data/fitness_centre.db
ENTRYPOINT ["fitness-centre"]
```

Build & run:

```bash
docker build -t rahi-fitness-centre .
docker run -it -v fitness_data:/data rahi-fitness-centre
```

## Database configuration in production

### SQLite (simple, single-host)
Set `SQLITE_PATH` to a persistent, backed-up location:

```bash
export DB_BACKEND=sqlite
export SQLITE_PATH=/var/lib/fitness/fitness_centre.db
```

### MySQL (multi-user / managed)
```bash
pip install ".[mysql]"
export DB_BACKEND=mysql
export MYSQL_HOST=your-db-host
export MYSQL_PORT=3306
export MYSQL_USER=fitness_app        # a dedicated, least-privilege user
export MYSQL_PASSWORD=...            # inject via your secrets manager
export MYSQL_DATABASE=fit_project
fitness-centre
```

Tables are created automatically on first run (`CREATE TABLE IF NOT EXISTS`).

## Production checklist

- [ ] Secrets provided via environment/secret manager — **never** committed.
- [ ] Dedicated, least-privilege MySQL user (not `root`).
- [ ] Database file/host on persistent, backed-up storage.
- [ ] Running on a supported, patched Python (3.9+).
- [ ] `.env` excluded from images and version control.
- [ ] CI green (`ruff`, `pytest`, build) before release.

## Releasing a new version

1. Bump the version in `pyproject.toml` **and** `src/fitness_centre/__init__.py`.
2. Update `CHANGELOG.md`.
3. Tag the release: `git tag v1.x.y && git push --tags`.
4. CI builds and uploads the distribution artifacts.
