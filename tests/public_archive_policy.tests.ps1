$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
$policyPath = Join-Path $repoRoot 'tools/public_archive_policy.json'
$fixtureRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("public-archive-policy-" + [guid]::NewGuid().ToString('N'))

function Assert-True([bool] $Condition, [string] $Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
}

try {
    $bytePreservationAttribute = & git -C $repoRoot check-attr text -- tools/build_public_snapshot.ps1
    Assert-True ($LASTEXITCODE -eq 0) 'Git byte-preservation attribute query succeeds'
    Assert-True $bytePreservationAttribute.EndsWith('text: unset') 'Git checkout must not rewrite authenticated snapshot bytes'
    $whitespaceAttribute = & git -C $repoRoot check-attr whitespace -- tools/build_public_snapshot.ps1
    Assert-True ($LASTEXITCODE -eq 0) 'Git whitespace-policy attribute query succeeds'
    Assert-True $whitespaceAttribute.EndsWith('whitespace: unset') 'Git diff checks must preserve intentional source whitespace'

    $null = New-Item -ItemType Directory -Path $fixtureRoot -Force
    $paths = @(
        'strategy/example.md',
        'strategy/templates/record.md',
        'strategy/tempest/record.md',
        'strategy/diagram.svg',
        'theory/proof.tex',
        'validation/check.py',
        'literature/references.bib',
        'tmp/source.pdf',
        'audit/handoff/example.zip',
        'validation/__pycache__/check.pyc',
        'paper/build/main.aux',
        'literature/paper.pdf',
        'audit/handoff_c2/return.md',
        'audit/reference_closed/record.md',
        'audit/discarded_build0/record.md',
        'audit/fresh_extraction_run1/record.md',
        'audit/staging_blind/record.md',
        'audit/source_cache/record.md',
        'audit/rendered_c5/page.md',
        'audit/temp_notes/record.md'
        'audit/build_run_1/record.md',
        'audit/candidate-render/page.md',
        'audit/extracted/record.md',
        'audit/intake/return.md',
        'validation/contact_sheets/pages.md',
        'literature/topic/sources/full.txt',
        'literature/topic/text/full.txt',
        'audit/topic/source/full.txt',
        'audit/topic/sources/full.txt',
        'audit/topic/source_material/full.txt',
        'paper/master_r10/iclr2027_conference.sty',
        'paper/master_r10/main.pdf',
        'paper/master_r10/figures/theory_summary.png',
        'paper/master_r10/figures/nested/unapproved.png'
    )
    foreach ($relativePath in $paths) {
        $fullPath = Join-Path $fixtureRoot $relativePath
        $null = New-Item -ItemType Directory -Path (Split-Path -Parent $fullPath) -Force
        Set-Content -LiteralPath $fullPath -Value 'fixture' -NoNewline
    }

    $env:PLM_INTERNAL_ROOT = $fixtureRoot
    $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json

    foreach ($requiredProperty in @('included_roots', 'included_root_files', 'text_extensions', 'always_excluded_extensions', 'path_exclusions', 'file_exclusions', 'allowed_milestone_files', 'allowed_milestone_directories', 'allowed_binary_path_patterns', 'preserve_duplicate_roots', 'third_party_path_patterns', 'sensitive_path_patterns', 'archive_extensions', 'sensitive_pattern_classes', 'controlling_hashes', 'maximum_file_bytes')) {
        Assert-True ($null -ne $policy.$requiredProperty) "policy property '$requiredProperty' is required"
    }

    $mustInclude = @(
        'strategy/example.md',
        'strategy/templates/record.md',
        'strategy/tempest/record.md',
        'strategy/diagram.svg',
        'theory/proof.tex',
        'validation/check.py',
        'literature/references.bib',
        'paper/master_r10/main.pdf',
        'paper/master_r10/figures/theory_summary.png'
    )
    $mustExclude = @(
        'tmp/source.pdf',
        'audit/handoff/example.zip',
        'validation/__pycache__/check.pyc',
        'paper/build/main.aux',
        'literature/paper.pdf',
        'audit/handoff_c2/return.md',
        'audit/reference_closed/record.md',
        'audit/discarded_build0/record.md',
        'audit/fresh_extraction_run1/record.md',
        'audit/staging_blind/record.md',
        'audit/source_cache/record.md',
        'audit/rendered_c5/page.md',
        'audit/temp_notes/record.md',
        'audit/build_run_1/record.md',
        'audit/candidate-render/page.md',
        'audit/extracted/record.md',
        'audit/intake/return.md',
        'validation/contact_sheets/pages.md',
        'literature/topic/sources/full.txt',
        'literature/topic/text/full.txt',
        'audit/topic/source/full.txt',
        'audit/topic/sources/full.txt',
        'audit/topic/source_material/full.txt',
        'paper/master_r10/iclr2027_conference.sty',
        'paper/master_r10/figures/nested/unapproved.png'
    )

    function Test-PublicPath([string] $RelativePath) {
        $normalized = $RelativePath.Replace('\', '/')
        $segments = $normalized.Split('/')
        $root = $segments[0]
        $extension = [System.IO.Path]::GetExtension($normalized).ToLowerInvariant()
        $directorySegments = if ($segments.Count -gt 1) { $segments[0..($segments.Count - 2)] } else { @() }
        $isExcludedPath = $directorySegments | Where-Object {
            $segment = ([string] $_).ToLowerInvariant()
            @($policy.path_exclusions) | Where-Object { $segment -like ([string] $_).ToLowerInvariant() }
        }
        $isThirdParty = @($policy.third_party_path_patterns) | Where-Object { $normalized -like ([string] $_) }
        $isSensitivePattern = @($policy.sensitive_path_patterns) | Where-Object { $normalized -like ([string] $_) }
        $isExcludedFile = @($policy.file_exclusions) | Where-Object { $normalized.ToLowerInvariant() -eq ([string] $_).ToLowerInvariant() -or [System.IO.Path]::GetFileName($normalized).ToLowerInvariant() -eq ([string] $_).ToLowerInvariant() }
        $isAllowedBinary = @($policy.allowed_milestone_files) | Where-Object { $normalized.ToLowerInvariant() -eq ([string] $_).ToLowerInvariant() }
        $isAllowedPattern = @($policy.allowed_binary_path_patterns) | Where-Object {
            $pattern = [string] $_
            $pathSeparator = $normalized.LastIndexOf('/')
            $patternSeparator = $pattern.LastIndexOf('/')
            if ($pathSeparator -lt 0 -or $patternSeparator -lt 0) { return $false }
            $pathDirectory = $normalized.Substring(0, $pathSeparator)
            $patternDirectory = $pattern.Substring(0, $patternSeparator)
            $pathLeaf = $normalized.Substring($pathSeparator + 1)
            $patternLeaf = $pattern.Substring($patternSeparator + 1)
            [string]::Equals($pathDirectory, $patternDirectory, [System.StringComparison]::OrdinalIgnoreCase) -and $pathLeaf -like $patternLeaf
        }
        $includedRoot = @($policy.included_roots) -contains $root
        $includedText = @($policy.text_extensions) -contains $extension
        $excludedExtension = @($policy.always_excluded_extensions) -contains $extension
        return $includedRoot -and (-not $isExcludedPath) -and (-not $isThirdParty) -and (-not $isSensitivePattern) -and (-not $isExcludedFile) -and (-not $excludedExtension) -and ($includedText -or $isAllowedBinary -or $isAllowedPattern)
    }

    foreach ($relativePath in $mustInclude) { Assert-True (Test-PublicPath $relativePath) "expected inclusion: $relativePath" }
    foreach ($relativePath in $mustExclude) { Assert-True (-not (Test-PublicPath $relativePath)) "expected exclusion: $relativePath" }
    Assert-True (Test-PublicPath 'audit/handbook/record.md') 'nonmatching directory must remain eligible'

    Write-Output 'PASS'
    exit 0
}
finally {
    Remove-Item -LiteralPath $fixtureRoot -Recurse -Force -ErrorAction SilentlyContinue
    Remove-Item Env:PLM_INTERNAL_ROOT -ErrorAction SilentlyContinue
}
