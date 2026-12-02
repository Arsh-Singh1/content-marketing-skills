#!/bin/sh
# Copies the shared helpers into every skill that uses them, so each skill works when installed on its own.
set -e
cd "$(dirname "$0")/.."
for d in skills/*/; do
  rm -rf "$d/scripts"
  for f in content.py render.py; do
    if grep -q "scripts/$f" "$d/SKILL.md"; then mkdir -p "$d/scripts"; cp "scripts/$f" "$d/scripts/$f"; fi
  done
done
echo "synced"
