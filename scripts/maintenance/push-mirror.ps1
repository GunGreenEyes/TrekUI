<#
.SYNOPSIS
  Pushes main and every tag to the read-only mirror, github.com/GunGreenEyes/TrekUI.

.DESCRIPTION
    powershell -File scripts/maintenance/push-mirror.ps1

  The project's home is github.com/mindattic/TrekUI. The mirror is kept for its history and its old web
  addresses: its Pages site forwards every page to mindattic.github.io/TrekUI, and every other workflow
  skips itself there. The push uses the GunGreenEyes gh login's token for this one command only, because
  git's stored credentials for github.com belong to mindattic. The token is never written to the git
  config or the output.
#>
[CmdletBinding()]
param([string]$Account = 'GunGreenEyes', [string]$Repo = 'GunGreenEyes/TrekUI')
$ErrorActionPreference = 'Stop'
Set-Location (Resolve-Path (Join-Path $PSScriptRoot '../..'))
$token = (& gh auth token --user $Account).Trim()
if (-not $token) { throw "no gh login for $Account (gh auth login)" }
$url = "https://x-access-token:$token@github.com/$Repo.git"
foreach ($refs in @('main', '--tags')) {
    & git -c credential.helper= push -q $url $refs 2>&1 | ForEach-Object { "$_".Replace($token, '***') }
    if ($LASTEXITCODE -ne 0) { throw "push $refs to $Repo failed" }
}
Write-Host "mirror $Repo is up to date"
