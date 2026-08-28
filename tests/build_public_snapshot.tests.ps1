$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
$exporterPath = Join-Path $repoRoot 'tools/build_public_snapshot.ps1'
$committedPolicyPath = Join-Path $repoRoot 'tools/public_archive_policy.json'
$fixtureRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("public-snapshot-exporter-" + [guid]::NewGuid().ToString('N'))
$sourceRoot = Join-Path $fixtureRoot 'source'
$destinationRoot = Join-Path $fixtureRoot 'destination'
$dryRunRoot = Join-Path $fixtureRoot 'dry-run-destination'
$collisionRoot = Join-Path $fixtureRoot 'collision-destination'
$fixturePolicyPath = Join-Path $fixtureRoot 'policy.json'

function Assert-True([bool] $Condition, [string] $Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
}

function Assert-Equal($Expected, $Actual, [string] $Message) {
    if ($Expected -ne $Actual) {
        throw "ASSERTION FAILED: $Message (expected '$Expected', got '$Actual')"
    }
}

function Write-Utf8Fixture([string] $RelativePath, [string] $Content) {
    $fullPath = Join-Path $sourceRoot $RelativePath
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $fullPath) -Force
    [System.IO.File]::WriteAllText($fullPath, $Content, [System.Text.UTF8Encoding]::new($false))
}

function Write-BinaryFixture([string] $RelativePath, [byte[]] $Bytes) {
    $fullPath = Join-Path $sourceRoot $RelativePath
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $fullPath) -Force
    [System.IO.File]::WriteAllBytes($fullPath, $Bytes)
}

