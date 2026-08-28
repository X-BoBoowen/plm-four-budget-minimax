$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
$exporterPath = Join-Path $repoRoot 'tools/build_public_snapshot.ps1'
$committedPolicyPath = Join-Path $repoRoot 'tools/public_archive_policy.json'
$fixtureRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("public-snapshot-adversarial-" + [guid]::NewGuid().ToString('N'))
$failures = [System.Collections.Generic.List[string]]::new()

function Assert-True([bool] $Condition, [string] $Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
}

function Assert-Equal($Expected, $Actual, [string] $Message) {
    if ($Expected -ne $Actual) { throw "ASSERTION FAILED: $Message" }
}

function Write-Utf8([string] $Root, [string] $RelativePath, [string] $Content) {
    $path = Join-Path $Root $RelativePath
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $path) -Force
    [System.IO.File]::WriteAllText($path, $Content, [System.Text.UTF8Encoding]::new($false))
}

function Write-Bytes([string] $Root, [string] $RelativePath, [byte[]] $Bytes) {
    $path = Join-Path $Root $RelativePath
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $path) -Force
    [System.IO.File]::WriteAllBytes($path, $Bytes)
}

function New-FixturePolicy([string] $Path, [hashtable] $Properties = @{}) {
    $source = Join-Path (Split-Path -Parent $Path) 'source'
    $freezeTime = '2026-08-27T22:07:30.1617434+08:00'
    Write-Utf8 $source 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md' "# Fixture protocol`n`nFrozen at: ``$freezeTime```n"
    if (-not (Test-Path -LiteralPath (Join-Path $source 'paper/master_r10/main.pdf'))) {
        Write-Bytes $source 'paper/master_r10/main.pdf' ([byte[]] (37, 80, 68, 70, 45, 49, 46, 55))
    }
    if (-not (Test-Path -LiteralPath (Join-Path $source 'paper/iclr2027_candidate_c8/main.pdf'))) {
        Write-Bytes $source 'paper/iclr2027_candidate_c8/main.pdf' ([byte[]] (37, 80, 68, 70, 45, 49, 46, 55, 10))
    }
    $policy = Get-Content -Raw -LiteralPath $committedPolicyPath | ConvertFrom-Json
    foreach ($entry in $Properties.GetEnumerator()) {
        $policy | Add-Member -NotePropertyName $entry.Key -NotePropertyValue $entry.Value -Force
    }
    $policy.controlling_hashes = [pscustomobject]@{
        'Master-R10' = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $source 'paper/master_r10/main.pdf')).Hash.ToUpperInvariant()
        'Candidate-C8' = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $source 'paper/iclr2027_candidate_c8/main.pdf')).Hash.ToUpperInvariant()
    }
    $policy.controlling_artifacts = [pscustomobject]@{
        'Master-R10' = [pscustomobject]@{
            repository_relative_source_path = 'paper/master_r10/main.pdf'
            publication_status = 'controlling technical master'
        }
        'Candidate-C8' = [pscustomobject]@{
            repository_relative_source_path = 'paper/iclr2027_candidate_c8/main.pdf'
            publication_status = 'current anonymous conference candidate; submission-readiness audit pending'
        }
    }
    $policy.controlling_role_order = @('Master-R10', 'Candidate-C8')
    $policy.anonymous_candidate_role = 'Candidate-C8'
    $sourceFiles = @(Get-ChildItem -LiteralPath $source -File -Recurse -Force)
    [int64] $sourceBytes = 0
    foreach ($sourceFile in $sourceFiles) { $sourceBytes += [int64] $sourceFile.Length }
    $policy.snapshot_lock = [pscustomobject]@{
        schema_version = 2
        source_freeze_time = $freezeTime
        source_freeze_record = 'strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md'
        source_file_count = $sourceFiles.Count
        source_bytes = $sourceBytes
    }
    [System.IO.File]::WriteAllText($Path, ($policy | ConvertTo-Json -Depth 20), [System.Text.UTF8Encoding]::new($false))
}

