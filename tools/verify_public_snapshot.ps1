[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $RepositoryRoot,

    [switch] $InternalCurrentTreeOnly
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$script:Blockers = [System.Collections.Generic.List[object]]::new()
$tracked = @()
$verificationStage = 'start'
$script:ReleaseStage = 'not-started'
$script:StatusRule = 'not-started'
$policy = $null
$script:AiReviewBanner = 'AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.'
$script:ExclusionClasses = @(
    'EXCLUDED_ARCHIVE',
    'EXCLUDED_BUILD_INTERMEDIATE',
    'EXCLUDED_CACHE_OR_TEMP',
    'EXCLUDED_DUPLICATE',
    'EXCLUDED_SENSITIVE',
    'EXCLUDED_THIRD_PARTY',
    'EXCLUDED_UNSUPPORTED_BINARY'
)
$script:InventoryDigestAlgorithm = 'SHA-256 of UTF-8 LF SOURCE_INVENTORY_V1 records (public rows, then exclusion rows)'

function Add-Blocker([string] $Category, [string] $RelativePath, [string] $Locator) {
    $reportedPath = if ([string]::IsNullOrEmpty($RelativePath)) { '<repository>' } else { $RelativePath }
    $script:Blockers.Add([pscustomobject]@{ Category = $Category; Path = $reportedPath; Locator = $Locator })
}

function ConvertTo-SafeRelativePath([string] $Path) {
    if ([string]::IsNullOrWhiteSpace($Path)) { return $null }
    $normalized = $Path.Replace('\', '/')
    if ($normalized.StartsWith('/') -or $normalized -match '^[A-Za-z]:' -or $normalized.Contains("`0")) { return $null }
    foreach ($segment in $normalized.Split('/')) {
        if ([string]::IsNullOrEmpty($segment) -or $segment -eq '.' -or $segment -eq '..' -or
            $segment -match '[\x00-\x1F<>:"|?*]' -or $segment.EndsWith('.') -or $segment.EndsWith(' ')) {
            return $null
        }
    }
    return $normalized
}

function Get-PolicyValues([object] $Policy, [string] $PropertyName) {
    $property = $Policy.PSObject.Properties[$PropertyName]
    if ($null -eq $property -or $null -eq $property.Value) { return @() }
    return @($property.Value | ForEach-Object { [string] $_ })
}

function Get-OrdinalSortedStrings([string[]] $Values) {
    [string[]] $sorted = @($Values)
    [System.Array]::Sort($sorted, [System.StringComparer]::Ordinal)
    return $sorted
}

function Get-ControllingRoleConfiguration([object] $Policy, [string] $Root, [string] $Category = 'POLICY') {
    $artifactProperty = $Policy.PSObject.Properties['controlling_artifacts']
    $hashProperty = $Policy.PSObject.Properties['controlling_hashes']
    if ($null -eq $artifactProperty -or $null -eq $artifactProperty.Value -or $null -eq $hashProperty -or $null -eq $hashProperty.Value) {
        Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-roles-missing'
        return $null
    }
    $artifactRoles = @($artifactProperty.Value.PSObject.Properties | ForEach-Object { [string] $_.Name })
    $hashRoles = @($hashProperty.Value.PSObject.Properties | ForEach-Object { [string] $_.Name })
    $artifactSet = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
    $hashSet = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
    foreach ($role in $artifactRoles) {
        if ([string]::IsNullOrWhiteSpace($role) -or -not $artifactSet.Add($role)) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-artifact-roles-invalid'
            return $null
        }
    }
    foreach ($role in $hashRoles) {
        if ([string]::IsNullOrWhiteSpace($role) -or -not $hashSet.Add($role)) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-hash-roles-invalid'
            return $null
        }
    }
    if ($artifactSet.Count -eq 0 -or $artifactSet.Count -ne $hashSet.Count -or -not $artifactSet.SetEquals($hashSet)) {
        Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-role-sets-mismatch'
        return $null
    }

    $orderProperty = $Policy.PSObject.Properties['controlling_role_order']
    if ($null -eq $orderProperty) {
        $roles = Get-OrdinalSortedStrings $artifactRoles
    }
    else {
        if ($null -eq $orderProperty.Value) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-role-order-invalid'
            return $null
        }
        $roles = @($orderProperty.Value | ForEach-Object { [string] $_ })
        $orderSet = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
        foreach ($role in $roles) {
            if ([string]::IsNullOrWhiteSpace($role) -or -not $orderSet.Add($role)) {
                Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-role-order-invalid'
                return $null
            }
        }
        if ($orderSet.Count -ne $artifactSet.Count -or -not $orderSet.SetEquals($artifactSet)) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-role-order-mismatch'
            return $null
        }
    }

    $resolvedRoot = [System.IO.Path]::GetFullPath($Root)
    $rootPrefix = if ($resolvedRoot.EndsWith([System.IO.Path]::DirectorySeparatorChar)) { $resolvedRoot } else { $resolvedRoot + [System.IO.Path]::DirectorySeparatorChar }
    $artifactPaths = [System.Collections.Generic.Dictionary[string, string]]::new([System.StringComparer]::Ordinal)
    $artifactFullPaths = [System.Collections.Generic.Dictionary[string, string]]::new([System.StringComparer]::Ordinal)
    foreach ($role in $roles) {
        $artifact = $artifactProperty.Value.PSObject.Properties[$role]
        $artifactPath = if ($null -eq $artifact -or $null -eq $artifact.Value) { $null } else { ConvertTo-SafeRelativePath ([string] $artifact.Value.repository_relative_source_path) }
        if ($null -eq $artifactPath) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-artifact-path-unsafe'
            return $null
        }
        $artifactFullPath = [System.IO.Path]::GetFullPath((Join-Path $resolvedRoot $artifactPath))
        if (-not $artifactFullPath.StartsWith($rootPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'controlling-artifact-path-escaped-root'
            return $null
        }
        $artifactPaths.Add($role, $artifactPath)
        $artifactFullPaths.Add($role, $artifactFullPath)
    }

    $anonymousRoleProperty = $Policy.PSObject.Properties['anonymous_candidate_role']
    if ($null -eq $anonymousRoleProperty) {
        $candidateRoles = @($roles | Where-Object { $_ -clike 'Candidate-*' })
        if ($candidateRoles.Count -ne 1) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'anonymous-candidate-role-ambiguous'
            return $null
        }
        $anonymousRole = [string] $candidateRoles[0]
    }
    else {
        $anonymousRole = [string] $anonymousRoleProperty.Value
        if ([string]::IsNullOrWhiteSpace($anonymousRole) -or -not $artifactSet.Contains($anonymousRole)) {
            Add-Blocker $Category 'tools/public_archive_policy.json' 'anonymous-candidate-role-invalid'
            return $null
        }
    }
    return [pscustomobject]@{ Roles = @($roles); AnonymousCandidateRole = $anonymousRole; ArtifactPaths = $artifactPaths; ArtifactFullPaths = $artifactFullPaths }
}

function Test-PolicyPattern([string] $RelativePath, [string[]] $Patterns) {
    foreach ($pattern in $Patterns) {
        if ($RelativePath -clike $pattern) { return $true }
    }
    return $false
}

function Test-ConstrainedBinaryPattern([string] $RelativePath, [string] $Pattern) {
    $pathSeparator = $RelativePath.LastIndexOf('/')
    $patternSeparator = $Pattern.LastIndexOf('/')
    if ($pathSeparator -lt 0 -or $patternSeparator -lt 0) { return $false }
    $pathDirectory = $RelativePath.Substring(0, $pathSeparator)
    $patternDirectory = $Pattern.Substring(0, $patternSeparator)
    if (-not [string]::Equals($pathDirectory, $patternDirectory, [System.StringComparison]::OrdinalIgnoreCase)) {
        return $false
    }
    $pathLeaf = $RelativePath.Substring($pathSeparator + 1)
    $patternLeaf = $Pattern.Substring($patternSeparator + 1)
    return $pathLeaf -like $patternLeaf
}

function Test-AllowedBinaryPath([string] $RelativePath, [object] $Policy) {
    foreach ($allowedPath in (Get-PolicyValues $Policy 'allowed_milestone_files')) {
        if ([string]::Equals($RelativePath, $allowedPath, [System.StringComparison]::Ordinal)) { return $true }
    }
    foreach ($pattern in (Get-PolicyValues $Policy 'allowed_binary_path_patterns')) {
        if (Test-ConstrainedBinaryPattern $RelativePath $pattern) { return $true }
    }
    return $false
}

function Get-MagicClass([string] $Path) {
    $stream = [System.IO.File]::Open($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::Read)
    try {
        $buffer = [byte[]]::new(512)
        $count = $stream.Read($buffer, 0, $buffer.Length)
        $isoBuffer = [byte[]]::new(5)
        $isoCount = 0
        if ($stream.Length -ge 32774) {
            $null = $stream.Seek(32769, [System.IO.SeekOrigin]::Begin)
            $isoCount = $stream.Read($isoBuffer, 0, $isoBuffer.Length)
        }
    }
    finally {
        $stream.Dispose()
    }
    if ($count -ge 4 -and $buffer[0] -eq 0x50 -and $buffer[1] -eq 0x4B -and
        (($buffer[2] -eq 0x03 -and $buffer[3] -eq 0x04) -or ($buffer[2] -eq 0x05 -and $buffer[3] -eq 0x06) -or ($buffer[2] -eq 0x07 -and $buffer[3] -eq 0x08))) { return 'archive' }
    if ($count -ge 2 -and $buffer[0] -eq 0x1F -and $buffer[1] -eq 0x8B) { return 'archive' }
    if ($count -ge 6 -and $buffer[0] -eq 0x37 -and $buffer[1] -eq 0x7A -and $buffer[2] -eq 0xBC -and $buffer[3] -eq 0xAF -and $buffer[4] -eq 0x27 -and $buffer[5] -eq 0x1C) { return 'archive' }
    if ($count -ge 262 -and $buffer[257] -eq 0x75 -and $buffer[258] -eq 0x73 -and $buffer[259] -eq 0x74 -and $buffer[260] -eq 0x61 -and $buffer[261] -eq 0x72) { return 'archive' }
    if ($count -ge 3 -and $buffer[0] -eq 0x42 -and $buffer[1] -eq 0x5A -and $buffer[2] -eq 0x68) { return 'archive' }
    if ($count -ge 6 -and $buffer[0] -eq 0xFD -and $buffer[1] -eq 0x37 -and $buffer[2] -eq 0x7A -and $buffer[3] -eq 0x58 -and $buffer[4] -eq 0x5A -and $buffer[5] -eq 0x00) { return 'archive' }
    if ($count -ge 7 -and $buffer[0] -eq 0x52 -and $buffer[1] -eq 0x61 -and $buffer[2] -eq 0x72 -and $buffer[3] -eq 0x21 -and $buffer[4] -eq 0x1A -and $buffer[5] -eq 0x07 -and ($buffer[6] -eq 0x00 -or $buffer[6] -eq 0x01)) { return 'archive' }
    if ($count -ge 4 -and $buffer[0] -eq 0x28 -and $buffer[1] -eq 0xB5 -and $buffer[2] -eq 0x2F -and $buffer[3] -eq 0xFD) { return 'archive' }
    if ($count -ge 4 -and $buffer[0] -eq 0x04 -and $buffer[1] -eq 0x22 -and $buffer[2] -eq 0x4D -and $buffer[3] -eq 0x18) { return 'archive' }
    if ($count -ge 4 -and $buffer[0] -eq 0x4D -and $buffer[1] -eq 0x53 -and $buffer[2] -eq 0x43 -and $buffer[3] -eq 0x46) { return 'archive' }
    if ($isoCount -eq 5 -and $isoBuffer[0] -eq 0x43 -and $isoBuffer[1] -eq 0x44 -and $isoBuffer[2] -eq 0x30 -and $isoBuffer[3] -eq 0x30 -and $isoBuffer[4] -eq 0x31) { return 'archive' }
    if ($count -ge 5 -and $buffer[0] -eq 0x25 -and $buffer[1] -eq 0x50 -and $buffer[2] -eq 0x44 -and $buffer[3] -eq 0x46 -and $buffer[4] -eq 0x2D) { return 'pdf' }
    if ($count -ge 8 -and $buffer[0] -eq 0x89 -and $buffer[1] -eq 0x50 -and $buffer[2] -eq 0x4E -and $buffer[3] -eq 0x47 -and $buffer[4] -eq 0x0D -and $buffer[5] -eq 0x0A -and $buffer[6] -eq 0x1A -and $buffer[7] -eq 0x0A) { return 'png' }
    return 'other'
}

