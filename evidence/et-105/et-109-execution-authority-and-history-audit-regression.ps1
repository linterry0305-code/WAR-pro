[CmdletBinding()]
param()

# ET-109 deterministic regression harness.
# Scope: disposable synthetic Git repositories under the user TEMP directory only.
# It performs no outbound network request, no Python Install Manager action, no ET-105
# observation, no Candidate A or Tcl/Tk action, no system-configuration change, and it
# creates no context-b-* evidence. It never reads or writes the formal repository.
#
# The gate implemented by Invoke-Et109ExecutionGate mirrors the baseline gate of both
# ET-105 helpers. The only intentional divergence is that GovernanceAnchorCommit,
# AllowedSuccessorPaths and MaxSuccessorCommits are parameters here, because a synthetic
# repository cannot contain the helpers' hardcoded constants.

$ErrorActionPreference = 'Stop'

$certificatePath = 'evidence/et-105/execution-authority-certificate.json'
$mainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
$diagnosticHelperPath = 'evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1'
$allowedSuccessorPath = 'tasks/IR-167-organization-independent-review-of-et-109-derived-execution-authority-and-full-commit-range-audit.md'

function Get-GitExecutablePath {
    $candidates = @(Get-Command -Name 'git.exe' -CommandType Application -ErrorAction Stop)
    if ($candidates.Count -eq 0) { throw 'REGRESSION_SETUP_FAILED: git executable is unavailable.' }
    return $candidates[0].Path
}

