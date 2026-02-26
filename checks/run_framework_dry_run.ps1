param(
  [string]$PythonExe = "py",
  [string[]]$PythonArgs = @("-3")
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$requiredPaths = @(
  "context/CONTEXT_MANIFEST.md",
  "context/CONTEXT_PACK_SPEC.md",
  "traceability/GOAL_COVERAGE_MATRIX.md",
  "execution/STATE_MACHINE.md",
  "security/PROMPT_SECURITY_POLICY.md",
  "evals/planner_regression_cases.md",
  "innovation/ASYMMETRIC_EDGE_REGISTRY.md",
  "quality/COUNTERFACTUAL_REVIEW.md",
  "quality/drift_report.json",
  "contracts/instances/goals.contract.json",
  "contracts/instances/plan.contract.json",
  "contracts/instances/coverage.contract.json",
  "contracts/instances/handoff.contract.json"
)

$failures = @()

Write-Host "Running framework dry-run in: $root"

foreach ($relativePath in $requiredPaths) {
  $fullPath = Join-Path $root $relativePath
  if (-not (Test-Path -LiteralPath $fullPath)) {
    $failures += "Missing required file: $relativePath"
  }
}

$validator = Join-Path $PSScriptRoot "validate_contracts.py"
Write-Host "Executing staged preflight: full"
& $PythonExe @PythonArgs $validator --stage full
if ($LASTEXITCODE -ne 0) {
  $failures += "Contract validation failed."
}

if ($failures.Count -gt 0) {
  Write-Host ""
  Write-Host "FRAMEWORK DRY-RUN FAILED" -ForegroundColor Red
  foreach ($f in $failures) {
    Write-Host "- $f" -ForegroundColor Red
  }
  exit 1
}

Write-Host ""
Write-Host "FRAMEWORK DRY-RUN PASSED" -ForegroundColor Green
exit 0
