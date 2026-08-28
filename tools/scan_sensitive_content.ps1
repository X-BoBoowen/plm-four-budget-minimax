[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $RepositoryRoot,

    [string[]] $Paths,

    [string] $PathsFile
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

function Stop-Scan([string] $Category, [string] $Message) {
    Write-Output "[$Category] <repository> scan $Message"
    Write-Output 'Sensitive content scan: files=0 blockers=1'
    exit 1
}

function ConvertTo-SafeRelativePath([string] $Path) {
    if ([string]::IsNullOrWhiteSpace($Path)) { Stop-Scan 'UNSAFE_PATH' 'invalid-path' }
    $normalized = $Path.Replace('\', '/')
    if ($normalized.StartsWith('/') -or $normalized -match '^[A-Za-z]:') {
        Stop-Scan 'UNSAFE_PATH' 'rooted-path'
    }
    $segments = $normalized.Split('/')
    foreach ($segment in $segments) {
        if ([string]::IsNullOrEmpty($segment) -or $segment -eq '.' -or $segment -eq '..') {
            Stop-Scan 'UNSAFE_PATH' 'unsafe-segment'
        }
    }
    return $segments -join '/'
}

function New-FindingList {
    return ,[System.Collections.Generic.List[object]]::new()
}

function Add-Finding(
    [System.Collections.Generic.List[object]] $Findings,
    [string] $Category,
    [string] $RelativePath,
    [string] $Locator
) {
    $reportedPath = if ($Locator.StartsWith('filename', [System.StringComparison]::Ordinal) -or
        $RelativePath -match '(?i)(?:source[-_]?cache|worktree|users?|accounts?|hosts?|private)') {
        '<redacted-path>'
    }
    else {
        $RelativePath
    }
    $Findings.Add([pscustomobject]@{
        Category = $Category
        Path = $reportedPath
        Locator = $Locator
        Preview = '<redacted>'
    })
}

function Test-GitHubNoreplyEmail([string] $Value) {
    return $Value -match '^(?:[0-9]+\+)?[A-Za-z0-9_.-]+@users\.noreply\.github\.com$'
}

function Find-SensitiveText(
    [System.Collections.Generic.List[object]] $Findings,
    [string] $RelativePath,
    [string] $Text,
    [string] $LocatorPrefix
) {
    $lines = $Text -split "`r?`n"
    for ($index = 0; $index -lt $lines.Count; $index++) {
        $line = [string] $lines[$index]
        $locator = if ([string]::IsNullOrEmpty($LocatorPrefix)) { "line:$($index + 1)" } else { "${LocatorPrefix}:$($index + 1)" }

        $isSanitizationFixtureEvidence = $RelativePath -match '^tests/build_public_snapshot(?:\.adversarial)?\.tests\.ps1$' -and
            ($line -match 'LOCAL_IDENTITY\s*=\s*re\.compile' -or $line -match '/root.*sanitized')
        $snapshotSchemaKeyPattern = '^\s*' + ('authoritative' + '_source') + '\s*=\s*\[ordered\]@\{$'
        $isSnapshotSchemaFixtureEvidence = $RelativePath -ceq 'tests/verify_public_snapshot.tests.ps1' -and
            $line -match $snapshotSchemaKeyPattern

        if (-not $isSanitizationFixtureEvidence -and
            ($line -cmatch '(?<![A-Za-z0-9_])(?:[A-Za-z]:\\(?:Users|Documents and Settings|ProgramData|Windows|Temp)\\[^\s<>"''|]+|(?<!\\)\\\\[A-Za-z0-9][A-Za-z0-9.-]{1,62}\\[^\s<>"''|]+)' -or
            $line -cmatch '(?<![A-Za-z0-9_])(?:(?:/(?:home|Users)/[A-Za-z0-9][A-Za-z0-9._ -]*(?:/[^\s<>"''|]+)?)|(?:/root(?=$|[\s<>"''|/])(?:/[^\s<>"''|]+)?))')) {
            Add-Finding $Findings 'SENSITIVE_LOCAL_PATH' $RelativePath $locator
        }

        foreach ($emailMatch in [regex]::Matches($line, '(?i)(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?![A-Za-z0-9.-])')) {
            if (-not (Test-GitHubNoreplyEmail $emailMatch.Value)) {
                Add-Finding $Findings 'SENSITIVE_EMAIL' $RelativePath $locator
            }
        }

        if ($line -match '(?i)(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}|ASIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|xox[baprs]-[A-Za-z0-9-]{10,})') {
            Add-Finding $Findings 'SENSITIVE_CREDENTIAL' $RelativePath $locator
        }

        if (-not $isSnapshotSchemaFixtureEvidence -and
            $line -match '(?i)(?:\.worktrees[/\\]|(?:private|authoritative)[_-]?(?:source|root|repo)(?:\s*[:=]|[/\\]))') {
            Add-Finding $Findings 'SENSITIVE_SOURCE_LOCATOR' $RelativePath $locator
        }
    }
}

function Find-SensitivePath(
    [System.Collections.Generic.List[object]] $Findings,
    [string] $RelativePath
) {
    Find-SensitiveText $Findings $RelativePath $RelativePath 'filename'

    if ($RelativePath -match '(?i)(?:^|/)(?:home|users)/[A-Za-z0-9][A-Za-z0-9._ -]*(?:/|$)') {
        Add-Finding $Findings 'SENSITIVE_LOCAL_PATH' $RelativePath 'filename'
    }
    if ($RelativePath -match '(?i)(?:^|/)(?:(?:private|authoritative)[-_]?(?:source|root|repo)(?:[-_][^/]+)?|[^/]*worktree[^/]*|source[-_]?cache[^/]*)(?:/|\.|$)') {
        Add-Finding $Findings 'SENSITIVE_SOURCE_LOCATOR' $RelativePath 'filename'
    }
    if ($RelativePath -match '(?i)(?:^|/)(?:(?:account|host|user)[-_][^/]+|source[-_]?cache[^/]*|[^/]*worktree[^/]*)(?:/|\.|$)') {
        Add-Finding $Findings 'SENSITIVE_IDENTIFIER' $RelativePath 'filename'
    }
}

function Inspect-Pdf(
    [System.Collections.Generic.List[object]] $Findings,
    [string] $RelativePath,
    [string] $FullPath
) {
    $python = Get-Command py -ErrorAction SilentlyContinue
    if ($null -eq $python) {
        Write-Output '[PDF_DEPENDENCY] <repository> dependency install-python-and-pypdf'
        Write-Output 'Sensitive content scan: files=0 blockers=1'
        exit 1
    }

    $pythonCode = @'
import json
import sys
try:
    from pypdf import PdfReader
except Exception:
    raise SystemExit(41)
try:
    reader = PdfReader(sys.argv[1])
    metadata = {str(k): str(v) for k, v in (reader.metadata or {}).items()}
    pages = [(page.extract_text() or "") for page in reader.pages]
    print(json.dumps({"metadata": metadata, "pages": pages}, ensure_ascii=True))
except Exception:
    raise SystemExit(42)
'@
    $temporaryScript = Join-Path ([System.IO.Path]::GetTempPath()) ('public-pdf-inspection-' + [guid]::NewGuid().ToString('N') + '.py')
    [System.IO.File]::WriteAllText($temporaryScript, $pythonCode, [System.Text.UTF8Encoding]::new($false))
    $savedErrorActionPreference = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Continue'
        $jsonText = & $python.Source -3 $temporaryScript $FullPath 2>$null
        $pythonExit = $LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $savedErrorActionPreference
        Remove-Item -LiteralPath $temporaryScript -Force -ErrorAction SilentlyContinue
    }
    if ($pythonExit -eq 41) {
        Write-Output '[PDF_DEPENDENCY] <repository> dependency install-python-and-pypdf'
        Write-Output 'Sensitive content scan: files=0 blockers=1'
        exit 1
    }
    if ($pythonExit -ne 0 -or [string]::IsNullOrWhiteSpace(($jsonText -join ''))) {
        Add-Finding $Findings 'PDF_INSPECTION' $RelativePath 'file'
        return
    }

    try {
        $inspection = ($jsonText -join "`n") | ConvertFrom-Json
        foreach ($property in $inspection.metadata.PSObject.Properties) {
            $locatorName = if ($property.Name -match '^/[A-Za-z0-9_-]+$') { $property.Name.TrimStart('/') } else { 'field' }
            Find-SensitiveText $Findings $RelativePath ([string] $property.Value) ("metadata:" + $locatorName)
        }
        for ($pageIndex = 0; $pageIndex -lt $inspection.pages.Count; $pageIndex++) {
            Find-SensitiveText $Findings $RelativePath ([string] $inspection.pages[$pageIndex]) ("page:" + ($pageIndex + 1))
        }
    }
    catch {
        Add-Finding $Findings 'PDF_INSPECTION' $RelativePath 'file'
    }
}

try {
    $resolvedRoot = [System.IO.Path]::GetFullPath($RepositoryRoot)
    if (-not (Test-Path -LiteralPath $resolvedRoot -PathType Container)) {
        Stop-Scan 'REPOSITORY' 'root-unavailable'
    }

    if ($null -ne $Paths -and $Paths.Count -gt 0 -and -not [string]::IsNullOrEmpty($PathsFile)) {
        Stop-Scan 'SCANNER_INPUT' 'ambiguous-path-set'
    }

    $relativePaths = if (-not [string]::IsNullOrEmpty($PathsFile)) {
        $resolvedPathsFile = [System.IO.Path]::GetFullPath($PathsFile)
        if (-not (Test-Path -LiteralPath $resolvedPathsFile -PathType Leaf)) {
            Stop-Scan 'SCANNER_INPUT' 'path-set-unavailable'
        }
        try {
            @([System.IO.File]::ReadAllLines($resolvedPathsFile, [System.Text.UTF8Encoding]::new($false, $true)) | ForEach-Object {
                ConvertTo-SafeRelativePath ([string] $_)
            })
        }
        catch {
            Stop-Scan 'SCANNER_INPUT' 'path-set-invalid'
        }
    }
    elseif ($null -ne $Paths -and $Paths.Count -gt 0) {
        @($Paths | ForEach-Object { ConvertTo-SafeRelativePath ([string] $_) })
    }
    else {
        $tracked = & git -C $resolvedRoot ls-files -z 2>$null
        if ($LASTEXITCODE -ne 0) { Stop-Scan 'REPOSITORY' 'tracked-set-unavailable' }
        @((($tracked -join '') -split "`0") | Where-Object { -not [string]::IsNullOrEmpty($_) } | ForEach-Object {
            ConvertTo-SafeRelativePath $_
        })
    }

    $relativePaths = @($relativePaths | Sort-Object -Unique -CaseSensitive)
    $findings = New-FindingList
    $textExtensions = @('.bib', '.csv', '.json', '.md', '.ps1', '.py', '.svg', '.tex', '.tsv', '.txt')
    $strictUtf8 = [System.Text.UTF8Encoding]::new($false, $true)
    foreach ($relativePath in $relativePaths) {
        $fullPath = Join-Path $resolvedRoot $relativePath
        if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) {
            Stop-Scan 'TRACKED_PATH' 'file-unavailable'
        }

        Find-SensitivePath $findings $relativePath

        $extension = [System.IO.Path]::GetExtension($relativePath).ToLowerInvariant()
        if ($textExtensions -contains $extension -or $extension -eq '') {
            try {
                $text = $strictUtf8.GetString([System.IO.File]::ReadAllBytes($fullPath))
                Find-SensitiveText $findings $relativePath $text ''
            }
            catch {
                Add-Finding $findings 'TEXT_DECODE' $relativePath 'file'
            }
        }
        elseif ($extension -eq '.pdf') {
            Inspect-Pdf $findings $relativePath $fullPath
        }
    }

    foreach ($finding in $findings) {
        Write-Output "[$($finding.Category)] $($finding.Path) $($finding.Locator) $($finding.Preview)"
    }
    Write-Output "Sensitive content scan: files=$($relativePaths.Count) blockers=$($findings.Count)"
    if ($findings.Count -gt 0) { exit 1 }
    exit 0
}
catch {
    $exceptionType = $_.Exception.GetType().Name
    Stop-Scan 'SCANNER_ERROR' ("unexplained-blocker-" + $exceptionType)
}