function Test-ExcludedPathSegment([string] $RelativePath, [object] $Policy) {
    $segments = $RelativePath.Split('/')
    if ($segments.Count -le 1) { return $false }
    foreach ($segment in $segments[0..($segments.Count - 2)]) {
        foreach ($pattern in (Get-PolicyValues $Policy 'path_exclusions')) {
            if ($segment -like $pattern) { return $true }
        }
    }
    return $false
}

function Test-ArchiveSuffix([string] $RelativePath, [object] $Policy) {
    $lower = $RelativePath.ToLowerInvariant()
    foreach ($extension in (Get-PolicyValues $Policy 'archive_extensions')) {
        if ($lower.EndsWith($extension.ToLowerInvariant())) { return $true }
    }
    return $false
}

function Test-BuildIntermediate([string] $RelativePath, [object] $Policy) {
    $lower = $RelativePath.ToLowerInvariant()
    foreach ($extension in (Get-PolicyValues $Policy 'always_excluded_extensions')) {
        if ($lower.EndsWith($extension.ToLowerInvariant()) -and -not (Test-ArchiveSuffix $RelativePath $Policy)) { return $true }
    }
    return Test-ExcludedPathSegment $RelativePath $Policy
}

function Test-TextPath([string] $RelativePath, [object] $Policy) {
    $extension = [System.IO.Path]::GetExtension($RelativePath).ToLowerInvariant()
    if ((Get-PolicyValues $Policy 'text_extensions') -contains $extension) { return $true }
    return $RelativePath -in @('.gitattributes', '.gitignore', 'LICENSE')
}

function Test-TrackedPolicy([string] $Root, [string[]] $TrackedPaths, [object] $Policy) {
    $maximumBytes = [int64] $Policy.maximum_file_bytes
    foreach ($relativePath in $TrackedPaths) {
        if ($relativePath -match '(?i)(?:^|/)[^/]*(?:worktree|source[-_]?cache|private[-_]?cache)[^/]*(?:/|$)') {
            Add-Blocker 'UNSAFE_PATH' '<redacted-path>' 'name'
        }
        $fullPath = Join-Path $Root $relativePath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) {
            Add-Blocker 'TRACKED_PATH' $relativePath 'missing-file'
            continue
        }
        $file = Get-Item -LiteralPath $fullPath
        if ([int64] $file.Length -ge $maximumBytes) {
            Add-Blocker 'FILE_SIZE' $relativePath 'policy-limit'
            continue
        }
        if (Test-ArchiveSuffix $relativePath $Policy) {
            Add-Blocker 'TRACKED_ARCHIVE' $relativePath 'suffix'
            continue
        }
        if (Test-BuildIntermediate $relativePath $Policy) {
            Add-Blocker 'TRACKED_BUILD_INTERMEDIATE' $relativePath 'policy'
            continue
        }
        $magic = Get-MagicClass $fullPath
        if ($magic -eq 'archive') {
            Add-Blocker 'TRACKED_ARCHIVE' $relativePath 'magic'
            continue
        }
        $extension = [System.IO.Path]::GetExtension($relativePath).ToLowerInvariant()
        if ($extension -eq '.pdf') {
            if ($magic -ne 'pdf') { Add-Blocker 'BINARY_MAGIC' $relativePath 'pdf-mismatch' }
            if (-not (Test-AllowedBinaryPath $relativePath $Policy)) { Add-Blocker 'THIRD_PARTY_BINARY' $relativePath 'not-allowlisted' }
            continue
        }
        if ($extension -eq '.png') {
            if ($magic -ne 'png') { Add-Blocker 'BINARY_MAGIC' $relativePath 'png-mismatch' }
            if (-not (Test-AllowedBinaryPath $relativePath $Policy)) { Add-Blocker 'TRACKED_UNSUPPORTED_BINARY' $relativePath 'not-allowlisted' }
            continue
        }
        if (-not (Test-TextPath $relativePath $Policy)) {
            Add-Blocker 'TRACKED_UNSUPPORTED_BINARY' $relativePath 'extension'
        }
    }
}

function Test-TrackedModes([string] $Root) {
    $entries = @(& git -C $Root ls-files -s 2>$null)
    if ($LASTEXITCODE -ne 0) {
        Add-Blocker 'REPOSITORY' '' 'index-modes-unavailable'
        return
    }
    foreach ($entry in $entries) {
        if ([string] $entry -notmatch '^(\d{6})\s+[0-9a-fA-F]{40,64}\s+\d+\t(.+)$') {
            Add-Blocker 'REPOSITORY' '' 'invalid-index-entry'
            continue
        }
        $mode = $Matches[1]
        $relativePath = $Matches[2]
        if ($mode -ne '100644') { Add-Blocker 'TRACKED_LINK' $relativePath 'index-mode' }
        $fullPath = Join-Path $Root $relativePath
        if (Test-Path -LiteralPath $fullPath) {
            $attributes = [System.IO.File]::GetAttributes($fullPath)
            if (($attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                Add-Blocker 'TRACKED_LINK' $relativePath 'reparse-point'
            }
        }
    }
}

function Get-Sha256([string] $Path) {
    return (Get-FileHash -Algorithm SHA256 -LiteralPath $Path).Hash.ToUpperInvariant()
}

function Get-Sha256Bytes([byte[]] $Bytes) {
    $sha256 = [System.Security.Cryptography.SHA256]::Create()
    try { return ([System.BitConverter]::ToString($sha256.ComputeHash($Bytes))).Replace('-', '') }
    finally { $sha256.Dispose() }
}

function Test-ExactTsvHeader([string] $Path, [string[]] $ExpectedHeader) {
    try { $firstLine = ([System.IO.File]::ReadAllText($Path) -split "`r?`n", 2)[0] }
    catch { return $false }
    return $firstLine -ceq ($ExpectedHeader -join "`t")
}

function New-OrdinalSet {
    return ,([System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal))
}

function Get-OverlayPathSet {
    $set = New-OrdinalSet
    foreach ($path in @(
        '.gitattributes',
        '.gitignore',
        'CONTENT_RIGHTS.md',
        'LICENSE',
        'PUBLICATION_STATUS.md',
        'README.md',
        'README.zh-CN.md',
        'THIRD_PARTY_NOTICE.md',
        'docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md',
        'docs/DECISION_AND_PHASE_MAP.md',
        'docs/FILE_MAP.md',
        'docs/HISTORICAL_TEX_ERRATUM.md',
        'docs/MANUSCRIPT_VERSION_MAP.md',
        'docs/PROJECT_OVERVIEW.md',
        'docs/PUBLIC_RELEASE_POLICY.md',
        'docs/REPRODUCIBILITY.md',
        'docs/RESEARCH_TIMELINE.md',
        'docs/SCIENTIFIC_RESULT.md',
        'docs/THEOREM_AND_PROOF_INDEX.md',
        'docs/VALIDATION_AND_AUDIT_INDEX.md',
        'docs/VERIFICATION_REPORT.md',
        'docs/superpowers/plans/2026-08-27-public-archive-implementation.md',
        'docs/superpowers/specs/2026-08-27-public-archive-design.md',
        'manifests/CONTROLLING_ARTIFACTS.tsv',
        'manifests/EXCLUSION_LEDGER.tsv',
        'manifests/PUBLIC_FILE_MANIFEST.tsv',
        'manifests/SNAPSHOT_METADATA.json',
        'manifests/SHA256SUMS.txt',
        'manifests/THIRD_PARTY_LEDGER.tsv',
        'review/README.md',
        'tests/build_public_snapshot.adversarial.tests.ps1',
        'tests/build_public_snapshot.tests.ps1',
        'tests/public_archive_policy.tests.ps1',
        'tests/verify_public_snapshot.tests.ps1',
        'tools/build_public_snapshot.ps1',
        'tools/public_archive_policy.json',
        'tools/scan_sensitive_content.ps1',
        'tools/verify_public_snapshot.ps1'
    )) {
        $null = $set.Add($path)
    }
    return ,$set
}

function Test-PublicManifest([string] $Root, [string[]] $TrackedPaths, [object] $Policy) {
    $manifestPath = Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
    if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) {
        Add-Blocker 'PUBLIC_MANIFEST' 'manifests/PUBLIC_FILE_MANIFEST.tsv' 'missing'
        return
    }
    if (-not (Test-ExactTsvHeader $manifestPath @('public_path', 'source_relative_path', 'source_sha256', 'public_sha256', 'source_bytes', 'bytes', 'publication_class', 'transformation'))) {
        Add-Blocker 'PUBLIC_MANIFEST' 'manifests/PUBLIC_FILE_MANIFEST.tsv' 'schema'
        return
    }
    try { $rows = @(Import-Csv -Delimiter "`t" -LiteralPath $manifestPath) }
    catch {
        Add-Blocker 'PUBLIC_MANIFEST' 'manifests/PUBLIC_FILE_MANIFEST.tsv' 'parse'
        return
    }
    $publicPaths = New-OrdinalSet
    $sourcePaths = New-OrdinalSet
    $trackedSet = New-OrdinalSet
    $overlay = Get-OverlayPathSet
    foreach ($path in $TrackedPaths) { $null = $trackedSet.Add($path) }
    foreach ($row in $rows) {
        $publicPath = ConvertTo-SafeRelativePath ([string] $row.public_path)
        $sourcePath = ConvertTo-SafeRelativePath ([string] $row.source_relative_path)
        if ($null -eq $publicPath -or $null -eq $sourcePath) {
            Add-Blocker 'PUBLIC_MANIFEST' 'manifests/PUBLIC_FILE_MANIFEST.tsv' 'unsafe-path'
            continue
        }
        if (-not $publicPaths.Add($publicPath)) { Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'duplicate-public-row' }
        if (-not $sourcePaths.Add($sourcePath)) { Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'duplicate-source-row' }
        if ($overlay.Contains($publicPath)) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'release-overlay-contamination'
        }
        if (-not $trackedSet.Contains($publicPath)) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'extra-row'
            continue
        }
        $fullPath = Join-Path $Root $publicPath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'missing-file'
            continue
        }
        $actualHash = Get-Sha256 $fullPath
        $actualBytes = (Get-Item -LiteralPath $fullPath).Length
        if ([string] $row.public_sha256 -notmatch '^[A-Fa-f0-9]{64}$' -or -not [string]::Equals($actualHash, ([string] $row.public_sha256).ToUpperInvariant(), [System.StringComparison]::Ordinal)) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'hash-mismatch'
        }
        $rowBytes = [int64] 0
        if (-not [int64]::TryParse([string] $row.bytes, [ref] $rowBytes) -or $rowBytes -ne $actualBytes) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'byte-mismatch'
        }
        $sourceBytes = [int64] 0
        if (-not [int64]::TryParse([string] $row.source_bytes, [ref] $sourceBytes) -or $sourceBytes -lt 0) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'source-byte-count'
        }
        if ([string] $row.source_sha256 -notmatch '^[A-Fa-f0-9]{64}$') { Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'source-hash-format' }
        if ([string] $row.publication_class -notin @('PUBLIC_BYTE_IDENTICAL', 'PUBLIC_SANITIZED_DERIVATIVE')) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'class'
        }
        elseif ([string] $row.publication_class -eq 'PUBLIC_BYTE_IDENTICAL' -and
            -not [string]::Equals([string] $row.source_sha256, [string] $row.public_sha256, [System.StringComparison]::OrdinalIgnoreCase)) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'byte-identical-hash'
        }
        elseif ([string] $row.publication_class -eq 'PUBLIC_BYTE_IDENTICAL' -and $sourceBytes -ne $actualBytes) {
            Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'byte-identical-source-bytes'
        }
        elseif ([string] $row.publication_class -eq 'PUBLIC_SANITIZED_DERIVATIVE') {
            if (-not ([string] $row.transformation).EndsWith('DERIVATIVE_NOTICE')) {
                Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'derivative-label'
            }
            if ([string]::Equals([string] $row.source_sha256, [string] $row.public_sha256, [System.StringComparison]::OrdinalIgnoreCase)) {
                Add-Blocker 'PUBLIC_MANIFEST' $publicPath 'derivative-source-public-equality'
            }
        }
    }

    $includedRoots = Get-PolicyValues $Policy 'included_roots'
    foreach ($path in $TrackedPaths) {
        if ($overlay.Contains($path)) { continue }
        $rootName = $path.Split('/')[0]
        $isResearchPayload = $includedRoots -contains $rootName -or (Get-PolicyValues $Policy 'included_root_files') -contains $path
        if ($isResearchPayload -and -not $publicPaths.Contains($path)) {
            Add-Blocker 'PUBLIC_MANIFEST' $path 'missing-row'
        }
        elseif (-not $isResearchPayload) {
            Add-Blocker 'PUBLIC_MANIFEST' $path 'unbounded-overlay'
        }
    }
}

