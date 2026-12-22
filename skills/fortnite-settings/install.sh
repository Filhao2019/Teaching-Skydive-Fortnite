#!/bin/sh
# Installs the fortnite-settings skill for the current user (macOS or Linux).
set -eu
src=$(cd "$(dirname "$0")" && pwd)
dest="$HOME/.agents/skills/fortnite-settings"
mkdir -p "$dest/references"
cp "$src/SKILL.md" "$dest/SKILL.md"
cp "$src/references/profile-template.md" "$dest/references/profile-template.md"
echo "Installed to $dest"
