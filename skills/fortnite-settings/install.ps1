# Installs the fortnite-settings skill for the current user (Windows).
$ErrorActionPreference = "Stop"
$dest = Join-Path $HOME ".agents\skills\fortnite-settings"
New-Item -ItemType Directory -Force -Path (Join-Path $dest "references") | Out-Null
Copy-Item (Join-Path $PSScriptRoot "SKILL.md") $dest -Force
Copy-Item (Join-Path $PSScriptRoot "references\profile-template.md") (Join-Path $dest "references") -Force
Write-Host "Installed to $dest"
