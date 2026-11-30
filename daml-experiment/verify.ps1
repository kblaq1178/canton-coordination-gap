$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (-not (Get-Command dpm -ErrorAction SilentlyContinue)) { throw 'DPM is missing. Install it using the official Digital Asset instructions first.' }
$log = Join-Path $PSScriptRoot 'verification-logs'
New-Item -ItemType Directory -Force $log | Out-Null
foreach ($step in @('build','test')) {
  & dpm $step 2>&1 | Tee-Object -FilePath (Join-Path $log "$step.txt")
  if ($LASTEXITCODE -ne 0) { throw "Daml $step failed. No verification claim is authorized." }
}
Write-Host 'IDE-ledger build and test commands succeeded. Review the logs and run the optional sandbox separately.'
