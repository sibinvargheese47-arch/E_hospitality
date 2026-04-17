#!/usr/bin/env bash
# ════════════════════════════════════════════════
#  E-Hospitality — One-Command Setup & Run
#  Usage:  bash setup.sh
# ════════════════════════════════════════════════

set -e

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║     E-Hospitality — Django Setup         ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# ── 1. Create and activate virtual environment ──
if [ ! -d "venv" ]; then
  echo "→ Creating virtual environment..."
  python3 -m venv venv
fi

source venv/bin/activate
echo "✓ Virtual environment active"

# ── 2. Install dependencies ──
echo "→ Installing Django..."
pip install -r requirements.txt -q
echo "✓ Django installed"

# ── 3. Run migrations ──
echo "→ Running database migrations..."
python manage.py makemigrations accounts core --noinput 2>/dev/null || true
python manage.py migrate --noinput
echo "✓ Database migrated"

# ── 4. Collect static files ──
echo "→ Collecting static files..."
python manage.py collectstatic --noinput -v 0
echo "✓ Static files collected"

# ── 5. Seed demo data ──
echo "→ Seeding demo data..."
python manage.py seed_demo_data

# ── 6. Launch ──
echo ""
echo "╔══════════════════════════════════════════╗"
echo "║  🏥  E-Hospitality is ready!             ║"
echo "║                                          ║"
echo "║  Open:  http://127.0.0.1:8000/          ║"
echo "║                                          ║"
echo "║  Patient  → patient@ehospital.com        ║"
echo "║             Patient@123                  ║"
echo "║  Admin    → admin@ehospital.com          ║"
echo "║             Admin@456                    ║"
echo "║  Doctor   → doctor@ehospital.com         ║"
echo "║             Doctor@789                   ║"
echo "╚══════════════════════════════════════════╝"
echo ""

python manage.py runserver
