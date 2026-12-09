param([switch]$SkipPreparation)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$python = '.venv/Scripts/python.exe'
if (!$SkipPreparation) {
    foreach ($name in 'profile_data', 'investigate_anomalies', 'clean_data') {
        & $python "analysis/$name.py"
        if ($LASTEXITCODE) { throw "$name failed" }
    }
}
foreach ($name in 'customer_activity', 'monthly_customers', 'repeat_purchase', 'cohorts', 'rfm', 'investigate_findings', 'visualizations', 'export_dashboard') {
    & $python "analysis/$name.py"
    if ($LASTEXITCODE) { throw "$name failed" }
}
