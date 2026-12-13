#!/usr/bin/env bash
set -o errexit

python manage.py collectstatic --no-input
python manage.py migrate --no-input

exec gunicorn learning_log.wsgi:application --bind "0.0.0.0:${PORT:-10000}"