function Invoke-Git {
    param([string]$GitExecutablePath, [string]$RepositoryRoot, [string[]]$Arguments)
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo.FileName = $GitExecutablePath
    $process.StartInfo.Arguments = [string]::Join(' ', $Arguments)
    $process.StartInfo.WorkingDirectory = $RepositoryRoot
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

function Invoke-GitChecked {
    param([string]$GitExecutablePath, [string]$RepositoryRoot, [string[]]$Arguments)
    $result = Invoke-Git -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments $Arguments
    if ($result.exitCode -ne 0) { throw ('GIT_COMMAND_FAILED: ' + [string]::Join(' ', $Arguments) + ' :: ' + $result.stderr.Trim()) }
    return $result.stdout
}

function Split-Lines {
    param([string]$Value)
    return ,@($Value -split "`r?`n" | ForEach-Object { $_.Trim() } | Where-Object { $_.Length -gt 0 })
}

function Test-FullCommitHexId {
    param([object]$Value)
    if ($null -eq $Value -or -not ($Value -is [string])) { return $false }
    return ($Value -match '^[0-9a-f]{40}$')
}

function Invoke-Et109ExecutionGate {
    param(
        [string]$GitExecutablePath,
        [string]$RepositoryRoot,
        [string]$GovernanceAnchorCommit,
        [string[]]$AllowedSuccessorPaths,
        [int]$MaxSuccessorCommits
    )
    try {
        $branch = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('branch', '--show-current')).Trim()
        if ($branch -ne 'main') { throw 'BASELINE_GATE_FAILED: branch mismatch.' }
        $head = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-parse', 'HEAD')).Trim()
        if (-not (Test-FullCommitHexId -Value $head)) { throw 'BASELINE_GATE_FAILED: current HEAD is not a full 40-hex Git object identity.' }

        $resolvedGovernanceAnchor = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-parse', ($GovernanceAnchorCommit + '^{commit}'))).Trim()
        if ($resolvedGovernanceAnchor -cne $GovernanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: governance anchor is not a full immutable commit identity.' }
        [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('merge-base', '--is-ancestor', $GovernanceAnchorCommit, 'HEAD'))

        $ancestryPathCommits = Split-Lines -Value (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-list', '--first-parent', '--ancestry-path', '--reverse', ($GovernanceAnchorCommit + '..HEAD')))
        if ($ancestryPathCommits.Count -lt 1) { throw 'BASELINE_GATE_FAILED: no execution anchor commit exists after the governance anchor.' }
        $derivedAnchorByAncestry = $ancestryPathCommits[0]
        if (-not (Test-FullCommitHexId -Value $derivedAnchorByAncestry)) { throw 'BASELINE_GATE_FAILED: ancestry-derived execution anchor is not a full 40-hex Git object identity.' }

        $certificateHistoryCommits = Split-Lines -Value (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-list', '--first-parent', '--reverse', 'HEAD', '--', $certificatePath))
        if ($certificateHistoryCommits.Count -lt 1) { throw 'BASELINE_GATE_FAILED: the execution authority certificate path has no committed history.' }
        $derivedAnchorByCertificate = $certificateHistoryCommits[0]
        if ($derivedAnchorByAncestry -cne $derivedAnchorByCertificate) { throw 'BASELINE_GATE_FAILED: independent execution anchor derivations disagree.' }
        if ($certificateHistoryCommits.Count -ne 1) { throw 'BASELINE_GATE_FAILED: the execution authority certificate path was changed after the execution anchor.' }
        $executionAnchorCommit = $derivedAnchorByAncestry

        $anchorParentTokens = @((Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-list', '--no-walk', '--parents', $executionAnchorCommit)).Trim() -split '\s+' | Where-Object { $_.Length -gt 0 })
        if ($anchorParentTokens.Count -ne 2) { throw 'BASELINE_GATE_FAILED: the execution anchor is a merge or root commit.' }
        if ($anchorParentTokens[1] -cne $GovernanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: the execution anchor is not the immediate successor of the governance anchor.' }

        $certificate = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('show', ($executionAnchorCommit + ':' + $certificatePath))) | ConvertFrom-Json
        if ($certificate.schema -cne 'ET-109-execution-authority/v1') { throw 'BASELINE_GATE_FAILED: execution authority certificate schema is invalid.' }
        if ($certificate.governanceAnchorCommit -cne $GovernanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: execution authority certificate names a different governance anchor.' }
        if ($certificate.certificatePath -cne $certificatePath -or $certificate.mainHelperPath -cne $mainHelperPath -or $certificate.diagnosticHelperPath -cne $diagnosticHelperPath) { throw 'BASELINE_GATE_FAILED: execution authority certificate binds different paths.' }
        if ($certificate.mergeCommitsAllowed -ne $false -or $certificate.allowedSuccessorStatus -cne 'A' -or $certificate.allowedSuccessorMode -cne '100644') { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized successor policy.' }
        if ([int]$certificate.maxSuccessorCommits -ne $MaxSuccessorCommits) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized successor commit count.' }
        $certificateSuccessorPaths = @($certificate.allowedSuccessorPaths)
        if ($certificateSuccessorPaths.Count -ne $AllowedSuccessorPaths.Count) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized successor path set.' }
        for ($pathIndex = 0; $pathIndex -lt $AllowedSuccessorPaths.Count; $pathIndex++) {
            if ($certificateSuccessorPaths[$pathIndex] -cne $AllowedSuccessorPaths[$pathIndex]) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized successor path set.' }
        }
        if (-not (Test-FullCommitHexId -Value $certificate.mainHelperBlob) -or -not (Test-FullCommitHexId -Value $certificate.diagnosticHelperBlob)) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an invalid helper blob.' }

        $anchorMainBlob = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $mainHelperPath))).Trim()
        $anchorDiagnosticBlob = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $diagnosticHelperPath))).Trim()
        if ($anchorMainBlob -cne $certificate.mainHelperBlob -or $anchorDiagnosticBlob -cne $certificate.diagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: execution anchor helper blobs do not match the authority certificate.' }
        $currentMainBlob = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath)).Trim()
        $currentDiagnosticBlob = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath)).Trim()
        if ($anchorMainBlob -cne $currentMainBlob -or $anchorDiagnosticBlob -cne $currentDiagnosticBlob) { throw 'BASELINE_GATE_FAILED: current executing helper identity does not match the authorized execution anchor.' }

        $firstParentRange = Split-Lines -Value (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-list', '--first-parent', '--reverse', ($executionAnchorCommit + '..HEAD')))
        $allReachableRange = Split-Lines -Value (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-list', ($executionAnchorCommit + '..HEAD')))
        if ($firstParentRange.Count -ne $allReachableRange.Count) { throw 'BASELINE_GATE_FAILED: successor range contains history outside the first-parent chain.' }
        $sortedFirstParent = @($firstParentRange | Sort-Object)
        $sortedAllReachable = @($allReachableRange | Sort-Object)
        for ($index = 0; $index -lt $sortedFirstParent.Count; $index++) {
            if ($sortedFirstParent[$index] -cne $sortedAllReachable[$index]) { throw 'BASELINE_GATE_FAILED: successor range contains history outside the first-parent chain.' }
        }
        if ($firstParentRange.Count -gt 0 -and $firstParentRange[$firstParentRange.Count - 1] -cne $head) { throw 'BASELINE_GATE_FAILED: successor range does not terminate at HEAD.' }
        if ($firstParentRange.Count -eq 0 -and $executionAnchorCommit -cne $head) { throw 'BASELINE_GATE_FAILED: empty successor range does not terminate at HEAD.' }

        $consumedPaths = New-Object System.Collections.Generic.List[string]
        $expectedParent = $executionAnchorCommit
        foreach ($commit in $firstParentRange) {
            if (-not (Test-FullCommitHexId -Value $commit)) { throw 'BASELINE_GATE_FAILED: audited successor commit is not a full 40-hex Git object identity.' }
            $parentTokens = @((Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('rev-list', '--no-walk', '--parents', $commit)).Trim() -split '\s+' | Where-Object { $_.Length -gt 0 })
            if ($parentTokens.Count -ne 2) { throw 'BASELINE_GATE_FAILED: successor commit is a merge or root commit.' }
            if ($parentTokens[1] -cne $expectedParent) { throw 'BASELINE_GATE_FAILED: successor parent chain is discontinuous.' }
            $rawTransitions = Split-Lines -Value (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('diff-tree', '-r', '--no-renames', '--no-commit-id', $commit))
            if ($rawTransitions.Count -ne 1) { throw 'BASELINE_GATE_FAILED: successor commit changes an unauthorized number of tracked paths.' }
            $transitionMatch = [regex]::Match($rawTransitions[0], '^:(?<sourceMode>[0-7]{6}) (?<destinationMode>[0-7]{6}) (?<sourceObject>[0-9a-f]+) (?<destinationObject>[0-9a-f]+) (?<status>[A-Z])\t(?<path>.+)$')
            if (-not $transitionMatch.Success) { throw 'BASELINE_GATE_FAILED: successor tree transition is not parsable.' }
            if ($transitionMatch.Groups['status'].Value -cne 'A') { throw 'BASELINE_GATE_FAILED: successor tree transition is not an authorized addition.' }
            if ($transitionMatch.Groups['sourceMode'].Value -cne '000000' -or $transitionMatch.Groups['destinationMode'].Value -cne '100644') { throw 'BASELINE_GATE_FAILED: successor tree transition has an unauthorized file mode.' }
            $transitionPath = $transitionMatch.Groups['path'].Value
            if (@($AllowedSuccessorPaths | Where-Object { $_ -ceq $transitionPath }).Count -ne 1) { throw 'BASELINE_GATE_FAILED: successor commit changes an unauthorized path.' }
            if ($consumedPaths.Contains($transitionPath)) { throw 'BASELINE_GATE_FAILED: an authorized successor path was changed more than once.' }
            $consumedPaths.Add($transitionPath)
            $expectedParent = $commit
        }
        if ($firstParentRange.Count -gt $MaxSuccessorCommits) { throw 'BASELINE_GATE_FAILED: successor commit count exceeds the authorized maximum.' }

        $staged = Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('diff', '--cached', '--name-status')
        $unstaged = Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('diff', '--name-status')
        [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $RepositoryRoot -Arguments @('diff', '--check'))
        if ($staged.Trim().Length -ne 0 -or $unstaged.Trim().Length -ne 0) { throw 'BASELINE_GATE_FAILED: tracked drift present.' }

        return [pscustomobject]@{ decision = 'PASS'; reason = ''; executionAnchorCommit = $executionAnchorCommit; successorCommitCount = $firstParentRange.Count }
    } catch {
        return [pscustomobject]@{ decision = 'FAIL'; reason = $_.Exception.Message; executionAnchorCommit = $null; successorCommitCount = $null }
    }
}

