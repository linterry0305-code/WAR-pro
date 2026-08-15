[CmdletBinding()]
param(
    [string]$RepositoryRoot = 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
)

# ET-109-R1 production-path regression harness.
#
# Fidelity model. This harness contains no replica of the ET-105 baseline gate. It loads the
# shipped helper sources read-only, dot-sources the definition-only prefix of each helper
# (everything above the '# --- ET-109 DEFINITIONS END ---' marker) and executes the shipped
# baseline gate statement sequence verbatim, extracted from between the
# '# >>> ET-109 BASELINE GATE SEQUENCE BEGIN' and '# <<< ET-109 BASELINE GATE SEQUENCE END'
# markers. Every regression therefore exercises the shipped Git command-vector construction,
# allowlist construction, allowlist lookup, executable validation, argument-count validation,
# per-argument comparison, process invocation, exit-code handling and per-commit audit.
# The only divergence from a production run is the value of three script-scope constants
# (governance anchor, allowed successor paths, successor bound), which a synthetic repository
# cannot inherit from the formal repository. That divergence is data, not code.
#
# Scope. Disposable synthetic Git repositories under the user TEMP directory only. It performs
# no outbound network request, no Python Install Manager action, no ET-105 observation, no
# Candidate A or Tcl/Tk action, no system-configuration change, and it creates no context-b-*
# evidence. It reads the two formal-repository helper source files read-only and writes
# nothing inside the formal repository.

$ErrorActionPreference = 'Stop'

$certificatePath = 'evidence/et-105/execution-authority-certificate-et-109-r1.json'
$mainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
$diagnosticHelperPath = 'evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1'
$allowedSuccessorPath = 'tasks/IR-168-organization-independent-review-of-et-109-r1-per-commit-audit-allowlist-construction-and-regression-fidelity-correction.md'

$definitionsMarker = '# --- ET-109 DEFINITIONS END ---'
$gateBeginMarker = '# >>> ET-109 BASELINE GATE SEQUENCE BEGIN'
$gateEndMarker = '# <<< ET-109 BASELINE GATE SEQUENCE END'

