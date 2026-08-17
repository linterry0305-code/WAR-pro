[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$expectedRoot = 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
$governanceAnchorCommit = '684c47614731dd5d3e6c210de10af7370b3abe76'
$executionAuthorityCertificatePath = 'evidence/et-105/execution-authority-certificate-et-113.json'
$mainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
$diagnosticHelperPath = 'evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1'
$successorPolicyTemplates = @(
    [pscustomobject]@{ ordinal = 1; paths = @('tasks/IR-172-organization-independent-review-of-et-113-canonical-verdict-gate-remediation.md'); status = 'A'; mode = '100644'; requiredVerdict = 'Approved|Approved with Observation' },
    [pscustomobject]@{ ordinal = 2; paths = @('tasks/ET-105-attempt-6-evidence-reconciliation.md', 'evidence/et-105/context-b-20260815-125528-959/context.json', 'evidence/et-105/context-b-20260815-125528-959/external-command-scope.json', 'evidence/et-105/context-b-20260815-125528-959/final-classification.json', 'evidence/et-105/context-b-20260815-125528-959/local-observations.json', 'evidence/et-105/context-b-20260815-125528-959/repository-baseline.json'); status = 'A'; mode = '100644'; requiredVerdict = $null },
    [pscustomobject]@{ ordinal = 3; paths = @('tasks/IR-173-organization-independent-review-of-et-105-attempt-6-evidence-reconciliation.md'); status = 'A'; mode = '100644'; requiredVerdict = $null }
)
$expectedLogHash = '432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E'

function Assert-IdentityGate {
    $isNativeWindows = [Environment]::OSVersion.Platform -eq [PlatformID]::Win32NT
    if (-not $isNativeWindows) { throw 'IDENTITY_GATE_FAILED: native Windows is required.' }
    if ($PSVersionTable.PSEdition -ne 'Desktop') { throw 'IDENTITY_GATE_FAILED: Windows PowerShell Desktop is required.' }
    if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'IDENTITY_GATE_FAILED: Windows PowerShell 5.1 is required.' }
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($identity)
    $isAdmin = $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
    if ($isAdmin) { throw 'IDENTITY_GATE_FAILED: elevated administrator token is prohibited.' }
    return [pscustomobject]@{ Identity = $identity; IsNativeWindows = $isNativeWindows; IsAdmin = $isAdmin }
}

function ConvertTo-CanonicalWindowsDirectoryPath {
    param([string]$Path)
    if ([string]::IsNullOrWhiteSpace($Path)) { throw 'BASELINE_GATE_FAILED: repository root is empty.' }
    $separator = [string][IO.Path]::DirectorySeparatorChar
    $normalizedSeparators = $Path.Replace('\', $separator).Replace('/', $separator)
    return [IO.Path]::GetFullPath($normalizedSeparators).TrimEnd([IO.Path]::DirectorySeparatorChar)
}

function Test-CanonicalRepositoryPathRegression {
    $backslashPath = 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
    $forwardSlashPath = 'C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill'
    $differentPath = 'C:\Users\林豐穎\Desktop\選股測試\different-repository'
    $canonicalBackslash = ConvertTo-CanonicalWindowsDirectoryPath -Path $backslashPath
    $canonicalForwardSlash = ConvertTo-CanonicalWindowsDirectoryPath -Path $forwardSlashPath
    $canonicalDifferent = ConvertTo-CanonicalWindowsDirectoryPath -Path $differentPath
    if (-not [string]::Equals($canonicalBackslash, $canonicalForwardSlash, [StringComparison]::OrdinalIgnoreCase)) { throw 'BASELINE_GATE_FAILED: canonical path regression check failed.' }
    if ([string]::Equals($canonicalBackslash, $canonicalDifferent, [StringComparison]::OrdinalIgnoreCase)) { throw 'BASELINE_GATE_FAILED: canonical path regression check failed.' }
}

function Resolve-GitExecutablePath {
    $gitCommandCandidates = @(Get-Command -Name 'git.exe' -CommandType Application -ErrorAction Stop)
    if ($gitCommandCandidates.Count -eq 0) { throw 'BASELINE_GATE_FAILED: git executable is unavailable.' }
    $selectedCommand = $gitCommandCandidates[0]
    $selectedPath = $selectedCommand.Path
    if ($selectedPath -is [array] -or -not ($selectedPath -is [string]) -or [string]::IsNullOrWhiteSpace($selectedPath)) { throw 'BASELINE_GATE_FAILED: git executable path is invalid.' }
    if ($selectedPath.Contains("`r") -or $selectedPath.Contains("`n") -or $selectedPath.Contains('"')) { throw 'BASELINE_GATE_FAILED: git executable path is invalid.' }
    $canonicalPath = [IO.Path]::GetFullPath($selectedPath)
    if (-not (Test-Path -LiteralPath $canonicalPath -PathType Leaf)) { throw 'BASELINE_GATE_FAILED: git executable is unavailable.' }
    return [pscustomobject]@{
        SelectedPath = (Get-Item -LiteralPath $canonicalPath -ErrorAction Stop).FullName
        CandidatePaths = @($gitCommandCandidates | ForEach-Object { $_.Path })
        CandidateCount = $gitCommandCandidates.Count
    }
}

function Test-GitExecutableResolutionRegression {
    $actualShape = [object[]]@(
        'C:\Program Files\Git\cmd\git.exe',
        'C:\Users\林豐穎\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\git\cmd\git.exe'
    )
    if ($actualShape.GetType().FullName -ne 'System.Object[]') { throw 'BASELINE_GATE_FAILED: git resolution regression check failed.' }
    $selectedPath = $actualShape[0]
    if (-not ($selectedPath -is [string])) { throw 'BASELINE_GATE_FAILED: git resolution regression check failed.' }
    if ([string]::IsNullOrWhiteSpace([IO.Path]::GetFullPath($selectedPath))) { throw 'BASELINE_GATE_FAILED: git resolution regression check failed.' }
}

function Assert-FullCommitHexId {
    param([object]$Value, [string]$Context)
    if ($null -eq $Value -or -not ($Value -is [string]) -or ($Value -notmatch '^[0-9a-f]{40}$')) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' is not a full 40-hex Git object identity.') }
}

