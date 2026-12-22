#!/bin/sh
# Installs the fortnite-drop-spot skill for the current user (macOS or Linux).
set -eu
src=$(cd "$(dirname "$0")" && pwd)
dest="$HOME/.agents/skills/fortnite-drop-spot"
mkdir -p "$dest/references" "$dest/scripts"
cp "$src/SKILL.md" "$dest/SKILL.md"
cp "$src"/references/*.md "$dest/references/"
cp "$src"/scripts/*.py "$dest/scripts/"
echo "Installed to $dest"