$sessionRoot = Join-Path $env:TEMP ('et-109-r1-regression-' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $sessionRoot -Force | Out-Null
$sessionRoot = (Get-Item -LiteralPath $sessionRoot).FullName

function Get-GitBlobIdentity {
    param([string]$FullPath)
    $bytes = [IO.File]::ReadAllBytes($FullPath)
    $header = [Text.Encoding]::ASCII.GetBytes('blob ' + $bytes.Length + "`0")
    $buffer = New-Object byte[] ($header.Length + $bytes.Length)
    [Array]::Copy($header, 0, $buffer, 0, $header.Length)
    [Array]::Copy($bytes, 0, $buffer, $header.Length, $bytes.Length)
    $sha1 = [Security.Cryptography.SHA1]::Create()
    try { return [BitConverter]::ToString($sha1.ComputeHash($buffer)).Replace('-', '').ToLowerInvariant() } finally { $sha1.Dispose() }
}

$results = New-Object System.Collections.Generic.List[object]
$script:caseIndex = 0

function Get-GitExecutablePath {
    $candidates = @(Get-Command -Name 'git.exe' -CommandType Application -ErrorAction Stop)
    if ($candidates.Count -eq 0) { throw 'REGRESSION_SETUP_FAILED: git executable is unavailable.' }
    return $candidates[0].Path
}

function Invoke-HarnessGit {
    param([string]$GitExecutablePath, [string]$WorkingDirectory, [string[]]$Arguments)
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo.FileName = $GitExecutablePath
    $process.StartInfo.Arguments = [string]::Join(' ', $Arguments)
    $process.StartInfo.WorkingDirectory = $WorkingDirectory
    $process.StartInfo.UseShellExecute = $false
    $process.StartInfo.RedirectStandardOutput = $true
    $process.StartInfo.RedirectStandardError = $true
    $process.StartInfo.StandardOutputEncoding = [Text.Encoding]::UTF8
    $process.StartInfo.StandardErrorEncoding = [Text.Encoding]::UTF8
    $process.StartInfo.CreateNoWindow = $true
    [void]$process.Start()
    $stdoutTask = $process.StandardOutput.ReadToEndAsync()
    $stderrTask = $process.StandardError.ReadToEndAsync()
    $process.WaitForExit()
    return [pscustomobject]@{ exitCode = $process.ExitCode; stdout = $stdoutTask.GetAwaiter().GetResult(); stderr = $stderrTask.GetAwaiter().GetResult() }
}

function Invoke-HarnessGitChecked {
    param([string]$GitExecutablePath, [string]$WorkingDirectory, [string[]]$Arguments)
    $result = Invoke-HarnessGit -GitExecutablePath $GitExecutablePath -WorkingDirectory $WorkingDirectory -Arguments $Arguments
    if ($result.exitCode -ne 0) { throw ('GIT_COMMAND_FAILED: ' + [string]::Join(' ', $Arguments) + ' :: ' + $result.stderr.Trim()) }
    return $result.stdout
}

function Get-ShippedHelperSource {
    param([string]$HelperFullPath, [string]$HelperRelativePath)
    if (-not (Test-Path -LiteralPath $HelperFullPath -PathType Leaf)) { throw ('REGRESSION_SETUP_FAILED: shipped helper is unavailable: ' + $HelperFullPath) }
    $bytes = [IO.File]::ReadAllBytes($HelperFullPath)
    if ($bytes.Length -lt 3 -or $bytes[0] -ne 0xEF -or $bytes[1] -ne 0xBB -or $bytes[2] -ne 0xBF) { throw ('REGRESSION_SETUP_FAILED: shipped helper is not UTF-8 BOM encoded: ' + $HelperFullPath) }
    $text = [IO.File]::ReadAllText($HelperFullPath)
    $definitionsIndex = $text.IndexOf($definitionsMarker)
    if ($definitionsIndex -lt 0) { throw ('REGRESSION_SETUP_FAILED: definitions marker not found in ' + $HelperRelativePath) }
    $gateBeginIndex = $text.IndexOf($gateBeginMarker)
    $gateEndIndex = $text.IndexOf($gateEndMarker)
    if ($gateBeginIndex -lt 0 -or $gateEndIndex -lt 0 -or $gateEndIndex -le $gateBeginIndex) { throw ('REGRESSION_SETUP_FAILED: gate sequence markers not found in ' + $HelperRelativePath) }
    $definitionsText = $text.Substring(0, $definitionsIndex)
    $gateText = $text.Substring($gateBeginIndex + $gateBeginMarker.Length, $gateEndIndex - $gateBeginIndex - $gateBeginMarker.Length)
    $definitionsPath = Join-Path $sessionRoot ((Split-Path $HelperRelativePath -Leaf) + '.definitions.ps1')
    [IO.File]::WriteAllText($definitionsPath, $definitionsText, (New-Object Text.UTF8Encoding($true)))
    $definitionsErrors = $null
    [void][Management.Automation.Language.Parser]::ParseFile($definitionsPath, [ref]$null, [ref]$definitionsErrors)
    if ($definitionsErrors.Count -ne 0) { throw ('REGRESSION_SETUP_FAILED: dot-sourced definition prefix does not parse for ' + $HelperRelativePath) }
    $blob = Get-GitBlobIdentity -FullPath $HelperFullPath
    return [pscustomobject]@{
        relativePath = $HelperRelativePath
        fullPath = $HelperFullPath
        byteLength = $bytes.Length
        sha256 = (Get-FileHash -LiteralPath $HelperFullPath -Algorithm SHA256).Hash
        gitBlob = $blob
        definitionsPath = $definitionsPath
        definitionsSha256 = (Get-FileHash -LiteralPath $definitionsPath -Algorithm SHA256).Hash
        gateText = $gateText
        gateSha256 = [BitConverter]::ToString(([Security.Cryptography.SHA256]::Create()).ComputeHash([Text.Encoding]::UTF8.GetBytes($gateText))).Replace('-', '')
    }
}

function Set-SyntheticFile {
    param([string]$Root, [string]$RelativePath, [string]$Content)
    $full = Join-Path $Root ($RelativePath -replace '/', '\')
    $directory = Split-Path -Parent $full
    if (-not (Test-Path -LiteralPath $directory -PathType Container)) { New-Item -ItemType Directory -Path $directory -Force | Out-Null }
    [IO.File]::WriteAllText($full, $Content, (New-Object Text.UTF8Encoding($false)))
}

function Add-SyntheticCommit {
    param([string]$GitExecutablePath, [string]$Root, [string]$Message, [switch]$AllowEmpty)
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('add', '-A'))
    $arguments = @('commit', '-q', '-m', $Message)
    if ($AllowEmpty) { $arguments = @('commit', '-q', '--allow-empty', '-m', $Message) }
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments $arguments)
    return (Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('rev-parse', 'HEAD')).Trim()
}

