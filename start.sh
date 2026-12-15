#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

echo "Starting Medical Image Analysis (docker compose)..."
docker compose up --build "$@"
