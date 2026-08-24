[CmdletBinding()]
param(
  [ValidateSet('generic','codex','claude','copilot','cursor','gemini')][string]$Agent = 'generic',
  [ValidateSet('user','project')][string]$Scope = 'user',
  [string]$ProjectRoot = (Get-Location).Path,
  [string]$TargetDir,
  [switch]$DryRun,
  [switch]$Force,
  [switch]$Help
)

$ErrorActionPreference = 'Stop'
if ($Help) {
  @'
Install the canonical lvgl-preview skill into a supported agent skill root.

Usage: ./install.ps1 [-Agent NAME] [-Scope user|project] [-ProjectRoot DIR]
  [-TargetDir DIR] [-DryRun] [-Force] [-Help]
'@ | Write-Output
  exit 0
}
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Source = Join-Path $RepoRoot 'skills/lvgl-preview'
if (-not (Test-Path (Join-Path $Source 'SKILL.md'))) { throw "Canonical skill not found: $Source" }

if (-not $TargetDir) {
  if ($Scope -eq 'user') {
    switch ($Agent) {
      'generic' { $TargetDir = Join-Path $HOME '.agents/skills' }
      'copilot' { $TargetDir = Join-Path $HOME '.agents/skills' }
      'codex' { $TargetDir = Join-Path $HOME '.codex/skills' }
      'claude' { $TargetDir = Join-Path $HOME '.claude/skills' }
      'cursor' { $TargetDir = Join-Path $HOME '.cursor/skills' }
      'gemini' { $TargetDir = Join-Path $HOME '.gemini/skills' }
    }
  } else {
    switch ($Agent) {
      'generic' { $TargetDir = Join-Path $ProjectRoot '.agents/skills' }
      'codex' { $TargetDir = Join-Path $ProjectRoot '.agents/skills' }
      'copilot' { $TargetDir = Join-Path $ProjectRoot '.agents/skills' }
      'claude' { $TargetDir = Join-Path $ProjectRoot '.claude/skills' }
      'cursor' { $TargetDir = Join-Path $ProjectRoot '.cursor/skills' }
      'gemini' { $TargetDir = Join-Path $ProjectRoot '.gemini/skills' }
    }
  }
}
$Destination = Join-Path $TargetDir 'lvgl-preview'
if ($DryRun) { Write-Output "DRY-RUN agent=$Agent scope=$Scope`nsource=$Source`ndestination=$Destination"; exit 0 }
New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
if (Test-Path $Destination) {
  if (-not (Test-Path (Join-Path $Destination '.lvgl-preview-skill.json')) -and -not $Force) {
    throw "Destination exists and is not installer-managed: $Destination. Review it or pass -Force."
  }
  if (-not (Test-Path (Join-Path $Destination '.lvgl-preview-skill.json'))) {
    Write-Warning "Replacing unmanaged destination because -Force was supplied: $Destination"
  }
  if (-not $Force) { Write-Output "Updating installer-managed skill: $Destination" }
  Remove-Item -Recurse -Force $Destination
}
Copy-Item -Recurse $Source $Destination
Set-Content -NoNewline -Path (Join-Path $Destination '.lvgl-preview-skill.json') -Value '{"name":"lvgl-preview","version":"0.1.0","managed_by":"lvgl-preview installer"}'
Write-Output "Installed lvgl-preview for $Agent at $Destination"