function Test-LedgerRelations([string] $Root) {
    $exclusionPath = Join-Path $Root 'manifests/EXCLUSION_LEDGER.tsv'
    $thirdPartyPath = Join-Path $Root 'manifests/THIRD_PARTY_LEDGER.tsv'
    if (-not (Test-Path -LiteralPath $exclusionPath -PathType Leaf) -or -not (Test-Path -LiteralPath $thirdPartyPath -PathType Leaf)) {
        Add-Blocker 'LEDGER_RELATION' 'manifests' 'missing-ledger'
        return
    }
    if (-not (Test-ExactTsvHeader $exclusionPath @('source_relative_path', 'source_sha256', 'bytes', 'exclusion_class', 'reason')) -or
        -not (Test-ExactTsvHeader $thirdPartyPath @('source_relative_path', 'source_sha256', 'bytes', 'public_locator', 'disposition'))) {
        Add-Blocker 'LEDGER_SCHEMA' 'manifests' 'header'
        return
    }
    try {
        $exclusions = @(Import-Csv -Delimiter "`t" -LiteralPath $exclusionPath)
        $thirdPartyRows = @(Import-Csv -Delimiter "`t" -LiteralPath $thirdPartyPath)
    }
    catch {
        Add-Blocker 'LEDGER_RELATION' 'manifests' 'parse'
        return
    }
    $exclusionByPath = @{}
    $seenClasses = New-OrdinalSet
    $allowedReasons = @(
        'Archive payload excluded.',
        'Binary or file type is not allowlisted.',
        'Binary payload has a text extension.',
        'Build-intermediate extension excluded.',
        'Exact duplicate payload excluded.',
        'Excluded by build-intermediate path policy.',
        'Excluded by cache-or-temporary path policy.',
        'Excluded by exact sensitive-path policy.',
        'Excluded by sensitive-path policy.',
        'Payload exceeds the public size limit.',
        'Path is outside the public allowlist.',
        'Sensitive content excluded.',
        'Sensitive source path excluded.',
        'Text payload is not valid UTF-8.',
        'Third-party payload excluded.'
    )
    foreach ($row in $exclusions) {
        $path = [string] $row.source_relative_path
        if ($exclusionByPath.ContainsKey($path)) {
            Add-Blocker 'LEDGER_RELATION' 'manifests/EXCLUSION_LEDGER.tsv' 'duplicate-row'
        }
        else { $exclusionByPath[$path] = $row }
        $bytes = [int64] 0
        $class = [string] $row.exclusion_class
        $reason = [string] $row.reason
        if ($null -eq (ConvertTo-SafeRelativePath $path) -or
            [string] $row.source_sha256 -notmatch '^[A-Fa-f0-9]{64}$' -or
            -not [int64]::TryParse([string] $row.bytes, [ref] $bytes) -or $bytes -lt 0 -or
            $class -notin $script:ExclusionClasses -or
            [string]::IsNullOrWhiteSpace($reason) -or $reason -notin $allowedReasons) {
            Add-Blocker 'LEDGER_RELATION' 'manifests/EXCLUSION_LEDGER.tsv' 'invalid-row'
            Add-Blocker 'LEDGER_SCHEMA' 'manifests/EXCLUSION_LEDGER.tsv' 'required-fields'
        }
        if ($class -in $script:ExclusionClasses) { $null = $seenClasses.Add($class) }
    }
    foreach ($class in $script:ExclusionClasses) {
        if (-not $seenClasses.Contains($class)) { Add-Blocker 'LEDGER_SCHEMA' 'manifests/EXCLUSION_LEDGER.tsv' ('missing-class-' + $class) }
    }
    $thirdPartySet = New-OrdinalSet
    foreach ($row in $thirdPartyRows) {
        $path = [string] $row.source_relative_path
        $thirdPartyBytes = [int64] 0
        if (-not $thirdPartySet.Add($path)) { Add-Blocker 'LEDGER_RELATION' 'manifests/THIRD_PARTY_LEDGER.tsv' 'duplicate-row' }
        if ($null -eq (ConvertTo-SafeRelativePath $path) -or
            [string] $row.source_sha256 -notmatch '^[A-Fa-f0-9]{64}$' -or
            -not [int64]::TryParse([string] $row.bytes, [ref] $thirdPartyBytes) -or $thirdPartyBytes -lt 0 -or
            -not [string]::IsNullOrEmpty([string] $row.public_locator) -or
            [string] $row.disposition -cne 'Excluded; payload not redistributed.') {
            Add-Blocker 'LEDGER_SCHEMA' 'manifests/THIRD_PARTY_LEDGER.tsv' 'required-fields'
        }
        if (-not $exclusionByPath.ContainsKey($path)) {
            Add-Blocker 'LEDGER_RELATION' 'manifests/THIRD_PARTY_LEDGER.tsv' 'missing-exclusion'
            continue
        }
        $exclusion = $exclusionByPath[$path]
        if ([string] $exclusion.exclusion_class -ne 'EXCLUDED_THIRD_PARTY' -or
            -not [string]::Equals([string] $exclusion.source_sha256, [string] $row.source_sha256, [System.StringComparison]::OrdinalIgnoreCase) -or
            [string] $exclusion.bytes -ne [string] $row.bytes) {
            Add-Blocker 'LEDGER_RELATION' 'manifests/THIRD_PARTY_LEDGER.tsv' 'inconsistent-relation'
        }
    }
    foreach ($row in $exclusions) {
        if ([string] $row.exclusion_class -eq 'EXCLUDED_THIRD_PARTY' -and -not $thirdPartySet.Contains([string] $row.source_relative_path)) {
            Add-Blocker 'LEDGER_RELATION' 'manifests/EXCLUSION_LEDGER.tsv' 'missing-third-party-row'
        }
    }
}

function Get-SourceInventoryDigest([object[]] $PublicRows, [object[]] $ExcludedRows) {
    $lines = [System.Collections.Generic.List[string]]::new()
    $lines.Add('SOURCE_INVENTORY_V1')
    foreach ($row in $PublicRows) {
        $lines.Add((@(
            'PUBLIC', [string] $row.source_relative_path, [string] $row.source_sha256,
            [string] $row.source_bytes, [string] $row.public_path, [string] $row.public_sha256,
            [string] $row.bytes, [string] $row.publication_class, [string] $row.transformation
        ) -join "`t"))
    }
    foreach ($row in $ExcludedRows) {
        $lines.Add((@(
            'EXCLUDED', [string] $row.source_relative_path, [string] $row.source_sha256,
            [string] $row.bytes, [string] $row.exclusion_class, [string] $row.reason
        ) -join "`t"))
    }
    return Get-Sha256Bytes ([System.Text.UTF8Encoding]::new($false).GetBytes(($lines -join "`n") + "`n"))
}

function Get-RawPolicyFreezeTime([string] $Root) {
    $policyPath = Join-Path $Root 'tools/public_archive_policy.json'
    try {
        $policyRaw = [System.IO.File]::ReadAllText($policyPath)
        $freezeMatches = [regex]::Matches($policyRaw, '"source_freeze_time"\s*:\s*"(?<freeze>[^"\r\n]+)"')
        if ($freezeMatches.Count -eq 1) { return [string] $freezeMatches[0].Groups['freeze'].Value }
    }
    catch { }
    return $null
}