function New-SyntheticRepository {
    param([string]$GitExecutablePath, [string]$Root)
    New-Item -ItemType Directory -Path $Root -Force | Out-Null
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('init', '-q', '-b', 'main'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('config', 'user.email', 'regression@example.invalid'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('config', 'user.name', 'ET109Regression'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('config', 'core.autocrlf', 'false'))
    New-Item -ItemType Directory -Path (Join-Path $Root 'evidence\et-105') -Force | Out-Null
    New-Item -ItemType Directory -Path (Join-Path $Root 'tasks') -Force | Out-Null
    New-Item -ItemType Directory -Path (Join-Path $Root 'war_pro') -Force | Out-Null

    Set-SyntheticFile -Root $Root -RelativePath 'war_pro/product.py' -Content "product-baseline`n"
    Set-SyntheticFile -Root $Root -RelativePath 'tasks/GOVERNANCE.md' -Content "governance-anchor-record`n"
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('add', '-A'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('commit', '-q', '-m', 'governance-anchor'))
    $governanceAnchor = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('rev-parse', 'HEAD')).Trim()

    Set-SyntheticFile -Root $Root -RelativePath $mainHelperPath -Content "main-helper-authorized`n"
    Set-SyntheticFile -Root $Root -RelativePath $diagnosticHelperPath -Content "diagnostic-helper-authorized`n"
    $mainBlob = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath)).Trim()
    $diagnosticBlob = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath)).Trim()
    Set-SyntheticFile -Root $Root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $governanceAnchor -MainBlob $mainBlob -DiagnosticBlob $diagnosticBlob -SuccessorPaths @($allowedSuccessorPath))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('add', '-A'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('commit', '-q', '-m', 'execution-anchor'))
    $executionAnchor = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('rev-parse', 'HEAD')).Trim()

    return [pscustomobject]@{ root = $Root; governanceAnchor = $governanceAnchor; executionAnchor = $executionAnchor }
}

