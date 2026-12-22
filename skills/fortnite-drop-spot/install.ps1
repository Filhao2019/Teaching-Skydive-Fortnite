# Installs the fortnite-drop-spot skill for the current user (Windows).
$ErrorActionPreference = "Stop"
$dest = Join-Path $HOME ".agents\skills\fortnite-drop-spot"
New-Item -ItemType Directory -Force -Path (Join-Path $dest "references"), (Join-Path $dest "scripts") | Out-Null
Copy-Item (Join-Path $PSScriptRoot "SKILL.md") $dest -Force
Copy-Item (Join-Path $PSScriptRoot "references\*.md") (Join-Path $dest "references") -Force
Copy-Item (Join-Path $PSScriptRoot "scripts\*.py") (Join-Path $dest "scripts") -Force
Write-Host "Installed to $dest"