function Test-SnapshotMetadata([string] $Root, [object] $Policy) {
    $relativePath = 'manifests/SNAPSHOT_METADATA.json'
    $path = Join-Path $Root $relativePath
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'missing'
        return
    }
    try {
        $raw = [System.IO.File]::ReadAllText($path)
        $metadata = $raw | ConvertFrom-Json
        $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'))
        $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/EXCLUSION_LEDGER.tsv'))
        $thirdPartyRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/THIRD_PARTY_LEDGER.tsv'))
        $controllingRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $Root 'manifests/CONTROLLING_ARTIFACTS.tsv'))
    }
    catch {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'parse'
        return
    }
    $controllingRoles = Get-ControllingRoleConfiguration $Policy $Root 'SNAPSHOT_METADATA'
    if ($null -eq $controllingRoles) { return }
    $snapshotLockProperty = $Policy.PSObject.Properties['snapshot_lock']
    if ($null -eq $snapshotLockProperty -or $null -eq $snapshotLockProperty.Value) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'policy-lock'
        return
    }
    $snapshotLock = $snapshotLockProperty.Value
    $freezeProperty = $snapshotLock.PSObject.Properties['source_freeze_time']
    if ($null -eq $freezeProperty -or $null -eq $freezeProperty.Value) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'policy-lock-freeze-time'
        return
    }
    $expectedFreeze = Get-RawPolicyFreezeTime $Root
    if ([string]::IsNullOrEmpty($expectedFreeze) -or $raw -notmatch '"freeze_time"\s*:\s*"(?<freeze>[^"]+)"' -or [string] $matches['freeze'] -cne $expectedFreeze) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'freeze-time'
    }
    $metadataSchema = [int] $metadata.schema_version
    $policySchema = [int] $snapshotLock.schema_version
    if ($metadataSchema -notin @(1, 2) -or $policySchema -ne $metadataSchema) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'schema-version'
    }
    $recordLocator = ConvertTo-SafeRelativePath ([string] $metadata.authoritative_source.record_locator)
    if ($null -eq $recordLocator -or $recordLocator -cne [string] $snapshotLock.source_freeze_record) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'freeze-record'
    }
    $recordHashProperty = $metadata.authoritative_source.PSObject.Properties['record_sha256']
    $recordBytesProperty = $metadata.authoritative_source.PSObject.Properties['record_bytes']
    $legacySchema = $metadataSchema -eq 1 -and $null -eq $recordHashProperty -and $null -eq $recordBytesProperty
    if ($null -ne $recordLocator -and $recordLocator -ceq [string] $snapshotLock.source_freeze_record -and $legacySchema) {
        $recordPath = Join-Path $Root $recordLocator
        if (-not (Test-Path -LiteralPath $recordPath -PathType Leaf) -or
            -not [System.IO.File]::ReadAllText($recordPath).Contains($expectedFreeze)) {
            Add-Blocker 'SNAPSHOT_METADATA' $recordLocator 'freeze-record-evidence'
        }
    }
    elseif ($null -ne $recordLocator -and $recordLocator -ceq [string] $snapshotLock.source_freeze_record -and $metadataSchema -in @(1, 2)) {
        [int64] $recordBytes = -1
        $recordHash = if ($null -eq $recordHashProperty) { '' } else { [string] $recordHashProperty.Value }
        $recordBindingValid = $recordHash -cmatch '^[A-F0-9]{64}$' -and
            $null -ne $recordBytesProperty -and
            [int64]::TryParse([string] $recordBytesProperty.Value, [ref] $recordBytes) -and
            $recordBytes -ge 0
        if (-not $recordBindingValid) {
            Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'freeze-record-binding'
        }
        else {
            $publicRecordRows = @($publicRows | Where-Object {
                [string] $_.source_relative_path -ceq $recordLocator -and
                [string] $_.source_sha256 -ceq $recordHash -and
                [string] $_.source_bytes -ceq [string] $recordBytes
            })
            $excludedRecordRows = @($excludedRows | Where-Object {
                [string] $_.source_sha256 -ceq $recordHash -and
                [string] $_.bytes -ceq [string] $recordBytes
            })
            $recordPath = Join-Path $Root $recordLocator
            if (Test-Path -LiteralPath $recordPath -PathType Leaf) {
                if ($publicRecordRows.Count -ne 1 -or $excludedRecordRows.Count -ne 0 -or
                    -not [System.IO.File]::ReadAllText($recordPath).Contains($expectedFreeze)) {
                    Add-Blocker 'SNAPSHOT_METADATA' $recordLocator 'freeze-record-evidence'
                }
            }
            else {
                $excludedLocator = if ($excludedRecordRows.Count -eq 1) { [string] $excludedRecordRows[0].source_relative_path } else { '' }
                $excludedLocatorBound = $excludedLocator -ceq $recordLocator
                if ($publicRecordRows.Count -ne 0 -or $excludedRecordRows.Count -ne 1 -or
                    [string] $excludedRecordRows[0].exclusion_class -cne 'EXCLUDED_SENSITIVE' -or -not $excludedLocatorBound) {
                    Add-Blocker 'SNAPSHOT_METADATA' $recordLocator 'freeze-record-exclusion-binding'
                }
            }
        }
    }

    [int64] $sourceBytes = 0
    $sourceBytesValid = $true
    foreach ($row in $publicRows) {
        $value = [int64] 0
        if (-not [int64]::TryParse([string] $row.source_bytes, [ref] $value) -or $value -lt 0) { $sourceBytesValid = $false }
        else { $sourceBytes += $value }
    }
    foreach ($row in $excludedRows) {
        $value = [int64] 0
        if (-not [int64]::TryParse([string] $row.bytes, [ref] $value) -or $value -lt 0) { $sourceBytesValid = $false }
        else { $sourceBytes += $value }
    }
    $sourceCount = $publicRows.Count + $excludedRows.Count
    if (-not $sourceBytesValid -or
        [int64] $metadata.authoritative_source.bytes -ne $sourceBytes -or
        [int64] $snapshotLock.source_bytes -ne $sourceBytes) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'source-bytes'
    }
    if ([int] $metadata.authoritative_source.file_count -ne $sourceCount -or
        [int] $snapshotLock.source_file_count -ne $sourceCount) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'source-count'
    }
    if ([int] $metadata.accounting.public_manifest_count -ne $publicRows.Count -or
        [int] $metadata.accounting.exclusion_count -ne $excludedRows.Count -or
        [int] $metadata.accounting.third_party_count -ne $thirdPartyRows.Count -or
        [int] $metadata.accounting.public_plus_exclusion_total -ne $sourceCount) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'accounting-counts'
    }

    $histogramProperties = @($metadata.accounting.exclusion_class_histogram.PSObject.Properties)
    if ($histogramProperties.Count -ne $script:ExclusionClasses.Count) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'histogram-schema'
    }
    foreach ($class in $script:ExclusionClasses) {
        $property = $metadata.accounting.exclusion_class_histogram.PSObject.Properties[$class]
        $actualCount = @($excludedRows | Where-Object exclusion_class -ceq $class).Count
        if ($null -eq $property -or [int] $property.Value -ne $actualCount) {
            Add-Blocker 'SNAPSHOT_METADATA' $relativePath ('histogram-' + $class)
        }
    }
    if ([string] $metadata.accounting.inventory_digest_algorithm -cne $script:InventoryDigestAlgorithm -or
        [string] $metadata.accounting.inventory_sha256 -notmatch '^[A-F0-9]{64}$' -or
        -not [string]::Equals([string] $metadata.accounting.inventory_sha256, (Get-SourceInventoryDigest $publicRows $excludedRows), [System.StringComparison]::Ordinal)) {
        Add-Blocker 'SNAPSHOT_METADATA' $relativePath 'inventory-digest'
    }
    foreach ($manifestName in @('PUBLIC_FILE_MANIFEST.tsv', 'EXCLUSION_LEDGER.tsv', 'THIRD_PARTY_LEDGER.tsv', 'CONTROLLING_ARTIFACTS.tsv')) {
        $hashProperty = $metadata.manifest_sha256.PSObject.Properties[$manifestName]
        $manifestPath = Join-Path $Root ('manifests/' + $manifestName)
        if ($null -eq $hashProperty -or [string] $hashProperty.Value -notmatch '^[A-F0-9]{64}$' -or
            -not [string]::Equals([string] $hashProperty.Value, (Get-Sha256 $manifestPath), [System.StringComparison]::Ordinal)) {
            Add-Blocker 'SNAPSHOT_METADATA' $relativePath ('manifest-hash-' + $manifestName)
        }
    }

    foreach ($role in $controllingRoles.Roles) {
        $controlRow = @($controllingRows | Where-Object role -ceq $role)
        $metadataProperty = $metadata.controlling_artifacts.PSObject.Properties[$role]
        $policyArtifactPath = $controllingRoles.ArtifactPaths[$role]
        $policyArtifactProperty = $Policy.controlling_artifacts.PSObject.Properties[$role]
        $policyHashProperty = $Policy.controlling_hashes.PSObject.Properties[$role]
        if ($controlRow.Count -ne 1 -or $null -eq $metadataProperty -or $null -eq $policyArtifactProperty -or $null -eq $policyHashProperty) {
            Add-Blocker 'SNAPSHOT_METADATA' $relativePath ('control-' + $role)
            continue
        }
        $row = $controlRow[0]
        if ([string] $metadataProperty.Value.path -cne [string] $row.repository_relative_source_path -or
            [string] $metadataProperty.Value.sha256 -cne ([string] $row.sha256).ToUpperInvariant() -or
            [string] $metadataProperty.Value.status -cne [string] $row.publication_status -or
            [string] $row.repository_relative_source_path -cne $policyArtifactPath -or
            [string] $row.publication_status -cne [string] $policyArtifactProperty.Value.publication_status -or
            -not [string]::Equals([string] $row.sha256, [string] $policyHashProperty.Value, [System.StringComparison]::OrdinalIgnoreCase)) {
            Add-Blocker 'SNAPSHOT_METADATA' $relativePath ('control-binding-' + $role)
        }
    }
}

function Test-ReviewNotices([string] $Root) {
    $reviewRoot = Join-Path $Root 'review'
    $readmePath = Join-Path $reviewRoot 'README.md'
    if (-not (Test-Path -LiteralPath $readmePath -PathType Leaf)) {
        Add-Blocker 'AI_REVIEW_NOTICE' 'review/README.md' 'missing-directory-guide'
    }
    $manifestPath = Join-Path $Root 'manifests/PUBLIC_FILE_MANIFEST.tsv'
    if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) { return }
    try { $manifestRows = @(Import-Csv -Delimiter "`t" -LiteralPath $manifestPath) }
    catch { return }
    foreach ($file in Get-ChildItem -LiteralPath $reviewRoot -File -Filter '*.md' -Recurse -ErrorAction SilentlyContinue) {
        $relativePath = Get-RelativePathForReport $Root $file.FullName
        if ($relativePath -ceq 'review/README.md') { continue }
        $text = [System.IO.File]::ReadAllText($file.FullName)
        $bannerMatches = [regex]::Matches($text, [regex]::Escape($script:AiReviewBanner))
        $bannerIndex = $text.IndexOf($script:AiReviewBanner, [System.StringComparison]::Ordinal)
        if ($bannerMatches.Count -ne 1 -or $bannerIndex -lt 0 -or $bannerIndex -gt 1024) {
            Add-Blocker 'AI_REVIEW_NOTICE' $relativePath 'missing-or-duplicate-banner'
        }
        $scoreOrVerdict = [regex]::Match($text, '(?im)^\s*(?:#+\s*)?(?:score|verdict|recommendation|decision)\b')
        if ($scoreOrVerdict.Success -and ($bannerIndex -lt 0 -or $bannerIndex -gt $scoreOrVerdict.Index)) {
            Add-Blocker 'AI_REVIEW_NOTICE' $relativePath 'banner-after-score-or-verdict'
        }
        if ([regex]::Matches($text, 'PUBLIC SANITIZED DERIVATIVE:').Count -ne 1) {
            Add-Blocker 'AI_REVIEW_NOTICE' $relativePath 'derivative-notice'
        }
        $rows = @($manifestRows | Where-Object public_path -ceq $relativePath)
        if ($rows.Count -ne 1 -or [string] $rows[0].publication_class -cne 'PUBLIC_SANITIZED_DERIVATIVE') {
            Add-Blocker 'AI_REVIEW_NOTICE' $relativePath 'manifest-class'
            continue
        }
        $transformations = @(([string] $rows[0].transformation).Split(';'))
        if ($transformations -notcontains 'AI_REVIEW_NOTICE' -or
            $transformations.Count -lt 2 -or
            $transformations[$transformations.Count - 1] -cne 'DERIVATIVE_NOTICE') {
            Add-Blocker 'AI_REVIEW_NOTICE' $relativePath 'manifest-transformation'
        }
    }
}

function Test-TextControls([string] $Root, [string[]] $Paths, [object] $Policy) {
    $allowedBareCr = @{
        'paper/iclr2027_candidate_c1/appendices/B_upper_proof.tex' = 2518
        'paper/master_r2/appendices/B_upper_proof.tex' = 2518
    }
    foreach ($relativePath in $Paths) {
        if (-not (Test-TextPath $relativePath $Policy)) { continue }
        $fullPath = Join-Path $Root $relativePath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) { continue }
        if ([int64] (Get-Item -LiteralPath $fullPath).Length -ge [int64] $Policy.maximum_file_bytes) { continue }
        [byte[]] $bytes = [System.IO.File]::ReadAllBytes($fullPath)
        $matchedAllowedCr = $false
        for ($offset = 0; $offset -lt $bytes.Length; $offset++) {
            $value = $bytes[$offset]
            if ($value -eq 0x0D -and $offset + 1 -lt $bytes.Length -and $bytes[$offset + 1] -eq 0x0A) { continue }
            if ($value -eq 0x0D -and $allowedBareCr.ContainsKey($relativePath) -and
                $offset -eq [int] $allowedBareCr[$relativePath] -and
                $offset + 1 -lt $bytes.Length -and $bytes[$offset + 1] -eq 0x6D) {
                $matchedAllowedCr = $true
                continue
            }
            if (($value -lt 0x20 -and $value -notin @(0x09, 0x0A)) -or $value -eq 0x7F) {
                Add-Blocker 'TEXT_CONTROL' $relativePath ('byte-offset-' + $offset)
            }
        }
        if ($allowedBareCr.ContainsKey($relativePath) -and -not $matchedAllowedCr) {
            Add-Blocker 'TEXT_CONTROL' $relativePath 'documented-bare-cr-missing'
        }
    }
}