function New-CertificateContent {
    param([string]$GovernanceAnchor, [string]$MainBlob, [string]$DiagnosticBlob, [string[]]$SuccessorPaths, [int]$MaxSuccessors = 1)
    $pathLines = ($SuccessorPaths | ForEach-Object { '    "' + $_ + '"' }) -join ",`n"
    return @"
{
  "schema": "ET-109-execution-authority/v1",
  "governanceAnchorCommit": "$GovernanceAnchor",
  "governanceAnchorRecord": "tasks/synthetic-governance-anchor.md",
  "certificatePath": "$certificatePath",
  "mainHelperPath": "$mainHelperPath",
  "diagnosticHelperPath": "$diagnosticHelperPath",
  "mainHelperBlob": "$MainBlob",
  "diagnosticHelperBlob": "$DiagnosticBlob",
  "allowedSuccessorPaths": [
$pathLines
  ],
  "maxSuccessorCommits": $MaxSuccessors,
  "allowedSuccessorStatus": "A",
  "allowedSuccessorMode": "100644",
  "mergeCommitsAllowed": false
}
"@
}

function Get-SyntheticHelperBlobs {
    param([string]$GitExecutablePath, [string]$Root)
    $main = (Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath)).Trim()
    $diagnostic = (Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath)).Trim()
    return [pscustomobject]@{ main = $main; diagnostic = $diagnostic }
}

function Set-AnchorCertificate {
    param([string]$GitExecutablePath, [string]$Root, [string]$GovernanceAnchor, [string]$MainBlob, [string]$DiagnosticBlob, [string[]]$SuccessorPaths, [int]$MaxSuccessors = 1)
    Set-SyntheticFile -Root $Root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $GovernanceAnchor -MainBlob $MainBlob -DiagnosticBlob $DiagnosticBlob -SuccessorPaths $SuccessorPaths -MaxSuccessors $MaxSuccessors)
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('add', '-A'))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('commit', '-q', '--amend', '--no-edit'))
    return (Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('rev-parse', 'HEAD')).Trim()
}

function New-SyntheticRepository {
    param([string]$GitExecutablePath, [string]$Root, [switch]$OmitCertificate)
    New-Item -ItemType Directory -Path $Root -Force | Out-Null
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('init', '-q', '-b', 'main'))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('config', 'user.email', 'regression@example.invalid'))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('config', 'user.name', 'regression'))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('config', 'commit.gpgsign', 'false'))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $GitExecutablePath -WorkingDirectory $Root -Arguments @('config', 'core.autocrlf', 'false'))

    Set-SyntheticFile -Root $Root -RelativePath 'war_pro/product.py' -Content "product-baseline`n"
    $baseline = Add-SyntheticCommit -GitExecutablePath $GitExecutablePath -Root $Root -Message 'baseline'

    Set-SyntheticFile -Root $Root -RelativePath 'tasks/synthetic-governance-anchor.md' -Content "synthetic governance anchor`n"
    $governanceAnchor = Add-SyntheticCommit -GitExecutablePath $GitExecutablePath -Root $Root -Message 'governance-anchor'

    Set-SyntheticFile -Root $Root -RelativePath $mainHelperPath -Content "main-helper-authorized`n"
    Set-SyntheticFile -Root $Root -RelativePath $diagnosticHelperPath -Content "diagnostic-helper-authorized`n"
    $blobs = Get-SyntheticHelperBlobs -GitExecutablePath $GitExecutablePath -Root $Root
    if (-not $OmitCertificate) {
        Set-SyntheticFile -Root $Root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $governanceAnchor -MainBlob $blobs.main -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath))
    }
    $executionAnchor = Add-SyntheticCommit -GitExecutablePath $GitExecutablePath -Root $Root -Message 'execution-anchor'

    return [pscustomobject]@{ root = $Root; baseline = $baseline; governanceAnchor = $governanceAnchor; executionAnchor = $executionAnchor; mainBlob = $blobs.main; diagnosticBlob = $blobs.diagnostic }
}

