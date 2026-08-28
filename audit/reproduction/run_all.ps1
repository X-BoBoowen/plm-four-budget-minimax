# PUBLIC SANITIZED DERIVATIVE: private path and identity values were replaced for publication.

param(
    [switch]$SkipBuild,
    [switch]$SkipRender
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$Python = '<WINDOWS_USER_PROFILE>\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
$Poppler = '<WINDOWS_USER_PROFILE>\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe'
$Tectonic = Join-Path $RepoRoot 'validation\tools\tectonic\bin\tectonic.exe'
$RunId = Get-Date -Format 'yyyyMMdd-HHmmss'
$RunRoot = Join-Path $PSScriptRoot "runs\$RunId"
New-Item -ItemType Directory -Path $RunRoot -Force | Out-Null

& (Join-Path $PSScriptRoot 'verify_protected.ps1') | Tee-Object -FilePath (Join-Path $RunRoot 'protected_hashes.txt')

$Candidate = Join-Path $RepoRoot 'paper\iclr2027_candidate_c1_r1'
$Master = Join-Path $RepoRoot 'paper\master_r3'
& $Python (Join-Path $PSScriptRoot 'scripts\source_integrity.py') $Candidate | Tee-Object -FilePath (Join-Path $RunRoot 'candidate_source_integrity.txt')
& $Python (Join-Path $PSScriptRoot 'scripts\source_integrity.py') $Master | Tee-Object -FilePath (Join-Path $RunRoot 'master_source_integrity.txt')

$TestFiles = @(
    'validation\plm_4b_p_interior_k6\tests\test_verify_exact_identities.py',
    'validation\plm_4b_o_interior_k7\tests\test_verify_exact_identities.py',
    'validation\plm_4b_ab_native_k9\tests\test_verify_exact_identities.py',
    'validation\plm_4b_ab_native_k9\tests\test_falsifier_raw_laws.py',
    'validation\plm_4b_common_stochastic_k10\tests\test_verify_exact_identities.py',
    'validation\plm_4b_common_stochastic_k10\tests\test_falsifier_raw_laws.py',
    'validation\plm_4b_proof_complete_r1\tests\test_source_integrity_gate.py'
)
foreach ($Rel in $TestFiles) {
    $SafeName = ($Rel -replace '[\\/]', '_') + '.txt'
    & $Python (Join-Path $RepoRoot $Rel) 2>&1 | Tee-Object -FilePath (Join-Path $RunRoot $SafeName)
    if ($LASTEXITCODE -ne 0) { throw "Test failed: $Rel" }
}

if (-not $SkipBuild) {
    $env:FONTCONFIG_FILE = Join-Path $RepoRoot 'validation\plm_4b_proof_complete_r1\fonts.conf'
    foreach ($Item in @(@('candidate',$Candidate),@('master',$Master))) {
        $Name = $Item[0]
        $Source = $Item[1]
        $Copy = Join-Path $RunRoot "$Name-source-copy"
        $Out = Join-Path $RunRoot "$Name-build"
        Copy-Item -LiteralPath $Source -Destination $Copy -Recurse
        New-Item -ItemType Directory -Path $Out -Force | Out-Null
        & $Tectonic (Join-Path $Copy 'main.tex') --outdir $Out --keep-logs 2>&1 | Tee-Object -FilePath (Join-Path $RunRoot "$Name-build-command.txt")
        if ($LASTEXITCODE -ne 0) { throw "Tectonic build failed: $Name" }
        if (-not $SkipRender) {
            $Render = Join-Path $RunRoot "$Name-render"
            New-Item -ItemType Directory -Path $Render -Force | Out-Null
            & $Poppler -png -r 144 (Join-Path $Out 'main.pdf') (Join-Path $Render 'page')
            if ($LASTEXITCODE -ne 0) { throw "PDF render failed: $Name" }
        }
    }
}

Write-Output "RUN_COMPLETE=$RunRoot"
Write-Output 'Interpret all PASS lines as supporting evidence only; they do not replace independent mathematical review.'
