@echo off
cd /d "%~dp0"

if not exist ".venv\" uv sync

docker compose up -d --wait db
uv run fastapi dev app/main.py