# Executes the shipped baseline gate sequence of one helper, verbatim, in an isolated scope.
$productionGateRunner = {
    param(
        [string]$DefinitionsPath,
        [string]$GateText,
        [string]$GitExecutablePath,
        [string]$Root,
        [string]$GovernanceAnchor,
        [string[]]$SuccessorPaths,
        [int]$MaxSuccessors
    )
    $ErrorActionPreference = 'Stop'
    . $DefinitionsPath
    $governanceAnchorCommit = $GovernanceAnchor
    $allowedGovernanceSuccessorPaths = $SuccessorPaths
    $maxGovernanceSuccessorCommits = $MaxSuccessors
    $gitExecutablePath = $GitExecutablePath
    $expectedCanonicalRoot = $Root
    $expectedCanonicalRepositoryRoot = $Root
    $baselineCommandRecords = New-GitBaselineProcessAllowlist -GitExecutablePath $gitExecutablePath
    $gitBaselineProcessAllowlist = $baselineCommandRecords
    $commitRangeAudit = $null
    try {
        . ([scriptblock]::Create($GateText))
        return [pscustomobject]@{ decision = 'PASS'; reason = ''; audit = $commitRangeAudit }
    } catch {
        return [pscustomobject]@{ decision = 'FAIL'; reason = $_.Exception.Message; audit = $commitRangeAudit }
    }
}

# Exercises the shipped allowlist construction directly and reports its structure.
$productionAllowlistProbe = {
    param(
        [string]$DefinitionsPath,
        [string]$GitExecutablePath,
        [string]$AnchorCommit,
        [string[]]$Commits,
        [string]$NameProperty,
        [string]$ExecutableProperty,
        [string]$ArgumentsProperty
    )
    $ErrorActionPreference = 'Stop'
    . $DefinitionsPath
    $rangeAllowlist = @(@(New-GitBaselineProcessAllowlist -GitExecutablePath $GitExecutablePath) + @(New-GitExecutionAnchorProcessAllowlist -GitExecutablePath $GitExecutablePath -AnchorCommit $AnchorCommit))
    $auditAllowlist = New-GitCommitAuditAllowlist -RangeAllowlist $rangeAllowlist -GitExecutablePath $GitExecutablePath -Commits $Commits
    $entries = New-Object System.Collections.Generic.List[object]
    foreach ($entry in $auditAllowlist) {
        $entries.Add([pscustomobject]@{
            isArray = ($entry -is [array])
            typeName = $entry.GetType().FullName
            name = $entry.$NameProperty
            nameIsScalarString = ($entry.$NameProperty -is [string])
            executable = $entry.$ExecutableProperty
            executableIsScalarString = ($entry.$ExecutableProperty -is [string])
            argumentsIsArray = ($entry.$ArgumentsProperty -is [array])
            argumentCount = @($entry.$ArgumentsProperty).Count
            allArgumentsScalarStrings = (@($entry.$ArgumentsProperty | Where-Object { -not ($_ -is [string]) }).Count -eq 0)
        })
    }
    return [pscustomobject]@{ rangeCount = $rangeAllowlist.Count; totalCount = $auditAllowlist.Count; entries = @($entries.ToArray()) }
}

