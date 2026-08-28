[CmdletBinding()]
param(
    [ValidateSet('All', 'Scanner', 'TrackedPolicy', 'Manifests', 'ReleaseClaims', 'ControlAndIdentity', 'IndexViews', 'ScannerFilenames', 'ArchiveMagic', 'OverlayDisjointness', 'CandidateStatus', 'SpacePaths', 'Metadata', 'ReviewNotices', 'History', 'BinaryAdmission', 'TextQa')]
    [string] $Group = 'All',

    [string] $TestFilter = ''
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$repoRoot = Split-Path -Parent $PSScriptRoot
$scannerPath = Join-Path $repoRoot 'tools/scan_sensitive_content.ps1'
$verifierPath = Join-Path $repoRoot 'tools/verify_public_snapshot.ps1'
$policyPath = Join-Path $repoRoot 'tools/public_archive_policy.json'
$fixtureParent = Join-Path ([System.IO.Path]::GetTempPath()) ('public-verifier-tests-' + [guid]::NewGuid().ToString('N'))
$baseFixture = Join-Path $fixtureParent 'base'
$script:TestsRun = 0
$script:PowerShellExecutable = (Get-Process -Id $PID).Path

function Assert-True([bool] $Condition, [string] $Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
}

function Assert-Equal($Expected, $Actual, [string] $Message) {
    if ($Expected -ne $Actual) {
        throw "ASSERTION FAILED: $Message (expected '$Expected', actual '$Actual')"
    }
}

function Assert-Contains([string] $Text, [string] $Expected, [string] $Message) {
    Assert-True ($Text.Contains($Expected)) $Message
}

function Assert-NotContains([string] $Text, [string] $Forbidden, [string] $Message) {
    Assert-True (-not $Text.Contains($Forbidden)) $Message
}

function Write-Utf8File([string] $Path, [string] $Content) {
    $parent = Split-Path -Parent $Path
    if (-not [string]::IsNullOrEmpty($parent)) {
        [System.IO.Directory]::CreateDirectory($parent) | Out-Null
    }
    [System.IO.File]::WriteAllText($Path, $Content, [System.Text.UTF8Encoding]::new($false))
}

function Get-RelativePath([string] $Root, [string] $Path) {
    $rootUri = [System.Uri]::new(($Root.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar))
    $pathUri = [System.Uri]::new($Path)
    return [System.Uri]::UnescapeDataString($rootUri.MakeRelativeUri($pathUri).ToString())
}

function Get-Hash([string] $Path) {
    return (Get-FileHash -Algorithm SHA256 -LiteralPath $Path).Hash
}

function Get-BytesHash([byte[]] $Bytes) {
    $sha256 = [System.Security.Cryptography.SHA256]::Create()
    try { return ([System.BitConverter]::ToString($sha256.ComputeHash($Bytes))).Replace('-', '') }
    finally { $sha256.Dispose() }
}

function Invoke-Git([string] $Root, [string[]] $Arguments) {
    $output = & git -C $Root @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Git fixture operation failed without exposing its arguments or values."
    }
    return $output
}

function Write-ReleaseChecksums([string] $Root) {
    $checksumPath = Join-Path $Root 'manifests/SHA256SUMS.txt'
    $gitMetadataPrefix = (Join-Path $Root '.git') + [System.IO.Path]::DirectorySeparatorChar
    $rows = [System.Collections.Generic.List[string]]::new()
    $rows.Add("sha256`tbytes`tpath")
    $files = Get-ChildItem -LiteralPath $Root -File -Recurse -Force | Where-Object {
        -not $_.FullName.StartsWith($gitMetadataPrefix, [System.StringComparison]::OrdinalIgnoreCase) -and
        -not [string]::Equals($_.FullName, $checksumPath, [System.StringComparison]::OrdinalIgnoreCase)
    }
    $records = foreach ($file in $files) {
        [pscustomobject]@{
            Path = Get-RelativePath $Root $file.FullName
            FullPath = $file.FullName
            Bytes = [int64] $file.Length
        }
    }
    foreach ($record in @($records | Sort-Object -Property Path -CaseSensitive)) {
        $rows.Add("$(Get-Hash $record.FullPath)`t$($record.Bytes)`t$($record.Path)")
    }
    Write-Utf8File $checksumPath (($rows -join "`n") + "`n")
}