function New-CertificateContent {
    param([string]$GovernanceAnchor, [string]$MainBlob, [string]$DiagnosticBlob, [string[]]$SuccessorPaths)
    $quotedPaths = @($SuccessorPaths | ForEach-Object { '    "' + $_ + '"' })
    $lines = @(
        '{',
        '  "schema": "ET-109-execution-authority/v1",',
        ('  "governanceAnchorCommit": "' + $GovernanceAnchor + '",'),
        ('  "certificatePath": "' + $certificatePath + '",'),
        ('  "mainHelperPath": "' + $mainHelperPath + '",'),
        ('  "diagnosticHelperPath": "' + $diagnosticHelperPath + '",'),
        ('  "mainHelperBlob": "' + $MainBlob + '",'),
        ('  "diagnosticHelperBlob": "' + $DiagnosticBlob + '",'),
        '  "allowedSuccessorPaths": [',
        ([string]::Join(",`n", $quotedPaths)),
        '  ],',
        '  "maxSuccessorCommits": 1,',
        '  "allowedSuccessorStatus": "A",',
        '  "allowedSuccessorMode": "100644",',
        '  "mergeCommitsAllowed": false',
        '}'
    )
    return ([string]::Join("`n", $lines) + "`n")
}

function Set-SyntheticFile {
    param([string]$Root, [string]$RelativePath, [string]$Content)
    $full = Join-Path $Root ($RelativePath -replace '/', '\')
    $parent = Split-Path -Path $full -Parent
    if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
    [IO.File]::WriteAllText($full, $Content, (New-Object Text.UTF8Encoding($false)))
}

function Add-SyntheticCommit {
    param([string]$GitExecutablePath, [string]$Root, [string]$Message)
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('add', '-A'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('commit', '-q', '-m', $Message))
}

function Set-AnchorCertificate {
    param([string]$GitExecutablePath, [string]$Root, [string]$GovernanceAnchor, [string]$MainBlob, [string]$DiagnosticBlob, [string[]]$SuccessorPaths)
    Set-SyntheticFile -Root $Root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $GovernanceAnchor -MainBlob $MainBlob -DiagnosticBlob $DiagnosticBlob -SuccessorPaths $SuccessorPaths)
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('add', '-A'))
    [void](Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('commit', '-q', '--amend', '--no-edit'))
}

