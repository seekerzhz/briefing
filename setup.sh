#!/usr/bin/env bash
set -euo pipefail

APP_NAME="Briefing"
PYTHON_MIN_MAJOR=3
PYTHON_MIN_MINOR=13

# ---- Utilities ----
info()  { printf "  [INFO]  %s\n" "$*"; }
ok()    { printf "  [OK]    %s\n" "$*"; }
warn()  { printf "  [WARN]  %s\n" "$*" >&2; }
fatal() { printf "  [FATAL] %s\n" "$*" >&2; exit 1; }

header() {
  printf "\n========================================\n"
  printf "  %s\n" "$1"
  printf "========================================\n"
}

# ---- Pre-flight checks ----
check_python() {
  if ! command -v python3 &>/dev/null; then
    fatal "python3 not found. Install Python $PYTHON_MIN_MAJOR.$PYTHON_MIN_MINOR+ first."
  fi

  local ver
  ver=$(python3 --version 2>&1 | sed -E 's/.* ([0-9]+)\.([0-9]+).*/\1.\2/')
  local major="${ver%.*}"
  local minor="${ver#*.}"

  if (( major < PYTHON_MIN_MAJOR || (major == PYTHON_MIN_MAJOR && minor < PYTHON_MIN_MINOR) )); then
    fatal "Python $PYTHON_MIN_MAJOR.$PYTHON_MIN_MINOR+ required (found $ver)."
  fi
  ok "Python $ver"
}

check_node() {
  if ! command -v node &>/dev/null; then
    warn "node not found. Install Node.js 18+ to run the frontend."
    return 1
  fi
  ok "Node $(node --version)"
}

check_npm() {
  if ! command -v npm &>/dev/null; then
    warn "npm not found. Install npm to install frontend dependencies."
    return 1
  fi
  ok "npm $(npm --version)"
}

check_xelatex() {
  if ! command -v xelatex &>/dev/null; then
    warn "xelatex not found. PDF generation will be disabled."
    info "  Install TeX Live (https://tug.org/texlive) or MiKTeX (https://miktex.org)."
    return 1
  fi
  ok "xelatex found"
}

# ---- Setup steps ----
setup_python_env() {
  header "Python virtual environment"

  if [ -d .venv ]; then
    info "Virtual environment already exists at .venv"
  else
    python3 -m venv .venv
    info "Created .venv"
  fi

  source .venv/bin/activate

  pip install --upgrade pip --quiet
  pip install -r requirements.txt --quiet
  pip install -e . --quiet
  ok "Python dependencies installed"
}

setup_frontend() {
  header "Frontend (npm)"

  if [ ! -d frontend/node_modules ]; then
    (cd frontend && npm install)
    ok "Frontend dependencies installed"
  else
    info "node_modules already exists, skipping"
  fi
}

setup_env_file() {
  header "Environment file"

  if [ -f .env ]; then
    info ".env already exists, keeping as-is"
  else
    cat > .env <<-EOF
# Local development placeholders. Replace these before enabling real providers.
OPENAI_API_KEY=
SMTP_HOST=
SMTP_PORT=587
SMTP_USERNAME=
SMTP_PASSWORD=
EOF
    ok "Created .env from template"
  fi
}

print_summary() {
  header "Setup complete"

  echo "  $APP_NAME is ready to use."
  echo ""
  echo "  Quick start:"
  echo "    source .venv/bin/activate"
  echo "    python main.py --date $(date +%Y-%m-%d)"
  echo ""
  echo "  Frontend dev server:"
  echo "    cd frontend && npm run dev"
  echo ""
  echo "  Run tests:"
  echo "    source .venv/bin/activate && pytest"
  echo ""
}

# ---- Main ----
main() {
  header "$APP_NAME — Setup"

  check_python
  check_node   || true
  check_npm    || true
  check_xelatex || true

  setup_python_env
  setup_env_file

  if command -v npm &>/dev/null; then
    setup_frontend
  fi

  print_summary
}

main