function Invoke-ExporterFails([string] $Source, [string] $Destination, [string] $Policy) {
    try {
        $null = & $exporterPath -SourceRoot $Source -DestinationRoot $Destination -PolicyPath $Policy
        return $false
    }
    catch {
        return $true
    }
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

function Invoke-Case([string] $Name, [scriptblock] $Body) {
    try {
        & $Body
        Write-Output "PASS: $Name"
    }
    catch {
        $failures.Add($Name)
        Write-Output "FAIL: $Name"
    }
}

try {
    $null = New-Item -ItemType Directory -Path $fixtureRoot -Force

    Invoke-Case 'P0-1 rejects destination and source reparse paths' {
        $caseRoot = Join-Path $fixtureRoot 'reparse'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
        Write-Utf8 $source 'audit/sentinel.md' "sentinel`n"
        New-FixturePolicy $policy
        $null = New-Item -ItemType Directory -Path $destination -Force
        $junction = Join-Path $destination 'manifests'
        $sourceAudit = Join-Path $source 'audit'
        $null = New-Item -ItemType Junction -Path $junction -Target $sourceAudit
        try {
            $countBefore = @(Get-ChildItem -LiteralPath $source -File -Recurse -Force).Count
            Assert-True (Invoke-ExporterFails $source $destination $policy) 'destination junction must fail closed'
            $countAfter = @(Get-ChildItem -LiteralPath $source -File -Recurse -Force).Count
            Assert-Equal $countBefore $countAfter 'destination junction must not change the source'
        }
        finally {
            if ([System.IO.Directory]::Exists($junction)) { [System.IO.Directory]::Delete($junction) }
        }

        $sourceAlias = Join-Path $caseRoot 'source-alias'
        $null = New-Item -ItemType Junction -Path $sourceAlias -Target $source
        try {
            Assert-True (Invoke-ExporterFails $sourceAlias (Join-Path $caseRoot 'alias-destination') $policy) 'source-root junction must fail closed'
        }
        finally {
            if ([System.IO.Directory]::Exists($sourceAlias)) { [System.IO.Directory]::Delete($sourceAlias) }
        }

        $destinationTarget = Join-Path $caseRoot 'destination-target'
        $destinationAlias = Join-Path $caseRoot 'destination-alias'
        $null = New-Item -ItemType Directory -Path $destinationTarget -Force
        $null = New-Item -ItemType Junction -Path $destinationAlias -Target $destinationTarget
        try {
            Assert-True (Invoke-ExporterFails $source $destinationAlias $policy) 'destination-root junction must fail closed'
        }
        finally {
            if ([System.IO.Directory]::Exists($destinationAlias)) { [System.IO.Directory]::Delete($destinationAlias) }
        }

        $externalSourceDirectory = Join-Path $caseRoot 'external-source-directory'
        $nestedSourceLink = Join-Path $source 'review/linked-source'
        Write-Utf8 $externalSourceDirectory 'payload.md' "linked payload`n"
        $null = New-Item -ItemType Directory -Path (Split-Path -Parent $nestedSourceLink) -Force
        $null = New-Item -ItemType Junction -Path $nestedSourceLink -Target $externalSourceDirectory
        try {
            Assert-True (Invoke-ExporterFails $source (Join-Path $caseRoot 'nested-link-destination') $policy) 'nested source junction must fail closed'
        }
        finally {
            if ([System.IO.Directory]::Exists($nestedSourceLink)) { [System.IO.Directory]::Delete($nestedSourceLink) }
        }
    }

    Invoke-Case 'P1-1 authenticates a complete prior snapshot before replacing manifests' {
        $manifestNames = @('PUBLIC_FILE_MANIFEST.tsv', 'EXCLUSION_LEDGER.tsv', 'THIRD_PARTY_LEDGER.tsv', 'CONTROLLING_ARTIFACTS.tsv', 'SNAPSHOT_METADATA.json', 'SHA256SUMS.txt')
        foreach ($manifestName in $manifestNames) {
            $caseRoot = Join-Path $fixtureRoot ('partial-' + $manifestName.Replace('.', '-'))
            $source = Join-Path $caseRoot 'source'
            $destination = Join-Path $caseRoot 'destination'
            $policy = Join-Path $caseRoot 'policy.json'
            Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
            New-FixturePolicy $policy
            $manifestPath = Join-Path $destination (Join-Path 'manifests' $manifestName)
            $null = New-Item -ItemType Directory -Path (Split-Path -Parent $manifestPath) -Force
            [System.IO.File]::WriteAllText($manifestPath, "unrelated`n", [System.Text.UTF8Encoding]::new($false))
            Assert-True (Invoke-ExporterFails $source $destination $policy) "partial manifest collision must fail: $manifestName"
            Assert-True (-not (Test-Path -LiteralPath (Join-Path $destination 'strategy/allowed.md'))) 'manifest failure must happen before payload write'
        }

        $caseRoot = Join-Path $fixtureRoot 'unrelated-complete-set'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
        New-FixturePolicy $policy
        foreach ($manifestName in $manifestNames) {
            $manifestPath = Join-Path $destination (Join-Path 'manifests' $manifestName)
            $null = New-Item -ItemType Directory -Path (Split-Path -Parent $manifestPath) -Force
            [System.IO.File]::WriteAllText($manifestPath, "unrelated`n", [System.Text.UTF8Encoding]::new($false))
        }
        Assert-True (Invoke-ExporterFails $source $destination $policy) 'unrelated complete manifest set must fail authentication'
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $destination 'strategy/allowed.md'))) 'unrelated complete manifest set fails before payload write'

        $caseRoot = Join-Path $fixtureRoot 'manifest-parent-leaf'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
        New-FixturePolicy $policy
        $null = New-Item -ItemType Directory -Path $destination -Force
        [System.IO.File]::WriteAllText((Join-Path $destination 'manifests'), "public control file`n", [System.Text.UTF8Encoding]::new($false))
        Assert-True (Invoke-ExporterFails $source $destination $policy) 'manifest parent leaf must fail during preflight'
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $destination 'strategy/allowed.md'))) 'manifest parent leaf failure precedes every payload write'
        Assert-Equal "public control file`n" ([System.IO.File]::ReadAllText((Join-Path $destination 'manifests'))) 'manifest parent control file remains unchanged'

        $caseRoot = Join-Path $fixtureRoot 'tampered-rerun'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
        New-FixturePolicy $policy
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy
        Write-Utf8 $source 'strategy/new.md' "new payload`n"
        New-FixturePolicy $policy
        [System.IO.File]::AppendAllText((Join-Path $destination 'manifests/PUBLIC_FILE_MANIFEST.tsv'), "tampered`n", [System.Text.UTF8Encoding]::new($false))
        Assert-True (Invoke-ExporterFails $source $destination $policy) 'tampered prior snapshot must fail authentication'
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $destination 'strategy/new.md'))) 'failed rerun authentication must precede new payload write'
    }

    Invoke-Case 'P1-2 uses opaque locators for sensitive relative paths' {
        $caseRoot = Join-Path $fixtureRoot 'sensitive-paths'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        $privateEmail = 'private.fixture' + '@' + 'example.invalid'
        $credentialName = 'sk-' + 'proj-' + ('b' * 24)
        Write-Utf8 $source ("review/$privateEmail/note.md") "safe content`n"
        Write-Utf8 $source ("review/$credentialName/note.md") "safe content two`n"
        New-FixturePolicy $policy
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy
        $exclusions = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/EXCLUSION_LEDGER.tsv'))
        Assert-Equal 2 $exclusions.Count 'both sensitive source paths are excluded'
        Assert-Equal 'SENSITIVE_PATH_000001' $exclusions[0].source_relative_path 'first sensitive path receives an ordinal opaque locator'
        Assert-Equal 'SENSITIVE_PATH_000002' $exclusions[1].source_relative_path 'second sensitive path receives an ordinal opaque locator'
        foreach ($row in $exclusions) { Assert-Equal 'EXCLUDED_SENSITIVE' $row.exclusion_class 'sensitive path terminal class' }
        $manifestText = (Get-ChildItem -LiteralPath (Join-Path $destination 'manifests') -File | ForEach-Object { [System.IO.File]::ReadAllText($_.FullName) }) -join "`n"
        Assert-True (-not $manifestText.Contains($privateEmail)) 'private email path is absent from all manifests'
        Assert-True (-not $manifestText.Contains($credentialName)) 'credential-shaped path is absent from all manifests'
    }

    Invoke-Case 'P1-2a binds an excluded sensitive freeze record without publishing it' {
        $caseRoot = Join-Path $fixtureRoot 'sensitive-freeze-record'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policyPath = Join-Path $caseRoot 'policy.json'
        $freezeTime = '2026-08-27T22:07:30.1617434+08:00'
        $privateUnc = '\\' + 'PRIVATE-HOST\share\state.md'
        Write-Utf8 $source 'PROJECT_STATE.md' "Frozen at: ``$freezeTime```nprivate pointer: $privateUnc`n"
        New-FixturePolicy $policyPath
        $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
        $policy.snapshot_lock.source_freeze_record = 'PROJECT_STATE.md'
        $sourceFiles = @(Get-ChildItem -LiteralPath $source -File -Recurse -Force)
        [int64] $sourceBytes = 0
        foreach ($sourceFile in $sourceFiles) { $sourceBytes += [int64] $sourceFile.Length }
        $policy.snapshot_lock.source_file_count = $sourceFiles.Count
        $policy.snapshot_lock.source_bytes = $sourceBytes
        [System.IO.File]::WriteAllText($policyPath, ($policy | ConvertTo-Json -Depth 20), [System.Text.UTF8Encoding]::new($false))
        $recordPath = Join-Path $source 'PROJECT_STATE.md'
        $recordHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $recordPath).Hash
        $recordBytes = (Get-Item -LiteralPath $recordPath).Length

        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policyPath
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $destination 'PROJECT_STATE.md'))) 'sensitive freeze record payload is not published'
        $metadata = Get-Content -Raw -LiteralPath (Join-Path $destination 'manifests/SNAPSHOT_METADATA.json') | ConvertFrom-Json
        Assert-Equal 'PROJECT_STATE.md' ([string] $metadata.authoritative_source.record_locator) 'metadata keeps the real authority locator'
        Assert-Equal $recordHash ([string] $metadata.authoritative_source.record_sha256) 'metadata binds the original authority hash'
        Assert-Equal $recordBytes ([int64] $metadata.authoritative_source.record_bytes) 'metadata binds the original authority bytes'
        $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/EXCLUSION_LEDGER.tsv'))
        $authorityRows = @($excludedRows | Where-Object { $_.source_sha256 -ceq $recordHash -and [int64] $_.bytes -eq $recordBytes })
        Assert-Equal 1 $authorityRows.Count 'one exclusion row authenticates the authority record'
        Assert-Equal 'PROJECT_STATE.md' ([string] $authorityRows[0].source_relative_path) 'excluded authority row preserves its exact safe locator'
        Assert-Equal 'EXCLUDED_SENSITIVE' ([string] $authorityRows[0].exclusion_class) 'authority record remains sensitively excluded'

        foreach ($tamper in @('time', 'locator')) {
            $tamperedPolicyPath = Join-Path $caseRoot ("policy-$tamper.json")
            $tampered = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
            if ($tamper -eq 'time') { $tampered.snapshot_lock.source_freeze_time = '2026-08-27T22:07:30.1617434+00:00' }
            else { $tampered.snapshot_lock.source_freeze_record = 'missing-authority.md' }
            [System.IO.File]::WriteAllText($tamperedPolicyPath, ($tampered | ConvertTo-Json -Depth 20), [System.Text.UTF8Encoding]::new($false))
            Assert-True (Invoke-ExporterFails $source (Join-Path $caseRoot ("destination-$tamper")) $tamperedPolicyPath) "forged freeze $tamper fails closed"
        }
    }

    Invoke-Case 'P1-2b rejects an authority record whose exact locator cannot be safely ledgered' {
        $caseRoot = Join-Path $fixtureRoot 'unsafe-freeze-record-locator'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policyPath = Join-Path $caseRoot 'policy.json'
        $freezeTime = '2026-08-27T22:07:30.1617434+08:00'
        $privateEmail = 'private.freeze' + '@' + 'example.invalid'
        $recordRelativePath = "strategy/$privateEmail/PROJECT_STATE.md"
        Write-Utf8 $source $recordRelativePath "Frozen at: ``$freezeTime```n"
        New-FixturePolicy $policyPath
        $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
        $policy.snapshot_lock.source_freeze_record = $recordRelativePath
        $sourceFiles = @(Get-ChildItem -LiteralPath $source -File -Recurse -Force)
        [int64] $sourceBytes = 0
        foreach ($sourceFile in $sourceFiles) { $sourceBytes += [int64] $sourceFile.Length }
        $policy.snapshot_lock.source_file_count = $sourceFiles.Count
        $policy.snapshot_lock.source_bytes = $sourceBytes
        [System.IO.File]::WriteAllText($policyPath, ($policy | ConvertTo-Json -Depth 20), [System.Text.UTF8Encoding]::new($false))

        Assert-True (Invoke-ExporterFails $source $destination $policyPath) 'authority locator that requires an opaque placeholder fails closed'
        Assert-True (-not (Test-Path -LiteralPath $destination)) 'unsafe authority locator fails before destination creation'
    }

    Invoke-Case 'P1-3 centralizes expanded sensitive-path and credential handling' {
        $caseRoot = Join-Path $fixtureRoot 'sensitive-content'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        $projectKey = 'sk-' + 'proj-' + ('c' * 32)
        $awsSessionKey = 'AS' + 'IA' + ('D' * 16)
        $slashUnc = '//' + 'PRIVATE-HOST/share/private.txt'
        $backslashUnc = '\\' + '\' + 'PRIVATE-HOST\share\private.txt'
        $otherDrivePath = ([string] [char] 90) + ':' + '\private\result.txt'
        $rootHome = '/' + 'root/private/result.txt'
        $tildeHome = ([string] [char] 126) + '/.ssh/config'
        Write-Utf8 $source 'strategy/homes.md' "root=$rootHome`ntilde=$tildeHome`n"
        Write-Utf8 $source 'strategy/project-key.md' "token=$projectKey`n"
        Write-Utf8 $source 'strategy/aws-session.md' "token=$awsSessionKey`n"
        Write-Utf8 $source 'strategy/slash-unc.md' "path=$slashUnc`n"
        Write-Utf8 $source 'strategy/backslash-unc.md' "path=$backslashUnc`n"
        Write-Utf8 $source 'strategy/other-drive.md' "path=$otherDrivePath`n"
        $environmentAccount = if (-not [string]::IsNullOrWhiteSpace($env:USERNAME)) { $env:USERNAME } else { $env:USER }
        $environmentHost = if (-not [string]::IsNullOrWhiteSpace($env:COMPUTERNAME)) { $env:COMPUTERNAME } else { $env:HOSTNAME }
        if (-not [string]::IsNullOrWhiteSpace($environmentAccount) -and $environmentAccount.Length -ge 3) {
            Write-Utf8 $source 'strategy/environment-account.md' ("account=" + $environmentAccount + "`n")
        }
        if (-not [string]::IsNullOrWhiteSpace($environmentHost) -and $environmentHost.Length -ge 3) {
            Write-Utf8 $source 'strategy/environment-host.md' ("host=" + $environmentHost + "`n")
        }
        New-FixturePolicy $policy
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy
        $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/PUBLIC_FILE_MANIFEST.tsv'))
        $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/EXCLUSION_LEDGER.tsv'))
        $homesRow = @($publicRows | Where-Object source_relative_path -eq 'strategy/homes.md')
        Assert-Equal 1 $homesRow.Count '/root and tilde homes are sanitized'
        Assert-Equal 'PUBLIC_SANITIZED_DERIVATIVE' $homesRow[0].publication_class 'home paths create a sanitized derivative'
        $homesText = [System.IO.File]::ReadAllText((Join-Path $destination 'strategy/homes.md'))
        Assert-Equal 2 ([System.Text.RegularExpressions.Regex]::Matches($homesText, '<POSIX_HOME>').Count) 'both home forms use the stable placeholder'
        foreach ($path in @('strategy/project-key.md', 'strategy/aws-session.md', 'strategy/slash-unc.md', 'strategy/backslash-unc.md', 'strategy/other-drive.md')) {
            Assert-Equal 'EXCLUDED_SENSITIVE' @($excludedRows | Where-Object source_relative_path -eq $path)[0].exclusion_class "sensitive content is excluded: $path"
        }
        foreach ($optionalPath in @('strategy/environment-account.md', 'strategy/environment-host.md')) {
            if (Test-Path -LiteralPath (Join-Path $source $optionalPath)) {
                Assert-Equal 'EXCLUDED_SENSITIVE' @($excludedRows | Where-Object source_relative_path -eq $optionalPath)[0].exclusion_class "environment identity is excluded: $optionalPath"
            }
        }
    }

    Invoke-Case 'P1-4 and P1-7 enforce archive, binary, and policy pattern boundaries' {
        $caseRoot = Join-Path $fixtureRoot 'classification-policy'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'literature/vendor/note.txt' "third party text`n"
        Write-Utf8 $source 'literature/vendor-near/note.txt' "nearby first party text`n"
        Write-Bytes $source 'paper/milestones/chart.png' ([byte[]] (137, 80, 78, 71, 13, 10, 26, 10, 1))
        Write-Bytes $source 'paper/milestones/nested/chart.png' ([byte[]] (137, 80, 78, 71, 13, 10, 26, 10, 2))
        Write-Bytes $source 'paper/milestones/unapproved.bin' ([byte[]] (1, 2, 3, 4))
        Write-Utf8 $source 'paper/milestones/data.tar' "archive by extension`n"
        Write-Bytes $source 'strategy/disguised.md' ([byte[]] (80, 75, 3, 4, 65, 66, 67))
        Write-Bytes $source 'strategy/control.md' ([byte[]] (65, 0, 66))
        Write-Utf8 $source 'strategy/pdf-disguised.md' "%PDF-1.7`n"
        New-FixturePolicy $policy @{
            third_party_path_patterns = @('literature/vendor/*')
            allowed_binary_path_patterns = @('paper/milestones/*.png', 'paper/milestones/*.tar')
            archive_extensions = @('.zip', '.tar')
        }
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy
        $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/PUBLIC_FILE_MANIFEST.tsv'))
        $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/EXCLUSION_LEDGER.tsv'))
        $thirdRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/THIRD_PARTY_LEDGER.tsv'))
        Assert-Equal 'EXCLUDED_THIRD_PARTY' @($excludedRows | Where-Object source_relative_path -eq 'literature/vendor/note.txt')[0].exclusion_class 'whole-path third-party pattern classifies payload'
        Assert-Equal 1 @($thirdRows | Where-Object source_relative_path -eq 'literature/vendor/note.txt').Count 'patterned third-party payload enters third-party ledger'
        Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'literature/vendor-near/note.txt').Count 'nearby third-party pattern boundary remains eligible'
        Assert-Equal 1 @($publicRows | Where-Object source_relative_path -eq 'paper/milestones/chart.png').Count 'constrained whole-path binary pattern allows exact directory and basename glob'
        Assert-Equal 'EXCLUDED_UNSUPPORTED_BINARY' @($excludedRows | Where-Object source_relative_path -eq 'paper/milestones/nested/chart.png')[0].exclusion_class 'binary pattern does not cross a directory boundary'
        Assert-Equal 'EXCLUDED_UNSUPPORTED_BINARY' @($excludedRows | Where-Object source_relative_path -eq 'paper/milestones/unapproved.bin')[0].exclusion_class 'broad legacy directory does not allow arbitrary binary payloads'
        Assert-Equal 'EXCLUDED_ARCHIVE' @($excludedRows | Where-Object source_relative_path -eq 'paper/milestones/data.tar')[0].exclusion_class 'archive extension wins over binary allowlist'
        Assert-Equal 'EXCLUDED_ARCHIVE' @($excludedRows | Where-Object source_relative_path -eq 'strategy/disguised.md')[0].exclusion_class 'archive magic wins over text extension'
        Assert-Equal 'EXCLUDED_UNSUPPORTED_BINARY' @($excludedRows | Where-Object source_relative_path -eq 'strategy/control.md')[0].exclusion_class 'control-byte payload is not treated as text'
        Assert-Equal 'EXCLUDED_UNSUPPORTED_BINARY' @($excludedRows | Where-Object source_relative_path -eq 'strategy/pdf-disguised.md')[0].exclusion_class 'renamed binary signature is not treated as text'

        $unsafeRoot = Join-Path $fixtureRoot 'unsafe-binary-pattern'
        $unsafeSource = Join-Path $unsafeRoot 'source'
        $unsafeDestination = Join-Path $unsafeRoot 'destination'
        $unsafePolicy = Join-Path $unsafeRoot 'policy.json'
        Write-Bytes $unsafeSource 'paper/milestones/chart.png' ([byte[]] (137, 80, 78, 71, 13, 10, 26, 10, 3))
        New-FixturePolicy $unsafePolicy @{ allowed_binary_path_patterns = @('paper/*/*.png') }
        Assert-True (Invoke-ExporterFails $unsafeSource $unsafeDestination $unsafePolicy) 'wildcards in binary-pattern directories are rejected'
        Assert-True (-not (Test-Path -LiteralPath $unsafeDestination)) 'unsafe binary pattern fails before destination creation'
    }

    Invoke-Case 'P1-5 redacts source I/O diagnostics' {
        $caseRoot = Join-Path $fixtureRoot 'source-errors'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/locked.md' "locked`n"
        New-FixturePolicy $policy
        $lockedPath = Join-Path $source 'strategy/locked.md'
        $stream = [System.IO.File]::Open($lockedPath, [System.IO.FileMode]::Open, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
        try {
            $processInfo = [System.Diagnostics.ProcessStartInfo]::new()
            $processInfo.FileName = (Get-Command pwsh).Source
            $processInfo.Arguments = '-NoProfile -File "' + $exporterPath + '" -SourceRoot "' + $source + '" -DestinationRoot "' + $destination + '" -PolicyPath "' + $policy + '"'
            $processInfo.UseShellExecute = $false
            $processInfo.CreateNoWindow = $true
            $processInfo.RedirectStandardOutput = $true
            $processInfo.RedirectStandardError = $true
            $process = [System.Diagnostics.Process]::Start($processInfo)
            $output = $process.StandardOutput.ReadToEnd() + $process.StandardError.ReadToEnd()
            $process.WaitForExit()
            $exitCode = $process.ExitCode
            $process.Dispose()
        }
        finally {
            $stream.Dispose()
        }
        Assert-True ($exitCode -ne 0) 'locked source file must fail'
        Assert-True (-not $output.Contains($source)) 'source root is absent from emitted diagnostics'
        Assert-True (-not $output.Contains('locked.md')) 'source filename is absent from emitted diagnostics'
        Assert-True (-not [System.Text.RegularExpressions.Regex]::IsMatch($output, '(?i)[A-Z]:[\\/]')) 'direct-process diagnostics contain no Windows absolute path'
        foreach ($identity in @($env:USERNAME, $env:USER, $env:COMPUTERNAME, $env:HOSTNAME)) {
            if (-not [string]::IsNullOrWhiteSpace($identity)) {
                Assert-True (-not $output.Contains($identity)) 'direct-process diagnostics contain no environment identity value'
            }
        }
    }

    Invoke-Case 'P2-1 source-root sanitization obeys a complete-token boundary' {
        $caseRoot = Join-Path $fixtureRoot 'source-boundary'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/descendant.md' ("path=" + (Join-Path $source 'theory/result.md') + "`n")
        Write-Utf8 $source 'strategy/sibling.md' ("path=" + $source + "-sibling`n")
        New-FixturePolicy $policy
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy
        $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/PUBLIC_FILE_MANIFEST.tsv'))
        $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/EXCLUSION_LEDGER.tsv'))
        Assert-Equal 'PUBLIC_SANITIZED_DERIVATIVE' @($publicRows | Where-Object source_relative_path -eq 'strategy/descendant.md')[0].publication_class 'actual source descendant is sanitized'
        if ([System.IO.Path]::DirectorySeparatorChar -eq '\') {
            $siblingRow = @($publicRows | Where-Object source_relative_path -eq 'strategy/sibling.md')
            Assert-Equal 1 $siblingRow.Count 'Windows profile sanitization may retain the sibling path safely'
            Assert-True (-not $siblingRow[0].transformation.Contains('SOURCE_ROOT')) 'source-root replacement does not consume a sibling path'
            $siblingText = [System.IO.File]::ReadAllText((Join-Path $destination 'strategy/sibling.md'))
            Assert-True (-not $siblingText.Contains('<SOURCE_ROOT>-sibling')) 'sibling path is never rewritten as a source-root derivative'
        }
        else {
            Assert-Equal 'EXCLUDED_SENSITIVE' @($excludedRows | Where-Object source_relative_path -eq 'strategy/sibling.md')[0].exclusion_class 'remaining POSIX absolute sibling path is rejected'
        }
    }

    Invoke-Case 'P0-2 P1-6 P2-2 P2-3 pure helpers preserve safe path and hash invariants' {
        $caseRoot = Join-Path $fixtureRoot 'helper-contracts'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/helper.md' "helper`n"
        New-FixturePolicy $policy
        . $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy -DryRun | Out-Null

        Assert-Equal '/' (Remove-TrailingSeparatorsPreservingRoot '/' '/' '/') 'POSIX filesystem root is preserved'
        $windowsRoot = ([string] [char] 67) + ':' + '\'
        Assert-Equal $windowsRoot (Remove-TrailingSeparatorsPreservingRoot $windowsRoot $windowsRoot '\') 'Windows filesystem root is preserved'

        $unsafeRejected = $false
        try { $null = ConvertTo-SafeRelativePath 'strategy\..\..\outside.md' '/' }
        catch { $unsafeRejected = $true }
        Assert-True $unsafeRejected 'POSIX backslash filename cannot become a traversal path'
        $dotRejected = $false
        try { $null = ConvertTo-SafeRelativePath 'strategy/../outside.md' '/' }
        catch { $dotRejected = $true }
        Assert-True $dotRejected 'unsafe normalized segments are rejected'

        $dictionary = New-OrdinalPathDictionary
        $dictionary.Add('strategy/A.md', 1)
        $dictionary.Add('strategy/a.md', 2)
        Assert-Equal 2 $dictionary.Count 'case-distinct paths remain distinct under ordinal accounting'

        $record = Read-SourceRecord (Join-Path $source 'strategy/helper.md') 'strategy/helper.md'
        Assert-Equal $record.SourceSha256 (Get-Sha256Bytes $record.PayloadBytes) 'source provenance hash is computed from the exported byte buffer'
    }

    Invoke-Case 'P1-8 excludes full-tree source payload retention' {
        $tokens = $null
        $parseErrors = $null
        $exporterAst = [System.Management.Automation.Language.Parser]::ParseFile($exporterPath, [ref] $tokens, [ref] $parseErrors)
        Assert-Equal 0 @($parseErrors).Count 'exporter parses before memory-lifetime inspection'
        $retainedRecordVariables = @($exporterAst.FindAll({
            param($node)
            $node -is [System.Management.Automation.Language.VariableExpressionAst] -and $node.VariablePath.UserPath -eq 'sourceRecords'
        }, $true))
        Assert-Equal 0 $retainedRecordVariables.Count 'exporter has no full-tree source-record dictionary retaining PayloadBytes'

        $readCalls = @($exporterAst.FindAll({
            param($node)
            $node -is [System.Management.Automation.Language.CommandAst] -and $node.GetCommandName() -eq 'Read-SourceRecord'
        }, $true))
        Assert-Equal 1 $readCalls.Count 'each source record is created at one classification call site'
        $classificationLoop = $readCalls[0].Parent
        while ($null -ne $classificationLoop -and $classificationLoop -isnot [System.Management.Automation.Language.ForEachStatementAst]) {
            $classificationLoop = $classificationLoop.Parent
        }
        Assert-True ($null -ne $classificationLoop) 'source read occurs inside an ordinal classification loop'
        Assert-True ($classificationLoop.Extent.Text.Contains('$publicRows.Add')) 'the same loop classifies public rows'
        Assert-True ($classificationLoop.Extent.Text.Contains('$excludedRows.Add')) 'the same loop classifies excluded rows before releasing the buffer'
    }

    Invoke-Case 'P1-9 preserves executable regex contracts and notices sanitized code' {
        $caseRoot = Join-Path $fixtureRoot 'sanitized-code'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policy = Join-Path $caseRoot 'policy.json'
        $credential = 'ghp_' + ('q' * 24)
        Write-Utf8 $source 'validation/regex_literal.py' @"
import re

LOCAL_IDENTITY = re.compile(r"(?i)(?:\\Users\\|/Users/|/home/|$credential)")
"@
        Write-Utf8 $source 'validation/sanitized_import.py' @"
PUBLIC_PATH = r'''$source'''

def get_public_path():
    return PUBLIC_PATH
"@
        New-FixturePolicy $policy
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policy
        $publicRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/PUBLIC_FILE_MANIFEST.tsv'))
        $excludedRows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/EXCLUSION_LEDGER.tsv'))
        Assert-Equal 'EXCLUDED_SENSITIVE' @($excludedRows | Where-Object source_relative_path -eq 'validation/regex_literal.py')[0].exclusion_class 'regex alternatives are not consumed as concrete home paths'
        Assert-True (-not (Test-Path -LiteralPath (Join-Path $destination 'validation/regex_literal.py'))) 'sensitive regex fixture is excluded intact rather than corrupted'
        $moduleRow = @($publicRows | Where-Object source_relative_path -eq 'validation/sanitized_import.py')
        Assert-Equal 'PUBLIC_SANITIZED_DERIVATIVE' $moduleRow[0].publication_class 'concrete source path in Python remains safely sanitizable'
        $modulePath = Join-Path $destination 'validation/sanitized_import.py'
        $moduleText = [System.IO.File]::ReadAllText($modulePath)
        Assert-True ($moduleText.Contains('PUBLIC SANITIZED DERIVATIVE:')) 'sanitized executable contains the explicit derivative notice'
        $pythonCommand = Get-UsablePythonCommand
        $pythonProbePath = Join-Path $caseRoot 'sanitized_import_probe.py'
        [System.IO.File]::WriteAllText($pythonProbePath, "import importlib.util`nimport sys`n`np = sys.argv[1]`ns = importlib.util.spec_from_file_location('sanitized_import_adversarial', p)`nm = importlib.util.module_from_spec(s)`ns.loader.exec_module(m)`nassert m.get_public_path() == '<SOURCE_ROOT>'`n", [System.Text.UTF8Encoding]::new($false))
        & $pythonCommand -B $pythonProbePath $modulePath *> $null
        Assert-Equal 0 $LASTEXITCODE 'sanitized executable imports and runs its published contract'
        Assert-True (-not (Test-Path -LiteralPath (Join-Path (Split-Path -Parent $modulePath) '__pycache__'))) 'adversarial import check writes no bytecode cache'
    }

    Invoke-Case 'P1-10 derives controlling rows from an R11/C9 policy and rejects mismatched role sets' {
        $caseRoot = Join-Path $fixtureRoot 'policy-controlled-roles'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policyPath = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
        Write-Bytes $source 'paper/master_r11/main.pdf' ([byte[]] (37, 80, 68, 70, 45, 49, 46, 55))
        Write-Bytes $source 'paper/iclr2027_candidate_c9/main.pdf' ([byte[]] (37, 80, 68, 70, 45, 49, 46, 55, 10))
        New-FixturePolicy $policyPath
        $policy = Get-Content -Raw -LiteralPath $policyPath | ConvertFrom-Json
        $masterPath = 'paper/master_r11/main.pdf'
        $candidatePath = 'paper/iclr2027_candidate_c9/main.pdf'
        $policy.controlling_hashes = [pscustomobject]@{
            'Master-R11' = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $source $masterPath)).Hash.ToUpperInvariant()
            'Candidate-C9' = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $source $candidatePath)).Hash.ToUpperInvariant()
        }
        $policy.controlling_artifacts = [pscustomobject]@{
            'Master-R11' = [pscustomobject]@{ repository_relative_source_path = $masterPath; publication_status = 'controlling technical master' }
            'Candidate-C9' = [pscustomobject]@{ repository_relative_source_path = $candidatePath; publication_status = 'anonymous candidate' }
        }
        $policy | Add-Member -NotePropertyName controlling_role_order -NotePropertyValue @('Master-R11', 'Candidate-C9') -Force
        $policy | Add-Member -NotePropertyName anonymous_candidate_role -NotePropertyValue 'Candidate-C9' -Force
        $policy.allowed_milestone_files = @($policy.allowed_milestone_files) + @($masterPath, $candidatePath)
        [System.IO.File]::WriteAllText($policyPath, ($policy | ConvertTo-Json -Depth 20), [System.Text.UTF8Encoding]::new($false))
        $null = & $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policyPath
        $rows = @(Import-Csv -Delimiter "`t" -LiteralPath (Join-Path $destination 'manifests/CONTROLLING_ARTIFACTS.tsv'))
        Assert-Equal 2 $rows.Count 'R11/C9 policy produces exactly two controlling rows'
        Assert-Equal 'Master-R11' $rows[0].role 'policy order controls the first ledger row'
        Assert-Equal 'Candidate-C9' $rows[1].role 'policy order controls the second ledger row'

        $policy.controlling_role_order = @('Master-R11', 'Candidate-C9', 'Extra-Role')
        [System.IO.File]::WriteAllText($policyPath, ($policy | ConvertTo-Json -Depth 20), [System.Text.UTF8Encoding]::new($false))
        Assert-True (Invoke-ExporterFails $source (Join-Path $caseRoot 'invalid-destination') $policyPath) 'extra controlling role is rejected fail-closed'
    }

    Invoke-Case 'P1-11 uses ordinal fallback role ordering across English and Turkish cultures' {
        $caseRoot = Join-Path $fixtureRoot 'ordinal-role-order'
        $source = Join-Path $caseRoot 'source'
        $destination = Join-Path $caseRoot 'destination'
        $policyPath = Join-Path $caseRoot 'policy.json'
        Write-Utf8 $source 'strategy/allowed.md' "allowed`n"
        New-FixturePolicy $policyPath
        . $exporterPath -SourceRoot $source -DestinationRoot $destination -PolicyPath $policyPath -DryRun | Out-Null
        $roles = @('Master-I', 'Master-İ', 'Master-ı', 'Master-Z', 'Candidate-C9')
        $artifacts = [ordered]@{}
        $hashes = [ordered]@{}
        foreach ($role in $roles) {
            $artifacts[$role] = [pscustomobject]@{ repository_relative_source_path = 'paper/' + $role + '/main.pdf'; publication_status = 'fixture' }
            $hashes[$role] = 'A' * 64
        }
        $fallbackPolicy = [pscustomobject]@{
            controlling_artifacts = [pscustomobject] $artifacts
            controlling_hashes = [pscustomobject] $hashes
        }
        $expected = [string[]] $roles.Clone()
        [System.Array]::Sort($expected, [System.StringComparer]::Ordinal)
        $savedCulture = [System.Globalization.CultureInfo]::CurrentCulture
        try {
            foreach ($cultureName in @('en-US', 'tr-TR')) {
                [System.Globalization.CultureInfo]::CurrentCulture = [System.Globalization.CultureInfo]::GetCultureInfo($cultureName)
                $actual = @((Get-ControllingRoleConfiguration $fallbackPolicy).Roles)
                Assert-Equal ($expected -join '|') ($actual -join '|') ("fallback role order is ordinal in $cultureName; actual=" + ($actual -join '|'))
            }
        }
        finally { [System.Globalization.CultureInfo]::CurrentCulture = $savedCulture }
    }

    if ($failures.Count -gt 0) {
        throw ('ADVERSARIAL FAILURES: ' + ($failures -join ', '))
    }

    Write-Output 'PASS'
    exit 0
}
finally {
    Remove-Item -LiteralPath $fixtureRoot -Recurse -Force -ErrorAction SilentlyContinue
}
