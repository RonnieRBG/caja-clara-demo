#!/usr/bin/env bash
set -o errexit
python manage.py poner_al_dia
exec gunicorn cajaclara.wsgi --bind "0.0.0.0:${PORT:-8000}" --workers 1 --threads 4 --timeout 120 --access-logfile -