function Get-AnchorHelperBlobs {
    param([string]$GitExecutablePath, [string]$Root)
    return [pscustomobject]@{
        main = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath)).Trim()
        diagnostic = (Invoke-GitChecked -GitExecutablePath $GitExecutablePath -RepositoryRoot $Root -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath)).Trim()
    }
}

$git = Get-GitExecutablePath
$sessionRoot = Join-Path ([IO.Path]::GetTempPath()) ('et-109-regression-' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $sessionRoot -Force | Out-Null
$results = New-Object System.Collections.Generic.List[object]
$caseIndex = 0

function Invoke-RegressionCase {
    param([string]$Name, [string]$Expected, [scriptblock]$Build)
    $script:caseIndex = $script:caseIndex + 1
    $root = Join-Path $sessionRoot ('case-' + $script:caseIndex.ToString('00'))
    $context = New-SyntheticRepository -GitExecutablePath $git -Root $root
    $overrides = & $Build $context
    $governanceAnchor = $context.governanceAnchor
    $successorPaths = @($allowedSuccessorPath)
    $maxSuccessors = 1
    if ($null -ne $overrides) {
        if ($overrides.PSObject.Properties['governanceAnchor'] -and -not [string]::IsNullOrEmpty($overrides.governanceAnchor)) { $governanceAnchor = $overrides.governanceAnchor }
        if ($overrides.PSObject.Properties['successorPaths'] -and $null -ne $overrides.successorPaths) { $successorPaths = @($overrides.successorPaths) }
        if ($overrides.PSObject.Properties['maxSuccessors'] -and $null -ne $overrides.maxSuccessors) { $maxSuccessors = [int]$overrides.maxSuccessors }
    }
    $gate = Invoke-Et109ExecutionGate -GitExecutablePath $git -RepositoryRoot $root -GovernanceAnchorCommit $governanceAnchor -AllowedSuccessorPaths $successorPaths -MaxSuccessorCommits $maxSuccessors
    $results.Add([pscustomobject]@{ case = $Name; expected = $Expected; actual = $gate.decision; agrees = ($gate.decision -ceq $Expected); reason = $gate.reason })
}

# --- Legitimate paths -------------------------------------------------------
Invoke-RegressionCase -Name 'A01 legitimate anchor, no successor commit' -Expected 'PASS' -Build { param($c) $null }
Invoke-RegressionCase -Name 'A02 legitimate anchor, exact single governance successor' -Expected 'PASS' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor'
    $null
}