$git = Get-GitExecutablePath
$mainHelper = Get-ShippedHelperSource -HelperFullPath (Join-Path $RepositoryRoot ($mainHelperPath -replace '/', '\')) -HelperRelativePath $mainHelperPath
$diagnosticHelper = Get-ShippedHelperSource -HelperFullPath (Join-Path $RepositoryRoot ($diagnosticHelperPath -replace '/', '\')) -HelperRelativePath $diagnosticHelperPath

$helperTargets = @(
    [pscustomobject]@{ key = 'main'; source = $mainHelper; nameProperty = 'name'; executableProperty = 'executable'; argumentsProperty = 'arguments' },
    [pscustomobject]@{ key = 'diagnostic'; source = $diagnosticHelper; nameProperty = 'Name'; executableProperty = 'Executable'; argumentsProperty = 'Arguments' }
)

function Add-Result {
    param([string]$Case, [string]$Helper, [string]$Expected, [string]$Actual, [string]$Reason, [object]$Evidence = $null)
    $results.Add([pscustomobject]@{
        case = $Case
        helper = $Helper
        expected = $Expected
        actual = $Actual
        agrees = ($Actual -ceq $Expected)
        reason = $Reason
        evidence = $Evidence
    })
}

function Invoke-GateCase {
    param(
        [string]$Case,
        [string]$Expected,
        [scriptblock]$Build,
        [scriptblock]$Assert = $null,
        [switch]$OmitCertificate
    )
    foreach ($target in $helperTargets) {
        $script:caseIndex = $script:caseIndex + 1
        $root = Join-Path $sessionRoot ('case-' + $script:caseIndex.ToString('000'))
        $context = New-SyntheticRepository -GitExecutablePath $git -Root $root -OmitCertificate:$OmitCertificate
        $overrides = & $Build $context
        $governanceAnchor = $context.governanceAnchor
        $successorPaths = @($allowedSuccessorPath)
        $maxSuccessors = 1
        if ($null -ne $overrides) {
            if ($overrides.PSObject.Properties['governanceAnchor'] -and -not [string]::IsNullOrEmpty($overrides.governanceAnchor)) { $governanceAnchor = $overrides.governanceAnchor }
            if ($overrides.PSObject.Properties['successorPaths'] -and $null -ne $overrides.successorPaths) { $successorPaths = @($overrides.successorPaths) }
            if ($overrides.PSObject.Properties['maxSuccessors'] -and $null -ne $overrides.maxSuccessors) { $maxSuccessors = [int]$overrides.maxSuccessors }
        }
        $gate = & $productionGateRunner $target.source.definitionsPath $target.source.gateText $git $root $governanceAnchor $successorPaths $maxSuccessors
        $evidence = $null
        if ($null -ne $gate.audit) {
            $evidence = [pscustomobject]@{
                successorCommitCount = $gate.audit.successorCommitCount
                auditedTransitionCount = $gate.audit.auditedTransitionCount
                auditAllowlistEntryCount = $gate.audit.auditAllowlistEntryCount
                auditedPaths = @($gate.audit.auditedTransitions | ForEach-Object { $_.path })
            }
        }
        $actual = $gate.decision
        if ($null -ne $Assert -and $actual -ceq $Expected) {
            $assertionFailure = & $Assert $gate
            if (-not [string]::IsNullOrEmpty($assertionFailure)) { $actual = 'ASSERTION_FAILED'; $gate.reason = $assertionFailure }
        }
        if ($gate.reason -eq 'BASELINE_GATE_FAILED: Git command is not allowlisted.') { $actual = 'ALLOWLIST_CONSTRUCTION_DEFECT' }
        Add-Result -Case $Case -Helper $target.key -Expected $Expected -Actual $actual -Reason $gate.reason -Evidence $evidence
        Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
    }
}

# ---------------------------------------------------------------------------
# P-series: production-path acceptance and IR-167 B-1 structural regressions
# ---------------------------------------------------------------------------

Invoke-GateCase -Case 'P02 empty successor range' -Expected 'PASS' -Build { param($c) $null } -Assert {
    param($gate)
    if ($null -eq $gate.audit) { return 'per-commit audit result was not produced' }
    if ($gate.audit.successorCommitCount -ne 0) { return 'expected an empty successor range' }
    if ($gate.audit.auditedTransitionCount -ne 0) { return 'expected zero audited transitions' }
    if ($gate.audit.auditAllowlistEntryCount -ne 22) { return ('expected a 22-entry audit allowlist, observed ' + $gate.audit.auditAllowlistEntryCount) }
    return ''
}

Invoke-GateCase -Case 'P01 legitimate single IR-168 review successor' -Expected 'PASS' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor')
    $null
} -Assert {
    param($gate)
    if ($null -eq $gate.audit) { return 'per-commit audit result was not produced' }
    if ($gate.audit.successorCommitCount -ne 1) { return 'expected exactly one successor commit' }
    return ''
}

Invoke-GateCase -Case 'P03 non-empty range executes the per-commit audit' -Expected 'PASS' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor')
    $null
} -Assert {
    param($gate)
    if ($null -eq $gate.audit) { return 'per-commit audit result was not produced' }
    if ($gate.audit.auditedTransitionCount -ne 1) { return ('per-commit audit body did not execute; auditedTransitionCount = ' + $gate.audit.auditedTransitionCount) }
    if ($gate.audit.auditAllowlistEntryCount -ne 24) { return ('expected a 24-entry audit allowlist, observed ' + $gate.audit.auditAllowlistEntryCount) }
    $transition = @($gate.audit.auditedTransitions)[0]
    if ($null -eq $transition) { return 'no audited transition record was produced' }
    if ($transition.status -cne 'A') { return 'audited transition status was not read from real diff-tree output' }
    if ($transition.sourceMode -cne '000000' -or $transition.destinationMode -cne '100644') { return 'audited transition modes were not read from real diff-tree output' }
    if ($transition.path -cne $allowedSuccessorPath) { return 'audited transition path was not read from real diff-tree output' }
    return ''
}

foreach ($target in $helperTargets) {
    $script:caseIndex = $script:caseIndex + 1
    $probeRoot = Join-Path $sessionRoot ('case-' + $script:caseIndex.ToString('000'))
    $probeContext = New-SyntheticRepository -GitExecutablePath $git -Root $probeRoot
    foreach ($commitCount in @(0, 1, 2, 3)) {
        $commits = @()
        if ($commitCount -ge 1) { $commits += $probeContext.executionAnchor }
        if ($commitCount -ge 2) { $commits += $probeContext.governanceAnchor }
        if ($commitCount -ge 3) { $commits += $probeContext.baseline }
        $expectedTotal = 22 + (2 * $commitCount)
        $probe = & $productionAllowlistProbe $target.source.definitionsPath $git $probeContext.executionAnchor ([string[]]$commits) $target.nameProperty $target.executableProperty $target.argumentsProperty

        $countActual = 'FAIL'
        if ($probe.totalCount -eq $expectedTotal -and $probe.rangeCount -eq 22) { $countActual = 'PASS' }
        Add-Result -Case ('P04 audit allowlist count is exactly 22 + 2N (N=' + $commitCount + ')') -Helper $target.key -Expected 'PASS' -Actual $countActual -Reason ('rangeCount=' + $probe.rangeCount + ' totalCount=' + $probe.totalCount + ' expectedTotal=' + $expectedTotal) -Evidence $null

        $nested = @($probe.entries | Where-Object { $_.isArray -or $_.typeName -cne 'System.Management.Automation.PSCustomObject' })
        $nestedActual = 'FAIL'
        if ($nested.Count -eq 0) { $nestedActual = 'PASS' }
        Add-Result -Case ('P05 no audit entry is a nested array (N=' + $commitCount + ')') -Helper $target.key -Expected 'PASS' -Actual $nestedActual -Reason ('nestedOrNonScalarEntries=' + $nested.Count) -Evidence $null

        $structureFailures = New-Object System.Collections.Generic.List[string]
        for ($index = 0; $index -lt $probe.entries.Count; $index++) {
            $entry = $probe.entries[$index]
            if (-not $entry.nameIsScalarString) { $structureFailures.Add('entry ' + $index + ' name is not a scalar string') }
            if (-not $entry.executableIsScalarString) { $structureFailures.Add('entry ' + $index + ' executable is not a scalar string') }
            if (-not $entry.argumentsIsArray) { $structureFailures.Add('entry ' + $index + ' arguments is not an array') }
            if (-not $entry.allArgumentsScalarStrings) { $structureFailures.Add('entry ' + $index + ' has a non-scalar argument') }
            if ($entry.executable -cne $git) { $structureFailures.Add('entry ' + $index + ' executable is not the resolved Git path') }
        }
        for ($commitIndex = 0; $commitIndex -lt $commitCount; $commitIndex++) {
            $parentsEntry = $probe.entries[22 + (2 * $commitIndex)]
            $diffTreeEntry = $probe.entries[22 + (2 * $commitIndex) + 1]
            $commit = $commits[$commitIndex]
            if ($parentsEntry.name -cne ('git rev-list --parents ' + $commit)) { $structureFailures.Add('audit entry ' + $commitIndex + ' rev-list name mismatch') }
            if ($parentsEntry.argumentCount -ne 4) { $structureFailures.Add('audit entry ' + $commitIndex + ' rev-list argument count is ' + $parentsEntry.argumentCount + ' not 4') }
            if ($diffTreeEntry.name -cne ('git diff-tree ' + $commit)) { $structureFailures.Add('audit entry ' + $commitIndex + ' diff-tree name mismatch') }
            if ($diffTreeEntry.argumentCount -ne 5) { $structureFailures.Add('audit entry ' + $commitIndex + ' diff-tree argument count is ' + $diffTreeEntry.argumentCount + ' not 5') }
        }
        $structureActual = 'FAIL'
        if ($structureFailures.Count -eq 0) { $structureActual = 'PASS' }
        Add-Result -Case ('P06 every audit entry is a well-formed scalar command record (N=' + $commitCount + ')') -Helper $target.key -Expected 'PASS' -Actual $structureActual -Reason (($structureFailures.ToArray()) -join '; ') -Evidence $null
    }
    Remove-Item -LiteralPath $probeRoot -Recurse -Force -ErrorAction SilentlyContinue
}

# ---------------------------------------------------------------------------
# S-series: security regressions, all executed through the shipped gate
# ---------------------------------------------------------------------------

Invoke-GateCase -Case 'S01 unauthorized product commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-TAMPERED`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'unauthorized-change')
    $null
}

Invoke-GateCase -Case 'S02 unauthorized committed main-helper change' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-COMMITTED-DRIFT`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'committed-helper-drift')
    $null
}

Invoke-GateCase -Case 'S03 unauthorized committed diagnostic-helper change' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $diagnosticHelperPath -Content "diagnostic-helper-COMMITTED-DRIFT`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'committed-diagnostic-drift')
    $null
}

