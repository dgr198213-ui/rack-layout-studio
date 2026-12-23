#!/usr/bin/env bash
set -euo pipefail

: "${DEPLOY_HOST:?Falta DEPLOY_HOST}"
: "${DEPLOY_USER:?Falta DEPLOY_USER}"
: "${DEPLOY_PATH:?Falta DEPLOY_PATH}"
: "${DEPLOY_REF:?Falta DEPLOY_REF}"

ssh -o StrictHostKeyChecking=no "${DEPLOY_USER}@${DEPLOY_HOST}" bash -s -- "${DEPLOY_PATH}" "${DEPLOY_REF}" <<'REMOTE'
set -euo pipefail
DEPLOY_PATH="$1"
DEPLOY_REF="$2"
cd "$DEPLOY_PATH"
git fetch origin "$DEPLOY_REF"
git checkout "$DEPLOY_REF"
git reset --hard "origin/$DEPLOY_REF"
docker compose up -d --build --remove-orphans
docker image prune -f
REMOTE
