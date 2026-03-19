#!/bin/sh
set -e

echo "Waiting for PostgreSQL to be ready..."
until python - <<'EOF'
import os, psycopg2
try:
    psycopg2.connect(os.environ["DATABASE_URL"]).close()
    print("PostgreSQL is ready.")
except Exception:
    raise SystemExit(1)
EOF
do
    echo "  ...not ready yet, retrying in 2s"
    sleep 2
done

echo "Running Alembic migrations..."
alembic upgrade head

echo "Seeding database..."
python -m app.seed

echo "Starting application..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
