<#
.SYNOPSIS
  Run the HW06 Postman collection with Newman and save CLI, HTML (htmlextra) and JSON reports.

.EXAMPLE
  ./hw06/newman/run_newman.ps1                       # whole collection
  ./hw06/newman/run_newman.ps1 -Folder "FR-01 Register" -Label fr01
  ./hw06/newman/run_newman.ps1 -Folder "FR-09 Apply Coupon" -Data hw06/postman/data/fr09.csv
  ./hw06/newman/run_newman.ps1 -ListFile (Get-ChildItem hw06/ci/regression_*.txt) -Label ci   # CI regression subset

  -ListFile: text files with one folder or request name per line (lines starting with # and blank lines are skipped);
  the names are added to -Folder. Newman runs the selected requests in collection order, so PRE requests stay before their test.
  "00 Setup" always runs first when -Folder or -ListFile is given, so tokens are fresh.
  Output: hw06/newman/reports/<yyyyMMdd-HHmmss>_<label>/ (report.html, results.json, cli.txt, environment.json)
#>
param(
    [string[]]$Folder = @(),
    [string]$Label = "all",
    [string]$Data = "",
    [string[]]$ListFile = @()
)

$ErrorActionPreference = "Stop"
$hw06 = Split-Path -Parent $PSScriptRoot

foreach ($lf in $ListFile) {
    $names = @(Get-Content -LiteralPath $lf -Encoding utf8 | ForEach-Object { $_.Trim() } | Where-Object { $_ -and -not $_.StartsWith("#") })
    if ($names.Count -eq 0) { throw "List file has no request names: $lf" }
    $Folder += $names
}
$collection = Join-Path $hw06 "postman/collections/23120409_HW06_API_Testing.postman_collection.json"
$environment = Join-Path $hw06 "postman/environments/23120409_HW06_local.postman_environment.json"

$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$outDir = Join-Path $PSScriptRoot "reports/${stamp}_$Label"
New-Item -ItemType Directory -Force $outDir | Out-Null

$newmanArgs = @(
    "run", $collection,
    "-e", $environment,
    "-r", "cli,htmlextra,json",
    "--reporter-htmlextra-export", (Join-Path $outDir "report.html"),
    "--reporter-json-export", (Join-Path $outDir "results.json"),
    "--reporter-htmlextra-title", "HW06 API Testing - 23120409 - $Label",
    "--reporter-htmlextra-logs",
    "--export-environment", (Join-Path $outDir "environment.json")
)
if ($Folder.Count -gt 0) {
    $newmanArgs += @("--folder", "00 Setup")
    foreach ($f in $Folder) { $newmanArgs += @("--folder", $f) }
}
if ($Data) { $newmanArgs += @("-d", $Data) }

$cliFile = Join-Path $outDir "cli.txt"
"Host: $([Environment]::MachineName) | Run at: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | Output: $outDir" | Tee-Object -FilePath $cliFile
& newman @newmanArgs 2>&1 | Tee-Object -FilePath $cliFile -Append
exit $LASTEXITCODE
