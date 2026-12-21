#!/usr/bin/env bash
# Exécute les contrôles de conception dans plusieurs fuseaux horaires.
set -u
cd "$(dirname "$0")"
status=0
for tz in Europe/Paris America/New_York Pacific/Auckland UTC; do
  echo "──── TZ=$tz"
  TZ=$tz node conception-checks.mjs || status=1
done
exit $status
