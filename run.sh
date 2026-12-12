#!/bin/sh
set -eu
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
    exec python3 -m src.main "$@"
fi
exec python -m src.main "$@"