# --- IR-166 B-2: full commit-range audit -----------------------------------
Invoke-RegressionCase -Name 'B01 unauthorized product commit, later reverted to identical bytes' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-TAMPERED`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'unauthorized-change'
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-baseline`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'restore-original-bytes'
    $null
}
Invoke-RegressionCase -Name 'B02 main helper committed change, later reverted to identical bytes' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-TAMPERED`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'unauthorized-helper-change'
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-authorized`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'restore-helper-bytes'
    $null
}
Invoke-RegressionCase -Name 'B03 unauthorized product commit, not reverted' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-TAMPERED`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'unauthorized-change'
    $null
}
Invoke-RegressionCase -Name 'B04 allowed successor path plus a second file in one commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/extra.py' -Content "extra`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'successor-plus-extra'
    $null
}
Invoke-RegressionCase -Name 'B05 allowed successor path modified by a second commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor'
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record amended`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor-amended'
    $null
}
Invoke-RegressionCase -Name 'B06 allowed successor path deleted by a second commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor'
    Remove-Item -LiteralPath (Join-Path $c.root ($allowedSuccessorPath -replace '/', '\')) -Force
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor-deleted'
    $null
}
Invoke-RegressionCase -Name 'B07 allowed successor path committed with executable mode' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('add', '-A'))
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('update-index', '--chmod=+x', $allowedSuccessorPath))
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('commit', '-q', '-m', 'governance-successor-executable'))
    $null
}
Invoke-RegressionCase -Name 'B08 governance successor renamed by a later commit' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor'
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('mv', $allowedSuccessorPath, 'tasks/IR-999-renamed.md'))
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor-renamed'
    $null
}
Invoke-RegressionCase -Name 'B09 two individually allowlisted successors against a maximum of one' -Expected 'FAIL' -Build {
    param($c)
    $blobs = Get-AnchorHelperBlobs -GitExecutablePath $git -Root $c.root
    Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.governanceAnchor -MainBlob $blobs.main -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath, 'tasks/IR-168-second-review.md')
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor'
    Set-SyntheticFile -Root $c.root -RelativePath 'tasks/IR-168-second-review.md' -Content "second review`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'second-governance-successor'
    [pscustomobject]@{ successorPaths = @($allowedSuccessorPath, 'tasks/IR-168-second-review.md') }
}
Invoke-RegressionCase -Name 'B10 merge commit inside the successor range' -Expected 'FAIL' -Build {
    param($c)
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('checkout', '-q', '-b', 'side'))
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/side.py' -Content "side`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'side-change'
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('checkout', '-q', 'main'))
    Set-SyntheticFile -Root $c.root -RelativePath $allowedSuccessorPath -Content "independent review record`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'governance-successor'
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('merge', '-q', '--no-ff', '-m', 'merge-side', 'side'))
    $null
}