function Assert-ScalarProcessAllowlist {
    param([object[]]$Allowlist, [int]$ExpectedCount, [string]$Context)
    if ($null -eq $Allowlist) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' is null.') }
    if ($Allowlist.Count -ne $ExpectedCount) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' has ' + $Allowlist.Count + ' entries where ' + $ExpectedCount + ' are required.') }
    foreach ($entry in $Allowlist) {
        if ($null -eq $entry) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains a null entry.') }
        if ($entry -is [array]) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains a nested array entry.') }
        if ($entry.GetType().FullName -cne 'System.Management.Automation.PSCustomObject') { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry that is not a scalar command record.') }
        if (-not ($entry.name -is [string]) -or [string]::IsNullOrWhiteSpace($entry.name)) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry whose name is not a non-empty scalar string.') }
        if (-not ($entry.executable -is [string]) -or [string]::IsNullOrWhiteSpace($entry.executable)) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry whose executable is not a non-empty scalar string.') }
        if (-not ($entry.arguments -is [array]) -or $entry.arguments.Count -lt 1) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry whose argument vector is not a non-empty array.') }
        foreach ($argument in $entry.arguments) {
            if (-not ($argument -is [string]) -or $argument.Length -lt 1) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry with a non-scalar or empty argument.') }
        }
    }
}

function New-GitBaselineProcessAllowlist {
    param([string]$GitExecutablePath)
    return @(
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse --show-toplevel'; executable = $GitExecutablePath; arguments = @('rev-parse', '--show-toplevel') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git branch --show-current'; executable = $GitExecutablePath; arguments = @('branch', '--show-current') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse HEAD'; executable = $GitExecutablePath; arguments = @('rev-parse', 'HEAD') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse HEAD^'; executable = $GitExecutablePath; arguments = @('rev-parse', 'HEAD^') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse governance anchor commit'; executable = $GitExecutablePath; arguments = @('rev-parse', ($governanceAnchorCommit + '^{commit}')) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git merge-base --is-ancestor governance-anchor HEAD'; executable = $GitExecutablePath; arguments = @('merge-base', '--is-ancestor', $governanceAnchorCommit, 'HEAD') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-list --ancestry-path governance-anchor..HEAD'; executable = $GitExecutablePath; arguments = @('rev-list', '--first-parent', '--ancestry-path', '--reverse', ($governanceAnchorCommit + '..HEAD')) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-list certificate-path introduction'; executable = $GitExecutablePath; arguments = @('rev-list', '--first-parent', '--reverse', 'HEAD', '--', $executionAuthorityCertificatePath) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git hash-object current main-helper'; executable = $GitExecutablePath; arguments = @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git hash-object current diagnostic-helper'; executable = $GitExecutablePath; arguments = @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git log -1 --format=%s'; executable = $GitExecutablePath; arguments = @('log', '-1', '--format=%s') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git status --short --branch'; executable = $GitExecutablePath; arguments = @('status', '--short', '--branch') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --cached --name-status'; executable = $GitExecutablePath; arguments = @('diff', '--cached', '--name-status') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --name-status'; executable = $GitExecutablePath; arguments = @('diff', '--name-status') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --check'; executable = $GitExecutablePath; arguments = @('diff', '--check') }
    )
}

function New-GitExecutionAnchorProcessAllowlist {
    param([string]$GitExecutablePath, [string]$AnchorCommit)
    Assert-FullCommitHexId -Value $AnchorCommit -Context 'execution anchor allowlist commit'
    return @(
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git rev-list --parents execution-anchor'; executable = $GitExecutablePath; arguments = @('rev-list', '--no-walk', '--parents', $AnchorCommit) },
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git show execution authority certificate'; executable = $GitExecutablePath; arguments = @('show', ($AnchorCommit + ':' + $executionAuthorityCertificatePath)) },
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git rev-parse execution certificate blob'; executable = $GitExecutablePath; arguments = @('rev-parse', ($AnchorCommit + ':' + $executionAuthorityCertificatePath)) },
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git rev-parse execution main-helper blob'; executable = $GitExecutablePath; arguments = @('rev-parse', ($AnchorCommit + ':' + $mainHelperPath)) },
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git rev-parse execution diagnostic-helper blob'; executable = $GitExecutablePath; arguments = @('rev-parse', ($AnchorCommit + ':' + $diagnosticHelperPath)) },
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git rev-list --first-parent execution-anchor..HEAD'; executable = $GitExecutablePath; arguments = @('rev-list', '--first-parent', '--reverse', ($AnchorCommit + '..HEAD')) },
        [pscustomobject]@{ scope = 'precondition/anchor'; name = 'git rev-list --all-reachable execution-anchor..HEAD'; executable = $GitExecutablePath; arguments = @('rev-list', ($AnchorCommit + '..HEAD')) }
    )
}

function New-GitCommitAuditProcessAllowlist {
    param([string]$GitExecutablePath, [string[]]$Commits)
    $entries = New-Object System.Collections.Generic.List[object]
    foreach ($commit in $Commits) {
        Assert-FullCommitHexId -Value $commit -Context 'successor audit allowlist commit'
        $entries.Add([pscustomobject]@{ scope = 'precondition/history-audit'; name = ('git rev-list --parents ' + $commit); executable = $GitExecutablePath; arguments = @('rev-list', '--no-walk', '--parents', $commit) })
        $entries.Add([pscustomobject]@{ scope = 'precondition/history-audit'; name = ('git diff-tree ' + $commit); executable = $GitExecutablePath; arguments = @('diff-tree', '-r', '--no-renames', '--no-commit-id', $commit) })
    }
    return ,@($entries.ToArray())
}