function Test-ReleaseChecksums([string] $Root, [string] $IndexContentRoot, [string[]] $TrackedPaths) {
    $checksumRelative = 'manifests/SHA256SUMS.txt'
    $checksumPath = Join-Path $Root $checksumRelative
    if (-not (Test-Path -LiteralPath $checksumPath -PathType Leaf)) {
        Add-Blocker 'CHECKSUM' $checksumRelative 'missing'
        return
    }
    $lines = @(Get-Content -LiteralPath $checksumPath)
    if ($lines.Count -eq 0 -or $lines[0] -cne "sha256`tbytes`tpath") {
        Add-Blocker 'CHECKSUM' $checksumRelative 'header'
        return
    }
    $rowByPath = @{}
    for ($index = 1; $index -lt $lines.Count; $index++) {
        if ([string]::IsNullOrEmpty($lines[$index])) { continue }
        $fields = $lines[$index].Split("`t")
        if ($fields.Count -ne 3) {
            Add-Blocker 'CHECKSUM' $checksumRelative "row:$($index + 1)"
            continue
        }
        $path = ConvertTo-SafeRelativePath $fields[2]
        if ($null -eq $path -or $path -eq $checksumRelative) {
            Add-Blocker 'CHECKSUM' $checksumRelative 'unsafe-or-self-row'
            continue
        }
        if ($rowByPath.ContainsKey($path)) {
            Add-Blocker 'CHECKSUM' $path 'duplicate-row'
            continue
        }
        $rowByPath[$path] = [pscustomobject]@{ Hash = $fields[0]; Bytes = $fields[1] }
    }
    foreach ($path in $TrackedPaths) {
        if ($path -eq $checksumRelative) { continue }
        if (-not $rowByPath.ContainsKey($path)) {
            Add-Blocker 'CHECKSUM' $path 'missing-row'
            continue
        }
        $row = $rowByPath[$path]
        $fullPath = Join-Path $IndexContentRoot $path
        $bytes = [int64] 0
        if ([string] $row.Hash -notmatch '^[A-Fa-f0-9]{64}$' -or
            -not [string]::Equals((Get-Sha256 $fullPath), ([string] $row.Hash).ToUpperInvariant(), [System.StringComparison]::Ordinal) -or
            -not [int64]::TryParse([string] $row.Bytes, [ref] $bytes) -or $bytes -ne (Get-Item -LiteralPath $fullPath).Length) {
            Add-Blocker 'CHECKSUM' $path 'mismatch'
        }
        $null = $rowByPath.Remove($path)
    }
    foreach ($extraPath in $rowByPath.Keys) { Add-Blocker 'CHECKSUM' $extraPath 'extra-row' }
}

function New-IndexContentRoot([string] $RepositoryRoot) {
    $temporaryBase = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
    $temporaryRoot = [System.IO.Path]::GetFullPath((Join-Path $temporaryBase ('public-index-envelope-' + [guid]::NewGuid().ToString('N'))))
    $temporaryPrefix = $temporaryBase.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $temporaryRoot.StartsWith($temporaryPrefix, [System.StringComparison]::OrdinalIgnoreCase) -or
        (Test-Path -LiteralPath $temporaryRoot)) {
        throw 'Index-envelope temporary path escaped its validated parent.'
    }
    [System.IO.Directory]::CreateDirectory($temporaryRoot) | Out-Null
    $prefix = $temporaryRoot.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    $null = & git -C $RepositoryRoot checkout-index --all --prefix=$prefix 2>$null
    if ($LASTEXITCODE -ne 0) {
        Remove-IndexContentRoot $temporaryRoot
        throw 'The Git index envelope could not be materialized.'
    }
    return $temporaryRoot
}

function Remove-IndexContentRoot([string] $TemporaryRoot) {
    $temporaryBase = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
    $resolvedRoot = [System.IO.Path]::GetFullPath($TemporaryRoot)
    $temporaryPrefix = $temporaryBase.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $resolvedRoot.StartsWith($temporaryPrefix, [System.StringComparison]::OrdinalIgnoreCase) -or
        -not [System.IO.Path]::GetFileName($resolvedRoot).StartsWith('public-index-envelope-', [System.StringComparison]::Ordinal)) {
        throw 'Index-envelope cleanup target escaped its validated parent.'
    }
    if (Test-Path -LiteralPath $resolvedRoot) {
        Get-ChildItem -LiteralPath $resolvedRoot -File -Recurse -Force -ErrorAction SilentlyContinue | ForEach-Object { $_.IsReadOnly = $false }
        Remove-Item -LiteralPath $resolvedRoot -Recurse -Force
    }
}

function New-HistoryContentRoot([string] $RepositoryRoot, [string] $Commit) {
    $temporaryBase = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
    $temporaryRoot = [System.IO.Path]::GetFullPath((Join-Path $temporaryBase ('public-history-envelope-' + [guid]::NewGuid().ToString('N'))))
    $temporaryPrefix = $temporaryBase.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $temporaryRoot.StartsWith($temporaryPrefix, [System.StringComparison]::OrdinalIgnoreCase) -or
        (Test-Path -LiteralPath $temporaryRoot)) {
        throw 'History-envelope temporary path escaped its validated parent.'
    }
    $contentRoot = Join-Path $temporaryRoot 'tree'
    $temporaryIndex = Join-Path $temporaryRoot 'index'
    [System.IO.Directory]::CreateDirectory($contentRoot) | Out-Null
    $savedIndexFile = $env:GIT_INDEX_FILE
    try {
        $env:GIT_INDEX_FILE = $temporaryIndex
        $null = & git -C $RepositoryRoot read-tree $Commit 2>$null
        if ($LASTEXITCODE -ne 0) { throw 'The historical Git tree could not be read.' }
        $prefix = $contentRoot.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
        $null = & git -C $RepositoryRoot checkout-index --all --prefix=$prefix 2>$null
        if ($LASTEXITCODE -ne 0) { throw 'The historical Git tree could not be materialized.' }
    }
    catch {
        Remove-HistoryContentRoot $temporaryRoot
        throw
    }
    finally {
        if ($null -eq $savedIndexFile) { Remove-Item Env:GIT_INDEX_FILE -ErrorAction SilentlyContinue }
        else { $env:GIT_INDEX_FILE = $savedIndexFile }
    }
    return [pscustomobject]@{ TemporaryRoot = $temporaryRoot; ContentRoot = $contentRoot }
}

function Remove-HistoryContentRoot([string] $TemporaryRoot) {
    $temporaryBase = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
    $resolvedRoot = [System.IO.Path]::GetFullPath($TemporaryRoot)
    $temporaryPrefix = $temporaryBase.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $resolvedRoot.StartsWith($temporaryPrefix, [System.StringComparison]::OrdinalIgnoreCase) -or
        -not [System.IO.Path]::GetFileName($resolvedRoot).StartsWith('public-history-envelope-', [System.StringComparison]::Ordinal)) {
        throw 'History-envelope cleanup target escaped its validated parent.'
    }
    if (Test-Path -LiteralPath $resolvedRoot) {
        Get-ChildItem -LiteralPath $resolvedRoot -File -Recurse -Force -ErrorAction SilentlyContinue | ForEach-Object { $_.IsReadOnly = $false }
        Remove-Item -LiteralPath $resolvedRoot -Recurse -Force
    }
}

function Get-IndexEntryMap([string] $Root) {
    $map = @{}
    $entries = @(& git -C $Root ls-files -s 2>$null)
    if ($LASTEXITCODE -ne 0) { throw 'The current index object map is unavailable.' }
    foreach ($entry in $entries) {
        if ([string] $entry -notmatch '^(?<mode>\d{6})\s+(?<object>[0-9a-fA-F]{40,64})\s+0\t(?<path>.+)$') {
            throw 'The current index object map is invalid.'
        }
        $map[[string] $matches['path']] = ([string] $matches['object']).ToLowerInvariant()
    }
    return $map
}

