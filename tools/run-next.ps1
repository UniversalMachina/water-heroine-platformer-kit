<# Run one checkpointed batch now or once after a user-selected reset timestamp.
   No automatic billing changes, account switching, or infinite retries. #>
[CmdletBinding()]
param(
    [Nullable[DateTimeOffset]]$NotBefore,
    [string]$SessionId,
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$kitRoot = Split-Path -Parent $PSScriptRoot
$taskPrompt = 'Read AGENTS.md, STATUS.md and docs/PRODUCTION_GATES.md, then the next relevant asset queue row and its contracts. Inspect existing files before regenerating anything. Enforce the reference-pose/timing and separate-parallax evidence gates; do not skip them to generate faster. Complete one small next batch with the tools actually available. Save outputs, evidence and checkpoint STATUS.md after each asset. If a required reference, image-generation or review capability is unavailable, stop and record the blocker. Do not switch to paid API billing, publish, or loop through the entire queue in this single invocation.'
$parsedSession = [Guid]::Empty
if ($SessionId -and -not [Guid]::TryParseExact($SessionId, 'D', [ref]$parsedSession)) {
    throw 'Use an explicit session UUID from this computer/account, not --last.'
}
$cliArgs = @('exec', '--sandbox', 'workspace-write')
if ($SessionId) { $cliArgs += @('resume', $SessionId, $taskPrompt) }
else { $cliArgs += $taskPrompt }
if ($DryRun) {
    [PSCustomObject]@{ Directory=$kitRoot; NotBefore=$NotBefore; Command='codex'; Arguments=$cliArgs }
    return
}
$null = Get-Command codex -ErrorAction Stop
$localDir = Join-Path $kitRoot '.local'
$null = New-Item -ItemType Directory -Force $localDir
$lockPath = Join-Path $localDir 'batch.lock'
try { $lockHandle = [IO.File]::Open($lockPath, 'OpenOrCreate', 'ReadWrite', 'None') }
catch { throw 'Another launcher is already waiting or running for this kit.' }
try {
    if ($NotBefore) {
        Write-Host "Waiting until $NotBefore. Keep this terminal open and the computer awake. Ctrl+C cancels."
        while ([DateTimeOffset]::Now -lt $NotBefore) {
            $remaining = ($NotBefore - [DateTimeOffset]::Now).TotalSeconds
            Start-Sleep -Seconds ([Math]::Min(30, [Math]::Max(1, [Math]::Ceiling($remaining))))
        }
    }
    Push-Location $kitRoot
    try {
        & codex @cliArgs
        $batchExit = $LASTEXITCODE
    } finally { Pop-Location }
    if ($batchExit -ne 0) {
        throw "Codex stopped with exit code $batchExit. Check the reported error/reset time; no retry was scheduled."
    }
} finally { $lockHandle.Dispose() }