function Write-PublicManifest([string] $Root) {
    $paths = @(
        'paper/iclr2027_candidate_c8/main.pdf',
        'paper/iclr2027_candidate_c8/main.tex',
        'paper/iclr2027_candidate_c1/appendices/B_upper_proof.tex',
        'paper/master_r2/appendices/B_upper_proof.tex',
        'paper/master_r10/main.pdf',
        'review/fixture-review.md',
        'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
    )
    $rows = [System.Collections.Generic.List[string]]::new()
    $rows.Add("public_path`tsource_relative_path`tsource_sha256`tpublic_sha256`tsource_bytes`tbytes`tpublication_class`ttransformation")
    foreach ($relativePath in $paths) {
        $fullPath = Join-Path $Root $relativePath
        $hash = Get-Hash $fullPath
        $bytes = (Get-Item -LiteralPath $fullPath).Length
        if ($relativePath -ceq 'review/fixture-review.md') {
            $sourceHash = 'A' * 64
            $sourceBytes = 48
            $rows.Add("$relativePath`t$relativePath`t$sourceHash`t$hash`t$sourceBytes`t$bytes`tPUBLIC_SANITIZED_DERIVATIVE`tAI_REVIEW_NOTICE;DERIVATIVE_NOTICE")
        }
        else {
            $rows.Add("$relativePath`t$relativePath`t$hash`t$hash`t$bytes`t$bytes`tPUBLIC_BYTE_IDENTICAL`tNONE")
        }
    }
    Write-Utf8File (Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv') (($rows -join "`n") + "`n")
}

function Write-BaseLedgers([string] $Root) {
    $classes = @(
        'EXCLUDED_ARCHIVE',
        'EXCLUDED_BUILD_INTERMEDIATE',
        'EXCLUDED_CACHE_OR_TEMP',
        'EXCLUDED_DUPLICATE',
        'EXCLUDED_SENSITIVE',
        'EXCLUDED_THIRD_PARTY',
        'EXCLUDED_UNSUPPORTED_BINARY'
    )
    $reasons = @(
        'Archive payload excluded.',
        'Build-intermediate extension excluded.',
        'Excluded by cache-or-temporary path policy.',
        'Exact duplicate payload excluded.',
        'Sensitive content excluded.',
        'Third-party payload excluded.',
        'Binary or file type is not allowlisted.'
    )
    $rows = [System.Collections.Generic.List[string]]::new()
    $rows.Add("source_relative_path`tsource_sha256`tbytes`texclusion_class`treason")
    for ($index = 0; $index -lt $classes.Count; $index++) {
        $class = $classes[$index]
        $path = if ($class -eq 'EXCLUDED_SENSITIVE') { 'SENSITIVE_PATH_000001' } else { 'excluded/' + $class.ToLowerInvariant() + '.dat' }
        $hash = ([string] ($index + 1)) * 64
        $bytes = 11 + $index
        $rows.Add("$path`t$hash`t$bytes`t$class`t$($reasons[$index])")
    }
    Write-Utf8File (Join-Path $Root 'manifests/EXCLUSION_LEDGER.tsv') (($rows -join "`n") + "`n")

    $thirdPath = 'excluded/excluded_third_party.dat'
    $thirdHash = '6' * 64
    Write-Utf8File (Join-Path $Root 'manifests/THIRD_PARTY_LEDGER.tsv') ("source_relative_path`tsource_sha256`tbytes`tpublic_locator`tdisposition`n" +
        "$thirdPath`t$thirdHash`t16`t`tExcluded; payload not redistributed.`n")
}

function Get-InventoryDigest([object[]] $PublicRows, [object[]] $ExcludedRows) {
    $lines = [System.Collections.Generic.List[string]]::new()
    $lines.Add('SOURCE_INVENTORY_V1')
    foreach ($row in $PublicRows) {
        $lines.Add((@('PUBLIC', [string] $row.source_relative_path, [string] $row.source_sha256, [string] $row.source_bytes, [string] $row.public_path, [string] $row.public_sha256, [string] $row.bytes, [string] $row.publication_class, [string] $row.transformation) -join "`t"))
    }
    foreach ($row in $ExcludedRows) {
        $lines.Add((@('EXCLUDED', [string] $row.source_relative_path, [string] $row.source_sha256, [string] $row.bytes, [string] $row.exclusion_class, [string] $row.reason) -join "`t"))
    }
    return Get-BytesHash ([System.Text.UTF8Encoding]::new($false).GetBytes(($lines -join "`n") + "`n"))
}

function Write-SnapshotMetadata([string] $Root, [string] $FreezeRecordSha256 = '', [int64] $FreezeRecordBytes = -1) {
    $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'))
    $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/EXCLUSION_LEDGER.tsv'))
    $thirdPartyRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/THIRD_PARTY_LEDGER.tsv'))
    [int64] $sourceBytes = 0
    foreach ($row in $publicRows) { $sourceBytes += [int64] $row.source_bytes }
    foreach ($row in $excludedRows) { $sourceBytes += [int64] $row.bytes }
    $histogram = [ordered]@{}
    foreach ($class in @('EXCLUDED_ARCHIVE', 'EXCLUDED_BUILD_INTERMEDIATE', 'EXCLUDED_CACHE_OR_TEMP', 'EXCLUDED_DUPLICATE', 'EXCLUDED_SENSITIVE', 'EXCLUDED_THIRD_PARTY', 'EXCLUDED_UNSUPPORTED_BINARY')) {
        $histogram[$class] = @($excludedRows | Where-Object exclusion_class -ceq $class).Count
    }
    $controlRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/CONTROLLING_ARTIFACTS.tsv'))
    $control = [ordered]@{}
    foreach ($row in $controlRows) {
        $control[[string] $row.role] = [ordered]@{
            path = [string] $row.repository_relative_source_path
            sha256 = [string] $row.sha256
            status = [string] $row.publication_status
        }
    }
    $freezeRecordPath = Join-Path $Root 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
    if ([string]::IsNullOrEmpty($FreezeRecordSha256)) { $FreezeRecordSha256 = Get-Hash $freezeRecordPath }
    if ($FreezeRecordBytes -lt 0) { $FreezeRecordBytes = (Get-Item -LiteralPath $freezeRecordPath).Length }
    $metadata = [ordered]@{
        schema_version = 2
        authoritative_source = [ordered]@{
            freeze_time = '2026-08-27T22:07:30.1617434+08:00'
            record_locator = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
            record_sha256 = $FreezeRecordSha256
            record_bytes = $FreezeRecordBytes
            file_count = $publicRows.Count + $excludedRows.Count
            bytes = $sourceBytes
        }
        accounting = [ordered]@{
            public_manifest_count = $publicRows.Count
            exclusion_count = $excludedRows.Count
            third_party_count = $thirdPartyRows.Count
            public_plus_exclusion_total = $publicRows.Count + $excludedRows.Count
            exclusion_class_histogram = $histogram
            inventory_digest_algorithm = 'SHA-256 of UTF-8 LF SOURCE_INVENTORY_V1 records (public rows, then exclusion rows)'
            inventory_sha256 = Get-InventoryDigest $publicRows $excludedRows
        }
        manifest_sha256 = [ordered]@{
            'PUBLIC_FILE_MANIFEST.tsv' = Get-Hash (Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv')
            'EXCLUSION_LEDGER.tsv' = Get-Hash (Join-Path $Root 'manifests/EXCLUSION_LEDGER.tsv')
            'THIRD_PARTY_LEDGER.tsv' = Get-Hash (Join-Path $Root 'manifests/THIRD_PARTY_LEDGER.tsv')
            'CONTROLLING_ARTIFACTS.tsv' = Get-Hash (Join-Path $Root 'manifests/CONTROLLING_ARTIFACTS.tsv')
        }
        controlling_artifacts = $control
    }
    Write-Utf8File (Join-Path $Root 'manifests/SNAPSHOT_METADATA.json') (($metadata | ConvertTo-Json -Depth 10) + "`n")

    $policyPath = Join-Path $Root 'tools/public_archive_policy.json'
    $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
    $policy.snapshot_lock.source_freeze_time = '2026-08-27T22:07:30.1617434+08:00'
    $policy.snapshot_lock.source_file_count = $publicRows.Count + $excludedRows.Count
    $policy.snapshot_lock.source_bytes = $sourceBytes
    Write-Utf8File $policyPath (($policy | ConvertTo-Json -Depth 20) + "`n")
}

function Add-PublicPayload([string] $Root, [string] $RelativePath, [string] $Content) {
    $fullPath = Join-Path $Root $RelativePath
    Write-Utf8File $fullPath $Content
    $hash = Get-Hash $fullPath
    $bytes = (Get-Item -LiteralPath $fullPath).Length
    $manifestPath = Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
    $manifest = [System.IO.File]::ReadAllText($manifestPath).TrimEnd("`r", "`n")
    $row = "$RelativePath`t$RelativePath`t$hash`t$hash`t$bytes`t$bytes`tPUBLIC_BYTE_IDENTICAL`tNONE"
    Write-Utf8File $manifestPath ($manifest + "`n" + $row + "`n")
    Write-ReleaseChecksums $Root
    $null = Invoke-Git $Root @('add', '--all')
}

function Add-ByteIdenticalManifestRow([string] $Root, [string] $RelativePath) {
    $fullPath = Join-Path $Root $RelativePath
    $hash = Get-Hash $fullPath
    $bytes = (Get-Item -LiteralPath $fullPath).Length
    $manifestPath = Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
    $manifest = [System.IO.File]::ReadAllText($manifestPath).TrimEnd("`r", "`n")
    Write-Utf8File $manifestPath ($manifest + "`n$RelativePath`t$RelativePath`t$hash`t$hash`t$bytes`t$bytes`tPUBLIC_BYTE_IDENTICAL`tNONE`n")
}

function Set-C9ControllingPolicy([string] $Root) {
    $masterPath = 'paper/master_r11/main.pdf'
    $candidatePath = 'paper/iclr2027_candidate_c9/main.pdf'
    [System.IO.Directory]::CreateDirectory((Split-Path -Parent (Join-Path $Root $masterPath))) | Out-Null
    [System.IO.Directory]::CreateDirectory((Split-Path -Parent (Join-Path $Root $candidatePath))) | Out-Null
    Copy-Item -LiteralPath (Join-Path $Root 'paper/master_r10/main.pdf') -Destination (Join-Path $Root $masterPath)
    Copy-Item -LiteralPath (Join-Path $Root 'paper/iclr2027_candidate_c8/main.pdf') -Destination (Join-Path $Root $candidatePath)
    Write-Utf8File (Join-Path $Root 'paper/iclr2027_candidate_c9/main.tex') "\documentclass{article}`n\author{Anonymous}`n\begin{document}`nAnonymous C9 fixture.`n\end{document}`n"
    Add-ByteIdenticalManifestRow $Root $masterPath
    Add-ByteIdenticalManifestRow $Root $candidatePath
    Add-ByteIdenticalManifestRow $Root 'paper/iclr2027_candidate_c9/main.tex'

    $masterHash = Get-Hash (Join-Path $Root $masterPath)
    $candidateHash = Get-Hash (Join-Path $Root $candidatePath)
    $control = "role`trepository_relative_source_path`tsha256`tpublication_status`n" +
        "Master-R11`t$masterPath`t$masterHash`tcontrolling technical master`n" +
        "Candidate-C9`t$candidatePath`t$candidateHash`tcurrent anonymous conference candidate; submission-readiness audit pending`n"
    Write-Utf8File (Join-Path $Root 'manifests/CONTROLLING_ARTIFACTS.tsv') $control

    $fixturePolicyPath = Join-Path $Root 'tools/public_archive_policy.json'
    $policy = Get-Content -Raw -LiteralPath $fixturePolicyPath | ConvertFrom-Json
    $policy.controlling_hashes = [pscustomobject]@{
        'Master-R11' = $masterHash
        'Candidate-C9' = $candidateHash
    }
    $policy.controlling_artifacts = [pscustomobject]@{
        'Master-R11' = [pscustomobject]@{
            repository_relative_source_path = $masterPath
            publication_status = 'controlling technical master'
        }
        'Candidate-C9' = [pscustomobject]@{
            repository_relative_source_path = $candidatePath
            publication_status = 'current anonymous conference candidate; submission-readiness audit pending'
        }
    }
    $policy | Add-Member -NotePropertyName controlling_role_order -NotePropertyValue @('Master-R11', 'Candidate-C9') -Force
    $policy | Add-Member -NotePropertyName anonymous_candidate_role -NotePropertyValue 'Candidate-C9' -Force
    $policy.allowed_milestone_files = @($policy.allowed_milestone_files) + @($masterPath, $candidatePath)
    Write-Utf8File $fixturePolicyPath (($policy | ConvertTo-Json -Depth 20) + "`n")
    Write-SnapshotMetadata $Root
    Write-ReleaseChecksums $Root
}

function Update-PublicPayload([string] $Root, [string] $RelativePath, [string] $Content) {
    $fullPath = Join-Path $Root $RelativePath
    Write-Utf8File $fullPath $Content
    $hash = Get-Hash $fullPath
    $bytes = (Get-Item -LiteralPath $fullPath).Length
    $manifestPath = Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
    $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $manifestPath)
    $found = $false
    for ($index = 1; $index -lt $lines.Count; $index++) {
        $fields = $lines[$index].Split("`t")
        if ($fields[0] -ceq $RelativePath) {
            $fields[2] = $hash
            $fields[3] = $hash
            $fields[4] = [string] $bytes
            $fields[5] = [string] $bytes
            $lines[$index] = $fields -join "`t"
            $found = $true
        }
    }
    Assert-True $found 'public payload fixture row exists before update'
    Write-Utf8File $manifestPath (($lines -join "`n") + "`n")
    Write-ReleaseChecksums $Root
    $null = Invoke-Git $Root @('add', '--all')
}

function Write-MagicFile([string] $Path, [byte[]] $Magic, [int] $Offset = 0) {
    $bytes = [byte[]]::new($Offset + $Magic.Length + 1)
    [System.Array]::Copy($Magic, 0, $bytes, $Offset, $Magic.Length)
    [System.IO.File]::WriteAllBytes($Path, $bytes)
}

function New-MinimalPdf([string] $Path, [string] $BodyText, [string] $MetadataText) {
    $escape = {
        param([string] $Value)
        return $Value.Replace('\', '\\').Replace('(', '\(').Replace(')', '\)')
    }
    $body = & $escape $BodyText
    $metadata = & $escape $MetadataText
    $stream = "BT /F1 12 Tf 72 720 Td ($body) Tj ET"
    $objects = @(
        '<< /Type /Catalog /Pages 2 0 R >>',
        '<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 6 0 R >> >> /Contents 4 0 R >>',
        "<< /Length $([System.Text.Encoding]::ASCII.GetByteCount($stream)) >>`nstream`n$stream`nendstream",
        "<< /Title ($metadata) >>",
        '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>'
    )
    $builder = [System.Text.StringBuilder]::new()
    $null = $builder.Append("%PDF-1.4`n")
    $offsets = [System.Collections.Generic.List[int]]::new()
    foreach ($index in 0..($objects.Count - 1)) {
        $offsets.Add([System.Text.Encoding]::ASCII.GetByteCount($builder.ToString()))
        $null = $builder.Append("$($index + 1) 0 obj`n$($objects[$index])`nendobj`n")
    }
    $xrefOffset = [System.Text.Encoding]::ASCII.GetByteCount($builder.ToString())
    $null = $builder.Append("xref`n0 7`n0000000000 65535 f `n")
    foreach ($offset in $offsets) {
        $null = $builder.Append(('{0:D10} 00000 n ' -f $offset) + "`n")
    }
    $null = $builder.Append("trailer`n<< /Size 7 /Root 1 0 R /Info 5 0 R >>`nstartxref`n$xrefOffset`n%%EOF`n")
    $parent = Split-Path -Parent $Path
    [System.IO.Directory]::CreateDirectory($parent) | Out-Null
    [System.IO.File]::WriteAllBytes($Path, [System.Text.Encoding]::ASCII.GetBytes($builder.ToString()))
}

function New-BaseFixture {
    [System.IO.Directory]::CreateDirectory($baseFixture) | Out-Null
    foreach ($directory in @('docs', 'manifests', 'paper/master_r10', 'paper/master_r2/appendices', 'paper/iclr2027_candidate_c1/appendices', 'paper/iclr2027_candidate_c8', 'review', 'strategy/plm_4b_c7_final_bounded_revision_r0', 'tests', 'tools')) {
        [System.IO.Directory]::CreateDirectory((Join-Path $baseFixture $directory)) | Out-Null
    }

    if (Test-Path -LiteralPath $scannerPath -PathType Leaf) {
        Copy-Item -LiteralPath $scannerPath -Destination (Join-Path $baseFixture 'tools/scan_sensitive_content.ps1')
    }
    if (Test-Path -LiteralPath $verifierPath -PathType Leaf) {
        Copy-Item -LiteralPath $verifierPath -Destination (Join-Path $baseFixture 'tools/verify_public_snapshot.ps1')
    }
    Copy-Item -LiteralPath $policyPath -Destination (Join-Path $baseFixture 'tools/public_archive_policy.json')
    Copy-Item -LiteralPath (Join-Path $repoRoot 'paper/master_r10/main.pdf') -Destination (Join-Path $baseFixture 'paper/master_r10/main.pdf')
    Copy-Item -LiteralPath (Join-Path $repoRoot 'paper/iclr2027_candidate_c8/main.pdf') -Destination (Join-Path $baseFixture 'paper/iclr2027_candidate_c8/main.pdf')
    $fixturePolicyPath = Join-Path $baseFixture 'tools/public_archive_policy.json'
    $fixturePolicy = Get-Content -Raw -LiteralPath $fixturePolicyPath | ConvertFrom-Json
    $fixtureMasterHash = Get-Hash (Join-Path $baseFixture 'paper/master_r10/main.pdf')
    $fixtureCandidateHash = Get-Hash (Join-Path $baseFixture 'paper/iclr2027_candidate_c8/main.pdf')
    $fixturePolicy.controlling_hashes = [pscustomobject]@{
        'Master-R10' = $fixtureMasterHash
        'Candidate-C8' = $fixtureCandidateHash
    }
    $fixturePolicy.controlling_artifacts = [pscustomobject]@{
        'Master-R10' = [pscustomobject]@{ repository_relative_source_path = 'paper/master_r10/main.pdf'; publication_status = 'controlling technical master' }
        'Candidate-C8' = [pscustomobject]@{ repository_relative_source_path = 'paper/iclr2027_candidate_c8/main.pdf'; publication_status = 'current anonymous conference candidate; submission-readiness audit pending' }
    }
    $fixturePolicy.controlling_role_order = @('Master-R10', 'Candidate-C8')
    $fixturePolicy.anonymous_candidate_role = 'Candidate-C8'
    $fixturePolicy.snapshot_lock.source_freeze_time = '2026-08-27T22:07:30.1617434+08:00'
    $fixturePolicy.snapshot_lock.source_freeze_record = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
    $fixturePolicy.snapshot_lock.schema_version = 2
    Write-Utf8File $fixturePolicyPath (($fixturePolicy | ConvertTo-Json -Depth 20) + "`n")

    Write-Utf8File (Join-Path $baseFixture '.gitattributes') "* -text -whitespace`n"
    Write-Utf8File (Join-Path $baseFixture '.gitignore') ".env`n"
    Write-Utf8File (Join-Path $baseFixture 'LICENSE') "MIT license for first-party tools and tests only.`n"
    Write-Utf8File (Join-Path $baseFixture 'CONTENT_RIGHTS.md') "# Content rights`n`nResearch prose remains all rights reserved; third-party rights are unchanged.`n"
    Write-Utf8File (Join-Path $baseFixture 'THIRD_PARTY_NOTICE.md') "# Third-party notice`n`nNo third-party full text is redistributed. See [the ledger](manifests/THIRD_PARTY_LEDGER.tsv).`n"
    Write-Utf8File (Join-Path $baseFixture 'PUBLICATION_STATUS.md') "# Publication status`n`nThe adopted project-progress state is 92%. A 95% state is a proposal only and is not adopted. This archive is not peer reviewed, not accepted, and not submission-ready. Independent human verification remains pending.`n"
    Write-Utf8File (Join-Path $baseFixture 'README.md') "# Fixture archive`n`nRead the [status](PUBLICATION_STATUS.md), [rights notice](CONTENT_RIGHTS.md), [third-party notice](THIRD_PARTY_NOTICE.md), [AI status](docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md), [review guide](review/README.md), [snapshot metadata](manifests/SNAPSHOT_METADATA.json), [release policy](docs/PUBLIC_RELEASE_POLICY.md), [reproducibility limits](docs/REPRODUCIBILITY.md), and [verification report](docs/VERIFICATION_REPORT.md). The controlling [master](paper/master_r10/main.pdf) and anonymous [candidate](paper/iclr2027_candidate_c8/main.pdf) are included.`n"
    Write-Utf8File (Join-Path $baseFixture 'README.zh-CN.md') "# 公开快照测试夹具`n`n状态说明见 [PUBLICATION_STATUS.md](PUBLICATION_STATUS.md)。`n"
    Write-Utf8File (Join-Path $baseFixture 'docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md') "# AI assistance and audit status`n`nAI-assisted evidence is not independent human peer review or an independent human audit.`n"
    Write-Utf8File (Join-Path $baseFixture 'docs/PUBLIC_RELEASE_POLICY.md') "# Public release policy`n`nThe public tree is a bounded derived snapshot and excludes private and third-party payloads.`n"
    Write-Utf8File (Join-Path $baseFixture 'docs/REPRODUCIBILITY.md') "# Reproducibility`n`nThe public mirror does not support a clean current-paper rebuild.`n"
    Write-Utf8File (Join-Path $baseFixture 'docs/VERIFICATION_REPORT.md') "# Verification report`n`nAutomated archive checks do not constitute peer review, scientific proof, or submission readiness.`n"
    Write-Utf8File (Join-Path $baseFixture 'tests/public_archive_policy.tests.ps1') "Write-Output 'fixture policy test'`n"
    Write-Utf8File (Join-Path $baseFixture 'paper/iclr2027_candidate_c8/main.tex') "\\documentclass{article}`n\\author{Anonymous}`n\\begin{document}`nAnonymous candidate fixture.`n\\end{document}`n"
    Write-Utf8File (Join-Path $baseFixture 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md') "# Fixture freeze record`n`nFrozen at: ``2026-08-27T22:07:30.1617434+08:00```n"
    $reviewBanner = 'AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.'
    Write-Utf8File (Join-Path $baseFixture 'review/fixture-review.md') ("> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.`n`n> **$reviewBanner**`n`n# Fixture review`n`nScore: 5/10`n`nVerdict: internal only.`n")
    Write-Utf8File (Join-Path $baseFixture 'review/README.md') "# Review records`n`nEvery Markdown record in this directory is AI-assisted internal review evidence with zero human-review and acceptance credit.`n"
    $historicalTexBytes = [byte[]]::new(2530)
    for ($byteIndex = 0; $byteIndex -lt $historicalTexBytes.Length; $byteIndex++) { $historicalTexBytes[$byteIndex] = 0x20 }
    $historicalTexBytes[2518] = 0x0D
    $historicalTexBytes[2519] = 0x6D
    $historicalTexBytes[2520] = 0x20
    [System.IO.File]::WriteAllBytes((Join-Path $baseFixture 'paper/iclr2027_candidate_c1/appendices/B_upper_proof.tex'), $historicalTexBytes)
    [System.IO.File]::WriteAllBytes((Join-Path $baseFixture 'paper/master_r2/appendices/B_upper_proof.tex'), $historicalTexBytes)

    Write-PublicManifest $baseFixture
    Write-BaseLedgers $baseFixture
    $masterHash = Get-Hash (Join-Path $baseFixture 'paper/master_r10/main.pdf')
    $candidateHash = Get-Hash (Join-Path $baseFixture 'paper/iclr2027_candidate_c8/main.pdf')
    $control = "role`trepository_relative_source_path`tsha256`tpublication_status`n" +
        "Master-R10`tpaper/master_r10/main.pdf`t$masterHash`tcontrolling technical master`n" +
        "Candidate-C8`tpaper/iclr2027_candidate_c8/main.pdf`t$candidateHash`tcurrent anonymous conference candidate; submission-readiness audit pending`n"
    Write-Utf8File (Join-Path $baseFixture 'manifests/CONTROLLING_ARTIFACTS.tsv') $control
    Write-SnapshotMetadata $baseFixture
    Write-ReleaseChecksums $baseFixture

    $null = Invoke-Git $baseFixture @('init', '--quiet')
    $null = Invoke-Git $baseFixture @('config', 'user.name', 'X-BoBoowen')
    $safeEmail = 'X-BoBoowen' + '@' + 'users.noreply.github.com'
    $null = Invoke-Git $baseFixture @('config', 'user.email', $safeEmail)
    $null = Invoke-Git $baseFixture @('config', 'core.autocrlf', 'false')
    $null = Invoke-Git $baseFixture @('add', '--all')
    $null = Invoke-Git $baseFixture @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'fixture baseline')
}

function New-MutationFixture([string] $Name) {
    $target = Join-Path $fixtureParent $Name
    $null = & git clone --quiet --no-local $baseFixture $target 2>&1
    if ($LASTEXITCODE -ne 0) { throw 'Fixture clone failed.' }
    return $target
}

function Invoke-Tool([string] $ScriptPath, [string] $Root, [string[]] $ExtraArguments = @(), $PathOverride = $null) {
    $quote = {
        param([string] $Value)
        return "'" + $Value.Replace("'", "''") + "'"
    }
    $commandParts = @('&', (& $quote $ScriptPath), '-RepositoryRoot', (& $quote $Root))
    foreach ($argument in $ExtraArguments) {
        if ($argument -match '^-[A-Za-z][A-Za-z0-9]*$') { $commandParts += $argument }
        else { $commandParts += (& $quote $argument) }
    }
    $encodedCommand = [Convert]::ToBase64String([System.Text.Encoding]::Unicode.GetBytes(($commandParts -join ' ')))
    $arguments = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-EncodedCommand', $encodedCommand)
    $oldPath = $env:PATH
    $savedErrorActionPreference = $ErrorActionPreference
    try {
        if ($null -ne $PathOverride) { $env:PATH = $PathOverride }
        $ErrorActionPreference = 'Continue'
        $output = @(& $script:PowerShellExecutable @arguments 2>&1 | ForEach-Object { [string] $_ }) -join "`n"
        $exitCode = $LASTEXITCODE
    }
    finally {
        $env:PATH = $oldPath
        $ErrorActionPreference = $savedErrorActionPreference
    }
    return [pscustomobject]@{ ExitCode = $exitCode; Output = $output }
}

function Invoke-MutationTest([string] $Name, [string] $Category, [scriptblock] $Mutation, [string[]] $ForbiddenValues = @(), [bool] $StageAll = $true) {
    $root = New-MutationFixture $Name
    & $Mutation $root
    if ($StageAll) { $null = Invoke-Git $root @('add', '--all') }
    $result = Invoke-Tool $verifierPath $root
    Assert-True ($result.ExitCode -ne 0) "$Name is rejected"
    $observedCategories = @([regex]::Matches($result.Output, '\[[A-Z_]+\]|unexplained-blocker-[A-Za-z]+') | ForEach-Object { $_.Value }) -join ','
    Assert-True $result.Output.Contains("[$Category]") "$Name reports the expected category; observed categories: $observedCategories"
    foreach ($value in $ForbiddenValues) {
        Assert-NotContains $result.Output $value "$Name does not expose the injected value"
    }
}

function Invoke-ScannerMutationTest([string] $Name, [string] $Category, [scriptblock] $Mutation, [string[]] $ForbiddenValues, [string] $ScanPath = 'README.md') {
    $root = New-MutationFixture $Name
    & $Mutation $root
    $result = Invoke-Tool $scannerPath $root @('-Paths', $ScanPath)
    Assert-True ($result.ExitCode -ne 0) "$Name is rejected"
    $observedCategories = @([regex]::Matches($result.Output, '\[[A-Z_]+\]|unexplained-blocker-[A-Za-z]+') | ForEach-Object { $_.Value }) -join ','
    Assert-True $result.Output.Contains("[$Category]") "$Name reports the expected category; observed categories: $observedCategories"
    foreach ($value in $ForbiddenValues) {
        Assert-NotContains $result.Output $value "$Name does not expose the injected value"
    }
}

function Test-Case([string] $Name, [scriptblock] $Body) {
    if (-not [string]::IsNullOrEmpty($TestFilter) -and $Name -notlike ('*' + $TestFilter + '*')) { return }
    & $Body
    $script:TestsRun++
    Write-Output "PASS $Name"
}

$needsScanner = $Group -in @('All', 'Scanner', 'IndexViews', 'ScannerFilenames', 'SpacePaths')
$needsVerifier = $Group -ne 'Scanner' -and $Group -ne 'ScannerFilenames'
if ($needsScanner) { Assert-True (Test-Path -LiteralPath $scannerPath -PathType Leaf) 'required scanner script exists' }
if ($needsVerifier) { Assert-True (Test-Path -LiteralPath $verifierPath -PathType Leaf) 'required verifier script exists' }

try {
    [System.IO.Directory]::CreateDirectory($fixtureParent) | Out-Null
    New-BaseFixture

    if ($Group -eq 'All' -or $Group -eq 'Scanner') {
        Test-Case 'scanner accepts the clean tracked fixture and an explicit path set' {
            $result = Invoke-Tool $scannerPath $baseFixture @('-Paths', 'README.md')
            Assert-Equal 0 $result.ExitCode 'clean explicit scanner run succeeds'
            Assert-Contains $result.Output 'blockers=0' 'clean scanner prints a zero-blocker summary'
            $trackedResult = Invoke-Tool $scannerPath $baseFixture
            Assert-Equal 0 $trackedResult.ExitCode 'clean tracked scanner run succeeds'
            Assert-Contains $trackedResult.Output 'blockers=0' 'clean tracked scanner prints a zero-blocker summary'
        }

        $windowsPath = ([string][char]67) + ':' + [char]92 + ('Users') + [char]92 + ('fixture-account') + [char]92 + 'notes.txt'
        Test-Case 'scanner rejects a rooted Windows local path without echoing it' {
            Invoke-ScannerMutationTest 'scanner-windows-path' 'SENSITIVE_LOCAL_PATH' {
                param($root)
                Write-Utf8File (Join-Path $root 'README.md') ("local source: " + $windowsPath + "`n")
            } @($windowsPath)
        }

        $posixPath = '/' + 'home' + '/' + 'fixture-account' + '/' + 'notes.txt'
        Test-Case 'scanner rejects a POSIX home path without echoing it' {
            Invoke-ScannerMutationTest 'scanner-posix-path' 'SENSITIVE_LOCAL_PATH' {
                param($root)
                Write-Utf8File (Join-Path $root 'README.md') ("local source: " + $posixPath + "`n")
            } @($posixPath)
        }

        $privateEmail = 'fixture.owner' + '@' + 'example.invalid'
        $noreplyEmail = 'fixture-archive' + '@' + 'users.noreply.github.com'
        Test-Case 'scanner rejects private email with a redacted preview' {
            Invoke-ScannerMutationTest 'scanner-private-email' 'SENSITIVE_EMAIL' {
                param($root)
                Write-Utf8File (Join-Path $root 'README.md') ("contact: $privateEmail`n")
            } @($privateEmail)
        }
        Test-Case 'scanner allows a GitHub noreply identity' {
            $root = New-MutationFixture 'scanner-noreply-email'
            Write-Utf8File (Join-Path $root 'README.md') ("commit: $noreplyEmail`n")
            $result = Invoke-Tool $scannerPath $root @('-Paths', 'README.md')
            Assert-Equal 0 $result.ExitCode 'GitHub noreply identity is an explicit safe exception'
            Assert-Contains $result.Output 'blockers=0' 'noreply exception produces a clean summary'
        }
        Test-Case 'scanner allows the literal binding snapshot schema key in its verifier fixture' {
            $root = New-MutationFixture 'scanner-snapshot-schema-fixture'
            $relativePath = 'tests/verify_public_snapshot.tests.ps1'
            $schemaKey = 'authoritative' + '_source'
            Write-Utf8File (Join-Path $root $relativePath) "`$metadata = [ordered]@{`n    $schemaKey = [ordered]@{`n    }`n}`n"
            $result = Invoke-Tool $scannerPath $root @('-Paths', $relativePath)
            Assert-Equal 0 $result.ExitCode 'the binding schema key is safe fixture evidence'
            Assert-Contains $result.Output 'blockers=0' 'snapshot schema fixture produces a clean summary'
        }

        $credentialCases = [ordered]@{
            github = 'gh' + 'p_' + ('A' * 36)
            openai = 'sk-' + ('B' * 48)
            aws = 'AKIA' + ('C' * 16)
            privatekey = ('-----BEGIN ' + 'PRIVATE KEY-----')
        }
        foreach ($credentialCase in $credentialCases.GetEnumerator()) {
            $credentialValue = [string] $credentialCase.Value
            Test-Case "scanner rejects $($credentialCase.Key) credential shape with a redacted preview" {
                Invoke-ScannerMutationTest ('scanner-credential-' + $credentialCase.Key) 'SENSITIVE_CREDENTIAL' {
                    param($root)
                    Write-Utf8File (Join-Path $root 'README.md') ($credentialValue + "`n")
                } @($credentialValue)
            }
        }

        $accountComponent = 'fixture-account-' + [guid]::NewGuid().ToString('N').Substring(0, 8)
        $sensitiveNameRelativePath = 'docs/source-cache-' + $accountComponent + '.md'
        Test-Case 'scanner redacts a sensitive account-bearing file name' {
            Invoke-ScannerMutationTest 'scanner-sensitive-name' 'SENSITIVE_IDENTIFIER' {
                param($root)
                Write-Utf8File (Join-Path $root $sensitiveNameRelativePath) "fixture`n"
                $null = Invoke-Git $root @('add', '--', $sensitiveNameRelativePath)
            } @($accountComponent) $sensitiveNameRelativePath
        }

        $pdfTextSecret = 'pdf.owner' + '@' + 'example.invalid'
        $pdfMetadataSecret = 'gh' + 'o_' + ('D' * 36)
        Test-Case 'scanner inspects PDF text and metadata without exposing matches' {
            Invoke-ScannerMutationTest 'scanner-pdf' 'SENSITIVE_EMAIL' {
                param($root)
                $relativePath = 'docs/sensitive-fixture.pdf'
                New-MinimalPdf (Join-Path $root $relativePath) $pdfTextSecret $pdfMetadataSecret
                $null = Invoke-Git $root @('add', '--', $relativePath)
            } @($pdfTextSecret, $pdfMetadataSecret) 'docs/sensitive-fixture.pdf'
        }

        Test-Case 'scanner fails closed when PDF inspection dependency is unavailable' {
            $result = Invoke-Tool $scannerPath $baseFixture @('-Paths', 'paper/master_r10/main.pdf') ''
            Assert-True ($result.ExitCode -ne 0) 'missing PDF dependency is rejected'
            Assert-Contains $result.Output '[PDF_DEPENDENCY]' 'missing PDF dependency has an actionable category'
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'TrackedPolicy') {
        Test-Case 'verifier accepts the clean minimal public tree' {
            $result = Invoke-Tool $verifierPath $baseFixture
            $cleanCategories = @([regex]::Matches($result.Output, '\[[A-Z_]+\]') | ForEach-Object { $_.Value }) -join ','
            Assert-True ($result.ExitCode -eq 0) "clean verifier run succeeds; observed categories: $cleanCategories"
            Assert-Contains $result.Output 'blockers=0' 'clean verifier prints a zero-blocker summary'
        }

        Test-Case 'verifier rejects an archive suffix' {
            Invoke-MutationTest 'archive-suffix' 'TRACKED_ARCHIVE' {
                param($root)
                Write-Utf8File (Join-Path $root 'tests/payload.zip') "not an archive`n"
                $null = Invoke-Git $root @('add', '--', 'tests/payload.zip')
            }
        }
        Test-Case 'verifier rejects archive magic without an archive suffix' {
            Invoke-MutationTest 'archive-magic' 'TRACKED_ARCHIVE' {
                param($root)
                [System.IO.File]::WriteAllBytes((Join-Path $root 'tests/payload.dat'), [byte[]](0x50, 0x4B, 0x03, 0x04, 0x00))
                $null = Invoke-Git $root @('add', '--', 'tests/payload.dat')
            }
        }
        Test-Case 'verifier rejects a LaTeX build intermediate' {
            Invoke-MutationTest 'latex-intermediate' 'TRACKED_BUILD_INTERMEDIATE' {
                param($root)
                Write-Utf8File (Join-Path $root 'paper/master_r10/main.aux') "fixture`n"
                $null = Invoke-Git $root @('add', '--', 'paper/master_r10/main.aux')
            }
        }
        Test-Case 'verifier rejects an unapproved third-party PDF' {
            Invoke-MutationTest 'third-party-pdf' 'THIRD_PARTY_BINARY' {
                param($root)
                [System.IO.Directory]::CreateDirectory((Join-Path $root 'literature')) | Out-Null
                Copy-Item -LiteralPath (Join-Path $root 'paper/master_r10/main.pdf') -Destination (Join-Path $root 'literature/foreign.pdf')
                $null = Invoke-Git $root @('add', '--', 'literature/foreign.pdf')
            }
        }
        Test-Case 'verifier rejects a real file at the 100 MB boundary' {
            Invoke-MutationTest 'size-limit' 'FILE_SIZE' {
                param($root)
                $largePath = Join-Path $root 'tests/large-fixture.md'
                $stream = [System.IO.File]::Open($largePath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
                try { $stream.SetLength(100000000) } finally { $stream.Dispose() }
                $null = Invoke-Git $root @('add', '--', 'tests/large-fixture.md')
                Assert-Equal 100000000 (Get-Item -LiteralPath $largePath).Length 'size fixture has observable policy-boundary length'
            } @() $false
        }
        Test-Case 'verifier rejects an unsupported binary' {
            Invoke-MutationTest 'unsupported-binary' 'TRACKED_UNSUPPORTED_BINARY' {
                param($root)
                [System.IO.File]::WriteAllBytes((Join-Path $root 'tests/payload.bin'), [byte[]](0x00, 0x01, 0x02, 0x03))
                $null = Invoke-Git $root @('add', '--', 'tests/payload.bin')
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'Manifests') {
        $manifestPath = 'manifests/PUBLIC_FILE_MANIFEST.tsv'
        foreach ($case in @('missing', 'duplicate', 'extra', 'mismatched')) {
            Test-Case "verifier rejects a $case public-manifest row" {
                Invoke-MutationTest ('manifest-' + $case) 'PUBLIC_MANIFEST' {
                    param($root)
                    $path = Join-Path $root $manifestPath
                    $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $path)
                    if ($case -eq 'missing') { $lines.RemoveAt(1) }
                    elseif ($case -eq 'duplicate') { $lines.Add($lines[1]) }
                    elseif ($case -eq 'extra') { $lines.Add("docs/untracked.md`tdocs/untracked.md`t$([string]'0' * 64)`t$([string]'0' * 64)`t1`tPUBLIC_BYTE_IDENTICAL`tNONE") }
                    else {
                        $fields = $lines[1].Split("`t")
                        $fields[3] = [string]'0' * 64
                        $lines[1] = $fields -join "`t"
                    }
                    Write-Utf8File $path (($lines -join "`n") + "`n")
                }
            }
        }

        foreach ($case in @('missing', 'duplicate', 'extra', 'mismatched')) {
            Test-Case "verifier rejects a $case release-checksum row" {
                Invoke-MutationTest ('checksum-' + $case) 'CHECKSUM' {
                    param($root)
                    $path = Join-Path $root 'manifests/SHA256SUMS.txt'
                    $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $path)
                    if ($case -eq 'missing') { $lines.RemoveAt(1) }
                    elseif ($case -eq 'duplicate') { $lines.Add($lines[1]) }
                    elseif ($case -eq 'extra') { $lines.Add("$([string]'0' * 64)`t1`tdocs/not-tracked.md") }
                    else {
                        $fields = $lines[1].Split("`t")
                        $fields[0] = [string]'0' * 64
                        $lines[1] = $fields -join "`t"
                    }
                    Write-Utf8File $path (($lines -join "`n") + "`n")
                }
            }
        }

        Test-Case 'verifier rejects inconsistent duplicate exclusion relations' {
            Invoke-MutationTest 'ledger-duplicate' 'LEDGER_RELATION' {
                param($root)
                $row = "source.txt`t$([string]'0' * 64)`t1`tEXCLUDED_THIRD_PARTY`tExcluded fixture."
                Write-Utf8File (Join-Path $root 'manifests/EXCLUSION_LEDGER.tsv') ("source_relative_path`tsource_sha256`tbytes`texclusion_class`treason`n$row`n$row`n")
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'ReleaseClaims') {
        Test-Case 'verifier rejects a broken relative Markdown link in release navigation' {
            Invoke-MutationTest 'broken-link' 'MARKDOWN_LINK' {
                param($root)
                Write-Utf8File (Join-Path $root 'README.md') "# Fixture`n`n[missing](docs/does-not-exist.md)`n"
            }
        }
        $claims = @(
            'The archive has reached 95%.',
            'The manuscript is peer reviewed.',
            'The paper is accepted.',
            'The candidate is submission-ready.'
        )
        $claimIndex = 0
        foreach ($claim in $claims) {
            $claimIndex++
            Test-Case "verifier rejects unqualified current status claim $claimIndex" {
                Invoke-MutationTest ('status-claim-' + $claimIndex) 'STATUS_CLAIM' {
                    param($root)
                    Write-Utf8File (Join-Path $root 'PUBLICATION_STATUS.md') ("# Publication status`n`n" + $claim + "`n")
                }
            }
        }
        Test-Case 'verifier rejects a named public-repository locator in Candidate source' {
            Invoke-MutationTest 'candidate-locator' 'ANONYMITY' {
                param($root)
                Write-Utf8File (Join-Path $root 'paper/iclr2027_candidate_c8/main.tex') "Named public repository: https://github.com/example/archive-name`n"
            }
        }
        Test-Case 'verifier rejects a missing required notice' {
            Invoke-MutationTest 'missing-notice' 'NOTICE' {
                param($root)
                $null = Invoke-Git $root @('rm', '--quiet', '--', 'THIRD_PARTY_NOTICE.md')
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'ControlAndIdentity') {
        foreach ($case in @('master-path', 'master-hash', 'candidate-path', 'candidate-hash')) {
            Test-Case "verifier rejects wrong controlling artifact $case" {
                Invoke-MutationTest ('control-' + $case) 'CONTROLLING_ARTIFACT' {
                    param($root)
                    $path = Join-Path $root 'manifests/CONTROLLING_ARTIFACTS.tsv'
                    $rows = @(Import-Csv -Delimiter "`t" -LiteralPath $path)
                    if ($case.StartsWith('master')) { $row = $rows | Where-Object role -eq 'Master-R10' }
                    else { $row = $rows | Where-Object role -eq 'Candidate-C8' }
                    if ($case.EndsWith('path')) { $row.repository_relative_source_path = 'paper/wrong/main.pdf' }
                    else { $row.sha256 = [string]'0' * 64 }
                    $header = "role`trepository_relative_source_path`tsha256`tpublication_status"
                    $body = $rows | ForEach-Object { "$($_.role)`t$($_.repository_relative_source_path)`t$($_.sha256)`t$($_.publication_status)" }
                    Write-Utf8File $path (($header, $body -join "`n") -join "`n")
                }
            }
        }

        foreach ($case in @('hash-key-mismatch', 'missing-role-order', 'duplicate-role-order', 'anonymous-role-outside-set', 'unsafe-artifact-path')) {
            Test-Case "verifier rejects controlling policy $case" {
                Invoke-MutationTest ('control-policy-' + $case) 'POLICY' {
                    param($root)
                    $policyPath = Join-Path $root 'tools/public_archive_policy.json'
                    $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
                    switch ($case) {
                        'hash-key-mismatch' { $policy.controlling_hashes = [pscustomobject]@{ 'Master-R10' = $policy.controlling_hashes.'Master-R10' } }
                        'missing-role-order' { $policy | Add-Member -NotePropertyName controlling_role_order -NotePropertyValue @('Master-R10') -Force }
                        'duplicate-role-order' { $policy | Add-Member -NotePropertyName controlling_role_order -NotePropertyValue @('Master-R10', 'Master-R10') -Force }
                        'anonymous-role-outside-set' { $policy | Add-Member -NotePropertyName anonymous_candidate_role -NotePropertyValue 'Candidate-C99' -Force }
                        'unsafe-artifact-path' { $policy.controlling_artifacts.'Candidate-C8'.repository_relative_source_path = '../README.md' }
                    }
                    Write-Utf8File $policyPath (($policy | ConvertTo-Json -Depth 20) + "`n")
                    Write-ReleaseChecksums $root
                }
            }
        }

        $unsafeAuthor = 'fixture.author' + '@' + 'example.invalid'
        Test-Case 'verifier rejects an unsafe HEAD author email without printing it' {
            Invoke-MutationTest 'unsafe-author' 'GIT_IDENTITY' {
                param($root)
                $null = Invoke-Git $root @('config', 'user.email', $unsafeAuthor)
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '--allow-empty', '-m', 'unsafe identity fixture')
            } @($unsafeAuthor)
        }

        Test-Case 'verifier rejects a symlink-mode tracked entry' {
            Invoke-MutationTest 'symlink-mode' 'TRACKED_LINK' {
                param($root)
                $blob = ('README.md' | & git -C $root hash-object -w --stdin).Trim()
                if ($LASTEXITCODE -ne 0) { throw 'Could not create fixture blob.' }
                $null = Invoke-Git $root @('update-index', '--add', '--cacheinfo', "120000,$blob,docs/linked-entry")
            } @() $false
        }

        Test-Case 'verifier rejects an unsafe normalized tracked path name' {
            Invoke-MutationTest 'unsafe-path-name' 'UNSAFE_PATH' {
                param($root)
                $relativePath = 'docs/private-worktree-cache.md'
                Write-Utf8File (Join-Path $root $relativePath) "fixture`n"
                $null = Invoke-Git $root @('add', '--', $relativePath)
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'IndexViews') {
        $indexOnlyEmail = 'index.fixture' + '@' + 'example.invalid'
        Test-Case 'verifier rejects sensitive index bytes hidden by clean working-tree bytes' {
            $root = New-MutationFixture 'index-unsafe-worktree-clean'
            $readmePath = Join-Path $root 'README.md'
            $safeReadme = [System.IO.File]::ReadAllText($readmePath)
            Write-Utf8File $readmePath ("contact: $indexOnlyEmail`n")
            $null = Invoke-Git $root @('add', '--', 'README.md')
            Write-Utf8File $readmePath $safeReadme
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'unsafe staged index bytes are rejected'
            Assert-Contains $result.Output '[SENSITIVE_CONTENT_INDEX]' 'the staged index scanner view reports its category'
            Assert-NotContains $result.Output $indexOnlyEmail 'the staged value remains redacted'
        }

        $worktreeOnlyToken = 'gh' + 'p_' + ('W' * 36)
        Test-Case 'verifier rejects sensitive unstaged working-tree bytes over a clean index' {
            $root = New-MutationFixture 'index-clean-worktree-unsafe'
            Write-Utf8File (Join-Path $root 'README.md') ("token: $worktreeOnlyToken`n")
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'unsafe unstaged working-tree bytes are rejected'
            Assert-Contains $result.Output '[SENSITIVE_CONTENT_WORKTREE]' 'the working-tree scanner view reports its category'
            Assert-NotContains $result.Output $worktreeOnlyToken 'the unstaged value remains redacted'
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'ScannerFilenames') {
        $filenameEmail = 'filename.fixture' + '@' + 'example.invalid'
        $emailRelativePath = 'docs/' + $filenameEmail + '.md'
        Test-Case 'scanner applies private-email detection to normalized filenames' {
            Invoke-ScannerMutationTest 'filename-private-email' 'SENSITIVE_EMAIL' {
                param($root)
                Write-Utf8File (Join-Path $root $emailRelativePath) "fixture`n"
            } @($filenameEmail, $emailRelativePath) $emailRelativePath
        }

        $filenameCredential = 'gh' + 'p_' + ('F' * 36)
        $credentialRelativePath = 'docs/' + $filenameCredential + '.md'
        Test-Case 'scanner applies credential detection to normalized filenames' {
            Invoke-ScannerMutationTest 'filename-credential' 'SENSITIVE_CREDENTIAL' {
                param($root)
                Write-Utf8File (Join-Path $root $credentialRelativePath) "fixture`n"
            } @($filenameCredential, $credentialRelativePath) $credentialRelativePath
        }

        $filenameAccount = 'fixture-user-' + [guid]::NewGuid().ToString('N').Substring(0, 8)
        $localRelativePath = 'home/' + $filenameAccount + '/notes.md'
        Test-Case 'scanner applies rooted-local path detection to normalized path components' {
            Invoke-ScannerMutationTest 'filename-local-path' 'SENSITIVE_LOCAL_PATH' {
                param($root)
                Write-Utf8File (Join-Path $root $localRelativePath) "fixture`n"
            } @($filenameAccount, $localRelativePath) $localRelativePath
        }

        $sourceAccount = 'fixture-source-' + [guid]::NewGuid().ToString('N').Substring(0, 8)
        $sourceRelativePath = 'docs/private-source-' + $sourceAccount + '/notes.md'
        Test-Case 'scanner applies private-source detection to normalized path components' {
            Invoke-ScannerMutationTest 'filename-private-source' 'SENSITIVE_SOURCE_LOCATOR' {
                param($root)
                Write-Utf8File (Join-Path $root $sourceRelativePath) "fixture`n"
            } @($sourceAccount, $sourceRelativePath) $sourceRelativePath
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'ArchiveMagic') {
        $archiveCases = @(
            [pscustomobject]@{ Name = 'zip'; Bytes = [byte[]](0x50, 0x4B, 0x03, 0x04); Offset = 0 },
            [pscustomobject]@{ Name = 'gzip'; Bytes = [byte[]](0x1F, 0x8B, 0x08); Offset = 0 },
            [pscustomobject]@{ Name = 'sevenzip'; Bytes = [byte[]](0x37, 0x7A, 0xBC, 0xAF, 0x27, 0x1C); Offset = 0 },
            [pscustomobject]@{ Name = 'tar'; Bytes = [System.Text.Encoding]::ASCII.GetBytes('ustar'); Offset = 257 },
            [pscustomobject]@{ Name = 'bzip2'; Bytes = [byte[]](0x42, 0x5A, 0x68); Offset = 0 },
            [pscustomobject]@{ Name = 'xz'; Bytes = [byte[]](0xFD, 0x37, 0x7A, 0x58, 0x5A, 0x00); Offset = 0 },
            [pscustomobject]@{ Name = 'rar'; Bytes = [byte[]](0x52, 0x61, 0x72, 0x21, 0x1A, 0x07, 0x01, 0x00); Offset = 0 },
            [pscustomobject]@{ Name = 'zstd'; Bytes = [byte[]](0x28, 0xB5, 0x2F, 0xFD); Offset = 0 },
            [pscustomobject]@{ Name = 'lz4'; Bytes = [byte[]](0x04, 0x22, 0x4D, 0x18); Offset = 0 },
            [pscustomobject]@{ Name = 'cab'; Bytes = [System.Text.Encoding]::ASCII.GetBytes('MSCF'); Offset = 0 },
            [pscustomobject]@{ Name = 'iso'; Bytes = [System.Text.Encoding]::ASCII.GetBytes('CD001'); Offset = 32769 }
        )
        foreach ($archiveCase in $archiveCases) {
            Test-Case "verifier rejects renamed $($archiveCase.Name) archive magic" {
                Invoke-MutationTest ('archive-magic-' + $archiveCase.Name) 'TRACKED_ARCHIVE' {
                    param($root)
                    $relativePath = 'tests/renamed-' + $archiveCase.Name + '.dat'
                    Write-MagicFile (Join-Path $root $relativePath) $archiveCase.Bytes $archiveCase.Offset
                }
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'OverlayDisjointness') {
        Test-Case 'verifier rejects a release-overlay path inserted into the immutable public manifest' {
            Invoke-MutationTest 'manifest-overlay-contamination' 'PUBLIC_MANIFEST' {
                param($root)
                $relativePath = 'README.md'
                $fullPath = Join-Path $root $relativePath
                $hash = Get-Hash $fullPath
                $bytes = (Get-Item -LiteralPath $fullPath).Length
                $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $manifest = [System.IO.File]::ReadAllText($manifestPath).TrimEnd("`r", "`n")
                $row = "$relativePath`t$relativePath`t$hash`t$hash`t$bytes`tPUBLIC_BYTE_IDENTICAL`tNONE"
                Write-Utf8File $manifestPath ($manifest + "`n" + $row + "`n")
                Write-ReleaseChecksums $root
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'CandidateStatus') {
        Test-Case 'verifier requires an explicit anonymous author state in Candidate LaTeX' {
            Invoke-MutationTest 'candidate-missing-anonymous-author' 'ANONYMITY' {
                param($root)
                Update-PublicPayload $root 'paper/iclr2027_candidate_c8/main.tex' "\\documentclass{article}`n\\begin{document}`nAnonymous candidate fixture.`n\\end{document}`n"
            }
        }

        Test-Case 'verifier does not accept an anonymous author declaration outside Candidate main LaTeX' {
            Invoke-MutationTest 'candidate-anonymous-author-wrong-source' 'ANONYMITY' {
                param($root)
                Update-PublicPayload $root 'paper/iclr2027_candidate_c8/main.tex' "\\documentclass{article}`n\\begin{document}`nCandidate fixture.`n\\end{document}`n"
                Add-PublicPayload $root 'paper/iclr2027_candidate_c8/helper.tex' "\\author{Anonymous Authors}`n"
            }
        }

        Test-Case 'verifier rejects a named Candidate LaTeX author' {
            Invoke-MutationTest 'candidate-named-latex-author' 'ANONYMITY' {
                param($root)
                $namedAuthor = 'Named' + ' Release Author'
                Update-PublicPayload $root 'paper/iclr2027_candidate_c8/main.tex' "\\documentclass{article}`n\\author{$namedAuthor}`n\\begin{document}`nFixture.`n\\end{document}`n"
            }
        }

        Test-Case 'verifier rejects a public maintainer in Candidate Python source' {
            Invoke-MutationTest 'candidate-python-maintainer' 'ANONYMITY' {
                param($root)
                $maintainer = 'Named' + ' Release Maintainer'
                Add-PublicPayload $root 'paper/iclr2027_candidate_c8/metadata.py' ("maintainer = `"$maintainer`"`n")
            }
        }

        Test-Case 'verifier rejects a project repository in Candidate CSV source' {
            Invoke-MutationTest 'candidate-csv-repository' 'ANONYMITY' {
                param($root)
                $repository = 'https://' + 'github.com' + '/example/' + [guid]::NewGuid().ToString('N')
                Add-PublicPayload $root 'paper/iclr2027_candidate_c8/metadata.csv' ("field,value`nrepository,$repository`n")
            }
        }

        Test-Case 'verifier rejects a private locator in Candidate policy-derived text source' {
            Invoke-MutationTest 'candidate-json-private-locator' 'ANONYMITY' {
                param($root)
                $privateLocator = ([string][char]67) + ':' + [char]92 + 'Users' + [char]92 + 'candidate-fixture' + [char]92 + 'source'
                Add-PublicPayload $root 'paper/iclr2027_candidate_c8/metadata.json' ('{"source":"' + $privateLocator.Replace('\', '\\') + '"}' + "`n")
            }
        }

        $statusVariants = [ordered]@{
            peerreview = 'The manuscript passed peer review.'
            submission = 'The candidate is ready for submission.'
            acceptance = 'The submission received acceptance.'
            priority = 'This work claims priority over earlier approaches.'
            collision = 'This result is collision free.'
            distantnegation = 'This archive is not peer reviewed. The manuscript passed peer review.'
        }
        foreach ($statusVariant in $statusVariants.GetEnumerator()) {
            Test-Case "verifier rejects realistic current status variant $($statusVariant.Key)" {
                Invoke-MutationTest ('status-variant-' + $statusVariant.Key) 'STATUS_CLAIM' {
                    param($root)
                    $requiredQualification = 'Separately, the archive is not peer reviewed, not accepted, and not submission-ready.'
                    Write-Utf8File (Join-Path $root 'PUBLICATION_STATUS.md') ("# Publication status`n`n" + $statusVariant.Value + "`n`n" + $requiredQualification + "`n")
                    Write-ReleaseChecksums $root
                }
            }
        }

        Test-Case 'verifier allows local explicit qualification of otherwise positive status language' {
            $root = New-MutationFixture 'status-local-qualification'
            $qualified = '# Publication status' + "`n`n" +
                'The manuscript did not pass peer review. The submission did not receive acceptance. ' +
                'The candidate is not ready for submission and does not establish priority or a collision-free result. ' +
                'The archive is not peer reviewed, accepted, or submission-ready. ' +
                'Nothing here establishes scientific priority, a collision-free literature field, acceptance, or submission readiness. ' +
                'The detector rejects unqualified peer-review, acceptance, and submission-ready claims.' + "`n"
            Write-Utf8File (Join-Path $root 'PUBLICATION_STATUS.md') $qualified
            Write-ReleaseChecksums $root
            $null = Invoke-Git $root @('add', '--all')
            $result = Invoke-Tool $verifierPath $root
            $qualifiedCategories = @([regex]::Matches($result.Output, '\[[A-Z_]+\]') | ForEach-Object { $_.Value }) -join ','
            Assert-Equal 0 $result.ExitCode "clause-local explicit qualification is accepted; observed categories: $qualifiedCategories"
            Assert-Contains $result.Output 'blockers=0' 'qualified status produces a clean summary'
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'SpacePaths') {
        Test-Case 'scanner and verifier accept a clean repository rooted under a path containing spaces' {
            $root = New-MutationFixture 'clean root with spaces'
            $scannerResult = Invoke-Tool $scannerPath $root @('-Paths', 'README.md')
            Assert-Equal 0 $scannerResult.ExitCode 'scanner accepts a repository root containing spaces'
            $verifierResult = Invoke-Tool $verifierPath $root
            Assert-Equal 0 $verifierResult.ExitCode 'verifier accepts a repository root containing spaces'
            Assert-Contains $verifierResult.Output 'blockers=0' 'space-root verifier prints a clean summary'
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'Metadata') {
        Test-Case 'verifier rejects header-only source-accounting ledgers' {
            Invoke-MutationTest 'metadata-header-only-ledgers' 'SNAPSHOT_METADATA' {
                param($root)
                Write-Utf8File (Join-Path $root 'manifests/EXCLUSION_LEDGER.tsv') "source_relative_path`tsource_sha256`tbytes`texclusion_class`treason`n"
                Write-Utf8File (Join-Path $root 'manifests/THIRD_PARTY_LEDGER.tsv') "source_relative_path`tsource_sha256`tbytes`tpublic_locator`tdisposition`n"
                Write-ReleaseChecksums $root
            }
        }

        Test-Case 'verifier rejects a removed non-third-party exclusion row' {
            Invoke-MutationTest 'metadata-removed-exclusion-row' 'SNAPSHOT_METADATA' {
                param($root)
                $path = Join-Path $root 'manifests/EXCLUSION_LEDGER.tsv'
                $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $path)
                $lines.RemoveAt(1)
                Write-Utf8File $path (($lines -join "`n") + "`n")
                Write-ReleaseChecksums $root
            }
        }

        foreach ($fieldCase in @('bytes', 'reason', 'class', 'missing-required-class')) {
            Test-Case "verifier rejects exclusion-ledger mutation $fieldCase" {
                Invoke-MutationTest ('metadata-ledger-' + $fieldCase) 'LEDGER_SCHEMA' {
                    param($root)
                    $path = Join-Path $root 'manifests/EXCLUSION_LEDGER.tsv'
                    $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $path)
                    $fields = $lines[1].Split("`t")
                    switch ($fieldCase) {
                        'bytes' { $fields[2] = 'not-a-byte-count' }
                        'reason' { $fields[4] = '' }
                        'class' { $fields[3] = 'EXCLUDED_UNKNOWN' }
                        'missing-required-class' { $fields[3] = 'EXCLUDED_DUPLICATE' }
                    }
                    $lines[1] = $fields -join "`t"
                    Write-Utf8File $path (($lines -join "`n") + "`n")
                    Write-ReleaseChecksums $root
                }
            }
        }

        foreach ($metadataCase in @('public-count', 'source-count', 'source-bytes', 'histogram', 'inventory-digest', 'freeze-time', 'freeze-locator')) {
            Test-Case "verifier rejects snapshot metadata mutation $metadataCase" {
                Invoke-MutationTest ('metadata-field-' + $metadataCase) 'SNAPSHOT_METADATA' {
                    param($root)
                    $path = Join-Path $root 'manifests/SNAPSHOT_METADATA.json'
                    $raw = [System.IO.File]::ReadAllText($path)
                    $metadata = $raw | ConvertFrom-Json
                    switch ($metadataCase) {
                        'public-count' { $metadata.accounting.public_manifest_count = [int] $metadata.accounting.public_manifest_count + 1 }
                        'source-count' { $metadata.authoritative_source.file_count = [int] $metadata.authoritative_source.file_count + 1 }
                        'source-bytes' { $metadata.authoritative_source.bytes = [int64] $metadata.authoritative_source.bytes + 1 }
                        'histogram' { $metadata.accounting.exclusion_class_histogram.EXCLUDED_ARCHIVE = [int] $metadata.accounting.exclusion_class_histogram.EXCLUDED_ARCHIVE + 1 }
                        'inventory-digest' { $metadata.accounting.inventory_sha256 = '0' * 64 }
                        'freeze-time' {
                            $raw = $raw.Replace('2026-08-27T22:07:30.1617434+08:00', '2026-08-27T22:07:30.1617434+00:00')
                            Write-Utf8File $path $raw
                            Write-ReleaseChecksums $root
                            return
                        }
                        'freeze-locator' { $metadata.authoritative_source.record_locator = 'strategy/forged-authority.md' }
                    }
                    Write-Utf8File $path (($metadata | ConvertTo-Json -Depth 10) + "`n")
                    Write-ReleaseChecksums $root
                }
            }
        }

        Test-Case 'verifier rejects a forged authoritative freeze-record hash' {
            Invoke-MutationTest 'metadata-freeze-record-forged-hash' 'SNAPSHOT_METADATA' {
                param($root)
                $path = Join-Path $root 'manifests/SNAPSHOT_METADATA.json'
                $metadata = Get-Content -Raw -LiteralPath $path | ConvertFrom-Json
                $metadata.authoritative_source.record_sha256 = 'F' * 64
                Write-Utf8File $path (($metadata | ConvertTo-Json -Depth 10) + "`n")
                Write-ReleaseChecksums $root
            }
        }

        foreach ($excludedCase in @('clean', 'missing-row', 'wrong-hash', 'non-sensitive', 'unrelated-placeholder')) {
            Test-Case "verifier binds an excluded authoritative freeze record: $excludedCase" {
                $root = New-MutationFixture ('metadata-freeze-record-excluded-' + $excludedCase)
                $recordRelativePath = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
                $recordPath = Join-Path $root $recordRelativePath
                $recordHash = Get-Hash $recordPath
                $recordBytes = (Get-Item -LiteralPath $recordPath).Length
                $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $manifestLines = @(Get-Content -LiteralPath $manifestPath | Where-Object { -not $_.StartsWith($recordRelativePath + "`t", [System.StringComparison]::Ordinal) })
                Write-Utf8File $manifestPath (($manifestLines -join "`n") + "`n")
                Remove-Item -LiteralPath $recordPath -Force
                $ledgerPath = Join-Path $root 'manifests/EXCLUSION_LEDGER.tsv'
                $ledgerLines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $ledgerPath)
                $sensitiveIndex = -1
                for ($index = 1; $index -lt $ledgerLines.Count; $index++) {
                    $fields = $ledgerLines[$index].Split("`t")
                    if ($fields[3] -ceq 'EXCLUDED_SENSITIVE') { $sensitiveIndex = $index; break }
                }
                Assert-True ($sensitiveIndex -gt 0) 'fixture has a sensitive exclusion row'
                $fields = $ledgerLines[$sensitiveIndex].Split("`t")
                $fields[1] = if ($excludedCase -eq 'wrong-hash') { 'E' * 64 } else { $recordHash }
                $fields[2] = [string] $recordBytes
                if ($excludedCase -ne 'unrelated-placeholder') { $fields[0] = $recordRelativePath }
                if ($excludedCase -eq 'non-sensitive') { $fields[3] = 'EXCLUDED_DUPLICATE'; $fields[4] = 'Exact duplicate payload excluded.' }
                $ledgerLines[$sensitiveIndex] = $fields -join "`t"
                if ($excludedCase -eq 'missing-row') { $ledgerLines.RemoveAt($sensitiveIndex) }
                Write-Utf8File $ledgerPath (($ledgerLines -join "`n") + "`n")
                Write-SnapshotMetadata $root $recordHash $recordBytes
                Write-ReleaseChecksums $root
                $null = Invoke-Git $root @('add', '--all')
                $result = Invoke-Tool $verifierPath $root
                if ($excludedCase -eq 'clean') {
                    Assert-Equal 0 $result.ExitCode 'exact sensitive exclusion row authenticates the absent authority record'
                    Assert-Contains $result.Output 'blockers=0' 'clean excluded authority record passes'
                }
                else {
                    Assert-True ($result.ExitCode -ne 0) "tampered excluded authority record fails closed: $excludedCase"
                    Assert-Contains $result.Output '[SNAPSHOT_METADATA]' "tampered excluded authority record reports metadata blocker: $excludedCase"
                    if ($excludedCase -eq 'unrelated-placeholder') {
                        Assert-Contains $result.Output 'freeze-record-exclusion-binding' 'unrelated opaque placeholder cannot authenticate the authority locator'
                    }
                }
            }
        }

        Test-Case 'verifier rejects coherent policy and metadata authority-locator tampering' {
            $root = New-MutationFixture 'metadata-freeze-record-coherent-locator-tamper'
            $recordRelativePath = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
            $recordPath = Join-Path $root $recordRelativePath
            $recordHash = Get-Hash $recordPath
            $recordBytes = (Get-Item -LiteralPath $recordPath).Length
            $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
            $manifestLines = @(Get-Content -LiteralPath $manifestPath | Where-Object { -not $_.StartsWith($recordRelativePath + "`t", [System.StringComparison]::Ordinal) })
            Write-Utf8File $manifestPath (($manifestLines -join "`n") + "`n")
            Remove-Item -LiteralPath $recordPath -Force
            $ledgerPath = Join-Path $root 'manifests/EXCLUSION_LEDGER.tsv'
            $ledgerLines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $ledgerPath)
            for ($index = 1; $index -lt $ledgerLines.Count; $index++) {
                $fields = $ledgerLines[$index].Split("`t")
                if ($fields[3] -ceq 'EXCLUDED_SENSITIVE') {
                    $fields[1] = $recordHash
                    $fields[2] = [string] $recordBytes
                    $ledgerLines[$index] = $fields -join "`t"
                    break
                }
            }
            Write-Utf8File $ledgerPath (($ledgerLines -join "`n") + "`n")
            Write-SnapshotMetadata $root $recordHash $recordBytes
            $forgedLocator = 'strategy/forged-authority.md'
            foreach ($relativePath in @('tools/public_archive_policy.json', 'manifests/SNAPSHOT_METADATA.json')) {
                $path = Join-Path $root $relativePath
                $raw = [System.IO.File]::ReadAllText($path).Replace($recordRelativePath, $forgedLocator)
                Write-Utf8File $path $raw
            }
            Write-ReleaseChecksums $root
            $null = Invoke-Git $root @('add', '--all')
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'coherent locator tampering fails closed'
            Assert-Contains $result.Output 'freeze-record-exclusion-binding' 'coherent locator tampering cannot reuse an opaque placeholder'
        }

        Test-Case 'verifier preserves the exact policy freeze string across nonlocal offsets' {
            $root = New-MutationFixture 'metadata-freeze-nonlocal-offset'
            $nonlocalFreeze = '2026-08-27T16:07:30.1617434+02:00'
            $recordRelativePath = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
            $recordPath = Join-Path $root $recordRelativePath
            $recordRaw = [System.IO.File]::ReadAllText($recordPath).Replace('2026-08-27T22:07:30.1617434+08:00', $nonlocalFreeze)
            Update-PublicPayload $root $recordRelativePath $recordRaw
            Write-SnapshotMetadata $root
            foreach ($relativePath in @('tools/public_archive_policy.json', 'manifests/SNAPSHOT_METADATA.json')) {
                $path = Join-Path $root $relativePath
                $raw = [System.IO.File]::ReadAllText($path)
                $raw = $raw.Replace('2026-08-27T22:07:30.1617434+08:00', $nonlocalFreeze)
                Write-Utf8File $path $raw
            }
            Write-ReleaseChecksums $root
            $null = Invoke-Git $root @('add', '--all')
            $result = Invoke-Tool $verifierPath $root
            $observedCategories = @([regex]::Matches($result.Output, '\[[A-Z_]+\]') | ForEach-Object { $_.Value }) -join ','
            Assert-Equal 0 $result.ExitCode "matching raw policy and metadata freeze strings are host-time-zone independent; observed categories: $observedCategories; verifier output: $($result.Output)"
            Assert-Contains $result.Output 'blockers=0' 'nonlocal-offset fixture has no blockers'
        }

        foreach ($ledgerName in @('PUBLIC_FILE_MANIFEST.tsv', 'EXCLUSION_LEDGER.tsv', 'THIRD_PARTY_LEDGER.tsv', 'CONTROLLING_ARTIFACTS.tsv')) {
            Test-Case "verifier rejects wrong locked ledger hash $ledgerName" {
                Invoke-MutationTest ('metadata-hash-' + $ledgerName.Replace('.', '-')) 'SNAPSHOT_METADATA' {
                    param($root)
                    $path = Join-Path $root 'manifests/SNAPSHOT_METADATA.json'
                    $metadata = Get-Content -Raw -LiteralPath $path | ConvertFrom-Json
                    $metadata.manifest_sha256.$ledgerName = 'F' * 64
                    Write-Utf8File $path (($metadata | ConvertTo-Json -Depth 10) + "`n")
                    Write-ReleaseChecksums $root
                }
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'ReviewNotices') {
        Test-Case 'verifier rejects a review record without the per-file AI credit banner' {
            Invoke-MutationTest 'review-banner-missing' 'AI_REVIEW_NOTICE' {
                param($root)
                $relativePath = 'review/fixture-review.md'
                $fullPath = Join-Path $root $relativePath
                $text = [System.IO.File]::ReadAllText($fullPath)
                $text = $text.Replace("> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**`n`n", '')
                Write-Utf8File $fullPath $text
                $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $manifestPath)
                for ($index = 1; $index -lt $lines.Count; $index++) {
                    $fields = $lines[$index].Split("`t")
                    if ($fields[0] -ceq $relativePath) {
                        $fields[3] = Get-Hash $fullPath
                        $fields[5] = [string] (Get-Item -LiteralPath $fullPath).Length
                        $lines[$index] = $fields -join "`t"
                    }
                }
                Write-Utf8File $manifestPath (($lines -join "`n") + "`n")
                Write-ReleaseChecksums $root
            }
        }

        Test-Case 'verifier rejects a review derivative without AI transformation provenance' {
            Invoke-MutationTest 'review-transformation-missing' 'AI_REVIEW_NOTICE' {
                param($root)
                $path = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $text = [System.IO.File]::ReadAllText($path).Replace('AI_REVIEW_NOTICE;DERIVATIVE_NOTICE', 'DERIVATIVE_NOTICE')
                Write-Utf8File $path $text
                Write-ReleaseChecksums $root
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'BinaryAdmission') {
        Test-Case 'verifier ignores the legacy broad milestone directory allowance' {
            Invoke-MutationTest 'legacy-milestone-binary' 'THIRD_PARTY_BINARY' {
                param($root)
                $policyFile = Join-Path $root 'tools/public_archive_policy.json'
                $policy = Get-Content -Raw -LiteralPath $policyFile | ConvertFrom-Json
                $policy.allowed_milestone_directories = @('paper/milestones')
                Write-Utf8File $policyFile (($policy | ConvertTo-Json -Depth 20) + "`n")
                $relativePath = 'paper/milestones/unapproved.pdf'
                $fullPath = Join-Path $root $relativePath
                New-MinimalPdf $fullPath 'Legacy milestone fixture' 'Anonymous'
                $hash = Get-Hash $fullPath
                $bytes = (Get-Item -LiteralPath $fullPath).Length
                $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $manifest = [System.IO.File]::ReadAllText($manifestPath).TrimEnd("`r", "`n")
                Write-Utf8File $manifestPath ($manifest + "`n$relativePath`t$relativePath`t$hash`t$hash`t$bytes`t$bytes`tPUBLIC_BYTE_IDENTICAL`tNONE`n")
                Write-ReleaseChecksums $root
            }
        }


        Test-Case 'verifier rejects nested binary paths outside the exporter leaf-only allowlist' {
            Invoke-MutationTest 'nested-binary-path' 'THIRD_PARTY_BINARY' {
                param($root)
                $relativePath = 'paper/master_r10/figures/nested/unapproved.pdf'
                $fullPath = Join-Path $root $relativePath
                New-MinimalPdf $fullPath 'Nested binary fixture' 'Anonymous'
                $hash = Get-Hash $fullPath
                $bytes = (Get-Item -LiteralPath $fullPath).Length
                $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $manifest = [System.IO.File]::ReadAllText($manifestPath).TrimEnd("`r", "`n")
                Write-Utf8File $manifestPath ($manifest + "`n$relativePath`t$relativePath`t$hash`t$hash`t$bytes`t$bytes`tPUBLIC_BYTE_IDENTICAL`tNONE`n")
                Write-ReleaseChecksums $root
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'TextQa') {
        Test-Case 'verifier rejects an unexpected control byte in tracked text' {
            Invoke-MutationTest 'unexpected-text-control' 'TEXT_CONTROL' {
                param($root)
                $path = Join-Path $root 'docs/VERIFICATION_REPORT.md'
                $bytes = [System.Collections.Generic.List[byte]]::new()
                $bytes.AddRange([System.Text.Encoding]::UTF8.GetBytes('# Verification report'))
                $bytes.Add(0x01)
                $bytes.AddRange([System.Text.Encoding]::UTF8.GetBytes("`n"))
                [System.IO.File]::WriteAllBytes($path, $bytes.ToArray())
                Write-ReleaseChecksums $root
            }
        }

        Test-Case 'verifier rejects the historical bare CR at an unapproved offset' {
            Invoke-MutationTest 'historical-control-wrong-offset' 'TEXT_CONTROL' {
                param($root)
                $relativePath = 'paper/master_r2/appendices/B_upper_proof.tex'
                $path = Join-Path $root $relativePath
                $bytes = [System.IO.File]::ReadAllBytes($path)
                $bytes[2517] = 0x0D
                $bytes[2518] = 0x20
                [System.IO.File]::WriteAllBytes($path, $bytes)
                $hash = Get-Hash $path
                $manifestPath = Join-Path $root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
                $lines = [System.Collections.Generic.List[string]](Get-Content -LiteralPath $manifestPath)
                for ($index = 1; $index -lt $lines.Count; $index++) {
                    $fields = $lines[$index].Split("`t")
                    if ($fields[0] -ceq $relativePath) {
                        $fields[2] = $hash
                        $fields[3] = $hash
                        $lines[$index] = $fields -join "`t"
                    }
                }
                Write-Utf8File $manifestPath (($lines -join "`n") + "`n")
                Write-ReleaseChecksums $root
            }
        }
    }

    if ($Group -eq 'All' -or $Group -eq 'History') {
        $historyEmail = 'history.fixture' + '@' + 'example.invalid'
        Test-Case 'default verifier accepts the actual schema-v1 releases in history' {
            $task1Commit = '3a11502c0609647daca945ce5e6c9d516d53346e'
            $legacyMetadataRaw = (& git -C $repoRoot show ($task1Commit + ':manifests/SNAPSHOT_METADATA.json') 2>$null) -join "`n"
            Assert-Equal 0 $LASTEXITCODE 'actual Task 1 metadata bytes are reachable'
            $legacyMetadata = $legacyMetadataRaw | ConvertFrom-Json
            Assert-Equal 1 ([int] $legacyMetadata.schema_version) 'actual Task 1 metadata is schema v1'
            Assert-True ($null -eq $legacyMetadata.authoritative_source.PSObject.Properties['record_sha256']) 'actual Task 1 metadata predates authority hash binding'

            $task2Commit = '5b9dc8e2c029637d5d67befc22239589cbc397ed'
            $transitionalMetadataRaw = (& git -C $repoRoot show ($task2Commit + ':manifests/SNAPSHOT_METADATA.json') 2>$null) -join "`n"
            Assert-Equal 0 $LASTEXITCODE 'actual Task 2 metadata bytes are reachable'
            $transitionalMetadata = $transitionalMetadataRaw | ConvertFrom-Json
            Assert-Equal 1 ([int] $transitionalMetadata.schema_version) 'actual Task 2 metadata is schema v1'
            Assert-True ($null -ne $transitionalMetadata.authoritative_source.PSObject.Properties['record_sha256']) 'actual Task 2 metadata carries the transitional authority binding'

            $result = Invoke-Tool $verifierPath $repoRoot
            Assert-Equal 0 $result.ExitCode "default verifier accepts commit-local schema-v1 history: $($result.Output)"
            Assert-Contains $result.Output 'blockers=0' 'actual schema-v1 history has no blockers'
        }

        $nonreleaseMutations = [ordered]@{
            payload = 'paper/iclr2027_candidate_c8/main.tex'
            document = 'docs/VERIFICATION_REPORT.md'
            manifest = 'manifests/PUBLIC_FILE_MANIFEST.tsv'
            policy = 'tools/public_archive_policy.json'
        }
        foreach ($mutation in $nonreleaseMutations.GetEnumerator()) {
            Test-Case "verifier rejects a nonrelease $($mutation.Key) mutation in history" {
                $root = New-MutationFixture ('history-nonrelease-' + $mutation.Key)
                $relativePath = [string] $mutation.Value
                $fullPath = Join-Path $root $relativePath
                $originalBytes = [System.IO.File]::ReadAllBytes($fullPath)
                $mutatedBytes = [System.Collections.Generic.List[byte]]::new()
                $mutatedBytes.AddRange($originalBytes)
                $mutatedBytes.AddRange([System.Text.Encoding]::UTF8.GetBytes("`nfixture mutation`n"))
                [System.IO.File]::WriteAllBytes($fullPath, $mutatedBytes.ToArray())
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', ('nonrelease ' + $mutation.Key + ' mutation'))
                [System.IO.File]::WriteAllBytes($fullPath, $originalBytes)
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', ('restore nonrelease ' + $mutation.Key + ' mutation'))
                $result = Invoke-Tool $verifierPath $root
                Assert-True ($result.ExitCode -ne 0) "nonrelease $($mutation.Key) mutation fails closed"
                Assert-Contains $result.Output '[HISTORY_NONRELEASE]' "nonrelease $($mutation.Key) mutation reports the allowlist boundary"
            }
        }

        foreach ($deleteCase in @('alone', 'with-payload-document-policy-drift')) {
            Test-Case "verifier rejects complete release-envelope removal in history: $deleteCase" {
                $root = New-MutationFixture ('history-envelope-removed-' + $deleteCase)
                $releaseEnvelopePaths = @(
                    'manifests/PUBLIC_FILE_MANIFEST.tsv',
                    'manifests/EXCLUSION_LEDGER.tsv',
                    'manifests/THIRD_PARTY_LEDGER.tsv',
                    'manifests/CONTROLLING_ARTIFACTS.tsv',
                    'manifests/SNAPSHOT_METADATA.json',
                    'manifests/SHA256SUMS.txt'
                )
                $savedBytes = @{}
                foreach ($relativePath in $releaseEnvelopePaths) {
                    $fullPath = Join-Path $root $relativePath
                    $savedBytes[$relativePath] = [System.IO.File]::ReadAllBytes($fullPath)
                    Remove-Item -LiteralPath $fullPath -Force
                }
                $driftPaths = @()
                if ($deleteCase -eq 'with-payload-document-policy-drift') {
                    $driftPaths = @(
                        'paper/iclr2027_candidate_c8/main.tex',
                        'docs/VERIFICATION_REPORT.md',
                        'tools/public_archive_policy.json'
                    )
                    foreach ($relativePath in $driftPaths) {
                        $fullPath = Join-Path $root $relativePath
                        $savedBytes[$relativePath] = [System.IO.File]::ReadAllBytes($fullPath)
                        $mutatedBytes = [System.Collections.Generic.List[byte]]::new()
                        $mutatedBytes.AddRange([byte[]] $savedBytes[$relativePath])
                        $mutatedBytes.AddRange([System.Text.Encoding]::UTF8.GetBytes("`n "))
                        [System.IO.File]::WriteAllBytes($fullPath, $mutatedBytes.ToArray())
                    }
                }
                $savedIdentity = @($env:GIT_AUTHOR_NAME, $env:GIT_AUTHOR_EMAIL, $env:GIT_COMMITTER_NAME, $env:GIT_COMMITTER_EMAIL)
                try {
                    $env:GIT_AUTHOR_NAME = 'X-BoBoowen'
                    $env:GIT_AUTHOR_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                    $env:GIT_COMMITTER_NAME = 'X-BoBoowen'
                    $env:GIT_COMMITTER_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                    $null = Invoke-Git $root @('add', '--all')
                    $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', ('remove complete release envelope ' + $deleteCase))
                    foreach ($relativePath in @($releaseEnvelopePaths + $driftPaths)) {
                        [System.IO.File]::WriteAllBytes((Join-Path $root $relativePath), [byte[]] $savedBytes[$relativePath])
                    }
                    $null = Invoke-Git $root @('add', '--all')
                    $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', ('restore complete release envelope ' + $deleteCase))
                }
                finally {
                    $env:GIT_AUTHOR_NAME = $savedIdentity[0]
                    $env:GIT_AUTHOR_EMAIL = $savedIdentity[1]
                    $env:GIT_COMMITTER_NAME = $savedIdentity[2]
                    $env:GIT_COMMITTER_EMAIL = $savedIdentity[3]
                }
                $result = Invoke-Tool $verifierPath $root
                Assert-True ($result.ExitCode -ne 0) "complete release-envelope removal fails closed: $deleteCase"
                Assert-Contains $result.Output '[HISTORY_ENVELOPE_REMOVED]' "complete release-envelope removal reports lineage loss: $deleteCase; output=$($result.Output)"
            }
        }

        foreach ($transitionCase in @('stale-checksum', 'valid-checksum')) {
            Test-Case "verifier validates the first complete release-envelope transition: $transitionCase" {
                $root = New-MutationFixture ('history-first-complete-envelope-' + $transitionCase)
                $missingManifest = 'manifests/CONTROLLING_ARTIFACTS.tsv'
                $missingManifestPath = Join-Path $root $missingManifest
                $missingManifestBytes = [System.IO.File]::ReadAllBytes($missingManifestPath)
                $savedIdentity = @($env:GIT_AUTHOR_NAME, $env:GIT_AUTHOR_EMAIL, $env:GIT_COMMITTER_NAME, $env:GIT_COMMITTER_EMAIL)
                try {
                    $env:GIT_AUTHOR_NAME = 'X-BoBoowen'
                    $env:GIT_AUTHOR_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                    $env:GIT_COMMITTER_NAME = 'X-BoBoowen'
                    $env:GIT_COMMITTER_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                    $null = Invoke-Git $root @('checkout', '--quiet', '--orphan', 'partial-pre-release-lineage')
                    Remove-Item -LiteralPath $missingManifestPath -Force
                    $null = Invoke-Git $root @('add', '--all')
                    $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'five-file pre-release envelope')

                    [System.IO.File]::WriteAllBytes($missingManifestPath, $missingManifestBytes)
                    if ($transitionCase -eq 'stale-checksum') {
                        $stalePath = Join-Path $root 'tests/public_archive_policy.tests.ps1'
                        [System.IO.File]::AppendAllText($stalePath, "Write-Output 'stale transition fixture'`n", [System.Text.UTF8Encoding]::new($false))
                    }
                    $null = Invoke-Git $root @('add', '--all')
                    $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', ('first complete release envelope ' + $transitionCase))

                    if ($transitionCase -eq 'stale-checksum') {
                        Write-ReleaseChecksums $root
                        $null = Invoke-Git $root @('add', '--all')
                        $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'repair release checksum after transition')
                    }
                }
                finally {
                    $env:GIT_AUTHOR_NAME = $savedIdentity[0]
                    $env:GIT_AUTHOR_EMAIL = $savedIdentity[1]
                    $env:GIT_COMMITTER_NAME = $savedIdentity[2]
                    $env:GIT_COMMITTER_EMAIL = $savedIdentity[3]
                }
                $result = Invoke-Tool $verifierPath $root
                if ($transitionCase -eq 'stale-checksum') {
                    Assert-True ($result.ExitCode -ne 0) 'first complete envelope with stale checksum fails closed'
                    Assert-Contains $result.Output '[CHECKSUM]' "first complete envelope transition runs the checksum gate: $($result.Output)"
                }
                else {
                    Assert-Equal 0 $result.ExitCode "first complete envelope with a valid inherited checksum passes: $($result.Output)"
                    Assert-Contains $result.Output 'blockers=0' 'valid first complete envelope has no blockers'
                }
            }
        }

        Test-Case 'verifier rejects unsafe content in an ancestor after a clean successor commit' {
            $root = New-MutationFixture 'history-unsafe-then-clean'
            $relativePath = 'docs/ancestor-only.md'
            Write-Utf8File (Join-Path $root $relativePath) ("contact: $historyEmail`n")
            Write-ReleaseChecksums $root
            $null = Invoke-Git $root @('add', '--all')
            $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'unsafe ancestor fixture')
            $null = Invoke-Git $root @('rm', '--quiet', '--', $relativePath)
            Write-ReleaseChecksums $root
            $null = Invoke-Git $root @('add', '--all')
            $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'clean successor fixture')
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'unsafe ancestor is rejected after deletion'
            Assert-Contains $result.Output '[SENSITIVE_CONTENT_HISTORY]' 'unsafe ancestor reports the history category'
            Assert-NotContains $result.Output $historyEmail 'unsafe historical value remains redacted'
        }

        Test-Case 'verifier rejects an unsafe author name in a reachable ancestor' {
            $root = New-MutationFixture 'history-unsafe-identity'
            $relativePath = 'docs/identity-ancestor.md'
            Write-Utf8File (Join-Path $root $relativePath) "temporary identity fixture`n"
            Write-ReleaseChecksums $root
            $savedAuthorName = $env:GIT_AUTHOR_NAME
            try {
                $env:GIT_AUTHOR_NAME = 'Archive Fixture'
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'unsafe identity ancestor')
            }
            finally { $env:GIT_AUTHOR_NAME = $savedAuthorName }
            $null = Invoke-Git $root @('rm', '--quiet', '--', $relativePath)
            Write-ReleaseChecksums $root
            $null = Invoke-Git $root @('add', '--all')
            $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'clean identity successor')
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'unsafe ancestor identity is rejected'
            Assert-Contains $result.Output '[GIT_IDENTITY_HISTORY]' 'unsafe ancestor identity reports the history category'
        }

        Test-Case 'verifier rejects a partial release envelope in an ancestor even when its retained manifest is unchanged' {
            $root = New-MutationFixture 'history-partial-release-envelope'
            $removedManifestPaths = @(
                'manifests/EXCLUSION_LEDGER.tsv',
                'manifests/THIRD_PARTY_LEDGER.tsv',
                'manifests/CONTROLLING_ARTIFACTS.tsv',
                'manifests/SNAPSHOT_METADATA.json',
                'manifests/SHA256SUMS.txt'
            )
            $savedManifestBytes = @{}
            foreach ($relativePath in $removedManifestPaths) {
                $fullPath = Join-Path $root $relativePath
                $savedManifestBytes[$relativePath] = [System.IO.File]::ReadAllBytes($fullPath)
                Remove-Item -LiteralPath $fullPath -Force
            }
            $savedIdentity = @($env:GIT_AUTHOR_NAME, $env:GIT_AUTHOR_EMAIL, $env:GIT_COMMITTER_NAME, $env:GIT_COMMITTER_EMAIL)
            try {
                $env:GIT_AUTHOR_NAME = 'X-BoBoowen'
                $env:GIT_AUTHOR_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                $env:GIT_COMMITTER_NAME = 'X-BoBoowen'
                $env:GIT_COMMITTER_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'partial release envelope ancestor')
                foreach ($relativePath in $removedManifestPaths) {
                    [System.IO.File]::WriteAllBytes((Join-Path $root $relativePath), [byte[]] $savedManifestBytes[$relativePath])
                }
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'complete release envelope successor')
            }
            finally {
                $env:GIT_AUTHOR_NAME = $savedIdentity[0]
                $env:GIT_AUTHOR_EMAIL = $savedIdentity[1]
                $env:GIT_COMMITTER_NAME = $savedIdentity[2]
                $env:GIT_COMMITTER_EMAIL = $savedIdentity[3]
            }
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'partial historical release envelope is rejected'
            $observedCategories = @([regex]::Matches($result.Output, '\[[A-Z_]+\]') | ForEach-Object { $_.Value }) -join ','
            Assert-True $result.Output.Contains('[HISTORY_ENVELOPE_PARTIAL]') "partial historical release reports the lineage-aware envelope category; observed: $observedCategories"
        }

        Test-Case 'verifier validates C8 and C9 history commits with each commit policy' {
            $root = New-MutationFixture 'history-policy-c8-to-c9'
            Set-C9ControllingPolicy $root
            $savedIdentity = @($env:GIT_AUTHOR_NAME, $env:GIT_AUTHOR_EMAIL, $env:GIT_COMMITTER_NAME, $env:GIT_COMMITTER_EMAIL)
            try {
                $env:GIT_AUTHOR_NAME = 'X-BoBoowen'
                $env:GIT_AUTHOR_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                $env:GIT_COMMITTER_NAME = 'X-BoBoowen'
                $env:GIT_COMMITTER_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'C9 controlling policy fixture')
            }
            finally {
                $env:GIT_AUTHOR_NAME = $savedIdentity[0]
                $env:GIT_AUTHOR_EMAIL = $savedIdentity[1]
                $env:GIT_COMMITTER_NAME = $savedIdentity[2]
                $env:GIT_COMMITTER_EMAIL = $savedIdentity[3]
            }
            $result = Invoke-Tool $verifierPath $root
            Assert-Equal 0 $result.ExitCode ("C8 and C9 release commits verify with their own controlling policies: " + $result.Output)
        }

        Test-Case 'verifier rejects an unsafe anonymous-candidate path in a historical policy' {
            $root = New-MutationFixture 'history-unsafe-anonymous-candidate-path'
            $policyPath = Join-Path $root 'tools/public_archive_policy.json'
            $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
            $policy.controlling_artifacts.'Candidate-C8'.repository_relative_source_path = '../README.md'
            Write-Utf8File $policyPath (($policy | ConvertTo-Json -Depth 20) + "`n")
            Write-ReleaseChecksums $root
            $savedIdentity = @($env:GIT_AUTHOR_NAME, $env:GIT_AUTHOR_EMAIL, $env:GIT_COMMITTER_NAME, $env:GIT_COMMITTER_EMAIL)
            try {
                $env:GIT_AUTHOR_NAME = 'X-BoBoowen'
                $env:GIT_AUTHOR_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                $env:GIT_COMMITTER_NAME = 'X-BoBoowen'
                $env:GIT_COMMITTER_EMAIL = 'X-BoBoowen@users.noreply.github.com'
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'unsafe historical candidate path')
                Set-C9ControllingPolicy $root
                $null = Invoke-Git $root @('add', '--all')
                $null = Invoke-Git $root @('-c', 'core.hooksPath=NUL', 'commit', '--quiet', '-m', 'clean C9 successor')
            }
            finally {
                $env:GIT_AUTHOR_NAME = $savedIdentity[0]
                $env:GIT_AUTHOR_EMAIL = $savedIdentity[1]
                $env:GIT_COMMITTER_NAME = $savedIdentity[2]
                $env:GIT_COMMITTER_EMAIL = $savedIdentity[3]
            }
            $result = Invoke-Tool $verifierPath $root
            Assert-True ($result.ExitCode -ne 0) 'unsafe historical anonymous-candidate path is rejected'
            Assert-Contains $result.Output '[HISTORY_POLICY]' 'unsafe historical anonymous-candidate path reports the historical-policy category'
        }
    }

    Write-Output "PASS verify_public_snapshot.tests.ps1 tests=$script:TestsRun"
    exit 0
}
finally {
    $resolvedTemp = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
    $resolvedFixture = [System.IO.Path]::GetFullPath($fixtureParent)
    Assert-True $resolvedFixture.StartsWith($resolvedTemp, [System.StringComparison]::OrdinalIgnoreCase) 'fixture cleanup target remains inside the system temporary directory'
    if (Test-Path -LiteralPath $resolvedFixture) {
        Get-ChildItem -LiteralPath $resolvedFixture -Recurse -Force -ErrorAction SilentlyContinue | ForEach-Object {
            if (-not $_.PSIsContainer) { $_.IsReadOnly = $false }
        }
        Remove-Item -LiteralPath $resolvedFixture -Recurse -Force
    }
}