function New-GitCommitAuditAllowlist {
    param([object[]]$RangeAllowlist, [string]$GitExecutablePath, [string[]]$Commits)
    $commitAuditEntries = New-GitCommitAuditProcessAllowlist -GitExecutablePath $GitExecutablePath -Commits $Commits
    $combined = New-Object System.Collections.Generic.List[object]
    foreach ($rangeEntry in $RangeAllowlist) { $combined.Add($rangeEntry) }
    foreach ($auditEntry in $commitAuditEntries) { $combined.Add($auditEntry) }
    $allowlist = [object[]]$combined.ToArray()
    Assert-ScalarProcessAllowlist -Allowlist $allowlist -ExpectedCount ($RangeAllowlist.Count + (2 * $Commits.Count)) -Context 'per-commit audit allowlist'
    return ,$allowlist
}

function Invoke-AllowlistedGitBaselineProcess {
    param([object[]]$Allowlist, [string]$Name, [string]$FilePath, [string[]]$Arguments, [string]$WorkingDirectory)
    $matches = @($Allowlist | Where-Object { $_.name -ceq $Name })
    if ($matches.Count -ne 1) { throw 'BASELINE_GATE_FAILED: Git command is not allowlisted.' }
    $entry = $matches[0]
    if ($entry.executable -cne $FilePath -or $entry.arguments.Count -ne $Arguments.Count) { throw 'BASELINE_GATE_FAILED: Git command is not allowlisted.' }
    for ($index = 0; $index -lt $entry.arguments.Count; $index++) {
        if ($entry.arguments[$index] -cne $Arguments[$index]) { throw 'BASELINE_GATE_FAILED: Git command is not allowlisted.' }
    }
    if ([string]::IsNullOrWhiteSpace($WorkingDirectory) -or -not (Test-Path -LiteralPath $WorkingDirectory -PathType Container)) { throw 'BASELINE_GATE_FAILED: Git working directory is invalid.' }
    $canonicalWorkingDirectory = ConvertTo-CanonicalWindowsDirectoryPath -Path $WorkingDirectory
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo.FileName = $entry.executable
    $process.StartInfo.Arguments = [string]::Join(' ', $entry.arguments)
    $process.StartInfo.WorkingDirectory = $canonicalWorkingDirectory
    $process.StartInfo.UseShellExecute = $false
    $process.StartInfo.RedirectStandardOutput = $true
    $process.StartInfo.RedirectStandardError = $true
    $process.StartInfo.StandardOutputEncoding = [Text.Encoding]::UTF8
    $process.StartInfo.StandardErrorEncoding = [Text.Encoding]::UTF8
    $process.StartInfo.CreateNoWindow = $true
    try {
        if (-not $process.Start()) { return [pscustomobject]@{ name = $entry.name; filePath = $entry.executable; arguments = $entry.arguments; workingDirectory = $canonicalWorkingDirectory; exitCode = 1; stdout = ''; stderr = 'Git baseline process did not start.'; exceptionType = $null; exceptionMessage = $null } }
        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
        $stderrTask = $process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        return [pscustomobject]@{ name = $entry.name; filePath = $entry.executable; arguments = $entry.arguments; workingDirectory = $canonicalWorkingDirectory; exitCode = $process.ExitCode; stdout = $stdoutTask.GetAwaiter().GetResult(); stderr = $stderrTask.GetAwaiter().GetResult(); exceptionType = $null; exceptionMessage = $null }
    } catch {
        return [pscustomobject]@{ name = $entry.name; filePath = $entry.executable; arguments = $entry.arguments; workingDirectory = $canonicalWorkingDirectory; exitCode = 1; stdout = ''; stderr = ''; exceptionType = $_.Exception.GetType().FullName; exceptionMessage = $_.Exception.Message }
    }
}

function Get-AllowlistedGitBaselineStdout {
    param([object[]]$Allowlist, [string]$Name, [string]$GitExecutablePath, [string[]]$Arguments, [string]$WorkingDirectory)
    $result = Invoke-AllowlistedGitBaselineProcess -Allowlist $Allowlist -Name $Name -FilePath $GitExecutablePath -Arguments $Arguments -WorkingDirectory $WorkingDirectory
    if ($result.exitCode -ne 0) { throw ('BASELINE_GATE_FAILED: Git baseline command failed: ' + ($result | ConvertTo-Json -Compress -Depth 4)) }
    return $result.stdout
}

function Split-GitStdoutLines {
    param([string]$Value)
    return ,@($Value -split "`r?`n" | ForEach-Object { $_.Trim() } | Where-Object { $_.Length -gt 0 })
}

function Get-GitCommitParents {
    param([object[]]$Allowlist, [string]$Name, [string]$GitExecutablePath, [string]$Commit, [string]$WorkingDirectory)
    $parentLine = (Get-AllowlistedGitBaselineStdout -Allowlist $Allowlist -Name $Name -GitExecutablePath $GitExecutablePath -Arguments @('rev-list', '--no-walk', '--parents', $Commit) -WorkingDirectory $WorkingDirectory).Trim()
    $tokens = @($parentLine -split '\s+' | Where-Object { $_.Length -gt 0 })
    if ($tokens.Count -lt 1 -or $tokens[0] -cne $Commit) { throw 'BASELINE_GATE_FAILED: commit parent record is inconsistent.' }
    if ($tokens.Count -eq 1) { return ,@() }
    return ,@($tokens[1..($tokens.Count - 1)] | Where-Object { $_.Length -gt 0 })
}

