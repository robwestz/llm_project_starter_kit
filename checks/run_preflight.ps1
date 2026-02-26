param(
  [ValidateSet("context", "plan", "handoff", "full")]
  [string]$Stage = "plan",
  [string]$PythonExe = "py",
  [string[]]$PythonArgs = @("-3")
)

$scriptPath = Join-Path $PSScriptRoot "validate_contracts.py"

Write-Host "Running preflight contract validation (stage: $Stage)..."
& $PythonExe @PythonArgs $scriptPath --stage $Stage

if ($LASTEXITCODE -ne 0) {
  Write-Host "Preflight failed." -ForegroundColor Red
  exit $LASTEXITCODE
}

Write-Host "Preflight passed." -ForegroundColor Green
