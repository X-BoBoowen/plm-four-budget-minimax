[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $SourceRoot,

    [Parameter(Mandatory = $true)]
    [string] $DestinationRoot,

    [string] $PolicyPath = (Join-Path $PSScriptRoot 'public_archive_policy.json'),

    [switch] $DryRun
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$script:PlatformSeparator = [string] [System.IO.Path]::DirectorySeparatorChar
$script:PathComparison = if ($script:PlatformSeparator -eq '\') {
    [System.StringComparison]::OrdinalIgnoreCase
}
else {
    [System.StringComparison]::Ordinal
}

$script:TerminalClasses = @(
    'PUBLIC_BYTE_IDENTICAL',
    'PUBLIC_SANITIZED_DERIVATIVE',
    'EXCLUDED_THIRD_PARTY',
    'EXCLUDED_ARCHIVE',
    'EXCLUDED_CACHE_OR_TEMP',
    'EXCLUDED_BUILD_INTERMEDIATE',
    'EXCLUDED_DUPLICATE',
    'EXCLUDED_SENSITIVE',
    'EXCLUDED_UNSUPPORTED_BINARY'
)
$script:ExclusionClasses = @(
    'EXCLUDED_ARCHIVE',
    'EXCLUDED_BUILD_INTERMEDIATE',
    'EXCLUDED_CACHE_OR_TEMP',
    'EXCLUDED_DUPLICATE',
    'EXCLUDED_SENSITIVE',
    'EXCLUDED_THIRD_PARTY',
    'EXCLUDED_UNSUPPORTED_BINARY'
)
$script:AiReviewBanner = 'AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.'
$script:DerivativeNoticeText = 'PUBLIC SANITIZED DERIVATIVE: private path and identity values were replaced for publication.'

function Stop-PublicSnapshot([string] $Message) {
    $exception = [System.InvalidOperationException]::new($Message)
    $exception.Data['PublicSnapshotSafe'] = $true
    throw $exception
}

function Get-PolicyValues([object] $Policy, [string] $Name) {
    $property = $Policy.PSObject.Properties[$Name]
    if ($null -eq $property -or $null -eq $property.Value) { return @() }
    return @($property.Value | ForEach-Object { [string] $_ })
}

function Get-OrdinalSortedStrings([string[]] $Values) {
    [string[]] $sorted = @($Values)
    [System.Array]::Sort($sorted, [System.StringComparer]::Ordinal)
    return $sorted
}

function Get-ControllingRoleConfiguration([object] $Policy) {
    $artifacts = Get-RequiredPolicyProperty $Policy 'controlling_artifacts' 'The policy is missing controlling-artifact metadata.'
    $hashes = Get-RequiredPolicyProperty $Policy 'controlling_hashes' 'The policy is missing controlling-artifact hashes.'
    $artifactRoles = @($artifacts.PSObject.Properties | ForEach-Object { [string] $_.Name })
    $hashRoles = @($hashes.PSObject.Properties | ForEach-Object { [string] $_.Name })
    $artifactSet = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
    $hashSet = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
    foreach ($role in $artifactRoles) {
        if ([string]::IsNullOrWhiteSpace($role) -or -not $artifactSet.Add($role)) {
            Stop-PublicSnapshot 'The controlling-artifact role set is invalid.'
        }
    }
    foreach ($role in $hashRoles) {
        if ([string]::IsNullOrWhiteSpace($role) -or -not $hashSet.Add($role)) {
            Stop-PublicSnapshot 'The controlling-hash role set is invalid.'
        }
    }
    if ($artifactSet.Count -eq 0 -or $artifactSet.Count -ne $hashSet.Count -or
        -not $artifactSet.SetEquals($hashSet)) {
        Stop-PublicSnapshot 'The controlling-artifact and controlling-hash role sets must match exactly.'
    }

    $orderProperty = $Policy.PSObject.Properties['controlling_role_order']
    if ($null -eq $orderProperty) {
        $roles = Get-OrdinalSortedStrings $artifactRoles
    }
    else {
        if ($null -eq $orderProperty.Value) { Stop-PublicSnapshot 'The controlling-role order is invalid.' }
        $roles = @($orderProperty.Value | ForEach-Object { [string] $_ })
        $orderSet = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
        foreach ($role in $roles) {
            if ([string]::IsNullOrWhiteSpace($role) -or -not $orderSet.Add($role)) {
                Stop-PublicSnapshot 'The controlling-role order contains a duplicate or invalid role.'
            }
        }
        if ($orderSet.Count -ne $artifactSet.Count -or -not $orderSet.SetEquals($artifactSet)) {
            Stop-PublicSnapshot 'The controlling-role order must name exactly the controlling roles.'
        }
    }
    $artifactPaths = [System.Collections.Generic.Dictionary[string, string]]::new([System.StringComparer]::Ordinal)
    foreach ($role in $roles) {
        $artifact = $artifacts.PSObject.Properties[$role]
        $artifactPath = if ($null -eq $artifact -or $null -eq $artifact.Value) { $null } else { ConvertTo-SafeRelativePath ([string] $artifact.Value.repository_relative_source_path) '/' }
        if ($null -eq $artifactPath) { Stop-PublicSnapshot 'A controlling-artifact policy path is unsafe.' }
        $artifactPaths.Add($role, $artifactPath)
    }

    $anonymousRoleProperty = $Policy.PSObject.Properties['anonymous_candidate_role']
    if ($null -eq $anonymousRoleProperty) {
        $candidateRoles = @($roles | Where-Object { $_ -clike 'Candidate-*' })
        if ($candidateRoles.Count -ne 1) { Stop-PublicSnapshot 'The policy must identify exactly one Candidate-* controlling role.' }
        $anonymousRole = [string] $candidateRoles[0]
    }
    else {
        $anonymousRole = [string] $anonymousRoleProperty.Value
        if ([string]::IsNullOrWhiteSpace($anonymousRole) -or -not $artifactSet.Contains($anonymousRole)) {
            Stop-PublicSnapshot 'The anonymous-candidate role must be a controlling role.'
        }
    }
    return [pscustomobject]@{ Roles = @($roles); AnonymousCandidateRole = $anonymousRole; ArtifactPaths = $artifactPaths }
}

function New-OrdinalPathDictionary {
    return ,([System.Collections.Generic.Dictionary[string, object]]::new([System.StringComparer]::Ordinal))
}

function New-OrdinalStringDictionary {
    return ,([System.Collections.Generic.Dictionary[string, string]]::new([System.StringComparer]::Ordinal))
}

function Test-PathValueEqual([string] $Left, [string] $Right) {
    return [string]::Equals($Left, $Right, $script:PathComparison)
}

function Test-OrdinalIgnoreCaseEqual([string] $Left, [string] $Right) {
    return [string]::Equals($Left, $Right, [System.StringComparison]::OrdinalIgnoreCase)
}

function Test-ValueInList([string] $Value, [string[]] $Values) {
    foreach ($candidate in $Values) {
        if (Test-OrdinalIgnoreCaseEqual $Value $candidate) { return $true }
    }
    return $false
}

function Remove-TrailingSeparatorsPreservingRoot(
    [string] $FullPath,
    [string] $PathRoot,
    [string] $Separator
) {
    if ($FullPath.Length -le $PathRoot.Length) { return $PathRoot }
    return $FullPath.TrimEnd([char] $Separator)
}

function Get-NormalizedAbsolutePath([string] $Path) {
    $fullPath = [System.IO.Path]::GetFullPath($Path)
    $pathRoot = [System.IO.Path]::GetPathRoot($fullPath)
    if ([string]::IsNullOrEmpty($pathRoot)) { Stop-PublicSnapshot 'A filesystem path has no valid root.' }
    return Remove-TrailingSeparatorsPreservingRoot $fullPath $pathRoot $script:PlatformSeparator
}

function ConvertTo-SafeRelativePath([string] $RelativePath, [string] $PlatformSeparator = $script:PlatformSeparator) {
    if ([string]::IsNullOrWhiteSpace($RelativePath)) { Stop-PublicSnapshot 'A source path is unsafe.' }
    $normalized = $RelativePath
    if ($PlatformSeparator -eq '\') {
        $normalized = $normalized.Replace('\', '/')
    }
    elseif ($normalized.Contains('\')) {
        Stop-PublicSnapshot 'A source path is unsafe on this platform.'
    }

    if ($normalized.StartsWith('/') -or $normalized -match '^[A-Za-z]:') {
        Stop-PublicSnapshot 'A source path is not relative.'
    }
    $segments = $normalized.Split('/')
    if ($segments.Count -eq 0) { Stop-PublicSnapshot 'A source path is unsafe.' }
    foreach ($segment in $segments) {
        if ([string]::IsNullOrEmpty($segment) -or $segment -eq '.' -or $segment -eq '..') {
            Stop-PublicSnapshot 'A source path contains an unsafe segment.'
        }
        if ($segment -match '[\x00-\x1F<>:"|?*]' -or $segment.EndsWith('.') -or $segment.EndsWith(' ')) {
            Stop-PublicSnapshot 'A source path is not portable.'
        }
    }
    return $segments -join '/'
}

function Get-ContainedPath([string] $Root, [string] $RelativePath) {
    $safeRelativePath = ConvertTo-SafeRelativePath $RelativePath '/'
    $platformRelativePath = if ($script:PlatformSeparator -eq '/') {
        $safeRelativePath
    }
    else {
        $safeRelativePath.Replace('/', '\')
    }
    $candidate = [System.IO.Path]::GetFullPath((Join-Path $Root $platformRelativePath))
    $rootPrefix = if ($Root.EndsWith($script:PlatformSeparator)) { $Root } else { $Root + $script:PlatformSeparator }
    if (-not $candidate.StartsWith($rootPrefix, $script:PathComparison)) {
        Stop-PublicSnapshot 'A destination path escapes its root.'
    }
    return $candidate
}

function Assert-NoReparsePoint([string] $Path) {
    $fullPath = [System.IO.Path]::GetFullPath($Path)
    $pathRoot = [System.IO.Path]::GetPathRoot($fullPath)
    $current = $pathRoot
    if (Test-Path -LiteralPath $current) {
        $attributes = [System.IO.File]::GetAttributes($current)
        if (($attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
            Stop-PublicSnapshot 'A filesystem path contains a reparse point.'
        }
    }

    $remainder = $fullPath.Substring($pathRoot.Length).TrimStart([char] $script:PlatformSeparator)
    if ([string]::IsNullOrEmpty($remainder)) { return }
    foreach ($segment in $remainder.Split([char] $script:PlatformSeparator)) {
        if ([string]::IsNullOrEmpty($segment)) { continue }
        $current = Join-Path $current $segment
        if (-not (Test-Path -LiteralPath $current)) { break }
        $attributes = [System.IO.File]::GetAttributes($current)
        if (($attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
            Stop-PublicSnapshot 'A filesystem path contains a reparse point.'
        }
    }
}

function New-SafeDirectory([string] $DestinationRoot, [string] $RelativeDirectory) {
    Assert-NoReparsePoint $DestinationRoot
    if ([string]::IsNullOrEmpty($RelativeDirectory)) {
        if (-not (Test-Path -LiteralPath $DestinationRoot)) {
            [System.IO.Directory]::CreateDirectory($DestinationRoot) | Out-Null
        }
        Assert-NoReparsePoint $DestinationRoot
        return
    }

    $safeRelative = ConvertTo-SafeRelativePath $RelativeDirectory '/'
    $current = $DestinationRoot
    if (-not (Test-Path -LiteralPath $current)) {
        [System.IO.Directory]::CreateDirectory($current) | Out-Null
        Assert-NoReparsePoint $current
    }
    foreach ($segment in $safeRelative.Split('/')) {
        $current = Get-ContainedPath $DestinationRoot (($current.Substring($DestinationRoot.Length).TrimStart('\', '/').Replace('\', '/') + '/' + $segment).TrimStart('/'))
        if (Test-Path -LiteralPath $current -PathType Leaf) {
            Stop-PublicSnapshot 'A destination parent is not a directory.'
        }
        if (-not (Test-Path -LiteralPath $current)) {
            [System.IO.Directory]::CreateDirectory($current) | Out-Null
        }
        Assert-NoReparsePoint $current
    }
}

function Get-Sha256Bytes([byte[]] $Bytes) {
    $sha256 = [System.Security.Cryptography.SHA256]::Create()
    try {
        return ([System.BitConverter]::ToString($sha256.ComputeHash($Bytes))).Replace('-', '').ToUpperInvariant()
    }
    finally {
        $sha256.Dispose()
    }
}

function Read-SourceRecord([string] $FullPath, [string] $RelativePath) {
    try {
        [byte[]] $payloadBytes = [System.IO.File]::ReadAllBytes($FullPath)
    }
    catch {
        Stop-PublicSnapshot 'A source payload could not be read.'
    }
    return [pscustomobject]@{
        RelativePath = $RelativePath
        FullPath = $FullPath
        Bytes = [int64] $payloadBytes.LongLength
        SourceSha256 = Get-Sha256Bytes $payloadBytes
        PayloadBytes = $payloadBytes
    }
}

function Get-SourcePathMap([string] $ResolvedSourceRoot) {
    $fullPathByRelative = New-OrdinalPathDictionary
    $pending = [System.Collections.Generic.Stack[string]]::new()
    $pending.Push($ResolvedSourceRoot)
    try {
        while ($pending.Count -gt 0) {
            $directory = $pending.Pop()
            Assert-NoReparsePoint $directory
            foreach ($entry in [System.IO.Directory]::EnumerateFileSystemEntries($directory)) {
                $attributes = [System.IO.File]::GetAttributes($entry)
                if (($attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                    Stop-PublicSnapshot 'The source tree contains a reparse point.'
                }
                if (($attributes -band [System.IO.FileAttributes]::Directory) -ne 0) {
                    $pending.Push($entry)
                    continue
                }
                $rawRelativePath = $entry.Substring($ResolvedSourceRoot.Length).TrimStart([char] $script:PlatformSeparator)
                $relativePath = ConvertTo-SafeRelativePath $rawRelativePath $script:PlatformSeparator
                if ($fullPathByRelative.ContainsKey($relativePath)) {
                    Stop-PublicSnapshot 'The source tree has duplicate normalized paths.'
                }
                $fullPathByRelative.Add($relativePath, $entry)
            }
        }
    }
    catch {
        if ($_.Exception.Data['PublicSnapshotSafe']) { throw }
        Stop-PublicSnapshot 'The source tree could not be enumerated.'
    }
    return ,$fullPathByRelative
}

function Get-PathRuleClassification([string] $RelativePath, [string[]] $Patterns) {
    $segments = $RelativePath.Split('/')
    if ($segments.Count -le 1) { return $null }
    foreach ($segment in $segments[0..($segments.Count - 2)]) {
        foreach ($pattern in $Patterns) {
            if ($segment -like $pattern) {
                $normalizedPattern = $pattern.ToLowerInvariant()
                if ($normalizedPattern.StartsWith('handoff') -or
                    $normalizedPattern.StartsWith('reference') -or
                    $normalizedPattern.StartsWith('intake') -or
                    $normalizedPattern.Contains('do_not_distribute')) {
                    return [pscustomobject]@{ Class = 'EXCLUDED_SENSITIVE'; Reason = 'Excluded by sensitive-path policy.' }
                }
                if ($normalizedPattern.Contains('build') -or
                    $normalizedPattern.Contains('extract') -or
                    $normalizedPattern.Contains('render') -or
                    $normalizedPattern.Contains('visual') -or
                    $normalizedPattern.Contains('contact-sheet') -or
                    $normalizedPattern.Contains('contact_sheet') -or
                    $normalizedPattern.Contains('-pages') -or
                    $normalizedPattern.Contains('_pages') -or
                    $normalizedPattern.Contains('source-copy') -or
                    $normalizedPattern.Contains('source_copy') -or
                    $normalizedPattern.Contains('figure-reproduction') -or
                    $normalizedPattern.Contains('figure_reproduction')) {
                    return [pscustomobject]@{ Class = 'EXCLUDED_BUILD_INTERMEDIATE'; Reason = 'Excluded by build-intermediate path policy.' }
                }
                return [pscustomobject]@{ Class = 'EXCLUDED_CACHE_OR_TEMP'; Reason = 'Excluded by cache-or-temporary path policy.' }
            }
        }
    }
    return $null
}

function Test-PathHasSuffix([string] $RelativePath, [string[]] $Suffixes) {
    foreach ($suffix in $Suffixes) {
        if ($RelativePath.EndsWith($suffix, [System.StringComparison]::OrdinalIgnoreCase)) { return $true }
    }
    return $false
}

function Test-WholePathPattern([string] $RelativePath, [string[]] $Patterns) {
    foreach ($pattern in $Patterns) {
        if ($RelativePath -like $pattern) { return $true }
    }
    return $false
}

function Assert-SafeWholePathPatterns([string[]] $Patterns) {
    foreach ($pattern in $Patterns) {
        if ([string]::IsNullOrWhiteSpace($pattern) -or $pattern.Contains('\') -or $pattern.StartsWith('/') -or $pattern -match '^[A-Za-z]:') {
            Stop-PublicSnapshot 'A policy path pattern is unsafe.'
        }
        foreach ($segment in $pattern.Split('/')) {
            if ([string]::IsNullOrEmpty($segment) -or $segment -eq '.' -or $segment -eq '..') {
                Stop-PublicSnapshot 'A policy path pattern is unsafe.'
            }
        }
    }
}

function Get-ConstrainedBinaryPatterns([string[]] $Patterns, [string[]] $IncludedRoots) {
    $compiled = [System.Collections.Generic.List[object]]::new()
    foreach ($pattern in $Patterns) {
        if ([string]::IsNullOrWhiteSpace($pattern) -or $pattern.Contains('\') -or $pattern.StartsWith('/') -or $pattern -match '^[A-Za-z]:') {
            Stop-PublicSnapshot 'A binary allowlist pattern is unsafe.'
        }
        $segments = $pattern.Split('/')
        if ($segments.Count -lt 2 -or -not (Test-ValueInList $segments[0] $IncludedRoots)) {
            Stop-PublicSnapshot 'A binary allowlist pattern is outside included roots.'
        }
        for ($index = 0; $index -lt ($segments.Count - 1); $index++) {
            if ([string]::IsNullOrEmpty($segments[$index]) -or $segments[$index] -eq '.' -or $segments[$index] -eq '..' -or $segments[$index] -match '[*?\[]') {
                Stop-PublicSnapshot 'A binary allowlist pattern has an unconstrained directory.'
            }
        }
        $leafPattern = $segments[-1]
        if ([string]::IsNullOrEmpty($leafPattern) -or $leafPattern -eq '.' -or $leafPattern -eq '..' -or $leafPattern -match '[?\[]') {
            Stop-PublicSnapshot 'A binary allowlist pattern has an unsafe basename.'
        }
        $compiled.Add([pscustomobject]@{
            Directory = ($segments[0..($segments.Count - 2)] -join '/')
            LeafPattern = $leafPattern
        })
    }
    return @($compiled)
}

function Test-ConstrainedBinaryPath([string] $RelativePath, [object[]] $CompiledPatterns) {
    $separatorIndex = $RelativePath.LastIndexOf('/')
    if ($separatorIndex -lt 0) { return $false }
    $directory = $RelativePath.Substring(0, $separatorIndex)
    $leaf = $RelativePath.Substring($separatorIndex + 1)
    foreach ($pattern in $CompiledPatterns) {
        if ((Test-OrdinalIgnoreCaseEqual $directory $pattern.Directory) -and $leaf -like $pattern.LeafPattern) {
            return $true
        }
    }
    return $false
}

function Test-BytePrefix([byte[]] $Bytes, [byte[]] $Prefix) {
    if ($Bytes.Length -lt $Prefix.Length) { return $false }
    for ($index = 0; $index -lt $Prefix.Length; $index++) {
        if ($Bytes[$index] -ne $Prefix[$index]) { return $false }
    }
    return $true
}

function Test-ArchivePayload([byte[]] $Bytes) {
    if ((Test-BytePrefix $Bytes ([byte[]] (80, 75, 3, 4))) -or
        (Test-BytePrefix $Bytes ([byte[]] (80, 75, 5, 6))) -or
        (Test-BytePrefix $Bytes ([byte[]] (80, 75, 7, 8))) -or
        (Test-BytePrefix $Bytes ([byte[]] (31, 139))) -or
        (Test-BytePrefix $Bytes ([byte[]] (55, 122, 188, 175, 39, 28))) -or
        (Test-BytePrefix $Bytes ([byte[]] (82, 97, 114, 33, 26, 7))) -or
        (Test-BytePrefix $Bytes ([byte[]] (66, 90, 104))) -or
        (Test-BytePrefix $Bytes ([byte[]] (253, 55, 122, 88, 90, 0))) -or
        (Test-BytePrefix $Bytes ([byte[]] (4, 34, 77, 24)))) {
        return $true
    }
    if ($Bytes.Length -ge 262) {
        $tarMarker = [System.Text.Encoding]::ASCII.GetString($Bytes, 257, 5)
        if ($tarMarker -eq 'ustar') { return $true }
    }
    return $false
}

function Test-KnownBinaryPayload([byte[]] $Bytes) {
    if ((Test-BytePrefix $Bytes ([System.Text.Encoding]::ASCII.GetBytes('%PDF-'))) -or
        (Test-BytePrefix $Bytes ([byte[]] (137, 80, 78, 71, 13, 10, 26, 10))) -or
        (Test-BytePrefix $Bytes ([byte[]] (255, 216, 255))) -or
        (Test-BytePrefix $Bytes ([System.Text.Encoding]::ASCII.GetBytes('GIF87a'))) -or
        (Test-BytePrefix $Bytes ([System.Text.Encoding]::ASCII.GetBytes('GIF89a'))) -or
        (Test-BytePrefix $Bytes ([byte[]] (127, 69, 76, 70))) -or
        (Test-BytePrefix $Bytes ([byte[]] (77, 90)))) {
        return $true
    }
    foreach ($value in $Bytes) {
        if ($value -eq 0 -or ($value -lt 32 -and $value -notin @(9, 10, 13)) -or $value -eq 127) { return $true }
    }
    return $false
}

function Get-EnvironmentIdentityValues {
    $values = [System.Collections.Generic.List[string]]::new()
    foreach ($value in @($env:USERNAME, $env:USER, $env:COMPUTERNAME, $env:HOSTNAME)) {
        if ([string]::IsNullOrWhiteSpace($value) -or $value.Length -lt 3) { continue }
        $alreadyPresent = $false
        foreach ($existing in $values) {
            if (Test-OrdinalIgnoreCaseEqual $existing $value) { $alreadyPresent = $true; break }
        }
        if (-not $alreadyPresent) { $values.Add($value) }
    }
    return @($values)
}

function Test-SensitiveValue([string] $Text, [string[]] $EnvironmentIdentityValues) {
    $patterns = @(
        '(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b',
        '(?i)\b(?:ghp_|gho_|ghu_|ghs_|ghr_)[A-Za-z0-9]{20,}\b',
        '(?i)\bgithub_pat_[A-Za-z0-9_]{20,}\b',
        '(?i)\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}\b',
        '\b(?:AKIA|ASIA|AIDA|AROA|AIPA|ANPA|ANVA|APKA)[A-Z0-9]{16}\b',
        '\bAIza[A-Za-z0-9_-]{30,}\b',
        '(?i)\b(?:xox[baprs]-|glpat-|npm_|pypi-|hf_|sk-ant-|sk_live_)[A-Za-z0-9_-]{16,}\b',
        '-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
        '(?i)(?<!:)(?:\\\\|//)[A-Za-z0-9._-]+[\\/]',
        '(?i)(?<![A-Za-z0-9])[A-Z]:[\\/]',
        '(?i)(?<![A-Za-z0-9_.-])/(?:root|home|Users|tmp|var/tmp|private/tmp|mnt|media)/',
        '(?<![A-Za-z0-9_.-])~[\\/]'
    )
    foreach ($pattern in $patterns) {
        if ([System.Text.RegularExpressions.Regex]::IsMatch($Text, $pattern)) { return $true }
    }
    foreach ($identity in $EnvironmentIdentityValues) {
        $pattern = '(?i)(?<![A-Za-z0-9_.-])' + [System.Text.RegularExpressions.Regex]::Escape($identity) + '(?![A-Za-z0-9_.-])'
        if ([System.Text.RegularExpressions.Regex]::IsMatch($Text, $pattern)) { return $true }
    }
    return $false
}

function ConvertTo-SanitizedText(
    [string] $Text,
    [string[]] $SourceRootCandidates,
    [string[]] $EnvironmentIdentityValues
) {
    $sanitizedText = $Text
    $transformations = [System.Collections.Generic.List[string]]::new()
    $sourceRootRegexOptions = if ($script:PlatformSeparator -eq '\') {
        [System.Text.RegularExpressions.RegexOptions]::IgnoreCase
    }
    else {
        [System.Text.RegularExpressions.RegexOptions]::None
    }

    foreach ($candidate in $SourceRootCandidates) {
        if ([string]::IsNullOrEmpty($candidate)) { continue }
        $escaped = [System.Text.RegularExpressions.Regex]::Escape($candidate)
        $pattern = '(?<![A-Za-z0-9_.-])' + $escaped + '(?=$|[\\/\s"''<>|,;:\)\]\}])'
        $updated = [System.Text.RegularExpressions.Regex]::Replace($sanitizedText, $pattern, '<SOURCE_ROOT>', $sourceRootRegexOptions)
        if ($updated -cne $sanitizedText -and -not $transformations.Contains('SOURCE_ROOT')) { $transformations.Add('SOURCE_ROOT') }
        $sanitizedText = $updated
    }

    $windowsProfilePattern = '(?i)\b[A-Z]:[\\/]+Users[\\/]+[^\\/\r\n:"''<>|]+'
    $updated = [System.Text.RegularExpressions.Regex]::Replace($sanitizedText, $windowsProfilePattern, '<WINDOWS_USER_PROFILE>')
    if ($updated -cne $sanitizedText) { $transformations.Add('WINDOWS_USER_PROFILE') }
    $sanitizedText = $updated

    $posixPatterns = @(
        '(?<![A-Za-z0-9_.-])/(?:home|Users)/[A-Za-z0-9][A-Za-z0-9._ -]*(?=$|[\\/\s"''<>|,;:\)\]\}])',
        '(?<![A-Za-z0-9_.-])/root(?=$|[\\/\s"''<>|,;:\)\]\}])',
        '(?<![A-Za-z0-9_.-])~(?=[\\/])'
    )
    foreach ($pattern in $posixPatterns) {
        $updated = [System.Text.RegularExpressions.Regex]::Replace($sanitizedText, $pattern, '<POSIX_HOME>')
        if ($updated -cne $sanitizedText -and -not $transformations.Contains('POSIX_HOME')) { $transformations.Add('POSIX_HOME') }
        $sanitizedText = $updated
    }

    return [pscustomobject]@{
        Text = $sanitizedText
        Transformations = @($transformations)
        ContainsSensitiveValue = Test-SensitiveValue $sanitizedText $EnvironmentIdentityValues
    }
}

function Add-SanitizedDerivativeNotice([string] $Text, [string] $Extension) {
    $notice = $script:DerivativeNoticeText
    $lineEnding = if ($Text.Contains("`r`n")) { "`r`n" } else { "`n" }
    $normalizedExtension = $Extension.ToLowerInvariant()
    $noticeLine = switch ($normalizedExtension) {
        '.bib' { '% ' + $notice; break }
        '.md' { '> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.'; break }
        '.ps1' { '# ' + $notice; break }
        '.py' { '# ' + $notice; break }
        '.svg' { '<!-- ' + $notice + ' -->'; break }
        '.tex' { '% ' + $notice; break }
        '.txt' { $notice; break }
        default { return $null }
    }

    if (($normalizedExtension -eq '.py' -or $normalizedExtension -eq '.ps1') -and $Text.StartsWith('#!')) {
        $firstLineEnd = $Text.IndexOf("`n")
        if ($firstLineEnd -lt 0) { return $Text + $lineEnding + $noticeLine + $lineEnding }
        return $Text.Insert($firstLineEnd + 1, $noticeLine + $lineEnding)
    }
    if ($normalizedExtension -eq '.svg' -and $Text.StartsWith('<?xml')) {
        $firstLineEnd = $Text.IndexOf("`n")
        if ($firstLineEnd -lt 0) { return $Text + $lineEnding + $noticeLine + $lineEnding }
        return $Text.Insert($firstLineEnd + 1, $noticeLine + $lineEnding)
    }
    return $noticeLine + $lineEnding + $lineEnding + $Text
}

function Test-AiReviewMarkdownPath([string] $RelativePath) {
    return $RelativePath.StartsWith('review/', [System.StringComparison]::Ordinal) -and
        $RelativePath.EndsWith('.md', [System.StringComparison]::OrdinalIgnoreCase) -and
        -not [string]::Equals($RelativePath, 'review/README.md', [System.StringComparison]::Ordinal)
}

function Add-AiReviewDerivativeNotices([string] $Text) {
    $lineEnding = if ($Text.Contains("`r`n")) { "`r`n" } else { "`n" }
    $prefix = [System.Collections.Generic.List[string]]::new()
    if (-not $Text.Contains('PUBLIC SANITIZED DERIVATIVE:')) {
        $prefix.Add('> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.')
    }
    if (-not $Text.Contains($script:AiReviewBanner)) {
        $prefix.Add('> **' + $script:AiReviewBanner + '**')
    }
    if ($prefix.Count -eq 0) { return $Text }
    return ($prefix -join ($lineEnding + $lineEnding)) + $lineEnding + $lineEnding + $Text
}

function ConvertTo-TsvField([object] $Value) {
    $text = if ($null -eq $Value) { '' } else { [string] $Value }
    if ($text.IndexOfAny([char[]] @("`t", "`r", "`n", '"')) -ge 0) {
        return '"' + $text.Replace('"', '""') + '"'
    }
    return $text
}

function ConvertTo-TsvBytes([string[]] $Header, [object[]] $Rows) {
    $lines = [System.Collections.Generic.List[string]]::new()
    $lines.Add(($Header | ForEach-Object { ConvertTo-TsvField $_ }) -join "`t")
    foreach ($row in $Rows) {
        $fields = foreach ($column in $Header) { ConvertTo-TsvField $row.$column }
        $lines.Add($fields -join "`t")
    }
    return [System.Text.UTF8Encoding]::new($false).GetBytes(($lines -join "`n") + "`n")
}

function Assert-TsvHeader([string] $Text, [string[]] $ExpectedHeader) {
    $firstLine = ($Text -split "`r?`n", 2)[0]
    if ($firstLine -cne ($ExpectedHeader -join "`t")) {
        Stop-PublicSnapshot 'A prior manifest has an invalid schema.'
    }
}

function Get-ManifestPaths([string] $DestinationRoot) {
    return [ordered]@{
        Public = Get-ContainedPath $DestinationRoot 'manifests/PUBLIC_FILE_MANIFEST.tsv'
        Exclusion = Get-ContainedPath $DestinationRoot 'manifests/EXCLUSION_LEDGER.tsv'
        ThirdParty = Get-ContainedPath $DestinationRoot 'manifests/THIRD_PARTY_LEDGER.tsv'
        Controlling = Get-ContainedPath $DestinationRoot 'manifests/CONTROLLING_ARTIFACTS.tsv'
        Metadata = Get-ContainedPath $DestinationRoot 'manifests/SNAPSHOT_METADATA.json'
        Checksums = Get-ContainedPath $DestinationRoot 'manifests/SHA256SUMS.txt'
    }
}

function Assert-CompletePriorSnapshot(
    [string] $DestinationRoot,
    [object] $ManifestPaths,
    [object[]] $CurrentPublicRows
) {
    foreach ($path in $ManifestPaths.Values) {
        Assert-NoReparsePoint $path
        if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
            Stop-PublicSnapshot 'A prior exporter snapshot is incomplete.'
        }
    }

    try {
        $publicText = [System.IO.File]::ReadAllText($ManifestPaths.Public)
        $exclusionText = [System.IO.File]::ReadAllText($ManifestPaths.Exclusion)
        $thirdPartyText = [System.IO.File]::ReadAllText($ManifestPaths.ThirdParty)
        $controllingText = [System.IO.File]::ReadAllText($ManifestPaths.Controlling)
        $metadataText = [System.IO.File]::ReadAllText($ManifestPaths.Metadata)
        $checksumText = [System.IO.File]::ReadAllText($ManifestPaths.Checksums)
    }
    catch {
        Stop-PublicSnapshot 'A prior exporter snapshot could not be authenticated.'
    }

    Assert-TsvHeader $publicText @('public_path', 'source_relative_path', 'source_sha256', 'public_sha256', 'source_bytes', 'bytes', 'publication_class', 'transformation')
    Assert-TsvHeader $exclusionText @('source_relative_path', 'source_sha256', 'bytes', 'exclusion_class', 'reason')
    Assert-TsvHeader $thirdPartyText @('source_relative_path', 'source_sha256', 'bytes', 'public_locator', 'disposition')
    Assert-TsvHeader $controllingText @('role', 'repository_relative_source_path', 'sha256', 'publication_status')
    try { $null = $metadataText | ConvertFrom-Json }
    catch { Stop-PublicSnapshot 'A prior snapshot metadata manifest is invalid.' }
    try {
        $priorPublicRows = @($publicText | ConvertFrom-Csv -Delimiter "`t")
    }
    catch {
        Stop-PublicSnapshot 'A prior exporter snapshot could not be authenticated.'
    }

    $checksums = New-OrdinalStringDictionary
    foreach ($line in ($checksumText -split "`r?`n")) {
        if ([string]::IsNullOrEmpty($line)) { continue }
        if ($line -notmatch '^([0-9A-Fa-f]{64})  (.+)$') {
            Stop-PublicSnapshot 'A prior checksum manifest is invalid.'
        }
        $relativePath = ConvertTo-SafeRelativePath $matches[2] '/'
        if ($checksums.ContainsKey($relativePath)) { Stop-PublicSnapshot 'A prior checksum manifest has duplicate paths.' }
        $checksums.Add($relativePath, $matches[1].ToUpperInvariant())
    }

    $expectedChecksumPaths = New-OrdinalStringDictionary
    foreach ($relativePath in @('manifests/PUBLIC_FILE_MANIFEST.tsv', 'manifests/EXCLUSION_LEDGER.tsv', 'manifests/THIRD_PARTY_LEDGER.tsv', 'manifests/CONTROLLING_ARTIFACTS.tsv', 'manifests/SNAPSHOT_METADATA.json')) {
        $expectedChecksumPaths.Add($relativePath, '')
    }
    $priorByPath = New-OrdinalPathDictionary
    foreach ($row in $priorPublicRows) {
        $relativePath = ConvertTo-SafeRelativePath ([string] $row.public_path) '/'
        if ($priorByPath.ContainsKey($relativePath)) { Stop-PublicSnapshot 'A prior public manifest has duplicate paths.' }
        $priorByPath.Add($relativePath, $row)
        $expectedChecksumPaths.Add($relativePath, '')
    }
    if ($checksums.Count -ne $expectedChecksumPaths.Count) { Stop-PublicSnapshot 'A prior checksum manifest has incomplete coverage.' }
    foreach ($relativePath in $expectedChecksumPaths.Keys) {
        if (-not $checksums.ContainsKey($relativePath)) { Stop-PublicSnapshot 'A prior checksum manifest has incomplete coverage.' }
        $fullPath = Get-ContainedPath $DestinationRoot $relativePath
        Assert-NoReparsePoint $fullPath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) { Stop-PublicSnapshot 'A prior exporter snapshot is incomplete.' }
        try { [byte[]] $bytes = [System.IO.File]::ReadAllBytes($fullPath) }
        catch { Stop-PublicSnapshot 'A prior exporter snapshot could not be authenticated.' }
        if (-not (Test-OrdinalIgnoreCaseEqual (Get-Sha256Bytes $bytes) $checksums[$relativePath])) {
            Stop-PublicSnapshot 'A prior exporter snapshot failed checksum authentication.'
        }
    }

    if ($priorPublicRows.Count -ne $CurrentPublicRows.Count) { Stop-PublicSnapshot 'A rerun does not match the prior public payload set.' }
    foreach ($row in $CurrentPublicRows) {
        if (-not $priorByPath.ContainsKey($row.public_path)) { Stop-PublicSnapshot 'A rerun does not match the prior public payload set.' }
        $prior = $priorByPath[$row.public_path]
        foreach ($column in @('source_relative_path', 'source_sha256', 'public_sha256', 'source_bytes', 'bytes', 'publication_class', 'transformation')) {
            if ([string] $prior.$column -cne [string] $row.$column) {
                Stop-PublicSnapshot 'A rerun does not match the prior public payload set.'
            }
        }
    }
}

function Get-RequiredPolicyProperty([object] $Object, [string] $Name, [string] $ErrorMessage) {
    $property = $Object.PSObject.Properties[$Name]
    if ($null -eq $property -or $null -eq $property.Value) { Stop-PublicSnapshot $ErrorMessage }
    return $property.Value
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

function ConvertTo-JsonString([string] $Value) {
    if ($null -eq $Value) { return 'null' }
    $escaped = $Value.Replace('\', '\\').Replace('"', '\"').Replace("`r", '\r').Replace("`n", '\n').Replace("`t", '\t')
    return '"' + $escaped + '"'
}

function ConvertTo-SnapshotMetadataBytes(
    [object] $SnapshotLock,
    [string] $FreezeRecordSha256,
    [int64] $FreezeRecordBytes,
    [object[]] $PublicRows,
    [object[]] $ExcludedRows,
    [object[]] $ThirdPartyRows,
    [byte[]] $PublicManifestBytes,
    [byte[]] $ExclusionLedgerBytes,
    [byte[]] $ThirdPartyLedgerBytes,
    [byte[]] $ControllingArtifactBytes,
    [object[]] $ControllingArtifactRows
) {
    $histogramLines = [System.Collections.Generic.List[string]]::new()
    for ($index = 0; $index -lt $script:ExclusionClasses.Count; $index++) {
        $class = $script:ExclusionClasses[$index]
        $count = @($ExcludedRows | Where-Object exclusion_class -ceq $class).Count
        $suffix = if ($index -lt ($script:ExclusionClasses.Count - 1)) { ',' } else { '' }
        $histogramLines.Add(('      {0}: {1}{2}' -f (ConvertTo-JsonString $class), $count, $suffix))
    }
    $controlLines = [System.Collections.Generic.List[string]]::new()
    for ($index = 0; $index -lt $ControllingArtifactRows.Count; $index++) {
        $row = $ControllingArtifactRows[$index]
        $suffix = if ($index -lt ($ControllingArtifactRows.Count - 1)) { ',' } else { '' }
        $controlLines.Add(('    {0}: {{"path": {1}, "sha256": {2}, "status": {3}}}{4}' -f
            (ConvertTo-JsonString ([string] $row.role)),
            (ConvertTo-JsonString ([string] $row.repository_relative_source_path)),
            (ConvertTo-JsonString ([string] $row.sha256)),
            (ConvertTo-JsonString ([string] $row.publication_status)),
            $suffix))
    }
    $lines = [System.Collections.Generic.List[string]]::new()
    $lines.Add('{')
    $lines.Add(('  "schema_version": {0},' -f [int] $SnapshotLock.schema_version))
    $lines.Add('  "authoritative_source": {')
    $lines.Add(('    "freeze_time": {0},' -f (ConvertTo-JsonString ([string] $SnapshotLock.source_freeze_time))))
    $lines.Add(('    "record_locator": {0},' -f (ConvertTo-JsonString ([string] $SnapshotLock.source_freeze_record))))
    if ([int] $SnapshotLock.schema_version -ge 2) {
        $lines.Add(('    "record_sha256": {0},' -f (ConvertTo-JsonString $FreezeRecordSha256)))
        $lines.Add(('    "record_bytes": {0},' -f $FreezeRecordBytes))
    }
    $lines.Add(('    "file_count": {0},' -f [int] $SnapshotLock.source_file_count))
    $lines.Add(('    "bytes": {0}' -f [int64] $SnapshotLock.source_bytes))
    $lines.Add('  },')
    $lines.Add('  "accounting": {')
    $lines.Add(('    "public_manifest_count": {0},' -f $PublicRows.Count))
    $lines.Add(('    "exclusion_count": {0},' -f $ExcludedRows.Count))
    $lines.Add(('    "third_party_count": {0},' -f $ThirdPartyRows.Count))
    $lines.Add(('    "public_plus_exclusion_total": {0},' -f ($PublicRows.Count + $ExcludedRows.Count)))
    $lines.Add('    "exclusion_class_histogram": {')
    foreach ($line in $histogramLines) { $lines.Add($line) }
    $lines.Add('    },')
    $lines.Add('    "inventory_digest_algorithm": "SHA-256 of UTF-8 LF SOURCE_INVENTORY_V1 records (public rows, then exclusion rows)",')
    $lines.Add(('    "inventory_sha256": {0}' -f (ConvertTo-JsonString (Get-SourceInventoryDigest $PublicRows $ExcludedRows))))
    $lines.Add('  },')
    $lines.Add('  "manifest_sha256": {')
    $lines.Add(('    "PUBLIC_FILE_MANIFEST.tsv": {0},' -f (ConvertTo-JsonString (Get-Sha256Bytes $PublicManifestBytes))))
    $lines.Add(('    "EXCLUSION_LEDGER.tsv": {0},' -f (ConvertTo-JsonString (Get-Sha256Bytes $ExclusionLedgerBytes))))
    $lines.Add(('    "THIRD_PARTY_LEDGER.tsv": {0},' -f (ConvertTo-JsonString (Get-Sha256Bytes $ThirdPartyLedgerBytes))))
    $lines.Add(('    "CONTROLLING_ARTIFACTS.tsv": {0}' -f (ConvertTo-JsonString (Get-Sha256Bytes $ControllingArtifactBytes))))
    $lines.Add('  },')
    $lines.Add('  "controlling_artifacts": {')
    foreach ($line in $controlLines) { $lines.Add($line) }
    $lines.Add('  }')
    $lines.Add('}')
    return [System.Text.UTF8Encoding]::new($false).GetBytes(($lines -join "`n") + "`n")
}

function Write-AtomicBytes([string] $DestinationRoot, [string] $RelativePath, [byte[]] $Bytes, [bool] $MayReplace) {
    $path = Get-ContainedPath $DestinationRoot $RelativePath
    $relativeParent = [System.IO.Path]::GetDirectoryName($RelativePath.Replace('/', $script:PlatformSeparator))
    if ($null -eq $relativeParent) { $relativeParent = '' }
    $relativeParent = $relativeParent.Replace('\', '/')
    New-SafeDirectory $DestinationRoot $relativeParent
    Assert-NoReparsePoint $path
    if (Test-Path -LiteralPath $path -PathType Container) { Stop-PublicSnapshot 'A destination file collides with a directory.' }

    $parent = Split-Path -Parent $path
    $temporaryPath = Join-Path $parent ('.snapshot-write-' + [guid]::NewGuid().ToString('N'))
    $backupPath = Join-Path $parent ('.snapshot-backup-' + [guid]::NewGuid().ToString('N'))
    try {
        [System.IO.File]::WriteAllBytes($temporaryPath, $Bytes)
        Assert-NoReparsePoint $parent
        if (Test-Path -LiteralPath $path -PathType Leaf) {
            if (-not $MayReplace) { Stop-PublicSnapshot 'An unrelated destination file would be replaced.' }
            Assert-NoReparsePoint $path
            [System.IO.File]::Replace($temporaryPath, $path, $backupPath)
        }
        else {
            [System.IO.File]::Move($temporaryPath, $path)
        }
    }
    finally {
        Remove-Item -LiteralPath $temporaryPath -Force -ErrorAction SilentlyContinue
        Remove-Item -LiteralPath $backupPath -Force -ErrorAction SilentlyContinue
    }
}

function Invoke-BuildPublicSnapshot {
    if (-not (Test-Path -LiteralPath $SourceRoot -PathType Container)) { Stop-PublicSnapshot 'The source root is unavailable.' }
    if (-not (Test-Path -LiteralPath $PolicyPath -PathType Leaf)) { Stop-PublicSnapshot 'The public archive policy is unavailable.' }

    $resolvedSourceRoot = Get-NormalizedAbsolutePath $SourceRoot
    $resolvedDestinationRoot = Get-NormalizedAbsolutePath $DestinationRoot
    $resolvedPolicyPath = Get-NormalizedAbsolutePath $PolicyPath
    Assert-NoReparsePoint $resolvedSourceRoot
    Assert-NoReparsePoint $resolvedDestinationRoot

    $sourcePrefix = if ($resolvedSourceRoot.EndsWith($script:PlatformSeparator)) { $resolvedSourceRoot } else { $resolvedSourceRoot + $script:PlatformSeparator }
    if ((Test-PathValueEqual $resolvedSourceRoot $resolvedDestinationRoot) -or $resolvedDestinationRoot.StartsWith($sourcePrefix, $script:PathComparison)) {
        Stop-PublicSnapshot 'The destination must be outside the source tree.'
    }

    try {
        $policyText = [System.IO.File]::ReadAllText($resolvedPolicyPath)
        $policy = $policyText | ConvertFrom-Json
    }
    catch { Stop-PublicSnapshot 'The public archive policy is invalid.' }

    $snapshotLock = Get-RequiredPolicyProperty $policy 'snapshot_lock' 'The policy is missing the snapshot lock.'
    foreach ($requiredField in @('schema_version', 'source_freeze_time', 'source_freeze_record', 'source_file_count', 'source_bytes')) {
        $null = Get-RequiredPolicyProperty $snapshotLock $requiredField 'The snapshot lock is incomplete.'
    }
    $snapshotSchema = [int] $snapshotLock.schema_version
    if ($snapshotSchema -notin @(1, 2) -or
        [int] $snapshotLock.source_file_count -lt 1 -or
        [int64] $snapshotLock.source_bytes -lt 1) {
        Stop-PublicSnapshot 'The snapshot lock is invalid.'
    }
    $sourceFreezeRecord = ConvertTo-SafeRelativePath ([string] $snapshotLock.source_freeze_record) '/'
    if ($policyText -notmatch '"source_freeze_time"\s*:\s*"(?<freeze>[^"]+)"') {
        Stop-PublicSnapshot 'The source freeze time is unavailable.'
    }
    $sourceFreezeTime = [string] $matches['freeze']
    $snapshotLock.source_freeze_time = $sourceFreezeTime
    try { $null = [System.DateTimeOffset]::ParseExact($sourceFreezeTime, 'o', [System.Globalization.CultureInfo]::InvariantCulture) }
    catch { Stop-PublicSnapshot 'The source freeze time is invalid.' }

    $includedRoots = @(Get-PolicyValues $policy 'included_roots')
    $includedRootFiles = @(Get-PolicyValues $policy 'included_root_files')
    $textExtensions = @(Get-PolicyValues $policy 'text_extensions')
    $excludedExtensions = @(Get-PolicyValues $policy 'always_excluded_extensions')
    $pathExclusions = @(Get-PolicyValues $policy 'path_exclusions')
    $fileExclusions = @(Get-PolicyValues $policy 'file_exclusions')
    $allowedMilestoneFiles = @(Get-PolicyValues $policy 'allowed_milestone_files' | ForEach-Object { ConvertTo-SafeRelativePath $_ '/' })
    $preserveDuplicatePaths = @(Get-PolicyValues $policy 'preserve_duplicate_paths' | ForEach-Object { ConvertTo-SafeRelativePath $_ '/' })
    $preserveDuplicateRoots = @(Get-PolicyValues $policy 'preserve_duplicate_roots' | ForEach-Object { ConvertTo-SafeRelativePath $_ '/' })
    $thirdPartyPathPatterns = @(Get-PolicyValues $policy 'third_party_path_patterns')
    Assert-SafeWholePathPatterns $thirdPartyPathPatterns
    $sensitivePathPatterns = @(Get-PolicyValues $policy 'sensitive_path_patterns')
    Assert-SafeWholePathPatterns $sensitivePathPatterns
    $compiledBinaryPatterns = @(Get-ConstrainedBinaryPatterns @(Get-PolicyValues $policy 'allowed_binary_path_patterns') $includedRoots)
    $archiveExtensions = @('.zip', '.tar', '.tgz', '.tar.gz', '.gz', '.7z', '.rar') + @(Get-PolicyValues $policy 'archive_extensions')
    $archiveExtensions = @($archiveExtensions | ForEach-Object { $_.ToLowerInvariant() } | Select-Object -Unique)
    foreach ($extension in $archiveExtensions) {
        if (-not $extension.StartsWith('.') -or $extension -match '[*?\[\\/]') { Stop-PublicSnapshot 'An archive extension is unsafe.' }
    }
    $maximumFileBytesProperty = $policy.PSObject.Properties['maximum_file_bytes']
    if ($null -eq $maximumFileBytesProperty) { Stop-PublicSnapshot 'The policy is missing a size limit.' }
    $maximumFileBytes = [int64] $maximumFileBytesProperty.Value

    $fullPathByRelative = Get-SourcePathMap $resolvedSourceRoot
    [string[]] $orderedPaths = @($fullPathByRelative.Keys)
    [System.Array]::Sort($orderedPaths, [System.StringComparer]::Ordinal)
    if ($fullPathByRelative.Count -ne [int] $snapshotLock.source_file_count) {
        Stop-PublicSnapshot 'The authoritative source file count does not match the snapshot lock.'
    }
    if (-not $fullPathByRelative.ContainsKey($sourceFreezeRecord)) {
        Stop-PublicSnapshot 'The authoritative freeze record is unavailable.'
    }
    try {
        [byte[]] $freezeRecordPayload = [System.IO.File]::ReadAllBytes([string] $fullPathByRelative[$sourceFreezeRecord])
        $freezeRecordText = [System.Text.UTF8Encoding]::new($false, $true).GetString($freezeRecordPayload)
    }
    catch { Stop-PublicSnapshot 'The authoritative freeze record could not be read.' }
    if (-not $freezeRecordText.Contains($sourceFreezeTime)) {
        Stop-PublicSnapshot 'The authoritative freeze record does not contain the locked time.'
    }
    $freezeRecordSha256 = Get-Sha256Bytes $freezeRecordPayload
    [int64] $freezeRecordBytes = $freezeRecordPayload.Length

    $sourceRootCandidates = [System.Collections.Generic.List[string]]::new()
    foreach ($candidate in @($resolvedSourceRoot, $resolvedSourceRoot.Replace('\', '/'))) {
        $exists = $false
        foreach ($prior in $sourceRootCandidates) { if (Test-PathValueEqual $prior $candidate) { $exists = $true; break } }
        if (-not $exists) { $sourceRootCandidates.Add($candidate) }
    }
    if ([System.IO.Path]::IsPathRooted($SourceRoot)) {
        foreach ($candidate in @($SourceRoot, $SourceRoot.Replace('\', '/'))) {
            $exists = $false
            foreach ($prior in $sourceRootCandidates) { if (Test-PathValueEqual $prior $candidate) { $exists = $true; break } }
            if (-not $exists) { $sourceRootCandidates.Add($candidate) }
        }
    }
    $environmentIdentityValues = @(Get-EnvironmentIdentityValues)
    $utf8Strict = [System.Text.UTF8Encoding]::new($false, $true)
    $utf8Output = [System.Text.UTF8Encoding]::new($false)
    $publicRows = [System.Collections.Generic.List[object]]::new()
    $excludedRows = [System.Collections.Generic.List[object]]::new()
    $thirdPartyRows = [System.Collections.Generic.List[object]]::new()
    $plannedPayloads = [System.Collections.Generic.List[object]]::new()
    $canonicalHashes = New-OrdinalStringDictionary
    $accountedSourcePaths = New-OrdinalStringDictionary
    $sensitivePathCounter = 0
    [int64] $sourceBytesTotal = 0

    foreach ($relativePath in $orderedPaths) {
        $record = Read-SourceRecord ([string] $fullPathByRelative[$relativePath]) $relativePath
        $sourceBytesTotal += $record.Bytes
        $classification = $null
        $reason = $null
        [byte[]] $publicBytes = $null
        $publicHash = $null
        $transformation = 'NONE'
        $ledgerPath = $relativePath
        $pathContainsSensitiveValue = Test-SensitiveValue $relativePath $environmentIdentityValues
        $hideLedgerPath = $pathContainsSensitiveValue
        if ($pathContainsSensitiveValue) {
            $classification = 'EXCLUDED_SENSITIVE'
            $reason = 'Sensitive source path excluded.'
        }

        $pathClassification = Get-PathRuleClassification $relativePath $pathExclusions
        if ($null -ne $pathClassification -and $pathClassification.Class -eq 'EXCLUDED_SENSITIVE') {
            $hideLedgerPath = $true
        }
        if ($null -eq $classification -and $null -ne $pathClassification -and $pathClassification.Class -eq 'EXCLUDED_SENSITIVE') {
            $classification = $pathClassification.Class
            $reason = $pathClassification.Reason
        }
        if ($null -eq $classification -and (Test-WholePathPattern $relativePath $sensitivePathPatterns)) {
            $classification = 'EXCLUDED_SENSITIVE'
            $reason = 'Excluded by exact sensitive-path policy.'
            $hideLedgerPath = $true
        }
        if ($null -eq $classification -and ((Test-PathHasSuffix $relativePath $archiveExtensions) -or (Test-ArchivePayload $record.PayloadBytes))) {
            $classification = 'EXCLUDED_ARCHIVE'
            $reason = 'Archive payload excluded.'
        }
        if ($null -eq $classification -and (Test-WholePathPattern $relativePath $thirdPartyPathPatterns)) {
            $classification = 'EXCLUDED_THIRD_PARTY'
            $reason = 'Third-party payload excluded.'
        }
        if ($null -eq $classification) {
            $fileName = [System.IO.Path]::GetFileName($relativePath)
            foreach ($excludedFile in $fileExclusions) {
                $normalizedExcludedFile = $excludedFile.Replace('\', '/')
                if ((Test-OrdinalIgnoreCaseEqual $relativePath $normalizedExcludedFile) -or (Test-OrdinalIgnoreCaseEqual $fileName $normalizedExcludedFile)) {
                    $classification = 'EXCLUDED_THIRD_PARTY'
                    $reason = 'Third-party payload excluded.'
                    break
                }
            }
        }
        if ($null -eq $classification -and $null -ne $pathClassification) {
            $classification = $pathClassification.Class
            $reason = $pathClassification.Reason
        }
        if ($null -eq $classification -and (Test-PathHasSuffix $relativePath @($excludedExtensions | Where-Object { -not (Test-ValueInList $_ $archiveExtensions) }))) {
            $classification = 'EXCLUDED_BUILD_INTERMEDIATE'
            $reason = 'Build-intermediate extension excluded.'
        }
        if ($null -eq $classification -and $record.Bytes -gt $maximumFileBytes) {
            $classification = 'EXCLUDED_UNSUPPORTED_BINARY'
            $reason = 'Payload exceeds the public size limit.'
        }

        $segments = $relativePath.Split('/')
        $isIncludedRootPath = $segments.Count -gt 1 -and (Test-ValueInList $segments[0] $includedRoots)
        $isIncludedRootFile = $segments.Count -eq 1 -and (Test-ValueInList $relativePath $includedRootFiles)
        $isAllowedBinary = (Test-ValueInList $relativePath $allowedMilestoneFiles) -or (Test-ConstrainedBinaryPath $relativePath $compiledBinaryPatterns)
        $extension = [System.IO.Path]::GetExtension($relativePath)
        $isText = Test-ValueInList $extension $textExtensions
        if ($null -eq $classification -and -not ($isIncludedRootPath -or $isIncludedRootFile)) {
            $classification = 'EXCLUDED_SENSITIVE'
            $reason = 'Path is outside the public allowlist.'
        }
        if ($null -eq $classification -and $isText -and (Test-KnownBinaryPayload $record.PayloadBytes)) {
            $classification = 'EXCLUDED_UNSUPPORTED_BINARY'
            $reason = 'Binary payload has a text extension.'
        }
        if ($null -eq $classification -and -not ($isText -or $isAllowedBinary)) {
            $classification = 'EXCLUDED_UNSUPPORTED_BINARY'
            $reason = 'Binary or file type is not allowlisted.'
        }

        if ($null -eq $classification -and $isText) {
            try { $sourceText = $utf8Strict.GetString($record.PayloadBytes) }
            catch [System.Text.DecoderFallbackException] {
                $classification = 'EXCLUDED_UNSUPPORTED_BINARY'
                $reason = 'Text payload is not valid UTF-8.'
            }
            if ($null -eq $classification) {
                $sanitized = ConvertTo-SanitizedText $sourceText @($sourceRootCandidates) $environmentIdentityValues
                if ($sanitized.ContainsSensitiveValue) {
                    $classification = 'EXCLUDED_SENSITIVE'
                    $reason = 'Sensitive content excluded.'
                }
                elseif ($sanitized.Transformations.Count -gt 0 -or (Test-AiReviewMarkdownPath $relativePath)) {
                    $isAiReview = Test-AiReviewMarkdownPath $relativePath
                    $noticedText = if ($isAiReview) {
                        Add-AiReviewDerivativeNotices $sanitized.Text
                    }
                    else {
                        Add-SanitizedDerivativeNotice $sanitized.Text $extension
                    }
                    if ($null -eq $noticedText) {
                        $classification = 'EXCLUDED_SENSITIVE'
                        $reason = 'Sensitive content has no format-safe public derivative notice.'
                    }
                    else {
                        $classification = 'PUBLIC_SANITIZED_DERIVATIVE'
                        $transformationParts = [System.Collections.Generic.List[string]]::new()
                        foreach ($item in @($sanitized.Transformations)) { $transformationParts.Add([string] $item) }
                        if ($isAiReview) { $transformationParts.Add('AI_REVIEW_NOTICE') }
                        $transformationParts.Add('DERIVATIVE_NOTICE')
                        $transformation = @($transformationParts) -join ';'
                        [byte[]] $publicBytes = $utf8Output.GetBytes($noticedText)
                        $publicHash = Get-Sha256Bytes $publicBytes
                    }
                }
                else {
                    $classification = 'PUBLIC_BYTE_IDENTICAL'
                    [byte[]] $publicBytes = $record.PayloadBytes
                    $publicHash = $record.SourceSha256
                }
            }
        }
        if ($null -eq $classification -and $isAllowedBinary) {
            $classification = 'PUBLIC_BYTE_IDENTICAL'
            [byte[]] $publicBytes = $record.PayloadBytes
            $publicHash = $record.SourceSha256
        }

        $isPublic = $classification -eq 'PUBLIC_BYTE_IDENTICAL' -or $classification -eq 'PUBLIC_SANITIZED_DERIVATIVE'
        if ($isPublic) {
            $preserveDuplicate = (Test-ValueInList $relativePath $preserveDuplicatePaths)
            if (-not $preserveDuplicate) {
                foreach ($root in $preserveDuplicateRoots) {
                    if ($relativePath.StartsWith($root.Trim('/') + '/', [System.StringComparison]::OrdinalIgnoreCase)) { $preserveDuplicate = $true; break }
                }
            }
            if ($canonicalHashes.ContainsKey($record.SourceSha256) -and -not $preserveDuplicate) {
                $classification = 'EXCLUDED_DUPLICATE'
                $reason = 'Exact duplicate payload excluded.'
                $isPublic = $false
            }
            elseif (-not $canonicalHashes.ContainsKey($record.SourceSha256)) {
                $canonicalHashes.Add($record.SourceSha256, $relativePath)
            }
        }
        if (-not (Test-ValueInList $classification $script:TerminalClasses)) {
            Stop-PublicSnapshot 'A source payload has no valid terminal classification.'
        }
        if ($snapshotSchema -ge 2 -and $relativePath -ceq $sourceFreezeRecord -and -not $isPublic) {
            if ($classification -cne 'EXCLUDED_SENSITIVE' -or $hideLedgerPath) {
                Stop-PublicSnapshot 'The authoritative freeze record cannot be bound to its exact safe exclusion locator.'
            }
        }
        if ($accountedSourcePaths.ContainsKey($relativePath)) { Stop-PublicSnapshot 'A source path was accounted for more than once.' }
        $accountedSourcePaths.Add($relativePath, $classification)

        if ($isPublic) {
            $publicRows.Add([pscustomobject]@{
                public_path = $relativePath
                source_relative_path = $relativePath
                source_sha256 = $record.SourceSha256
                public_sha256 = $publicHash
                source_bytes = $record.Bytes
                bytes = $publicBytes.LongLength
                publication_class = $classification
                transformation = $transformation
            })
            if (-not $DryRun) {
                $plannedPayloads.Add([pscustomobject]@{ RelativePath = $relativePath; Bytes = $publicBytes; PublicSha256 = $publicHash })
            }
        }
        else {
            if ($hideLedgerPath) {
                $sensitivePathCounter++
                $ledgerPath = 'SENSITIVE_PATH_{0:D6}' -f $sensitivePathCounter
            }
            $excludedRows.Add([pscustomobject]@{
                source_relative_path = $ledgerPath
                source_sha256 = $record.SourceSha256
                bytes = $record.Bytes
                exclusion_class = $classification
                reason = $reason
            })
            if ($classification -eq 'EXCLUDED_THIRD_PARTY') {
                $thirdPartyRows.Add([pscustomobject]@{
                    source_relative_path = $ledgerPath
                    source_sha256 = $record.SourceSha256
                    bytes = $record.Bytes
                    public_locator = ''
                    disposition = 'Excluded; payload not redistributed.'
                })
            }
        }
        $record = $null
        $publicBytes = $null
    }

    if ($accountedSourcePaths.Count -ne $fullPathByRelative.Count -or ($publicRows.Count + $excludedRows.Count) -ne $fullPathByRelative.Count) {
        Stop-PublicSnapshot 'Source accounting is incomplete.'
    }
    if ($sourceBytesTotal -ne [int64] $snapshotLock.source_bytes) {
        Stop-PublicSnapshot 'The authoritative source byte count does not match the snapshot lock.'
    }

    $controllingRoles = Get-ControllingRoleConfiguration $policy
    $controllingPolicy = Get-RequiredPolicyProperty $policy 'controlling_artifacts' 'The policy is missing controlling-artifact metadata.'
    $controllingHashPolicy = Get-RequiredPolicyProperty $policy 'controlling_hashes' 'The policy is missing controlling-artifact hashes.'
    $controllingRows = [System.Collections.Generic.List[object]]::new()
    foreach ($role in $controllingRoles.Roles) {
        $artifactProperty = $controllingPolicy.PSObject.Properties[$role]
        $hashProperty = $controllingHashPolicy.PSObject.Properties[$role]
        if ($null -eq $artifactProperty -or $null -eq $artifactProperty.Value -or $null -eq $hashProperty -or $null -eq $hashProperty.Value) {
            Stop-PublicSnapshot 'The controlling-artifact policy is incomplete.'
        }
        $artifactPath = $controllingRoles.ArtifactPaths[$role]
        $artifactStatus = [string] $artifactProperty.Value.publication_status
        $artifactHash = ([string] $hashProperty.Value).ToUpperInvariant()
        $actualArtifactHash = if ($fullPathByRelative.ContainsKey($artifactPath)) {
            Get-Sha256Bytes ([System.IO.File]::ReadAllBytes([string] $fullPathByRelative[$artifactPath]))
        }
        else { '' }
        if ([string]::IsNullOrWhiteSpace($artifactStatus) -or $artifactHash -notmatch '^[0-9A-F]{64}$' -or
            -not $fullPathByRelative.ContainsKey($artifactPath) -or
            -not [string]::Equals($actualArtifactHash, $artifactHash, [System.StringComparison]::OrdinalIgnoreCase)) {
            Stop-PublicSnapshot 'A controlling artifact does not match its locked source hash.'
        }
        $matchingPublicRows = @($publicRows | Where-Object public_path -ceq $artifactPath)
        if ($matchingPublicRows.Count -ne 1 -or $matchingPublicRows[0].publication_class -cne 'PUBLIC_BYTE_IDENTICAL') {
            Stop-PublicSnapshot 'A controlling artifact is not preserved byte-identically.'
        }
        $controllingRows.Add([pscustomobject]@{
            role = $role
            repository_relative_source_path = $artifactPath
            sha256 = $artifactHash
            publication_status = $artifactStatus
        })
    }

    if ($DryRun) {
        foreach ($terminalClass in $script:TerminalClasses) {
            $count = @($publicRows | Where-Object publication_class -eq $terminalClass).Count + @($excludedRows | Where-Object exclusion_class -eq $terminalClass).Count
            if ($count -gt 0) { Write-Output ("{0}`t{1}" -f $terminalClass, $count) }
        }
        return
    }

    $manifestPaths = Get-ManifestPaths $resolvedDestinationRoot
    if (Test-Path -LiteralPath $resolvedDestinationRoot -PathType Leaf) {
        Stop-PublicSnapshot 'The destination root is not a directory.'
    }
    $manifestDirectoryPath = Get-ContainedPath $resolvedDestinationRoot 'manifests'
    Assert-NoReparsePoint $manifestDirectoryPath
    if (Test-Path -LiteralPath $manifestDirectoryPath -PathType Leaf) {
        Stop-PublicSnapshot 'A generated-manifest ancestor is not a directory.'
    }
    $manifestExists = @($manifestPaths.Values | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf })
    $mayReplaceManifests = $false
    if ($manifestExists.Count -gt 0) {
        if ($manifestExists.Count -ne $manifestPaths.Count) { Stop-PublicSnapshot 'A prior exporter snapshot is incomplete.' }
        Assert-CompletePriorSnapshot $resolvedDestinationRoot $manifestPaths @($publicRows)
        $mayReplaceManifests = $true
    }

    foreach ($payload in $plannedPayloads) {
        $destinationPath = Get-ContainedPath $resolvedDestinationRoot $payload.RelativePath
        Assert-NoReparsePoint $destinationPath
        if (Test-Path -LiteralPath $destinationPath -PathType Container) { Stop-PublicSnapshot 'A public payload collides with a directory.' }
        if (Test-Path -LiteralPath $destinationPath -PathType Leaf) {
            try { [byte[]] $existingBytes = [System.IO.File]::ReadAllBytes($destinationPath) }
            catch { Stop-PublicSnapshot 'A destination payload could not be verified.' }
            if (-not (Test-OrdinalIgnoreCaseEqual (Get-Sha256Bytes $existingBytes) $payload.PublicSha256)) {
                Stop-PublicSnapshot 'An unrelated destination payload would be replaced.'
            }
        }
    }
    foreach ($path in $manifestPaths.Values) {
        Assert-NoReparsePoint $path
        if (Test-Path -LiteralPath $path -PathType Container) { Stop-PublicSnapshot 'A manifest path collides with a directory.' }
    }

    foreach ($payload in $plannedPayloads) {
        $destinationPath = Get-ContainedPath $resolvedDestinationRoot $payload.RelativePath
        if (-not (Test-Path -LiteralPath $destinationPath -PathType Leaf)) {
            Write-AtomicBytes $resolvedDestinationRoot $payload.RelativePath $payload.Bytes $false
        }
    }

    $publicManifestBytes = ConvertTo-TsvBytes @('public_path', 'source_relative_path', 'source_sha256', 'public_sha256', 'source_bytes', 'bytes', 'publication_class', 'transformation') @($publicRows)
    $exclusionLedgerBytes = ConvertTo-TsvBytes @('source_relative_path', 'source_sha256', 'bytes', 'exclusion_class', 'reason') @($excludedRows)
    $thirdPartyLedgerBytes = ConvertTo-TsvBytes @('source_relative_path', 'source_sha256', 'bytes', 'public_locator', 'disposition') @($thirdPartyRows)
    $controllingArtifactBytes = ConvertTo-TsvBytes @('role', 'repository_relative_source_path', 'sha256', 'publication_status') @($controllingRows)
    $snapshotMetadataBytes = ConvertTo-SnapshotMetadataBytes $snapshotLock $freezeRecordSha256 $freezeRecordBytes @($publicRows) @($excludedRows) @($thirdPartyRows) $publicManifestBytes $exclusionLedgerBytes $thirdPartyLedgerBytes $controllingArtifactBytes @($controllingRows)
    Write-AtomicBytes $resolvedDestinationRoot 'manifests/PUBLIC_FILE_MANIFEST.tsv' $publicManifestBytes $mayReplaceManifests
    Write-AtomicBytes $resolvedDestinationRoot 'manifests/EXCLUSION_LEDGER.tsv' $exclusionLedgerBytes $mayReplaceManifests
    Write-AtomicBytes $resolvedDestinationRoot 'manifests/THIRD_PARTY_LEDGER.tsv' $thirdPartyLedgerBytes $mayReplaceManifests
    Write-AtomicBytes $resolvedDestinationRoot 'manifests/CONTROLLING_ARTIFACTS.tsv' $controllingArtifactBytes $mayReplaceManifests
    Write-AtomicBytes $resolvedDestinationRoot 'manifests/SNAPSHOT_METADATA.json' $snapshotMetadataBytes $mayReplaceManifests

    $checksumPaths = [System.Collections.Generic.List[string]]::new()
    foreach ($payload in $plannedPayloads) { $checksumPaths.Add($payload.RelativePath) }
    foreach ($relativePath in @('manifests/PUBLIC_FILE_MANIFEST.tsv', 'manifests/EXCLUSION_LEDGER.tsv', 'manifests/THIRD_PARTY_LEDGER.tsv', 'manifests/CONTROLLING_ARTIFACTS.tsv', 'manifests/SNAPSHOT_METADATA.json')) { $checksumPaths.Add($relativePath) }
    [string[]] $orderedChecksumPaths = @($checksumPaths)
    [System.Array]::Sort($orderedChecksumPaths, [System.StringComparer]::Ordinal)
    $checksumLines = foreach ($relativePath in $orderedChecksumPaths) {
        $fullPath = Get-ContainedPath $resolvedDestinationRoot $relativePath
        Assert-NoReparsePoint $fullPath
        [byte[]] $bytes = [System.IO.File]::ReadAllBytes($fullPath)
        '{0}  {1}' -f (Get-Sha256Bytes $bytes), $relativePath
    }
    $checksumBytes = $utf8Output.GetBytes(($checksumLines -join "`n") + "`n")
    Write-AtomicBytes $resolvedDestinationRoot 'manifests/SHA256SUMS.txt' $checksumBytes $mayReplaceManifests
}

try {
    Invoke-BuildPublicSnapshot
}
catch {
    $message = if ($_.Exception.Data['PublicSnapshotSafe']) {
        $_.Exception.Message
    }
    else {
        'Public snapshot export failed while safely processing source or destination data.'
    }
    $isDirectFileInvocation = $MyInvocation.InvocationName -ne '&' -and $MyInvocation.InvocationName -ne '.'
    if ($isDirectFileInvocation) {
        [System.Console]::Error.WriteLine($message)
        $host.SetShouldExit(1)
        return
    }
    throw [System.InvalidOperationException]::new($message)
}
