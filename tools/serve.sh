#!/usr/bin/env bash
# Локальное превью «Оракула». Запуск: bash tools/serve.sh  →  открой http://localhost:8800
# Вне артефакта (здесь нет CSP) страница сама пытается тянуть живой ТАСС через CORS-прокси.
cd "$(dirname "$0")/../src" || exit 1
echo "ОРАКУЛ → http://localhost:8800  (Ctrl+C чтобы остановить)"
python3 -m http.server 8800