# --- IR-166 B-1: execution anchor authority ---------------------------------
Invoke-RegressionCase -Name 'C01 substituted later anchor carrying a structurally valid certificate' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-SUBSTITUTED`n"
    $substitutedMainBlob = (Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath)).Trim()
    $substitutedDiagnosticBlob = (Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath)).Trim()
    Set-SyntheticFile -Root $c.root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $c.governanceAnchor -MainBlob $substitutedMainBlob -DiagnosticBlob $substitutedDiagnosticBlob -SuccessorPaths @($allowedSuccessorPath))
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'substituted-anchor'
    $null
}
Invoke-RegressionCase -Name 'C02 certificate path re-added by a later commit' -Expected 'FAIL' -Build {
    param($c)
    Remove-Item -LiteralPath (Join-Path $c.root ($certificatePath -replace '/', '\')) -Force
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'remove-certificate'
    Set-SyntheticFile -Root $c.root -RelativePath $certificatePath -Content (New-CertificateContent -GovernanceAnchor $c.governanceAnchor -MainBlob '0000000000000000000000000000000000000000' -DiagnosticBlob '0000000000000000000000000000000000000000' -SuccessorPaths @($allowedSuccessorPath))
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'copied-certificate'
    $null
}
Invoke-RegressionCase -Name 'C03 certificate names a different governance anchor' -Expected 'FAIL' -Build {
    param($c)
    $blobs = Get-AnchorHelperBlobs -GitExecutablePath $git -Root $c.root
    Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.executionAnchor -MainBlob $blobs.main -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath)
    $null
}
Invoke-RegressionCase -Name 'C04 certificate declares a helper blob absent from the anchor tree' -Expected 'FAIL' -Build {
    param($c)
    $blobs = Get-AnchorHelperBlobs -GitExecutablePath $git -Root $c.root
    Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.governanceAnchor -MainBlob '1111111111111111111111111111111111111111' -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath)
    $null
}
Invoke-RegressionCase -Name 'C05 certificate widens the allowed successor path set' -Expected 'FAIL' -Build {
    param($c)
    $blobs = Get-AnchorHelperBlobs -GitExecutablePath $git -Root $c.root
    Set-AnchorCertificate -GitExecutablePath $git -Root $c.root -GovernanceAnchor $c.governanceAnchor -MainBlob $blobs.main -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath, 'tasks/IR-999-attacker-widened.md')
    $null
}
Invoke-RegressionCase -Name 'C06 decoy authority object added at an unauthorized path' -Expected 'FAIL' -Build {
    param($c)
    $blobs = Get-AnchorHelperBlobs -GitExecutablePath $git -Root $c.root
    Set-SyntheticFile -Root $c.root -RelativePath 'evidence/et-105/execution-authority-certificate-copy.json' -Content (New-CertificateContent -GovernanceAnchor $c.governanceAnchor -MainBlob $blobs.main -DiagnosticBlob $blobs.diagnostic -SuccessorPaths @($allowedSuccessorPath))
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'decoy-authority-object'
    $null
}

# --- Current executing helper identity --------------------------------------
Invoke-RegressionCase -Name 'D01 working-tree main helper modified' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-WORKTREE-DRIFT`n"
    $null
}
Invoke-RegressionCase -Name 'D02 working-tree diagnostic helper modified' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $diagnosticHelperPath -Content "diagnostic-helper-WORKTREE-DRIFT`n"
    $null
}
Invoke-RegressionCase -Name 'D03 committed main helper change after the anchor' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $mainHelperPath -Content "main-helper-COMMITTED-DRIFT`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'committed-helper-drift'
    $null
}
Invoke-RegressionCase -Name 'D04 committed diagnostic helper change after the anchor' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath $diagnosticHelperPath -Content "diagnostic-helper-COMMITTED-DRIFT`n"
    Add-SyntheticCommit -GitExecutablePath $git -Root $c.root -Message 'committed-diagnostic-drift'
    $null
}

# --- Working-tree integrity --------------------------------------------------
Invoke-RegressionCase -Name 'E01 staged tracked drift' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-STAGED-DRIFT`n"
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('add', '-A'))
    $null
}
Invoke-RegressionCase -Name 'E02 unstaged tracked drift' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-UNSTAGED-DRIFT`n"
    $null
}
Invoke-RegressionCase -Name 'E03 git diff --check whitespace defect' -Expected 'FAIL' -Build {
    param($c)
    Set-SyntheticFile -Root $c.root -RelativePath 'war_pro/product.py' -Content "product-baseline   `n"
    $null
}
Invoke-RegressionCase -Name 'E04 branch is not main' -Expected 'FAIL' -Build {
    param($c)
    [void](Invoke-GitChecked -GitExecutablePath $git -RepositoryRoot $c.root -Arguments @('checkout', '-q', '-b', 'other'))
    $null
}

$agreed = @($results | Where-Object { $_.agrees }).Count
$total = $results.Count
[pscustomobject]@{
    regression = 'ET-109 execution authority and full commit-range history audit'
    timestampUtc = [DateTime]::UtcNow.ToString('o')
    outboundNetworkRequestsIntentionallyIssued = $false
    pythonInstallManagerInvoked = $false
    et105ObservationCommandsExecuted = $false
    candidateAOrTclTkActionsExecuted = $false
    systemConfigurationChanged = $false
    contextBEvidenceCreated = $false
    formalRepositoryTouched = $false
    syntheticRepositoryRoot = $sessionRoot
    totalCases = $total
    agreeingCases = $agreed
    allCasesAgree = ($agreed -eq $total)
    cases = @($results.ToArray())
} | ConvertTo-Json -Depth 6

Remove-Item -LiteralPath $sessionRoot -Recurse -Force -ErrorAction SilentlyContinue
