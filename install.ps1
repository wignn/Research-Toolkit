[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [ValidateSet('User','Project')][string]$Scope = 'User',
    [string]$ProjectPath = (Get-Location).Path,
    [switch]$Upgrade,
    [string[]]$Skill = @(),
    [switch]$ReplaceConflicts,
    [switch]$List
)
$ErrorActionPreference = 'Stop'
$script = Join-Path $PSScriptRoot 'install.py'
$cliArgs = @($script, '--scope', $Scope.ToLowerInvariant(), '--project-path', $ProjectPath)
if ($List) { $cliArgs += '--list' }
foreach ($selectedSkill in $Skill) { $cliArgs += @('--skill', $selectedSkill) }
if ($Upgrade) { $cliArgs += '--upgrade' }
if ($ReplaceConflicts) { $cliArgs += '--replace-conflicts' }
if (-not $PSCmdlet.ShouldProcess("Claude Code $Scope skills", 'Install/upgrade bundled thesis skills (existing versions backed up on upgrade)')) {
    $cliArgs += '--dry-run'
}
if (Get-Command python -ErrorAction SilentlyContinue) {
    & python @cliArgs
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 @cliArgs
} else { throw 'Python 3.9+ is required for this installer. See README.md for manual installation.' }
if ($LASTEXITCODE -ne 0) { throw "Installer exited with code $LASTEXITCODE" }
