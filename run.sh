#!/usr/bin/env bash
set -e

# Виртуальное окружение (опционально, но рекомендовано)
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

# Запуск сервера: слушаем 0.0.0.0, чтобы работало и на Android/Termux, и на хостинге
exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}"