function Get-CanonicalSuccessorPolicyVerdict {
    param([string]$ReviewContent)
    $pattern = '\A<!-- successor-policy-canonical-verdict/v1\r?\ndocument-type: organization-independent-review\r?\nverdict: (?<verdict>Approved|Approved with Observation|Rejected|STOP)\r?\n-->(?:\r?\n|\z)'
    $headerMarkers = [regex]::Matches($ReviewContent, '(?m)^<!-- successor-policy-canonical-verdict/v1\r?$')
    if ($headerMarkers.Count -ne 1) { throw 'BASELINE_GATE_FAILED: canonical predecessor review verdict header is duplicated or non-canonical.' }
    $match = [regex]::Match($ReviewContent, $pattern)
    if (-not $match.Success) { throw 'BASELINE_GATE_FAILED: canonical predecessor review verdict header is absent, malformed, duplicated, or non-canonical.' }
    return $match.Groups['verdict'].Value
}

function Assert-CompleteCommitRangeAudit {
    param(
        [object[]]$RangeAllowlist,
        [string]$GitExecutablePath,
        [string]$WorkingDirectory,
        [string]$AnchorCommit,
        [string]$HeadCommit,
        [object[]]$SuccessorTemplates
    )
    Assert-FullCommitHexId -Value $AnchorCommit -Context 'audited execution anchor'
    Assert-FullCommitHexId -Value $HeadCommit -Context 'audited HEAD'
    $firstParentRange = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $RangeAllowlist -Name 'git rev-list --first-parent execution-anchor..HEAD' -GitExecutablePath $GitExecutablePath -Arguments @('rev-list', '--first-parent', '--reverse', ($AnchorCommit + '..HEAD')) -WorkingDirectory $WorkingDirectory)
    $allReachableRange = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $RangeAllowlist -Name 'git rev-list --all-reachable execution-anchor..HEAD' -GitExecutablePath $GitExecutablePath -Arguments @('rev-list', ($AnchorCommit + '..HEAD')) -WorkingDirectory $WorkingDirectory)
    if ($firstParentRange.Count -ne $allReachableRange.Count) { throw 'BASELINE_GATE_FAILED: successor range contains history outside the first-parent chain.' }
    $sortedFirstParent = @($firstParentRange | Sort-Object)
    $sortedAllReachable = @($allReachableRange | Sort-Object)
    for ($index = 0; $index -lt $sortedFirstParent.Count; $index++) {
        if ($sortedFirstParent[$index] -cne $sortedAllReachable[$index]) { throw 'BASELINE_GATE_FAILED: successor range contains history outside the first-parent chain.' }
    }
    if ($firstParentRange.Count -gt 0 -and $firstParentRange[$firstParentRange.Count - 1] -cne $HeadCommit) { throw 'BASELINE_GATE_FAILED: successor range does not terminate at HEAD.' }
    if ($firstParentRange.Count -eq 0 -and $AnchorCommit -cne $HeadCommit) { throw 'BASELINE_GATE_FAILED: empty successor range does not terminate at HEAD.' }
    $auditAllowlist = New-GitCommitAuditAllowlist -RangeAllowlist $RangeAllowlist -GitExecutablePath $GitExecutablePath -Commits $firstParentRange
    $auditedTransitions = New-Object System.Collections.Generic.List[object]
    $expectedParent = $AnchorCommit
    for ($ordinalIndex = 0; $ordinalIndex -lt $firstParentRange.Count; $ordinalIndex++) {
        $commit = $firstParentRange[$ordinalIndex]
        if ($ordinalIndex -ge $SuccessorTemplates.Count) { throw 'BASELINE_GATE_FAILED: successor commit count exceeds the authorized maximum.' }
        $template = $SuccessorTemplates[$ordinalIndex]
        if ($template.ordinal -ne ($ordinalIndex + 1) -or @($template.paths).Count -lt 1 -or $template.status -cne 'A' -or $template.mode -cne '100644') { throw 'BASELINE_GATE_FAILED: successor policy template is invalid.' }
        $expectedPaths = @($template.paths)
        Assert-FullCommitHexId -Value $commit -Context 'audited successor commit'
        $parents = Get-GitCommitParents -Allowlist $auditAllowlist -Name ('git rev-list --parents ' + $commit) -GitExecutablePath $GitExecutablePath -Commit $commit -WorkingDirectory $WorkingDirectory
        if ($parents.Count -ne 1) { throw 'BASELINE_GATE_FAILED: successor commit is a merge or root commit.' }
        if ($parents[0] -cne $expectedParent) { throw 'BASELINE_GATE_FAILED: successor parent chain is discontinuous.' }
        $rawTransitions = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $auditAllowlist -Name ('git diff-tree ' + $commit) -GitExecutablePath $GitExecutablePath -Arguments @('diff-tree', '-r', '--no-renames', '--no-commit-id', $commit) -WorkingDirectory $WorkingDirectory)
        if ($rawTransitions.Count -ne $expectedPaths.Count) { throw 'BASELINE_GATE_FAILED: successor commit changes an unauthorized number of tracked paths.' }
        $actualPaths = New-Object System.Collections.Generic.List[string]
        foreach ($rawTransition in $rawTransitions) {
            $transitionMatch = [regex]::Match($rawTransition, '^:(?<sourceMode>[0-7]{6}) (?<destinationMode>[0-7]{6}) (?<sourceObject>[0-9a-f]+) (?<destinationObject>[0-9a-f]+) (?<status>[A-Z])\t(?<path>.+)$')
            if (-not $transitionMatch.Success) { throw 'BASELINE_GATE_FAILED: successor tree transition is not parsable.' }
            $transitionPath = $transitionMatch.Groups['path'].Value
            if ($transitionMatch.Groups['status'].Value -cne $template.status -or $transitionMatch.Groups['sourceMode'].Value -cne '000000' -or $transitionMatch.Groups['destinationMode'].Value -cne $template.mode) { throw 'BASELINE_GATE_FAILED: successor tree transition has an unauthorized status or file mode.' }
            if (@($expectedPaths | Where-Object { $_ -ceq $transitionPath }).Count -ne 1 -or $actualPaths.Contains($transitionPath)) { throw 'BASELINE_GATE_FAILED: successor commit changes an unauthorized path.' }
            $actualPaths.Add($transitionPath)
            $auditedTransitions.Add([pscustomobject]@{ ordinal = $template.ordinal; commit = $commit; parent = $parents[0]; status = $template.status; destinationMode = $template.mode; path = $transitionPath })
        }
        foreach ($expectedPath in $expectedPaths) { if (-not $actualPaths.Contains($expectedPath)) { throw 'BASELINE_GATE_FAILED: successor commit is missing an authorized path.' } }
        if (-not [string]::IsNullOrWhiteSpace([string]$template.requiredVerdict)) {
            $reviewPath = $expectedPaths[0]
            $verdictArguments = @('show', ($commit + ':' + $reviewPath))
            $verdictAllowlist = @($auditAllowlist) + @([pscustomobject]@{ name = 'git show review verdict'; executable = $GitExecutablePath; arguments = $verdictArguments })
            $reviewContent = Get-AllowlistedGitBaselineStdout -Allowlist $verdictAllowlist -Name 'git show review verdict' -GitExecutablePath $GitExecutablePath -Arguments $verdictArguments -WorkingDirectory $WorkingDirectory
            $canonicalVerdict = Get-CanonicalSuccessorPolicyVerdict -ReviewContent $reviewContent
            if ($canonicalVerdict -notmatch ('^(' + $template.requiredVerdict + ')$')) { throw 'BASELINE_GATE_FAILED: required predecessor review verdict is absent, ambiguous, or unacceptable.' }
        }
        $expectedParent = $commit
    }
    if ($firstParentRange.Count -gt $SuccessorTemplates.Count) { throw 'BASELINE_GATE_FAILED: successor commit count exceeds the authorized maximum.' }
    return [pscustomobject]@{
        anchorCommit = $AnchorCommit
        headCommit = $HeadCommit
        successorCommits = @($firstParentRange)
        successorCommitCount = $firstParentRange.Count
        allReachableCommitCount = $allReachableRange.Count
        maxSuccessorCommits = $SuccessorTemplates.Count
        successorTemplates = @($SuccessorTemplates)
        auditedTransitions = @($auditedTransitions.ToArray())
        auditedTransitionCount = $auditedTransitions.Count
        auditAllowlistEntryCount = $auditAllowlist.Count
        auditAllowlist = $auditAllowlist
    }
}