function Test-GitHistory([string] $RepositoryRoot, [string] $TrustedRoot, [object] $Policy) {
    $commits = @(& git -C $RepositoryRoot rev-list --topo-order --reverse HEAD 2>$null)
    if ($LASTEXITCODE -ne 0 -or $commits.Count -eq 0) {
        Add-Blocker 'GIT_HISTORY' '' 'commit-list'
        return
    }
    $indexEntries = Get-IndexEntryMap $RepositoryRoot
    $seenPathObjects = New-OrdinalSet
    foreach ($entry in $indexEntries.GetEnumerator()) { $null = $seenPathObjects.Add(([string] $entry.Key) + "`t" + ([string] $entry.Value)) }
    $releaseEstablishedByCommit = [System.Collections.Generic.Dictionary[string, bool]]::new([System.StringComparer]::Ordinal)
    $manifestPaths = @(
        'manifests/PUBLIC_FILE_MANIFEST.tsv',
        'manifests/EXCLUSION_LEDGER.tsv',
        'manifests/THIRD_PARTY_LEDGER.tsv',
        'manifests/CONTROLLING_ARTIFACTS.tsv',
        'manifests/SNAPSHOT_METADATA.json',
        'manifests/SHA256SUMS.txt'
    )
    $nonreleaseHistoryPaths = @(
        'tools/build_public_snapshot.ps1',
        'tools/verify_public_snapshot.ps1',
        'tests/verify_public_snapshot.tests.ps1',
        'tests/build_public_snapshot.tests.ps1',
        'tests/build_public_snapshot.adversarial.tests.ps1'
    )

    foreach ($commit in $commits) {
        $identityLine = ((& git -C $RepositoryRoot show -s '--format=%an%x09%ae%x09%cn%x09%ce' $commit 2>$null) -join '').Trim()
        if ($LASTEXITCODE -ne 0) {
            Add-Blocker 'GIT_IDENTITY_HISTORY' '' 'unavailable'
        }
        else {
            $identity = $identityLine.Split("`t")
            if ($identity.Count -ne 4 -or
                $identity[0] -cne 'X-BoBoowen' -or
                $identity[2] -cne 'X-BoBoowen' -or
                $identity[1] -notmatch '^(?:[0-9]+\+)?[A-Za-z0-9_.-]+@users\.noreply\.github\.com$' -or
                $identity[3] -notmatch '^(?:[0-9]+\+)?[A-Za-z0-9_.-]+@users\.noreply\.github\.com$') {
                Add-Blocker 'GIT_IDENTITY_HISTORY' '' 'author-or-committer'
            }
        }

        $treeId = ((& git -C $RepositoryRoot rev-parse ($commit + '^{tree}') 2>$null) -join '').Trim().ToLowerInvariant()
        if ($LASTEXITCODE -ne 0 -or $treeId -notmatch '^[0-9a-f]{40,64}$') {
            Add-Blocker 'GIT_HISTORY' '' 'tree-id'
            continue
        }
        $treeEntries = [System.Collections.Generic.List[object]]::new()
        $treeLines = @(& git -c core.quotePath=false -C $RepositoryRoot ls-tree -r --full-tree $commit 2>$null)
        if ($LASTEXITCODE -ne 0) {
            Add-Blocker 'GIT_HISTORY' '' 'tree-list'
            continue
        }
        $treePaths = [System.Collections.Generic.List[string]]::new()
        $newPaths = [System.Collections.Generic.List[string]]::new()
        foreach ($line in $treeLines) {
            if ([string] $line -notmatch '^(?<mode>\d{6})\s+(?<type>blob|commit)\s+(?<object>[0-9a-fA-F]{40,64})\t(?<path>.+)$') {
                Add-Blocker 'GIT_HISTORY' '' 'tree-entry'
                continue
            }
            $mode = [string] $matches['mode']
            $type = [string] $matches['type']
            $object = ([string] $matches['object']).ToLowerInvariant()
            $path = [string] $matches['path']
            if ($null -eq (ConvertTo-SafeRelativePath $path)) { Add-Blocker 'UNSAFE_PATH_HISTORY' '<redacted-path>' 'tree' }
            if ($type -cne 'blob' -or $mode -notin @('100644', '100755')) { Add-Blocker 'TRACKED_LINK_HISTORY' $path 'tree-mode' }
            $treePaths.Add($path)
            $pathObject = $path + "`t" + $object
            if (-not $seenPathObjects.Contains($pathObject)) {
                $newPaths.Add($path)
                $null = $seenPathObjects.Add($pathObject)
            }
            $treeEntries.Add([pscustomobject]@{ Path = $path; Object = $object })
        }

        $presentManifestEntries = @($treeEntries | Where-Object { $manifestPaths -contains $_.Path })
        $hasAnyReleaseEnvelope = $presentManifestEntries.Count -gt 0
        $hasCompleteReleaseEnvelope = $presentManifestEntries.Count -eq $manifestPaths.Count
        $commitLine = ((& git -C $RepositoryRoot rev-list --parents -n 1 $commit 2>$null) -join '').Trim()
        $commitFields = @($commitLine.Split(' ', [System.StringSplitOptions]::RemoveEmptyEntries))
        $isRootCommit = $LASTEXITCODE -eq 0 -and $commitFields.Count -eq 1
        $lineageReleaseEstablished = $false
        if ($commitFields.Count -gt 1) {
            foreach ($parentCommit in $commitFields[1..($commitFields.Count - 1)]) {
                if (-not $releaseEstablishedByCommit.ContainsKey($parentCommit)) {
                    Add-Blocker 'GIT_HISTORY' '' 'release-lineage-order'
                    $lineageReleaseEstablished = $true
                }
                elseif ($releaseEstablishedByCommit[$parentCommit]) {
                    $lineageReleaseEstablished = $true
                }
            }
        }
        if ($lineageReleaseEstablished) {
            if (-not $hasAnyReleaseEnvelope) {
                Add-Blocker 'HISTORY_ENVELOPE_REMOVED' 'manifests' 'complete-envelope-removed'
            }
            elseif (-not $hasCompleteReleaseEnvelope) {
                Add-Blocker 'HISTORY_ENVELOPE_PARTIAL' 'manifests' 'partial-release-envelope'
            }
        }
        $establishesFirstCompleteEnvelope = -not $lineageReleaseEstablished -and $hasCompleteReleaseEnvelope
        $releaseEstablishedByCommit[$commit] = $lineageReleaseEstablished -or $hasCompleteReleaseEnvelope
        $changedPaths = @(& git -c core.quotePath=false -C $RepositoryRoot diff-tree --root -m --no-commit-id --name-only -r $commit 2>$null)
        $historyDiffValid = $LASTEXITCODE -eq 0
        $isReleaseCommit = $historyDiffValid -and (
            $changedPaths -contains 'manifests/SNAPSHOT_METADATA.json' -or
            $changedPaths -contains 'manifests/SHA256SUMS.txt' -or
            $establishesFirstCompleteEnvelope -or
            ($isRootCommit -and $hasCompleteReleaseEnvelope)
        )
        if (-not $historyDiffValid -or $commitFields.Count -eq 0) {
            Add-Blocker 'GIT_HISTORY' '' 'commit-diff'
            $isReleaseCommit = $true
        }
        elseif ($lineageReleaseEstablished -and $hasCompleteReleaseEnvelope -and -not $isReleaseCommit) {
            foreach ($changedPath in $changedPaths) {
                if ($changedPath -notin $nonreleaseHistoryPaths) {
                    Add-Blocker 'HISTORY_NONRELEASE' '<redacted-path>' 'path-not-allowlisted'
                }
            }
        }
        $reviewDiffers = @($newPaths | Where-Object { $_.StartsWith('review/', [System.StringComparison]::Ordinal) }).Count -gt 0
        if ($newPaths.Count -eq 0 -and -not $hasAnyReleaseEnvelope -and -not $reviewDiffers) { continue }

        $materialized = $null
        try {
            $materialized = New-HistoryContentRoot $RepositoryRoot $commit
            # Pre-policy history is checked against the current policy only when that commit has no policy file.
            $historicalPolicy = $Policy
            $historicalPolicyPath = Join-Path $materialized.ContentRoot 'tools/public_archive_policy.json'
            if (Test-Path -LiteralPath $historicalPolicyPath -PathType Leaf) {
                try { $historicalPolicy = Get-Content -Raw -LiteralPath $historicalPolicyPath | ConvertFrom-Json }
                catch {
                    Add-Blocker 'HISTORY_POLICY' 'tools/public_archive_policy.json' 'invalid-json'
                    continue
                }
            }
            $historicalRoles = Get-ControllingRoleConfiguration $historicalPolicy $materialized.ContentRoot 'HISTORY_POLICY'
            if ($null -eq $historicalRoles) { continue }
            if ($newPaths.Count -gt 0) {
                Test-TrackedPolicy $materialized.ContentRoot @($newPaths) $historicalPolicy
                Test-TextControls $materialized.ContentRoot @($newPaths) $historicalPolicy
                Invoke-SensitiveScanner $TrustedRoot $materialized.ContentRoot @($newPaths) 'HISTORY' ([int64] $historicalPolicy.maximum_file_bytes)
            }
            $historicalCandidatePath = $historicalRoles.ArtifactPaths[$historicalRoles.AnonymousCandidateRole]
            $historicalCandidateDirectory = if ([string]::IsNullOrEmpty($historicalCandidatePath)) { '' } else { (Split-Path -Parent $historicalCandidatePath).Replace('\', '/') }
            $historicalCandidateDiffers = -not [string]::IsNullOrEmpty($historicalCandidateDirectory) -and @($newPaths | Where-Object { $_.StartsWith($historicalCandidateDirectory + '/', [System.StringComparison]::Ordinal) }).Count -gt 0
            if (($historicalCandidateDiffers -or $hasCompleteReleaseEnvelope) -and -not [string]::IsNullOrEmpty($historicalCandidateDirectory) -and (Test-Path -LiteralPath (Join-Path $materialized.ContentRoot $historicalCandidateDirectory) -PathType Container)) {
                Test-CandidateAnonymity $materialized.ContentRoot $historicalPolicy
            }
            if ($reviewDiffers -and (Test-Path -LiteralPath (Join-Path $materialized.ContentRoot 'review') -PathType Container)) {
                Test-ReviewNotices $materialized.ContentRoot
            }
            if ($hasCompleteReleaseEnvelope) {
                Test-PublicManifest $materialized.ContentRoot @($treePaths) $historicalPolicy
                Test-LedgerRelations $materialized.ContentRoot
                Test-SnapshotMetadata $materialized.ContentRoot $historicalPolicy
                Test-ControllingArtifacts $materialized.ContentRoot $historicalPolicy
                Test-ReviewNotices $materialized.ContentRoot
                if ($isReleaseCommit) {
                    Test-ReleaseChecksums $materialized.ContentRoot $materialized.ContentRoot @($treePaths)
                }
            }
        }
        finally {
            if ($null -ne $materialized) { Remove-HistoryContentRoot $materialized.TemporaryRoot }
        }
    }
}

function Get-ReleaseDocumentPaths {
    return @(
        'README.md',
        'README.zh-CN.md',
        'PUBLICATION_STATUS.md',
        'CONTENT_RIGHTS.md',
        'THIRD_PARTY_NOTICE.md',
        'docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md',
        'docs/DECISION_AND_PHASE_MAP.md',
        'docs/FILE_MAP.md',
        'docs/HISTORICAL_TEX_ERRATUM.md',
        'docs/MANUSCRIPT_VERSION_MAP.md',
        'docs/PROJECT_OVERVIEW.md',
        'docs/PUBLIC_RELEASE_POLICY.md',
        'docs/REPRODUCIBILITY.md',
        'docs/RESEARCH_TIMELINE.md',
        'docs/SCIENTIFIC_RESULT.md',
        'docs/THEOREM_AND_PROOF_INDEX.md',
        'docs/VALIDATION_AND_AUDIT_INDEX.md',
        'docs/VERIFICATION_REPORT.md',
        'review/README.md'
    )
}

function Test-MarkdownLinks([string] $Root) {
    $rootPrefix = $Root.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    foreach ($relativePath in Get-ReleaseDocumentPaths) {
        $fullPath = Join-Path $Root $relativePath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) { continue }
        $text = [System.IO.File]::ReadAllText($fullPath)
        foreach ($match in [regex]::Matches($text, '(?<!\!)\[[^\]]+\]\(([^)]+)\)')) {
            $target = $match.Groups[1].Value.Trim()
            if ($target.StartsWith('<') -and $target.EndsWith('>')) { $target = $target.Substring(1, $target.Length - 2) }
            if ($target -match '^(?i:https?|mailto|doi):' -or $target.StartsWith('#')) { continue }
            $targetWithoutFragment = ($target -split '[#?]', 2)[0]
            if ([string]::IsNullOrEmpty($targetWithoutFragment)) { continue }
            try { $decodedTarget = [System.Uri]::UnescapeDataString($targetWithoutFragment) }
            catch {
                Add-Blocker 'MARKDOWN_LINK' $relativePath 'invalid-encoding'
                continue
            }
            if ($decodedTarget.StartsWith('/') -or $decodedTarget -match '^[A-Za-z]:') {
                Add-Blocker 'MARKDOWN_LINK' $relativePath 'rooted-target'
                continue
            }
            $candidate = [System.IO.Path]::GetFullPath((Join-Path (Split-Path -Parent $fullPath) $decodedTarget))
            if (-not $candidate.StartsWith($rootPrefix, [System.StringComparison]::OrdinalIgnoreCase) -or -not (Test-Path -LiteralPath $candidate)) {
                Add-Blocker 'MARKDOWN_LINK' $relativePath 'missing-target'
            }
        }
    }
}

function Test-QualifiedStatusClause([string] $Clause, [string] $Rule) {
    switch ($Rule) {
        'percentage' { return $Clause -match '(?i)(proposal|proposed|not adopted|has not been adopted|conditional|contingent|only|pending|target|unadopted|unqualified|\u63D0\u8BAE|\u5C1A\u672A\u91C7\u7EB3|\u4EC5)' }
        'peer-review' { return $Clause -match '(?i)(?:\b(?:not|never)\s+(?:independently\s+)?peer[- ]reviewed\b|\bdid\s+not\s+pass\s+peer[- ]review\b|\bwithout\s+(?:independent\s+)?peer[- ]review\b|\bno\s+(?:independent\s+)?peer[- ]review\b|\bpeer[- ]review\s+(?:is\s+)?(?:pending|absent|unverified)\b|\bdoes\s+not\s+constitute\s+(?:independent\s+)?peer[- ]review\b|\bunqualified\b[^.;]*\bclaims?\b)' }
        'acceptance' { return $Clause -match '(?i)(?:\bnot\s+(?:(?:independently\s+)?peer[- ]reviewed,\s*)?accepted\b|\bnever\s+accepted\b|\bdid\s+not\s+(?:receive|secure|earn)\s+acceptance\b|\bacceptance\s+(?:is\s+)?(?:pending|unknown|unconfirmed)\b|\bno\s+acceptance\s+(?:claim|status)\b|\b(?:does\s+not|nothing\b[^.;]*)\s+(?:constitute|establish(?:es)?|claim)\s+acceptance\b|\bunqualified\b[^.;]*\bclaims?\b)' }
        'submission-ready' { return $Clause -match '(?i)(?:\bnot\s+(?:(?:independently\s+)?peer[- ]reviewed,\s*)?(?:accepted,\s*)?(?:or\s+)?submission[- ]ready\b|\bnot\s+ready\s+for\s+submission\b|\bsubmission\s+readiness\s+(?:audit\s+)?(?:is\s+)?pending\b|\b(?:does\s+not|nothing\b[^.;]*)\s+(?:constitute|establish(?:es)?|claim)\s+submission\s+readiness\b|\bno\s+submission[- ]readiness\s+claim\b|\bunqualified\b[^.;]*\bclaims?\b)' }
        'priority' { return $Clause -match '(?i)(?:\b(?:does\s+not|nothing\b[^.;]*)\s+(?:establish(?:es)?|prove|claim|demonstrate|confirm)\s+(?:scientific\s+)?(?:priority|firstness)\b|\bno\s+(?:scientific\s+)?(?:priority|firstness)\s+claim\b|\b(?:priority|firstness)\s+(?:is\s+)?(?:unclaimed|unproven|not established)\b|\bunqualified\b[^.;]*\bclaims?\b)' }
        'collision' { return $Clause -match '(?i)(?:\b(?:is|are|was|were)\s+not\s+collision[- ]free\b|\b(?:does\s+not|nothing\b[^.;]*)\s+(?:establish(?:es)?|prove|claim|demonstrate|confirm)\s+(?:a\s+)?collision[- ]free\s+(?:result|status)?\b|\bno\s+collision[- ]free\s+claim\b|\bunqualified\b[^.;]*\bclaims?\b)' }
    }
    return $false
}

function Test-CurrentStatusClaims([string] $Root) {
    $statusPatterns = [ordered]@{
        'percentage' = '95\s*%'
        'peer-review' = '(?i)\b(?:(?:is|was|has been|had been)\s+(?:independently\s+)?peer[- ]reviewed|passed\s+(?:independent\s+)?peer[- ]review|peer[- ]review\s+(?:was\s+)?(?:passed|completed|cleared))\b'
        'acceptance' = '(?i)\b(?:accepted|(?:received|secured|earned|granted|confirmed)\s+acceptance|acceptance\s+(?:has been\s+)?(?:received|secured|granted|confirmed))\b'
        'submission-ready' = '(?i)\b(?:submission[- ]ready|ready\s+for\s+submission|fit\s+for\s+submission|submission\s+readiness\s+(?:is|was|has been)\s+(?:established|confirmed|achieved))\b'
        'priority' = '(?i)\b(?:(?:establish(?:es|ed)?|prove[sd]?|claim(?:s|ed)?|demonstrat(?:es|ed)|confirm(?:s|ed))\s+(?:scientific\s+)?(?:priority|firstness)|(?:scientific\s+)?priority\s+(?:is|was|has been)\s+(?:established|proven|confirmed))\b'
        'collision' = '(?i)\b(?:(?:is|was|are|were)\s+collision[- ]free|(?:establish(?:es|ed)?|prove[sd]?|claim(?:s|ed)?|demonstrat(?:es|ed)|confirm(?:s|ed))\s+(?:a\s+)?collision[- ]free)\b'
    }
    foreach ($relativePath in Get-ReleaseDocumentPaths) {
        $fullPath = Join-Path $Root $relativePath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) { continue }
        $lines = [System.IO.File]::ReadAllLines($fullPath)
        for ($index = 0; $index -lt $lines.Count; $index++) {
            $unqualified = $false
            $clauses = @(([string] $lines[$index] -split '(?<=[.!?;])\s+') | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
            foreach ($clause in $clauses) {
                foreach ($statusPattern in $statusPatterns.GetEnumerator()) {
                    if ($clause -match $statusPattern.Value -and -not (Test-QualifiedStatusClause $clause $statusPattern.Key)) {
                        $script:StatusRule = $statusPattern.Key
                        $unqualified = $true
                    }
                }
            }
            if ($unqualified) { Add-Blocker 'STATUS_CLAIM' $relativePath "line:$($index + 1)" }
        }
    }
}

function Get-PdfInspection([string] $Path) {
    $python = Get-Command py -ErrorAction SilentlyContinue
    if ($null -eq $python) { return $null }
    $pythonCode = @'
import json
import sys
try:
    from pypdf import PdfReader
    reader = PdfReader(sys.argv[1])
    print(json.dumps({"metadata": {str(k): str(v) for k, v in (reader.metadata or {}).items()}, "text": "\n".join((p.extract_text() or "") for p in reader.pages)}, ensure_ascii=True))
except Exception:
    raise SystemExit(1)
'@
    $temporaryScript = Join-Path ([System.IO.Path]::GetTempPath()) ('public-pdf-inspection-' + [guid]::NewGuid().ToString('N') + '.py')
    [System.IO.File]::WriteAllText($temporaryScript, $pythonCode, [System.Text.UTF8Encoding]::new($false))
    $savedErrorActionPreference = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Continue'
        $json = & $python.Source -3 $temporaryScript $Path 2>$null
        $pythonExit = $LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $savedErrorActionPreference
        Remove-Item -LiteralPath $temporaryScript -Force -ErrorAction SilentlyContinue
    }
    if ($pythonExit -ne 0 -or [string]::IsNullOrWhiteSpace(($json -join ''))) { return $null }
    try { return (($json -join "`n") | ConvertFrom-Json) }
    catch { return $null }
}