Invoke-GateCase -Case 'S04 unauthorized commit then exact revert' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-TAMPERED`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'unauthorized-change')
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-baseline`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'restore-original-bytes')
    $anchorTree = (Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('rev-parse', ($c.executionAnchor + '^{tree}'))).Trim()
    $headTree = (Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('rev-parse', 'HEAD^{tree}')).Trim()
    if ($anchorTree -cne $headTree) { throw 'REGRESSION_SETUP_FAILED: revert case did not reproduce tree equality.' }
    $null
}

Invoke-GateCase -Case 'S05 IR review path plus an unauthorized second path in one commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/extra.py' -Content "extra`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'successor-plus-extra')
    $null
}

Invoke-GateCase -Case 'S06 IR review commit followed by an unauthorized second commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor')
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-SECOND-PATH`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'second-unauthorized-commit')
    $null
}

Invoke-GateCase -Case 'S07 rename an existing tracked file into the allowlisted path' -Expected 'FAIL' -Build {
    param($c)
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('mv', 'tasks/synthetic-governance-anchor.md', $allowedSuccessorPath))
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'renamed-into-allowlisted-path')
    $null
}

Invoke-GateCase -Case 'S08 allowlisted path added, deleted, re-added' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor')
    Remove-Item -LiteralPath (Join-Path $c.root ($allowedSuccessorPath -replace '/', '\')) -Force
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor-deleted')
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor-re-added')
    $null
}

Invoke-GateCase -Case 'S09 allowlisted path committed with mode 100755' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('add', '-A'))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('update-index', '--chmod=+x', $allowedSuccessorPath))
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('commit', '-q', '-m', 'governance-successor-executable'))
    $null
}

Invoke-GateCase -Case 'S10 merge commit inside the successor range' -Expected 'FAIL' -Build {
    param($c)
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('checkout', '-q', '-b', 'side'))
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/side.py' -Content "side`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'side-change')
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('checkout', '-q', 'main'))
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor')
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('merge', '-q', '--no-ff', '-m', 'merge-side', 'side'))
    $null
}

