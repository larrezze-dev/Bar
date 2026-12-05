# One-command local CI:  powershell -ExecutionPolicy Bypass -File tools\check.ps1 [-Preset debug|release] [-Format]
#   1. MSVC dev shell   2. configure + build   3. unit tests (ctest)
#   4. oracle model files: dry-run validation against the RSTAB API schema (no RSTAB/API key needed)
#   5. progress dashboard regeneration
param(
    [ValidateSet('debug', 'release')] [string] $Preset = 'debug',
    [switch] $Format   # apply clang-format to src/ and tests/ before building
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
. "$PSScriptRoot\devshell.ps1"

function Step($name, [scriptblock] $body) {
    Write-Host "`n=== $name ===" -ForegroundColor Cyan
    & $body
    if ($LASTEXITCODE -ne 0) { Write-Host "FAILED: $name" -ForegroundColor Red; exit $LASTEXITCODE }
}

if ($Format) {
    Step 'clang-format' {
        Get-ChildItem src, tests -Recurse -Include *.cpp, *.hpp, *.h | ForEach-Object { clang-format -i $_.FullName }
    }
}
Step 'product independence (no Dlubal API/files in src/)' {
    $hits = Get-ChildItem src -Recurse -File | Select-String -Pattern 'dlubal|RSTAB 9|rstab9|WebServiceGrpc' -SimpleMatch:$false
    if ($hits) { $hits | ForEach-Object { Write-Host $_ -ForegroundColor Red }; $global:LASTEXITCODE = 1 } else { $global:LASTEXITCODE = 0 }
}
Step "configure ($Preset)" { cmake --preset $Preset }
Step "build ($Preset)"     { cmake --build --preset $Preset }
Step 'unit tests'          { ctest --preset $Preset }
Step 'GUI smoke test'      { & "$PSScriptRoot\smoke_gui.ps1" -Exe "build\$Preset\bin\Bar.exe" }

$rstabPy = 'C:\Program Files\Dlubal\RSTAB 9.16\bin\python.exe'
if (Test-Path $rstabPy) {
    Step 'oracle cases (dry-run against API schema)' {
        foreach ($case in Get-ChildItem tests\oracle\cases -Filter *.model.json) {
            & $rstabPy tests\oracle\rstab_builder.py $case.FullName --dry-run
            if ($LASTEXITCODE -ne 0) { break }
        }
    }
} else {
    Write-Host 'RSTAB not installed: skipping oracle dry-run' -ForegroundColor Yellow
}
Step 'progress dashboard' { python tools\update_progress.py }
Write-Host "`nALL CHECKS PASSED" -ForegroundColor Green