function Test-CandidateAnonymity([string] $Root, [object] $Policy) {
    $controllingRoles = Get-ControllingRoleConfiguration $Policy $Root 'ANONYMITY'
    if ($null -eq $controllingRoles) { return }
    $candidateRelativePath = $controllingRoles.ArtifactPaths[$controllingRoles.AnonymousCandidateRole]
    $candidateDirectory = (Split-Path -Parent $candidateRelativePath).Replace('\', '/')
    if ([string]::IsNullOrEmpty($candidateDirectory)) {
        Add-Blocker 'ANONYMITY' $candidateRelativePath 'anonymous-candidate-directory-invalid'
        return
    }
    $candidateRoot = Join-Path $Root $candidateDirectory
    $candidateTexRelativePath = $candidateDirectory + '/main.tex'
    if (-not (Test-Path -LiteralPath $candidateRoot -PathType Container)) {
        Add-Blocker 'ANONYMITY' $candidateDirectory 'missing'
        return
    }
    $textExtensions = Get-PolicyValues $Policy 'text_extensions'
    $anonymousAuthorFound = $false
    $slash = [string][char]47
    $latexCommandPrefix = [regex]::Escape([string][char]92)
    $posixCandidatePathPattern = '(?<![A-Za-z0-9_])(?:(?:' + $slash + '(?:home|Users)/[A-Za-z0-9][A-Za-z0-9._ -]*(?:/[^\s<>"''|]+)?)|(?:' + $slash + 'root(?=$|[\s<>"''|/])(?:/[^\s<>"''|]+)?))'
    foreach ($source in Get-ChildItem -LiteralPath $candidateRoot -File -Recurse | Where-Object { $textExtensions -contains $_.Extension.ToLowerInvariant() }) {
        $relativePath = Get-RelativePathForReport $Root $source.FullName
        $text = [System.IO.File]::ReadAllText($source.FullName)
        if ($text -match '(?i)https?://(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org)/' -or $text -match '(?i)plm[-_ ]?four[-_ ]?budget') {
            Add-Blocker 'ANONYMITY' $relativePath 'public-repository-locator'
        }
        if ($text -cmatch '(?<![A-Za-z0-9_])(?:[A-Za-z]:\\(?:Users|Documents and Settings|ProgramData|Windows|Temp)\\[^\s<>"''|]+|(?<!\\)\\\\[A-Za-z0-9][A-Za-z0-9.-]{1,62}\\[^\s<>"''|]+)' -or
            $text -cmatch $posixCandidatePathPattern -or
            $text -match '(?i)(?:\.worktrees[/\\]|(?:private|authoritative)[_-]?(?:source|root|repo)(?:\s*[:=]|[/\\]))') {
            Add-Blocker 'ANONYMITY' $relativePath 'private-source-locator'
        }
        if ($source.Extension -ieq '.tex') {
            $withoutComments = [regex]::Replace($text, '(?m)(?<!\\)%.*$', '')
            $authorMatches = [regex]::Matches($withoutComments, ('(?is)' + $latexCommandPrefix + 'author\s*\{(?<value>.*?)\}'))
            foreach ($authorMatch in $authorMatches) {
                $author = $authorMatch.Groups['value'].Value.Trim()
                if ($author -match '(?i)^anonymous(?:\s+authors?)?$') {
                    if ($relativePath -ceq $candidateTexRelativePath) { $anonymousAuthorFound = $true }
                }
                else { Add-Blocker 'ANONYMITY' $relativePath 'named-latex-author' }
            }
        }
        if ($source.Extension -notin @('.tex', '.bib') -and
            $text -match '(?im)^\s*["'']?(?:author|maintainer|owner|contact)["'']?\s*[:=,]\s*["'']?(?!anonymous(?:\s+authors?)?["'']?\s*$)\S') {
            Add-Blocker 'ANONYMITY' $relativePath 'named-public-identity'
        }
    }
    if (-not $anonymousAuthorFound) {
        Add-Blocker 'ANONYMITY' $candidateTexRelativePath 'missing-anonymous-author-state'
    }
    $candidatePdf = $controllingRoles.ArtifactFullPaths[$controllingRoles.AnonymousCandidateRole]
    if (-not (Test-Path -LiteralPath $candidatePdf -PathType Leaf)) {
        Add-Blocker 'ANONYMITY' $candidateRelativePath 'missing'
        return
    }
    $inspection = Get-PdfInspection $candidatePdf
    if ($null -eq $inspection) {
        Add-Blocker 'PDF_DEPENDENCY' $candidateRelativePath 'install-python-and-pypdf'
        return
    }
    $combined = [string] $inspection.text
    foreach ($property in $inspection.metadata.PSObject.Properties) { $combined += "`n" + [string] $property.Value }
    if ($combined -match '(?i)https?://(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org)/' -or $combined -match '(?i)plm[-_ ]?four[-_ ]?budget') {
        Add-Blocker 'ANONYMITY' $candidateRelativePath 'public-repository-locator'
    }
    $authorProperty = $inspection.metadata.PSObject.Properties['/Author']
    if ($null -ne $authorProperty -and -not [string]::IsNullOrWhiteSpace([string] $authorProperty.Value) -and [string] $authorProperty.Value -notmatch '(?i)^anonymous(?:\s+authors?)?$') {
        Add-Blocker 'ANONYMITY' $candidateRelativePath 'named-author-metadata'
    }
}

function Get-RelativePathForReport([string] $Root, [string] $Path) {
    $rootUri = [System.Uri]::new(($Root.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar))
    return [System.Uri]::UnescapeDataString($rootUri.MakeRelativeUri([System.Uri]::new($Path)).ToString())
}

function Test-RequiredNotices([string] $Root) {
    $requirements = [ordered]@{
        'CONTENT_RIGHTS.md' = '(?i)rights'
        'THIRD_PARTY_NOTICE.md' = '(?i)third[- ]party'
        'PUBLICATION_STATUS.md' = '(?i)not (?:peer reviewed|accepted|submission-ready)'
        'docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md' = '(?i)AI'
        'docs/PUBLIC_RELEASE_POLICY.md' = '(?i)public release|public tree|public archive'
        'docs/REPRODUCIBILITY.md' = '(?i)reproduc'
        'docs/VERIFICATION_REPORT.md' = '(?i)verification'
        'review/README.md' = '(?i)AI-assisted|zero human-review'
    }
    foreach ($entry in $requirements.GetEnumerator()) {
        $path = Join-Path $Root $entry.Key
        if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
            Add-Blocker 'NOTICE' $entry.Key 'missing'
        }
        elseif ([System.IO.File]::ReadAllText($path) -notmatch $entry.Value) {
            Add-Blocker 'NOTICE' $entry.Key 'required-language'
        }
    }
}