Invoke-GateCase -Case 'S11 wrong governance anchor' -Expected 'FAIL' -Build {
    param($c)
    [pscustomobject]@{ governanceAnchor = $c.baseline }
}

Invoke-GateCase -Case 'S12 alternate execution anchor, certificate re-committed later' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-SUBSTITUTED`n"
    $blobs = Get-SyntheticHelperBlobs -GitExecutablePath $git -Root $c.root
    Set-SyntheticFile -Root $c.root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $c.governanceAnchor -MainBlob $blobs.main -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath))
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'substituted-anchor')
    $null
}

Invoke-GateCase -Case 'S13 copied certificate at a decoy path' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'evidence/et-105/execution-authority-certificate-copy.json' -Content (New-CertificateContent -GovernanceAnchor $c.governanceAnchor -MainBlob $c.mainBlob -DiagnosticBlob $c.diagnosticBlob -SuccessorPaths @($allowedSuccessorPath))
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'decoy-authority-object')
    $null
}

Invoke-GateCase -Case 'S14 certificate deleted then re-added' -Expected 'FAIL' -Build {
    param($c)
    Remove-Item -LiteralPath (Join-Path $c.root ($certificatePath -replace '/', '\')) -Force
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'remove-certificate')
    Set-SyntheticFile -Root $c.root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $c.governanceAnchor -MainBlob $c.mainBlob -DiagnosticBlob $c.diagnosticBlob -SuccessorPaths @($allowedSuccessorPath))
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'copied-certificate')
    $null
}

Invoke-GateCase -Case 'S15 certificate widens the allowed successor path set' -Expected 'FAIL' -Build {
    param($c)
    [void](Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.governanceAnchor -MainBlob $c.mainBlob -DiagnosticBlob $c.diagnosticBlob -SuccessorPaths @($allowedSuccessorPath, 'tasks/IR-999-attacker-widened.md'))
    $null
}

Invoke-GateCase -Case 'S16 certificate raises the successor bound' -Expected 'FAIL' -Build {
    param($c)
    [void](Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.governanceAnchor -MainBlob $c.mainBlob -DiagnosticBlob $c.diagnosticBlob -SuccessorPaths @($allowedSuccessorPath) -MaxSuccessors 5)
    $null
}

Invoke-GateCase -Case 'S17 certificate names a different governance anchor' -Expected 'FAIL' -Build {
    param($c)
    [void](Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.baseline -MainBlob $c.mainBlob -DiagnosticBlob $c.diagnosticBlob -SuccessorPaths @($allowedSuccessorPath))
    $null
}

Invoke-GateCase -Case 'S18 certificate absent from history' -Expected 'FAIL' -OmitCertificate -Build { param($c) $null }

Invoke-GateCase -Case 'S19 working-tree main-helper modification' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-WORKTREE-DRIFT`n"
    $null
}