function New-LocalObservation {
    param([string]$Name, [DateTime]$Started, [int]$ExitCode, [string]$Stdout, [string]$Stderr)
    return [pscustomobject]@{
        name = $Name; timestampUtc = $Started.ToString('o'); exitCode = $ExitCode; stdout = $Stdout; stderr = $Stderr
    }
}

function Write-JsonFile {
    param([string]$EvidenceRoot, [string]$Name, [object]$Value)
    $path = Join-Path $EvidenceRoot $Name
    $Value | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $path -Encoding utf8 -NoNewline
}

function Get-TrustedObservationExecutablePaths {
    if ([string]::IsNullOrWhiteSpace($env:SystemRoot)) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: SystemRoot is unavailable.' }
    $system32 = [IO.Path]::GetFullPath((Join-Path $env:SystemRoot 'System32'))
    $paths = [ordered]@{}
    foreach ($name in @('netsh.exe', 'ipconfig.exe', 'sc.exe')) {
        $candidate = [IO.Path]::GetFullPath((Join-Path $system32 $name))
        if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: trusted executable is unavailable.' }
        $paths[$name] = (Get-Item -LiteralPath $candidate -ErrorAction Stop).FullName
    }
    return [pscustomobject]$paths
}

function New-ObservationProcessAllowlist {
    param([object]$TrustedExecutables)
    return @(
        [pscustomobject]@{ Name = 'netsh winhttp show proxy'; Executable = $TrustedExecutables.'netsh.exe'; Arguments = @('winhttp', 'show', 'proxy') },
        [pscustomobject]@{ Name = 'ipconfig /all'; Executable = $TrustedExecutables.'ipconfig.exe'; Arguments = @('/all') },
        [pscustomobject]@{ Name = 'ipconfig /displaydns'; Executable = $TrustedExecutables.'ipconfig.exe'; Arguments = @('/displaydns') },
        [pscustomobject]@{ Name = 'sc query bits'; Executable = $TrustedExecutables.'sc.exe'; Arguments = @('query', 'bits') }
    )
}

function Invoke-AllowedProcess {
    param([string]$Name, [string]$FilePath, [string[]]$Arguments)
    $matchingEntries = @($processAllowlist | Where-Object { $_.Name -ceq $Name })
    if ($matchingEntries.Count -ne 1) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: command is not allowlisted.' }
    $entry = $matchingEntries[0]
    if ($entry.Executable -cne $FilePath) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: command is not allowlisted.' }
    if ($entry.Arguments.Count -ne $Arguments.Count) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: command is not allowlisted.' }
    for ($index = 0; $index -lt $entry.Arguments.Count; $index++) {
        if ($entry.Arguments[$index] -cne $Arguments[$index]) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: command is not allowlisted.' }
    }

    $process = New-Object System.Diagnostics.Process
    $process.StartInfo.FileName = $entry.Executable
    $process.StartInfo.Arguments = [string]::Join(' ', $entry.Arguments)
    $process.StartInfo.UseShellExecute = $false
    $process.StartInfo.RedirectStandardOutput = $true
    $process.StartInfo.RedirectStandardError = $true
    $process.StartInfo.CreateNoWindow = $true
    $started = [DateTime]::UtcNow
    try {
        $startedProcess = $process.Start()
        if (-not $startedProcess) { return New-LocalObservation -Name $entry.Name -Started $started -ExitCode 1 -Stdout '' -Stderr 'Trusted allowlisted process did not start.' }
        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
        $stderrTask = $process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        $stdoutText = $stdoutTask.GetAwaiter().GetResult()
        $stderrText = $stderrTask.GetAwaiter().GetResult()
    } catch {
        return New-LocalObservation -Name $entry.Name -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String)
    }
    return [pscustomobject]@{
        name = $entry.Name; filePath = $entry.Executable; arguments = $entry.Arguments; timestampUtc = $started.ToString('o')
        exitCode = $process.ExitCode; stdout = $stdoutText; stderr = $stderrText
    }
}