function Test-ControllingArtifacts([string] $Root, [object] $Policy) {
    $relativePath = 'manifests/CONTROLLING_ARTIFACTS.tsv'
    $path = Join-Path $Root $relativePath
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath 'missing-ledger'
        return
    }
    try { $rows = @(Import-Csv -Delimiter "`t" -LiteralPath $path) }
    catch {
        Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath 'parse'
        return
    }
    $controllingRoles = Get-ControllingRoleConfiguration $Policy $Root 'CONTROLLING_ARTIFACT'
    if ($null -eq $controllingRoles) { return }
    $expected = [ordered]@{}
    foreach ($role in $controllingRoles.Roles) {
        $hash = $Policy.controlling_hashes.PSObject.Properties[$role]
        if ($null -eq $hash -or $null -eq $hash.Value) {
            Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath ('policy-' + $role)
            continue
        }
        $expected[$role] = [pscustomobject]@{ Path = $controllingRoles.ArtifactPaths[$role]; FullPath = $controllingRoles.ArtifactFullPaths[$role]; Hash = [string] $hash.Value }
    }
    if ($rows.Count -ne $expected.Count) { Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath 'row-count' }
    foreach ($entry in $expected.GetEnumerator()) {
        $matching = @($rows | Where-Object { [string] $_.role -ceq $entry.Key })
        if ($matching.Count -ne 1) {
            Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath ('role-' + $entry.Key)
            continue
        }
        $row = $matching[0]
        if (-not [string]::Equals([string] $row.repository_relative_source_path, [string] $entry.Value.Path, [System.StringComparison]::Ordinal)) {
            Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath ('path-' + $entry.Key)
            continue
        }
        if (-not [string]::Equals([string] $row.sha256, [string] $entry.Value.Hash, [System.StringComparison]::OrdinalIgnoreCase)) {
            Add-Blocker 'CONTROLLING_ARTIFACT' $relativePath ('locked-hash-' + $entry.Key)
            continue
        }
        $artifactPath = $entry.Value.FullPath
        if (-not (Test-Path -LiteralPath $artifactPath -PathType Leaf) -or
            -not [string]::Equals((Get-Sha256 $artifactPath), [string] $entry.Value.Hash, [System.StringComparison]::OrdinalIgnoreCase)) {
            Add-Blocker 'CONTROLLING_ARTIFACT' $entry.Value.Path ('artifact-hash-' + $entry.Key)
        }
    }
}

function Test-GitIdentity([string] $Root) {
    $identityLine = ((& git -C $Root show -s '--format=%an%x09%ae%x09%cn%x09%ce' HEAD 2>$null) -join '').Trim()
    $identity = $identityLine.Split("`t")
    if ($LASTEXITCODE -ne 0 -or $identity.Count -ne 4 -or
        $identity[0] -cne 'X-BoBoowen' -or $identity[2] -cne 'X-BoBoowen' -or
        $identity[1] -notmatch '^(?:[0-9]+\+)?[A-Za-z0-9_.-]+@users\.noreply\.github\.com$' -or
        $identity[3] -notmatch '^(?:[0-9]+\+)?[A-Za-z0-9_.-]+@users\.noreply\.github\.com$') {
        Add-Blocker 'GIT_IDENTITY' '' 'head-author-or-committer'
    }
}

function Test-ReleaseDocuments([string] $Root, [object] $Policy) {
    $script:ReleaseStage = 'markdown-links'
    Test-MarkdownLinks $Root
    $script:ReleaseStage = 'status-claims'
    Test-CurrentStatusClaims $Root
    $script:ReleaseStage = 'candidate-anonymity'
    Test-CandidateAnonymity $Root $Policy
    $script:ReleaseStage = 'required-notices'
    Test-RequiredNotices $Root
    $script:ReleaseStage = 'complete'
}

function Invoke-SensitiveScanner(
    [string] $TrustedRoot,
    [string] $ScanRoot,
    [string[]] $TrackedPaths,
    [ValidateSet('INDEX', 'WORKTREE', 'HISTORY')]
    [string] $View,
    [int64] $MaximumFileBytes
) {
    $scannerPath = Join-Path $TrustedRoot 'tools/scan_sensitive_content.ps1'
    if (-not (Test-Path -LiteralPath $scannerPath -PathType Leaf)) {
        Add-Blocker 'SENSITIVE_SCANNER' 'tools/scan_sensitive_content.ps1' 'missing'
        return
    }
    $pathsFile = Join-Path ([System.IO.Path]::GetTempPath()) ('public-scanner-paths-' + [guid]::NewGuid().ToString('N') + '.txt')
    try {
        $scanPaths = [System.Collections.Generic.List[string]]::new()
        foreach ($relativePath in $TrackedPaths) {
            $fullPath = Join-Path $ScanRoot $relativePath
            if ((Test-Path -LiteralPath $fullPath -PathType Leaf) -and
                [int64] (Get-Item -LiteralPath $fullPath).Length -ge $MaximumFileBytes) {
                Add-Blocker 'FILE_SIZE' $relativePath ('policy-limit-' + $View.ToLowerInvariant())
                continue
            }
            $scanPaths.Add($relativePath)
        }
        [System.IO.File]::WriteAllLines($pathsFile, $scanPaths, [System.Text.UTF8Encoding]::new($false))
        $hostExecutable = (Get-Process -Id $PID).Path
        $quote = {
            param([string] $Value)
            return "'" + $Value.Replace("'", "''") + "'"
        }
        $command = '& ' + (& $quote $scannerPath) + ' -RepositoryRoot ' + (& $quote $ScanRoot) + ' -PathsFile ' + (& $quote $pathsFile)
        $encodedCommand = [Convert]::ToBase64String([System.Text.Encoding]::Unicode.GetBytes($command))
        $savedErrorActionPreference = $ErrorActionPreference
        try {
            $ErrorActionPreference = 'Continue'
            $scannerOutput = @(& $hostExecutable -NoProfile -ExecutionPolicy Bypass -EncodedCommand $encodedCommand 2>&1 | ForEach-Object { [string] $_ })
            $scannerExitCode = $LASTEXITCODE
        }
        finally { $ErrorActionPreference = $savedErrorActionPreference }
        if ($scannerExitCode -ne 0) {
            foreach ($line in $scannerOutput) {
                if ($line -match '^\[[A-Z_]+\] (?:<repository>|<redacted-path>|[A-Za-z0-9._+/-]+) [A-Za-z0-9:_-]+ (?:<redacted>|[A-Za-z0-9-]+)$') {
                    Write-Output $line
                }
            }
            Add-Blocker ('SENSITIVE_CONTENT_' + $View) '' 'scanner'
        }
    }
    finally {
        Remove-Item -LiteralPath $pathsFile -Force -ErrorAction SilentlyContinue
    }
}

$indexContentRoot = $null
try {
    $verificationStage = 'root'
    $resolvedRoot = [System.IO.Path]::GetFullPath($RepositoryRoot)
    if (-not (Test-Path -LiteralPath $resolvedRoot -PathType Container)) {
        Add-Blocker 'REPOSITORY' '' 'root-unavailable'
    }
    else {
        $verificationStage = 'git-worktree'
        $inside = & git -C $resolvedRoot rev-parse --is-inside-work-tree 2>$null
        if ($LASTEXITCODE -ne 0 -or ($inside -join '').Trim() -ne 'true') {
            Add-Blocker 'REPOSITORY' '' 'not-git-worktree'
        }
        else {
            $verificationStage = 'tracked-set'
            $tracked = @(& git -C $resolvedRoot ls-files 2>$null | Sort-Object -CaseSensitive)
            if ($LASTEXITCODE -ne 0) {
                Add-Blocker 'REPOSITORY' '' 'tracked-set-unavailable'
            }
            else {
                $pathsSafe = $true
                foreach ($path in $tracked) {
                    if ($null -eq (ConvertTo-SafeRelativePath ([string] $path))) {
                        Add-Blocker 'UNSAFE_PATH' '<redacted-path>' 'index'
                        $pathsSafe = $false
                    }
                }
                $verificationStage = 'tracked-modes'
                Test-TrackedModes $resolvedRoot
                $verificationStage = 'git-identity'
                Test-GitIdentity $resolvedRoot
                if ($pathsSafe) {
                    $verificationStage = 'index-materialization'
                    $indexContentRoot = New-IndexContentRoot $resolvedRoot
                    $verificationStage = 'policy'
                    $policyPath = Join-Path $indexContentRoot 'tools/public_archive_policy.json'
                    if (-not (Test-Path -LiteralPath $policyPath -PathType Leaf)) {
                        Add-Blocker 'POLICY' 'tools/public_archive_policy.json' 'missing'
                    }
                    else {
                        try { $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json }
                        catch { Add-Blocker 'POLICY' 'tools/public_archive_policy.json' 'invalid-json' }
                    }
                    if ($null -ne $policy) {
                        $verificationStage = 'controlling-policy'
                        $null = Get-ControllingRoleConfiguration $policy $indexContentRoot
                        $verificationStage = 'tracked-policy'
                        Test-TrackedPolicy $indexContentRoot $tracked $policy
                        $verificationStage = 'controlling-artifacts'
                        Test-ControllingArtifacts $indexContentRoot $policy
                        $verificationStage = 'public-manifest'
                        Test-PublicManifest $indexContentRoot $tracked $policy
                    }
                    $verificationStage = 'ledger-relations'
                    Test-LedgerRelations $indexContentRoot
                    if ($null -ne $policy) {
                        $verificationStage = 'snapshot-metadata'
                        Test-SnapshotMetadata $indexContentRoot $policy
                        $verificationStage = 'review-notices'
                        Test-ReviewNotices $indexContentRoot
                        $verificationStage = 'text-controls-index'
                        Test-TextControls $indexContentRoot $tracked $policy
                        $verificationStage = 'text-controls-worktree'
                        Test-TextControls $resolvedRoot $tracked $policy
                    }
                    $verificationStage = 'checksums'
                    Test-ReleaseChecksums $indexContentRoot $indexContentRoot $tracked
                    if ($null -ne $policy) {
                        $verificationStage = 'release-documents'
                        Test-ReleaseDocuments $indexContentRoot $policy
                    }
                    $scannerMaximumFileBytes = if ($null -eq $policy) { [int64]::MaxValue } else { [int64] $policy.maximum_file_bytes }
                    $verificationStage = 'sensitive-scanner-index'
                    Invoke-SensitiveScanner $indexContentRoot $indexContentRoot $tracked 'INDEX' $scannerMaximumFileBytes
                    $verificationStage = 'sensitive-scanner-worktree'
                    Invoke-SensitiveScanner $indexContentRoot $resolvedRoot $tracked 'WORKTREE' $scannerMaximumFileBytes
                    if (-not $InternalCurrentTreeOnly -and $null -ne $policy) {
                        $verificationStage = 'git-history'
                        Test-GitHistory $resolvedRoot $indexContentRoot $policy
                    }
                }
            }
        }
    }
}
catch {
    $releaseDetail = if ($verificationStage -eq 'release-documents') {
        if ($script:ReleaseStage -eq 'status-claims') { '-' + $script:ReleaseStage + '-' + $script:StatusRule } else { '-' + $script:ReleaseStage }
    }
    else { '' }
    Add-Blocker 'VERIFIER_ERROR' '' ($verificationStage + $releaseDetail + '-' + $_.Exception.GetType().Name)
}
finally {
    if ($null -ne $indexContentRoot) { Remove-IndexContentRoot $indexContentRoot }
}

foreach ($blocker in $script:Blockers) {
    Write-Output "[$($blocker.Category)] $($blocker.Path) $($blocker.Locator)"
}
$trackedCount = if ($null -eq $tracked) { 0 } else { @($tracked).Count }
Write-Output "Public snapshot verification: tracked=$trackedCount blockers=$($script:Blockers.Count)"
if ($script:Blockers.Count -gt 0) { exit 1 }
exit 0