Invoke-GateCase -Case 'S20 working-tree diagnostic-helper modification' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $diagnosticHelperPath -Content "diagnostic-helper-WORKTREE-DRIFT`n"
    $null
}

Invoke-GateCase -Case 'S21 staged tracked drift' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-STAGED-DRIFT`n"
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('add', '-A'))
    $null
}

Invoke-GateCase -Case 'S22 unstaged tracked drift' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-UNSTAGED-DRIFT`n"
    $null
}

Invoke-GateCase -Case 'S23 branch is not main' -Expected 'FAIL' -Build {
    param($c)
    [void](Invoke-HarnessGitChecked -GitExecutablePath $git -WorkingDirectory $c.root -Arguments @('checkout', '-q', '-b', 'other'))
    $null
}

Invoke-GateCase -Case 'S24 empty successor commit' -Expected 'FAIL' -Build {
    param($c)
    [void](Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'empty-successor' -AllowEmpty)
    $null
}

Invoke-GateCase -Case 'S25 unstaged whitespace defect' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-baseline   `n"
    $null
}

$agreed = @($results | Where-Object { $_.agrees }).Count
$total = $results.Count
$allowlistDefects = @($results | Where-Object { $_.actual -ceq 'ALLOWLIST_CONSTRUCTION_DEFECT' }).Count

[pscustomobject]@{
    regression = 'ET-109-R1 production-path execution authority and full commit-range history audit'
    timestampUtc = [DateTime]::UtcNow.ToString('o')
    fidelityModel = 'shipped helper definitions dot-sourced and shipped baseline gate sequence executed verbatim; no gate replica'
    outboundNetworkRequestsIntentionallyIssued = $false
    pythonInstallManagerInvoked = $false
    et105ObservationCommandsExecuted = $false
    candidateAOrTclTkActionsExecuted = $false
    systemConfigurationChanged = $false
    contextBEvidenceCreated = $false
    formalRepositoryModified = $false
    formalRepositoryHelperSourcesReadReadOnly = $true
    loadedHelpers = @(
        [pscustomobject]@{ path = $mainHelper.relativePath; byteLength = $mainHelper.byteLength; sha256 = $mainHelper.sha256; gitBlob = $mainHelper.gitBlob; definitionsSha256 = $mainHelper.definitionsSha256; gateSequenceSha256 = $mainHelper.gateSha256 },
        [pscustomobject]@{ path = $diagnosticHelper.relativePath; byteLength = $diagnosticHelper.byteLength; sha256 = $diagnosticHelper.sha256; gitBlob = $diagnosticHelper.gitBlob; definitionsSha256 = $diagnosticHelper.definitionsSha256; gateSequenceSha256 = $diagnosticHelper.gateSha256 }
    )
    syntheticRepositoryRoot = $sessionRoot
    totalCases = $total
    agreeingCases = $agreed
    allCasesAgree = ($agreed -eq $total)
    allowlistConstructionDefectCases = $allowlistDefects
    cases = @($results.ToArray())
} | ConvertTo-Json -Depth 8

Remove-Item -LiteralPath $sessionRoot -Recurse -Force -ErrorAction SilentlyContinue