function Get-RelativeFixturePath([string] $FullPath) {
    return $FullPath.Substring($sourceRoot.Length).TrimStart('\', '/').Replace('\', '/')
}

function Get-FileSha256([string] $Path) {
    return (Get-FileHash -Algorithm SHA256 -LiteralPath $Path).Hash.ToUpperInvariant()
}

function Get-UsablePythonCommand {
    $candidates = [System.Collections.Generic.List[string]]::new()
    if (-not [string]::IsNullOrWhiteSpace($env:PUBLIC_ARCHIVE_PYTHON)) {
        $candidates.Add($env:PUBLIC_ARCHIVE_PYTHON)
    }
    foreach ($name in @('python3', 'python')) {
        $command = Get-Command $name -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($null -ne $command) { $candidates.Add($command.Source) }
    }
    if (-not [string]::IsNullOrWhiteSpace($env:USERPROFILE)) {
        $candidates.Add((Join-Path $env:USERPROFILE '.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'))
    }
    foreach ($candidate in $candidates) {
        if ([string]::IsNullOrWhiteSpace($candidate)) { continue }
        try {
            & $candidate --version *> $null
            if ($LASTEXITCODE -eq 0) { return $candidate }
        }
        catch { }
    }
    throw 'A working Python interpreter is required for sanitized executable regression tests.'
}

try {
    $null = New-Item -ItemType Directory -Path $sourceRoot -Force

    Write-Utf8Fixture 'strategy/allowed.md' "allowed first-party text`n"
    Write-Utf8Fixture 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md' "# Fixture protocol`n`nFrozen at: ``2026-08-27T22:07:30.1617434+08:00```n"
    Write-Utf8Fixture 'strategy/templates/template.md' "first-party strategy template`n"
    Write-Utf8Fixture 'strategy/tempest/record.md' "nearby non-temporary record`n"
    Write-Utf8Fixture 'strategy/diagram.svg' '<svg xmlns="http://www.w3.org/2000/svg"><text>first-party figure</text></svg>'
    Write-Utf8Fixture 'PROJECT_STATE.md' "root control document`n"
    $fixtureDrive = ([string] [char] 67) + ':'
    $windowsProfile = $fixtureDrive + '\' + 'Users\FixtureAccount\private\result.txt'
    $windowsProfileSlash = $fixtureDrive + '/' + 'Users/FixtureAccount/private/result.txt'
    $windowsProfileWithSpace = $fixtureDrive + '\' + 'Users\Fixture Account\private\result.txt'
    $posixHome = '/' + 'home/fixtureaccount/private/result.txt'
    $posixHomeWithSpace = '/' + 'Users/Fixture Account/private/result.txt'
    Write-Utf8Fixture 'strategy/paths.md' @"
source=$sourceRoot
windows=$windowsProfile
windows-slash=$windowsProfileSlash
windows-space=$windowsProfileWithSpace
posix=$posixHome
posix-space=$posixHomeWithSpace
theorem=O/P necessity remains unchanged
"@
    Write-Utf8Fixture 'validation/sanitized_import.py' @"
PUBLIC_PATH = r'''$sourceRoot'''

def get_public_path():
    return PUBLIC_PATH
"@
    $regexCredential = 'ghp_' + ('r' * 24)
    Write-Utf8Fixture 'validation/regex_literal.py' @"
import re

LOCAL_IDENTITY = re.compile(r"(?i)(?:\\Users\\|/Users/|/home/|$regexCredential)")
"@
    $jsonSourceRoot = $sourceRoot.Replace('\', '/')
    Write-Utf8Fixture 'strategy/path-data.json' ('{"path":"' + $jsonSourceRoot + '"}' + "`n")
    Write-Utf8Fixture 'strategy/duplicate-a.md' "ordinary duplicate payload`n"
    Write-Utf8Fixture 'theory/duplicate-b.md' "ordinary duplicate payload`n"
    Write-Utf8Fixture 'strategy/preserve-source.md' "provenance duplicate payload`n"
    Write-Utf8Fixture 'theory/preserved.md' "provenance duplicate payload`n"
    Write-Utf8Fixture 'audit/handoff_c7/return.md' "sensitive-value-$([guid]::NewGuid().ToString('N'))`n"
    Write-Utf8Fixture 'audit/reference_closed2/record.md' "closed reference payload`n"
    Write-Utf8Fixture 'audit/discarded_build0/record.md' "discarded build payload`n"
    Write-Utf8Fixture 'audit/fresh_extraction_run1/record.md' "fresh extraction payload`n"
    Write-Utf8Fixture 'audit/staging_blind/record.md' "staging payload`n"
    Write-Utf8Fixture 'audit/source_cache/record.md' "source cache payload`n"
    Write-Utf8Fixture 'audit/rendered_c5/page.md' "rendered page payload`n"
    Write-Utf8Fixture 'audit/temp_notes/record.md' "temporary payload`n"
    Write-Utf8Fixture 'audit/build_run_1/record.md' "build payload`n"
    Write-Utf8Fixture 'audit/candidate-build/record.md' "suffix build payload`n"
    Write-Utf8Fixture 'audit/candidate-render/page.md' "suffix render payload`n"
    Write-Utf8Fixture 'audit/extracted/record.md' "extracted payload`n"
    Write-Utf8Fixture 'audit/figure_reproduction_r7/record.md' "visual reproduction payload`n"
    Write-Utf8Fixture 'audit/candidate-source-copy/record.md' "redundant source copy`n"
    Write-Utf8Fixture 'audit/intake/return.md' "closed review return`n"
    Write-Utf8Fixture 'validation/contact_sheets/pages.md' "contact sheet payload`n"
    Write-Utf8Fixture 'validation/candidate_pages/page.md' "page raster payload`n"
    Write-Utf8Fixture 'audit/DO_NOT_DISTRIBUTE/record.md' "closed payload`n"
    Write-Utf8Fixture 'audit/tmp2/record.md' "temporary payload two`n"
    Write-Utf8Fixture 'validation/__pycache__/check.py' "cache payload`n"
    Write-Utf8Fixture 'tests/.pytest_cache/state.txt' "test cache payload`n"
    Write-Utf8Fixture 'audit/handbook/record.md' "nearby eligible directory`n"
    Write-Utf8Fixture 'review/closed-review-pointer.md' "closed review pointer`n"
    Write-Utf8Fixture 'review/ai-report.md' "# Technical review`n`nScore: 7/10`n`nVerdict: revise.`n"
    Write-Utf8Fixture 'review/ai-path-report.md' "# Path-aware review`n`nsource=$sourceRoot`n`nRecommendation: revise.`n"
    Write-Utf8Fixture 'literature/topic/sources/full.txt' "third-party full text`n"
    Write-Utf8Fixture 'literature/topic/text/full.txt' "third-party extracted text`n"
    Write-Utf8Fixture 'audit/topic/source/full.txt' "third-party audit source`n"
    Write-Utf8Fixture 'audit/topic/sources/full.txt' "third-party audit sources`n"
    Write-Utf8Fixture 'audit/topic/source_material/full.txt' "third-party audit source material`n"
    Write-Utf8Fixture 'paper/master_r10/iclr2027_conference.sty' "third-party conference style`n"
    $privateEmail = 'fixture.private' + '@' + 'example.invalid'
    $credential = 'ghp_' + ('a' * 24)
    $privateHost = 'PRIVATE-' + 'HOST'
    Write-Utf8Fixture 'review/private-email.md' "owner=$privateEmail`n"
    Write-Utf8Fixture 'review/credential.md' "token=$credential`n"
    Write-Utf8Fixture 'review/hostname.md' "share=\\$privateHost\restricted`n"
    Write-BinaryFixture 'theory/invalid-utf8.md' ([byte[]] (255, 254, 253))
    Write-Utf8Fixture 'paper/build/main.aux' "latex intermediate`n"
    Write-BinaryFixture 'literature/paper.pdf' ([byte[]] (1, 2, 3, 4, 5))
    Write-BinaryFixture 'audit/review.zip' ([byte[]] (80, 75, 3, 4, 5))
    Write-Utf8Fixture 'audit/review.jar' "archive by extension`n"
    Write-Utf8Fixture 'audit/package.whl' "archive by extension`n"
    Write-BinaryFixture 'validation/tool.bin' ([byte[]] (9, 8, 7, 6))
    Write-BinaryFixture 'paper/master_r10/main.pdf' ([byte[]] (37, 80, 68, 70, 45, 49, 46, 55))
    Write-BinaryFixture 'paper/iclr2027_candidate_c8/main.pdf' ([byte[]] (37, 80, 68, 70, 45, 49, 46, 55, 10))
    Write-BinaryFixture 'paper/master_r10/figures/theory_summary.png' ([byte[]] (137, 80, 78, 71, 13, 10, 26, 10, 1))

    $policy = Get-Content -Raw -LiteralPath $committedPolicyPath | ConvertFrom-Json
    $policy | Add-Member -NotePropertyName preserve_duplicate_paths -NotePropertyValue @('theory/preserved.md') -Force
    $policy | Add-Member -NotePropertyName sensitive_path_patterns -NotePropertyValue @('review/closed-review-pointer.md') -Force
    $sourceFilesForLock = @(Get-ChildItem -LiteralPath $sourceRoot -File -Recurse -Force)
    $sourceBytesForLock = [int64] 0
    foreach ($sourceFileForLock in $sourceFilesForLock) { $sourceBytesForLock += [int64] $sourceFileForLock.Length }
    $policy | Add-Member -NotePropertyName snapshot_lock -NotePropertyValue ([pscustomobject]@{
        schema_version = 2
        source_freeze_time = '2026-08-27T22:07:30.1617434+08:00'
        source_freeze_record = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
        source_file_count = $sourceFilesForLock.Count
        source_bytes = $sourceBytesForLock
    }) -Force
    $policy | Add-Member -NotePropertyName controlling_artifacts -NotePropertyValue ([pscustomobject]@{
        'Master-R10' = [pscustomobject]@{
            repository_relative_source_path = 'paper/master_r10/main.pdf'
            publication_status = 'controlling technical master'
        }
        'Candidate-C8' = [pscustomobject]@{
            repository_relative_source_path = 'paper/iclr2027_candidate_c8/main.pdf'
            publication_status = 'current anonymous conference candidate; submission-readiness audit pending'
        }
    }) -Force
    $policy.controlling_hashes = [pscustomobject]@{
        'Master-R10' = Get-FileSha256 (Join-Path $sourceRoot 'paper/master_r10/main.pdf')
        'Candidate-C8' = Get-FileSha256 (Join-Path $sourceRoot 'paper/iclr2027_candidate_c8/main.pdf')
    }
    $policy.controlling_role_order = @('Master-R10', 'Candidate-C8')
    $policy.anonymous_candidate_role = 'Candidate-C8'
    $policyJson = $policy | ConvertTo-Json -Depth 20
    [System.IO.File]::WriteAllText($fixturePolicyPath, $policyJson, [System.Text.UTF8Encoding]::new($false))

    $sourceHashesBefore = @{}
    foreach ($file in Get-ChildItem -LiteralPath $sourceRoot -File -Recurse -Force) {
        $sourceHashesBefore[(Get-RelativeFixturePath $file.FullName)] = Get-FileSha256 $file.FullName
    }

    Assert-True (Test-Path -LiteralPath $exporterPath -PathType Leaf) 'exporter script must exist'

    $null = & $exporterPath -SourceRoot $sourceRoot -DestinationRoot $destinationRoot -PolicyPath $fixturePolicyPath

    $manifestDirectory = Join-Path $destinationRoot 'manifests'
    $publicManifestPath = Join-Path $manifestDirectory 'PUBLIC_FILE_MANIFEST.tsv'
    $exclusionLedgerPath = Join-Path $manifestDirectory 'EXCLUSION_LEDGER.tsv'
    $thirdPartyLedgerPath = Join-Path $manifestDirectory 'THIRD_PARTY_LEDGER.tsv'
    $controllingArtifactsPath = Join-Path $manifestDirectory 'CONTROLLING_ARTIFACTS.tsv'
    $snapshotMetadataPath = Join-Path $manifestDirectory 'SNAPSHOT_METADATA.json'
    $checksumsPath = Join-Path $manifestDirectory 'SHA256SUMS.txt'

    foreach ($requiredOutput in @($publicManifestPath, $exclusionLedgerPath, $thirdPartyLedgerPath, $controllingArtifactsPath, $snapshotMetadataPath, $checksumsPath)) {
        Assert-True (Test-Path -LiteralPath $requiredOutput -PathType Leaf) "required output exists: $requiredOutput"
    }

    $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath $publicManifestPath)
    $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath $exclusionLedgerPath)
    $thirdPartyRows = @(Import-Csv -Delimiter "`t" -LiteralPath $thirdPartyLedgerPath)

    $allowedSource = Join-Path $sourceRoot 'strategy/allowed.md'
    $allowedPublic = Join-Path $destinationRoot 'strategy/allowed.md'
    Assert-True (Test-Path -LiteralPath $allowedPublic -PathType Leaf) 'allowed first-party text is copied'
    Assert-Equal (Get-FileSha256 $allowedSource) (Get-FileSha256 $allowedPublic) 'unchanged text remains byte-identical'
    $allowedRow = @($publicRows | Where-Object source_relative_path -eq 'strategy/allowed.md')
    Assert-Equal 1 $allowedRow.Count 'allowed text has one public manifest row'
    Assert-Equal 'PUBLIC_BYTE_IDENTICAL' $allowedRow[0].publication_class 'unchanged text is classified byte-identical'
    Assert-Equal 'NONE' $allowedRow[0].transformation 'unchanged text records no transformation'

    $sanitizedPublicPath = Join-Path $destinationRoot 'strategy/paths.md'
    $sanitizedText = [System.IO.File]::ReadAllText($sanitizedPublicPath)
    Assert-True ($sanitizedText.Contains('<SOURCE_ROOT>')) 'source root is replaced with a stable placeholder'
    Assert-True ($sanitizedText.Contains('<WINDOWS_USER_PROFILE>')) 'Windows profiles are replaced with a stable placeholder'
    Assert-True ($sanitizedText.Contains('<POSIX_HOME>')) 'POSIX homes are replaced with a stable placeholder'
    Assert-True (-not $sanitizedText.Contains($sourceRoot)) 'source root is absent from sanitized output'
    Assert-True (-not $sanitizedText.Contains('FixtureAccount')) 'Windows account name is absent from sanitized output'
    Assert-True (-not $sanitizedText.Contains('fixtureaccount')) 'POSIX account name is absent from sanitized output'
    Assert-True ($sanitizedText.Contains('windows-space=<WINDOWS_USER_PROFILE>\private\result.txt')) 'Windows profile replacement supports account names containing spaces'
    Assert-True ($sanitizedText.Contains('posix-space=<POSIX_HOME>/private/result.txt')) 'POSIX home replacement supports account names containing spaces'
    Assert-True ($sanitizedText.Contains('theorem=O/P necessity remains unchanged')) 'scientific text is preserved'
    $sanitizedRow = @($publicRows | Where-Object source_relative_path -eq 'strategy/paths.md')
    Assert-Equal 1 $sanitizedRow.Count 'sanitized text has one public manifest row'
    Assert-Equal 'PUBLIC_SANITIZED_DERIVATIVE' $sanitizedRow[0].publication_class 'changed text is classified as a sanitized derivative'
    Assert-Equal 'SOURCE_ROOT;WINDOWS_USER_PROFILE;POSIX_HOME;DERIVATIVE_NOTICE' $sanitizedRow[0].transformation 'all transformation classes and the derivative notice are recorded deterministically'
    Assert-Equal (Get-FileSha256 (Join-Path $sourceRoot 'strategy/paths.md')) $sanitizedRow[0].source_sha256 'sanitized derivative records the source hash'
    Assert-Equal (Get-FileSha256 $sanitizedPublicPath) $sanitizedRow[0].public_sha256 'sanitized derivative records the public hash'

    $sanitizedRows = @($publicRows | Where-Object publication_class -eq 'PUBLIC_SANITIZED_DERIVATIVE')
    Assert-True ($sanitizedRows.Count -ge 2) 'fixture produces multiple sanitized derivatives'
    foreach ($row in $sanitizedRows) {
        $derivativeText = [System.IO.File]::ReadAllText((Join-Path $destinationRoot $row.public_path))
        Assert-True ($derivativeText.Contains('PUBLIC SANITIZED DERIVATIVE:')) "every sanitized manifest row contains the explicit derivative notice: $($row.public_path)"
        Assert-True ($row.transformation.EndsWith('DERIVATIVE_NOTICE')) "every sanitized manifest row authenticates the notice transformation: $($row.public_path)"
    }

    $aiBanner = 'AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.'
    foreach ($reviewPath in @('review/ai-report.md', 'review/ai-path-report.md')) {
        $reviewPublicPath = Join-Path $destinationRoot $reviewPath
        $reviewText = [System.IO.File]::ReadAllText($reviewPublicPath)
        Assert-True ($reviewText.Contains($aiBanner)) "AI review banner is present: $reviewPath"
        Assert-Equal 1 ([regex]::Matches($reviewText, [regex]::Escape($aiBanner))).Count "AI review banner appears once: $reviewPath"
        Assert-Equal 1 ([regex]::Matches($reviewText, 'PUBLIC SANITIZED DERIVATIVE:')).Count "derivative notice appears once: $reviewPath"
        Assert-True ($reviewText.IndexOf($aiBanner, [System.StringComparison]::Ordinal) -lt $reviewText.IndexOf('Score:', [System.StringComparison]::Ordinal) -or -not $reviewText.Contains('Score:')) "AI banner precedes scores: $reviewPath"
        Assert-True ($reviewText.IndexOf($aiBanner, [System.StringComparison]::Ordinal) -lt $reviewText.IndexOf('Verdict:', [System.StringComparison]::Ordinal) -or -not $reviewText.Contains('Verdict:')) "AI banner precedes verdicts: $reviewPath"
        $reviewRow = @($publicRows | Where-Object source_relative_path -eq $reviewPath)
        Assert-Equal 1 $reviewRow.Count "AI review has one public manifest row: $reviewPath"
        Assert-Equal 'PUBLIC_SANITIZED_DERIVATIVE' $reviewRow[0].publication_class "AI review is a disclosed derivative: $reviewPath"
        Assert-True ($reviewRow[0].transformation.Contains('AI_REVIEW_NOTICE')) "AI transformation is recorded: $reviewPath"
        Assert-True ($reviewRow[0].transformation.EndsWith('DERIVATIVE_NOTICE')) "derivative transformation is terminal: $reviewPath"
        Assert-Equal (Get-FileSha256 (Join-Path $sourceRoot $reviewPath)) $reviewRow[0].source_sha256 "AI review retains source provenance: $reviewPath"
        Assert-Equal (Get-FileSha256 $reviewPublicPath) $reviewRow[0].public_sha256 "AI review retains public provenance: $reviewPath"
        Assert-Equal (Get-Item -LiteralPath (Join-Path $sourceRoot $reviewPath)).Length ([int64] $reviewRow[0].source_bytes) "AI review records source bytes: $reviewPath"
    }

    $metadataText = Get-Content -Raw -LiteralPath $snapshotMetadataPath
    $metadata = $metadataText | ConvertFrom-Json
    Assert-Equal 2 ([int] $metadata.schema_version) 'successor snapshot metadata uses authority-binding schema v2'
    Assert-True ($metadataText.Contains('"freeze_time": "2026-08-27T22:07:30.1617434+08:00"')) 'snapshot metadata preserves the exact authoritative freeze'
    Assert-Equal 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md' ([string] $metadata.authoritative_source.record_locator) 'snapshot metadata identifies the freeze record'
    Assert-Equal (Get-FileSha256 (Join-Path $sourceRoot 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md')) ([string] $metadata.authoritative_source.record_sha256) 'snapshot metadata binds the original freeze-record hash'
    Assert-Equal (Get-Item -LiteralPath (Join-Path $sourceRoot 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md')).Length ([int64] $metadata.authoritative_source.record_bytes) 'snapshot metadata binds the original freeze-record byte count'
    Assert-Equal $sourceFilesForLock.Count ([int] $metadata.authoritative_source.file_count) 'snapshot metadata records the complete source file count'
    Assert-Equal $sourceBytesForLock ([int64] $metadata.authoritative_source.bytes) 'snapshot metadata records the complete source byte count'
    Assert-Equal $publicRows.Count ([int] $metadata.accounting.public_manifest_count) 'snapshot metadata records the public count'
    Assert-Equal $excludedRows.Count ([int] $metadata.accounting.exclusion_count) 'snapshot metadata records the exclusion count'
    Assert-Equal $thirdPartyRows.Count ([int] $metadata.accounting.third_party_count) 'snapshot metadata records the third-party count'
    Assert-Equal $sourceFilesForLock.Count ([int] $metadata.accounting.public_plus_exclusion_total) 'snapshot metadata reconciles public and exclusion rows'
    Assert-True ([string] $metadata.accounting.inventory_sha256 -match '^[0-9A-F]{64}$') 'snapshot metadata authenticates the canonical source inventory'
    Assert-Equal (Get-FileSha256 $publicManifestPath) ([string] $metadata.manifest_sha256.'PUBLIC_FILE_MANIFEST.tsv') 'snapshot metadata authenticates the public manifest'
    Assert-Equal (Get-FileSha256 $exclusionLedgerPath) ([string] $metadata.manifest_sha256.'EXCLUSION_LEDGER.tsv') 'snapshot metadata authenticates the exclusion ledger'
    Assert-Equal (Get-FileSha256 $thirdPartyLedgerPath) ([string] $metadata.manifest_sha256.'THIRD_PARTY_LEDGER.tsv') 'snapshot metadata authenticates the third-party ledger'
    Assert-Equal (Get-FileSha256 $controllingArtifactsPath) ([string] $metadata.manifest_sha256.'CONTROLLING_ARTIFACTS.tsv') 'snapshot metadata authenticates the controlling-artifact manifest'
    foreach ($class in @('EXCLUDED_ARCHIVE', 'EXCLUDED_BUILD_INTERMEDIATE', 'EXCLUDED_CACHE_OR_TEMP', 'EXCLUDED_DUPLICATE', 'EXCLUDED_SENSITIVE', 'EXCLUDED_THIRD_PARTY', 'EXCLUDED_UNSUPPORTED_BINARY')) {
        Assert-True ($null -ne $metadata.accounting.exclusion_class_histogram.PSObject.Properties[$class]) "snapshot metadata contains the full exclusion histogram class: $class"
    }

    $sanitizedModulePath = Join-Path $destinationRoot 'validation/sanitized_import.py'
    $sanitizedModuleRow = @($publicRows | Where-Object source_relative_path -eq 'validation/sanitized_import.py')
    Assert-Equal 1 $sanitizedModuleRow.Count 'sanitized Python fixture has one public manifest row'
    Assert-Equal 'PUBLIC_SANITIZED_DERIVATIVE' $sanitizedModuleRow[0].publication_class 'sanitized Python fixture remains publishable'
    $pythonCommand = Get-UsablePythonCommand
    $pythonProbePath = Join-Path $fixtureRoot 'sanitized_import_probe.py'
    [System.IO.File]::WriteAllText($pythonProbePath, "import importlib.util`nimport sys`n`np = sys.argv[1]`ns = importlib.util.spec_from_file_location('sanitized_import', p)`nm = importlib.util.module_from_spec(s)`ns.loader.exec_module(m)`nassert m.get_public_path() == '<SOURCE_ROOT>'`n", [System.Text.UTF8Encoding]::new($false))
    & $pythonCommand -B $pythonProbePath $sanitizedModulePath *> $null
    Assert-Equal 0 $LASTEXITCODE 'sanitized Python fixture imports and executes with its procedural contract intact'
    Assert-True (-not (Test-Path -LiteralPath (Join-Path (Split-Path -Parent $sanitizedModulePath) '__pycache__'))) 'sanitized executable import check writes no bytecode cache'

    $regexLiteralRow = @($excludedRows | Where-Object source_relative_path -eq 'validation/regex_literal.py')
    Assert-Equal 1 $regexLiteralRow.Count 'regex-literal Python fixture has one exclusion row'
    Assert-Equal 'EXCLUDED_SENSITIVE' $regexLiteralRow[0].exclusion_class 'regex-like path alternatives are not rewritten as concrete home paths'
    Assert-True (-not (Test-Path -LiteralPath (Join-Path $destinationRoot 'validation/regex_literal.py'))) 'sensitive regex-literal fixture is not published'

    $jsonDataRow = @($excludedRows | Where-Object source_relative_path -eq 'strategy/path-data.json')
    Assert-Equal 1 $jsonDataRow.Count 'sanitization-required JSON fixture has one exclusion row'
    Assert-Equal 'EXCLUDED_SENSITIVE' $jsonDataRow[0].exclusion_class 'structured data without a format-safe notice is excluded'
    Assert-True (-not (Test-Path -LiteralPath (Join-Path $destinationRoot 'strategy/path-data.json'))) 'sanitization-required JSON is not published'

    $ordinaryCanonical = @($publicRows | Where-Object source_relative_path -eq 'strategy/duplicate-a.md')
    $ordinaryDuplicate = @($excludedRows | Where-Object source_relative_path -eq 'theory/duplicate-b.md')
    Assert-Equal 1 $ordinaryCanonical.Count 'ordinally first duplicate is preserved'
    Assert-Equal 1 $ordinaryDuplicate.Count 'later ordinary duplicate is excluded'
    Assert-Equal 'EXCLUDED_DUPLICATE' $ordinaryDuplicate[0].exclusion_class 'later duplicate has the duplicate terminal class'
    Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'strategy/preserve-source.md').Count 'first provenance payload is public'
    Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'theory/preserved.md').Count 'preserved provenance duplicate remains public'

    Assert-Equal 'EXCLUDED_THIRD_PARTY' @($excludedRows | Where-Object source_relative_path -eq 'literature/paper.pdf')[0].exclusion_class 'policy-excluded PDF is third-party'
    foreach ($archivePath in @('audit/review.zip', 'audit/review.jar', 'audit/package.whl')) {
        Assert-Equal 'EXCLUDED_ARCHIVE' @($excludedRows | Where-Object source_relative_path -eq $archivePath)[0].exclusion_class "archive is excluded: $archivePath"
    }
    Assert-Equal 'EXCLUDED_UNSUPPORTED_BINARY' @($excludedRows | Where-Object source_relative_path -eq 'validation/tool.bin')[0].exclusion_class 'non-allowlisted binary is excluded'
    Assert-Equal 'EXCLUDED_UNSUPPORTED_BINARY' @($excludedRows | Where-Object source_relative_path -eq 'theory/invalid-utf8.md')[0].exclusion_class 'invalid UTF-8 text is excluded rather than guessed'
    Assert-Equal 1 @($thirdPartyRows | Where-Object source_relative_path -eq 'literature/paper.pdf').Count 'third-party PDF is represented in the third-party ledger'
    Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'paper/master_r10/main.pdf').Count 'actual controlling milestone path is public'
    Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'paper/master_r10/figures/theory_summary.png').Count 'exact-directory figure binary is public'
    foreach ($publicTextPath in @('strategy/templates/template.md', 'strategy/tempest/record.md', 'strategy/diagram.svg')) {
        Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq $publicTextPath).Count "required first-party text remains public: $publicTextPath"
    }

    foreach ($thirdPartyPath in @('literature/topic/sources/full.txt', 'literature/topic/text/full.txt', 'audit/topic/source/full.txt', 'audit/topic/sources/full.txt', 'audit/topic/source_material/full.txt', 'paper/master_r10/iclr2027_conference.sty')) {
        Assert-Equal 'EXCLUDED_THIRD_PARTY' @($excludedRows | Where-Object source_relative_path -eq $thirdPartyPath)[0].exclusion_class "raw third-party payload is excluded: $thirdPartyPath"
        Assert-Equal 1 @($thirdPartyRows | Where-Object source_relative_path -eq $thirdPartyPath).Count "raw third-party payload is ledgered: $thirdPartyPath"
    }

    $expectedPathClasses = [ordered]@{
        'audit/handoff_c7/return.md' = 'EXCLUDED_SENSITIVE'
        'audit/reference_closed2/record.md' = 'EXCLUDED_SENSITIVE'
        'audit/discarded_build0/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/fresh_extraction_run1/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/staging_blind/record.md' = 'EXCLUDED_CACHE_OR_TEMP'
        'audit/source_cache/record.md' = 'EXCLUDED_CACHE_OR_TEMP'
        'audit/rendered_c5/page.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/temp_notes/record.md' = 'EXCLUDED_CACHE_OR_TEMP'
        'audit/tmp2/record.md' = 'EXCLUDED_CACHE_OR_TEMP'
        'audit/build_run_1/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/candidate-build/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/candidate-render/page.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/extracted/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/figure_reproduction_r7/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/candidate-source-copy/record.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'validation/contact_sheets/pages.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'validation/candidate_pages/page.md' = 'EXCLUDED_BUILD_INTERMEDIATE'
        'audit/intake/return.md' = 'EXCLUDED_SENSITIVE'
        'audit/DO_NOT_DISTRIBUTE/record.md' = 'EXCLUDED_SENSITIVE'
        'validation/__pycache__/check.py' = 'EXCLUDED_CACHE_OR_TEMP'
        'tests/.pytest_cache/state.txt' = 'EXCLUDED_CACHE_OR_TEMP'
        'paper/build/main.aux' = 'EXCLUDED_BUILD_INTERMEDIATE'
    }
    foreach ($entry in $expectedPathClasses.GetEnumerator()) {
        $sourceHash = Get-FileSha256 (Join-Path $sourceRoot $entry.Key)
        $row = @(if ($entry.Value -eq 'EXCLUDED_SENSITIVE') {
            @($excludedRows | Where-Object source_sha256 -eq $sourceHash)
        }
        else {
            @($excludedRows | Where-Object source_relative_path -eq $entry.Key)
        })
        Assert-Equal 1 $row.Count "excluded path has one ledger row: $($entry.Key)"
        Assert-Equal $entry.Value $row[0].exclusion_class "excluded path has the required terminal class: $($entry.Key)"
        if ($entry.Value -eq 'EXCLUDED_SENSITIVE') {
            Assert-True ($row[0].source_relative_path -like 'SENSITIVE_PATH_*') "sensitive path uses an opaque ledger locator: $($entry.Key)"
        }
    }
    $closedPointerHash = Get-FileSha256 (Join-Path $sourceRoot 'review/closed-review-pointer.md')
    $closedPointerRow = @($excludedRows | Where-Object source_sha256 -eq $closedPointerHash)
    Assert-Equal 1 $closedPointerRow.Count 'exact sensitive path pattern has one ledger row'
    Assert-Equal 'EXCLUDED_SENSITIVE' $closedPointerRow[0].exclusion_class 'exact sensitive path pattern has the sensitive terminal class'
    Assert-True ($closedPointerRow[0].source_relative_path -like 'SENSITIVE_PATH_*') 'exact sensitive path pattern uses an opaque ledger locator'
    Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'audit/handbook/record.md').Count 'nearby nonmatching directory remains eligible'

    foreach ($sensitiveContentPath in @('review/private-email.md', 'review/credential.md', 'review/hostname.md')) {
        $row = @($excludedRows | Where-Object source_relative_path -eq $sensitiveContentPath)
        Assert-Equal 1 $row.Count "sensitive content has one ledger row: $sensitiveContentPath"
        Assert-Equal 'EXCLUDED_SENSITIVE' $row[0].exclusion_class "sensitive content has the sensitive terminal class: $sensitiveContentPath"
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $destinationRoot $sensitiveContentPath))) "sensitive content is not copied: $sensitiveContentPath"
    }

    $allLedgerText = [System.IO.File]::ReadAllText($exclusionLedgerPath) + [System.IO.File]::ReadAllText($thirdPartyLedgerPath)
    Assert-True (-not $allLedgerText.Contains('sensitive-value-')) 'sensitive excluded content is never reproduced in ledgers'
    Assert-True (-not $allLedgerText.Contains($privateEmail)) 'private email is never reproduced in ledgers'
    Assert-True (-not $allLedgerText.Contains($credential)) 'credential-shaped value is never reproduced in ledgers'
    Assert-True (-not $allLedgerText.Contains($privateHost)) 'private hostname is never reproduced in ledgers'
    Assert-True (-not $allLedgerText.Contains($sourceRoot)) 'private source root is never written to ledgers'
    foreach ($closedPathFragment in @('handoff_c7', 'reference_closed2', 'intake', 'DO_NOT_DISTRIBUTE', 'closed-review-pointer')) {
        Assert-True (-not $allLedgerText.Contains($closedPathFragment)) "closed-review source path is never reproduced in ledgers: $closedPathFragment"
    }

    $accountingRows = @($publicRows.source_relative_path) + @($excludedRows.source_relative_path)
    Assert-Equal $sourceHashesBefore.Count $accountingRows.Count 'every fixture source file has exactly one accounting row'
    $sensitiveSourceHashes = @($excludedRows | Where-Object source_relative_path -like 'SENSITIVE_PATH_*' | Select-Object -ExpandProperty source_sha256)
    foreach ($relativePath in $sourceHashesBefore.Keys) {
        if ($sensitiveSourceHashes -contains $sourceHashesBefore[$relativePath]) { continue }
        Assert-Equal 1 @($accountingRows | Where-Object { $_ -ceq $relativePath }).Count "non-sensitive source file is accounted for exactly once: $relativePath"
    }

    $manifestHashesBefore = @{}
    foreach ($manifestPath in @($publicManifestPath, $exclusionLedgerPath, $thirdPartyLedgerPath, $controllingArtifactsPath, $snapshotMetadataPath, $checksumsPath)) {
        $manifestHashesBefore[[System.IO.Path]::GetFileName($manifestPath)] = Get-FileSha256 $manifestPath
    }
    $null = & $exporterPath -SourceRoot $sourceRoot -DestinationRoot $destinationRoot -PolicyPath $fixturePolicyPath
    foreach ($manifestPath in @($publicManifestPath, $exclusionLedgerPath, $thirdPartyLedgerPath, $controllingArtifactsPath, $snapshotMetadataPath, $checksumsPath)) {
        Assert-Equal $manifestHashesBefore[[System.IO.Path]::GetFileName($manifestPath)] (Get-FileSha256 $manifestPath) "rerun is byte-identical: $manifestPath"
    }

    $null = & $exporterPath -SourceRoot $sourceRoot -DestinationRoot $dryRunRoot -PolicyPath $fixturePolicyPath -DryRun
    Assert-True (-not (Test-Path -LiteralPath $dryRunRoot)) 'dry run creates no destination payload or manifests'

    $collisionPath = Join-Path $collisionRoot 'strategy/allowed.md'
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $collisionPath) -Force
    [System.IO.File]::WriteAllText($collisionPath, "unrelated destination content`n", [System.Text.UTF8Encoding]::new($false))
    $collisionFailed = $false
    try {
        $null = & $exporterPath -SourceRoot $sourceRoot -DestinationRoot $collisionRoot -PolicyPath $fixturePolicyPath
    }
    catch {
        $collisionFailed = $true
    }
    Assert-True $collisionFailed 'unrelated destination collision fails closed'
    Assert-True (-not (Test-Path -LiteralPath (Join-Path $collisionRoot 'manifests'))) 'collision is detected before any manifest is written'

    foreach ($file in Get-ChildItem -LiteralPath $sourceRoot -File -Recurse -Force) {
        $relativePath = Get-RelativeFixturePath $file.FullName
        Assert-Equal $sourceHashesBefore[$relativePath] (Get-FileSha256 $file.FullName) "source remains byte-identical: $relativePath"
    }

    Write-Output 'PASS'
    exit 0
}
finally {
    Remove-Item -LiteralPath $fixtureRoot -Recurse -Force -ErrorAction SilentlyContinue
}