function Get-BitsServiceObservation {
    $started = [DateTime]::UtcNow
    try { return New-LocalObservation -Name 'Get-Service BITS' -Started $started -ExitCode 0 -Stdout (Get-Service -Name BITS | Select-Object Name, Status, StartType | Out-String) -Stderr '' }
    catch { return New-LocalObservation -Name 'Get-Service BITS' -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String) }
}

function Get-PythonManagerAppxObservation {
    $started = [DateTime]::UtcNow
    try { return New-LocalObservation -Name 'Get-AppxPackage PythonSoftwareFoundation.PythonManager' -Started $started -ExitCode 0 -Stdout (Get-AppxPackage -Name PythonSoftwareFoundation.PythonManager | Select-Object Name, PackageFullName, Version, InstallLocation, PublisherId | Out-String) -Stderr '' }
    catch { return New-LocalObservation -Name 'Get-AppxPackage PythonSoftwareFoundation.PythonManager' -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String) }
}

function Get-UserInternetSettingsObservation {
    $started = [DateTime]::UtcNow
    $path = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings'
    try {
        if (-not (Test-Path -LiteralPath $path)) { return New-LocalObservation -Name 'User Internet Settings proxy representation' -Started $started -ExitCode 0 -Stdout 'Absent' -Stderr '' }
        $output = Get-ItemProperty -LiteralPath $path | Select-Object ProxyEnable, ProxyServer, AutoConfigURL, AutoDetect | Out-String
        return New-LocalObservation -Name 'User Internet Settings proxy representation' -Started $started -ExitCode 0 -Stdout $output -Stderr ''
    } catch { return New-LocalObservation -Name 'User Internet Settings proxy representation' -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String) }
}

function Get-ProxyEnvironmentObservation {
    $started = [DateTime]::UtcNow
    try { return New-LocalObservation -Name 'Proxy-related process environment variables' -Started $started -ExitCode 0 -Stdout (Get-ChildItem Env: | Where-Object { $_.Name -match '^(HTTP|HTTPS|ALL)_PROXY$|^NO_PROXY$|^WINHTTP' } | Select-Object Name, Value | Out-String) -Stderr '' }
    catch { return New-LocalObservation -Name 'Proxy-related process environment variables' -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String) }
}

function Get-HostsObservation {
    $started = [DateTime]::UtcNow
    try {
        $hosts = Join-Path $env:SystemRoot 'System32\drivers\etc\hosts'
        $output = (Get-Item -LiteralPath $hosts | Select-Object FullName, Length, LastWriteTimeUtc | Out-String) + (Get-Content -LiteralPath $hosts | Out-String)
        return New-LocalObservation -Name 'Hosts file metadata and content' -Started $started -ExitCode 0 -Stdout $output -Stderr ''
    } catch { return New-LocalObservation -Name 'Hosts file metadata and content' -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String) }
}

function Get-ManagerConfigObservation {
    $started = [DateTime]::UtcNow
    try {
        $config = Join-Path $env:APPDATA 'Python\pymanager.json'
        if (-not (Test-Path -LiteralPath $config)) { return New-LocalObservation -Name 'Manager user configuration metadata and content' -Started $started -ExitCode 0 -Stdout 'Absent' -Stderr '' }
        $output = (Get-Item -LiteralPath $config | Select-Object FullName, Length, LastWriteTimeUtc | Out-String) + (Get-Content -LiteralPath $config | Out-String)
        return New-LocalObservation -Name 'Manager user configuration metadata and content' -Started $started -ExitCode 0 -Stdout $output -Stderr ''
    } catch { return New-LocalObservation -Name 'Manager user configuration metadata and content' -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String) }
}

# --- ET-109 DEFINITIONS END --- everything above this marker is definition-only and is
# --- dot-sourced verbatim by the regression harness so that regressions exercise the
# --- shipped allowlist, Git runner and per-commit audit rather than a replica.

$identityGate = Assert-IdentityGate
Test-CanonicalRepositoryPathRegression
$expectedCanonicalRepositoryRoot = ConvertTo-CanonicalWindowsDirectoryPath -Path $expectedRoot
if (-not (Test-Path -LiteralPath $expectedCanonicalRepositoryRoot -PathType Container)) { throw 'BASELINE_GATE_FAILED: expected repository root is unavailable.' }
$trustedExecutables = Get-TrustedObservationExecutablePaths
$processAllowlist = New-ObservationProcessAllowlist -TrustedExecutables $trustedExecutables
Test-GitExecutableResolutionRegression
$gitResolution = Resolve-GitExecutablePath
$gitExecutablePath = $gitResolution.SelectedPath
$baselineCommandRecords = New-GitBaselineProcessAllowlist -GitExecutablePath $gitExecutablePath
# >>> ET-109 BASELINE GATE SEQUENCE BEGIN
$gitDerivedRepositoryRoot = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse --show-toplevel' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', '--show-toplevel') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$gitDerivedCanonicalRepositoryRoot = ConvertTo-CanonicalWindowsDirectoryPath -Path $gitDerivedRepositoryRoot
if (-not [string]::Equals($expectedCanonicalRepositoryRoot, $gitDerivedCanonicalRepositoryRoot, [StringComparison]::OrdinalIgnoreCase)) { throw 'BASELINE_GATE_FAILED: repository root mismatch.' }
$repositoryRoot = $gitDerivedCanonicalRepositoryRoot
$branch = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git branch --show-current' -GitExecutablePath $gitExecutablePath -Arguments @('branch', '--show-current') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$head = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$parent = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse HEAD^' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD^') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$subject = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git log -1 --format=%s' -GitExecutablePath $gitExecutablePath -Arguments @('log', '-1', '--format=%s') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
if ($branch -ne 'main') { throw 'BASELINE_GATE_FAILED: branch mismatch.' }
Assert-FullCommitHexId -Value $head -Context 'current HEAD'
$resolvedGovernanceAnchor = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse governance anchor commit' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($governanceAnchorCommit + '^{commit}')) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
if ($resolvedGovernanceAnchor -cne $governanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: governance anchor is not a full immutable commit identity.' }
[void](Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git merge-base --is-ancestor governance-anchor HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('merge-base', '--is-ancestor', $governanceAnchorCommit, 'HEAD') -WorkingDirectory $expectedCanonicalRepositoryRoot)
$ancestryPathCommits = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-list --ancestry-path governance-anchor..HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('rev-list', '--first-parent', '--ancestry-path', '--reverse', ($governanceAnchorCommit + '..HEAD')) -WorkingDirectory $expectedCanonicalRepositoryRoot)
if ($ancestryPathCommits.Count -lt 1) { throw 'BASELINE_GATE_FAILED: no execution anchor commit exists after the governance anchor.' }
$derivedAnchorByAncestry = $ancestryPathCommits[0]
Assert-FullCommitHexId -Value $derivedAnchorByAncestry -Context 'ancestry-derived execution anchor'
$certificateHistoryCommits = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-list certificate-path introduction' -GitExecutablePath $gitExecutablePath -Arguments @('rev-list', '--first-parent', '--reverse', 'HEAD', '--', $executionAuthorityCertificatePath) -WorkingDirectory $expectedCanonicalRepositoryRoot)
if ($certificateHistoryCommits.Count -lt 1) { throw 'BASELINE_GATE_FAILED: the execution authority certificate path has no committed history.' }
$derivedAnchorByCertificate = $certificateHistoryCommits[0]
Assert-FullCommitHexId -Value $derivedAnchorByCertificate -Context 'certificate-derived execution anchor'
if ($derivedAnchorByAncestry -cne $derivedAnchorByCertificate) { throw 'BASELINE_GATE_FAILED: independent execution anchor derivations disagree.' }
if ($certificateHistoryCommits.Count -ne 1) { throw 'BASELINE_GATE_FAILED: the execution authority certificate path was changed after the execution anchor.' }
$executionAnchorCommit = $derivedAnchorByAncestry
$anchorCommandRecords = @(@($baselineCommandRecords) + @(New-GitExecutionAnchorProcessAllowlist -GitExecutablePath $gitExecutablePath -AnchorCommit $executionAnchorCommit))
$executionAnchorParents = Get-GitCommitParents -Allowlist $anchorCommandRecords -Name 'git rev-list --parents execution-anchor' -GitExecutablePath $gitExecutablePath -Commit $executionAnchorCommit -WorkingDirectory $expectedCanonicalRepositoryRoot
if ($executionAnchorParents.Count -ne 1) { throw 'BASELINE_GATE_FAILED: the execution anchor is a merge or root commit.' }
if ($executionAnchorParents[0] -cne $governanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: the execution anchor is not the immediate successor of the governance anchor.' }
$authorityCertificate = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorCommandRecords -Name 'git show execution authority certificate' -GitExecutablePath $gitExecutablePath -Arguments @('show', ($executionAnchorCommit + ':' + $executionAuthorityCertificatePath)) -WorkingDirectory $expectedCanonicalRepositoryRoot) | ConvertFrom-Json
if ($authorityCertificate.schema -cne 'ET-113-successor-policy/v1') { throw 'BASELINE_GATE_FAILED: execution authority certificate schema is invalid.' }
if ($authorityCertificate.governanceAnchorCommit -cne $governanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: execution authority certificate names a different governance anchor.' }
if ($authorityCertificate.certificatePath -cne $executionAuthorityCertificatePath -or $authorityCertificate.mainHelperPath -cne $mainHelperPath -or $authorityCertificate.diagnosticHelperPath -cne $diagnosticHelperPath) { throw 'BASELINE_GATE_FAILED: execution authority certificate binds different paths.' }
if ($authorityCertificate.mergeCommitsAllowed -ne $false) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized successor policy.' }
if ((@($authorityCertificate.successorTemplates) | ConvertTo-Json -Compress -Depth 5) -cne ($successorPolicyTemplates | ConvertTo-Json -Compress -Depth 5)) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized ordinal successor policy.' }
Assert-FullCommitHexId -Value $authorityCertificate.mainHelperBlob -Context 'certificate main-helper blob'
Assert-FullCommitHexId -Value $authorityCertificate.diagnosticHelperBlob -Context 'certificate diagnostic-helper blob'
$executionCertificateBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorCommandRecords -Name 'git rev-parse execution certificate blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $executionAuthorityCertificatePath)) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$executionMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorCommandRecords -Name 'git rev-parse execution main-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $mainHelperPath)) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$executionDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorCommandRecords -Name 'git rev-parse execution diagnostic-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $diagnosticHelperPath)) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
if ($executionMainHelperBlob -cne $authorityCertificate.mainHelperBlob -or $executionDiagnosticHelperBlob -cne $authorityCertificate.diagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: execution anchor helper blobs do not match the authority certificate.' }
$currentMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git hash-object current main-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$currentDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git hash-object current diagnostic-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
if ($executionMainHelperBlob -cne $currentMainHelperBlob -or $executionDiagnosticHelperBlob -cne $currentDiagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: current executing helper identity does not match the authorized execution anchor.' }
$commitRangeAudit = Assert-CompleteCommitRangeAudit -RangeAllowlist $anchorCommandRecords -GitExecutablePath $gitExecutablePath -WorkingDirectory $expectedCanonicalRepositoryRoot -AnchorCommit $executionAnchorCommit -HeadCommit $head -SuccessorTemplates $successorPolicyTemplates
$status = Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git status --short --branch' -GitExecutablePath $gitExecutablePath -Arguments @('status', '--short', '--branch') -WorkingDirectory $expectedCanonicalRepositoryRoot
$staged = Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --cached --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--cached', '--name-status') -WorkingDirectory $expectedCanonicalRepositoryRoot
$unstaged = Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--name-status') -WorkingDirectory $expectedCanonicalRepositoryRoot
[void](Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --check' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--check') -WorkingDirectory $expectedCanonicalRepositoryRoot)
if ($staged.Trim().Length -ne 0 -or $unstaged.Trim().Length -ne 0) { throw 'BASELINE_GATE_FAILED: tracked drift present.' }
# <<< ET-109 BASELINE GATE SEQUENCE END

$retainedLog = Join-Path $repositoryRoot 'evidence\et-103\python-install-manager-20260813173725-40996.log'
$actualLogHash = (Get-FileHash -LiteralPath $retainedLog -Algorithm SHA256).Hash
if ($actualLogHash -ne $expectedLogHash) { throw 'BASELINE_GATE_FAILED: retained Manager log hash mismatch.' }
$runId = 'context-b-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff')
$evidenceRoot = Join-Path $repositoryRoot ('evidence\et-105\' + $runId)
if (Test-Path -LiteralPath $evidenceRoot) { throw 'LOCAL_CONFIGURATION_GATE_FAILED: append-only evidence path collision.' }
New-Item -ItemType Directory -Path $evidenceRoot -ErrorAction Stop | Out-Null

$observations = New-Object System.Collections.Generic.List[object]
$observations.Add((Invoke-AllowedProcess -Name 'netsh winhttp show proxy' -FilePath $trustedExecutables.'netsh.exe' -Arguments @('winhttp', 'show', 'proxy')))
$observations.Add((Invoke-AllowedProcess -Name 'ipconfig /all' -FilePath $trustedExecutables.'ipconfig.exe' -Arguments @('/all')))
$observations.Add((Invoke-AllowedProcess -Name 'ipconfig /displaydns' -FilePath $trustedExecutables.'ipconfig.exe' -Arguments @('/displaydns')))
$observations.Add((Invoke-AllowedProcess -Name 'sc query bits' -FilePath $trustedExecutables.'sc.exe' -Arguments @('query', 'bits')))
$observations.Add((Get-BitsServiceObservation))
$observations.Add((Get-PythonManagerAppxObservation))
$observations.Add((Get-UserInternetSettingsObservation))
$observations.Add((Get-ProxyEnvironmentObservation))
$observations.Add((Get-HostsObservation))
$observations.Add((Get-ManagerConfigObservation))
$failedObservationNames = @($observations | Where-Object { $_.exitCode -ne 0 } | ForEach-Object { $_.name })
$requiredObservationCount = $observations.Count
$successfulObservationCount = $requiredObservationCount - $failedObservationNames.Count
$finalClassification = 'LOCAL_CONFIGURATION_EVIDENCE_COMPLETE'
if ($failedObservationNames.Count -ne 0) { $finalClassification = 'OBSERVABILITY_EVIDENCE_INSUFFICIENT' }

$context = [pscustomobject]@{
    timestampUtc = [DateTime]::UtcNow.ToString('o'); username = $identityGate.Identity.Name; sid = $identityGate.Identity.User.Value
    nativeWindows = $identityGate.IsNativeWindows; powershellEdition = $PSVersionTable.PSEdition; powershellVersion = $PSVersionTable.PSVersion.ToString()
    elevatedAdministrator = $identityGate.IsAdmin; outboundNetworkRequestsIntentionallyIssued = $false
}
$baseline = [pscustomobject]@{
    repositoryRoot = $repositoryRoot; expectedRepositoryRootRaw = $expectedRoot; gitDerivedRepositoryRootRaw = $gitDerivedRepositoryRoot
    expectedRepositoryRootCanonical = $expectedCanonicalRepositoryRoot; gitDerivedRepositoryRootCanonical = $gitDerivedCanonicalRepositoryRoot
    branch = $branch; head = $head; parent = $parent; subject = $subject
    governanceAnchorCommit = $governanceAnchorCommit; executionAnchorCommit = $executionAnchorCommit
    executionAnchorDerivedByAncestry = $derivedAnchorByAncestry; executionAnchorDerivedByCertificate = $derivedAnchorByCertificate
    executionAnchorParent = $executionAnchorParents[0]; executionCertificateBlob = $executionCertificateBlob; executionAuthorityCertificate = $authorityCertificate
    executionMainHelperBlob = $executionMainHelperBlob; executionDiagnosticHelperBlob = $executionDiagnosticHelperBlob; currentMainHelperBlob = $currentMainHelperBlob; currentDiagnosticHelperBlob = $currentDiagnosticHelperBlob
    commitRangeAudit = $commitRangeAudit; status = $status; staged = $staged; unstaged = $unstaged
    diffCheckExitCode = 0; retainedManagerLogSha256 = $actualLogHash; gitExecutablePath = $gitExecutablePath
    gitExecutableCandidatePaths = $gitResolution.CandidatePaths; gitExecutableCandidateCount = $gitResolution.CandidateCount
}
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'context.json' -Value $context
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'repository-baseline.json' -Value $baseline
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'external-command-scope.json' -Value ([pscustomobject]@{
    preconditionBaselineCommands = $baselineCommandRecords
    preconditionAnchorCommands = $anchorCommandRecords
    preconditionHistoryAuditCommands = $commitRangeAudit.auditAllowlist
    et105ObservationProcessAllowlist = $processAllowlist
})
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'local-observations.json' -Value $observations
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'final-classification.json' -Value ([pscustomobject]@{
    timestampUtc = [DateTime]::UtcNow.ToString('o'); classification = $finalClassification
    historicalConclusion = 'ET-103 records BITS WinError 12002 followed by WinHTTP WinError 12007; this capture makes no causal attribution.'
    failedObservationNames = $failedObservationNames; requiredObservationCount = $requiredObservationCount; successfulObservationCount = $successfulObservationCount
    outboundNetworkRequestsIntentionallyIssued = $false
})
