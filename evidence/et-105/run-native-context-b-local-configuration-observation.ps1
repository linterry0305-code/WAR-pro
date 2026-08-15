[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[0-9a-f]{40}$')]
    [string]$ExecutionCommit
)

$ErrorActionPreference = 'Stop'
$expectedRoot = 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
$executionBindingManifestPath = 'evidence/et-105/execution-binding-manifest.json'
$mainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
$diagnosticHelperPath = 'evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1'
$allowedGovernanceSuccessorPath = 'tasks/IR-166-organization-independent-review-of-et-108-execution-trust-binding-repair.md'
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

function New-GitBaselineProcessAllowlist {
    param([string]$GitExecutablePath)
    return @(
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse --show-toplevel'; executable = $GitExecutablePath; arguments = @('rev-parse', '--show-toplevel') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git branch --show-current'; executable = $GitExecutablePath; arguments = @('branch', '--show-current') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse HEAD'; executable = $GitExecutablePath; arguments = @('rev-parse', 'HEAD') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse HEAD^'; executable = $GitExecutablePath; arguments = @('rev-parse', 'HEAD^') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse execution commit'; executable = $GitExecutablePath; arguments = @('rev-parse', ($ExecutionCommit + '^{commit}')) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git merge-base --is-ancestor execution-commit HEAD'; executable = $GitExecutablePath; arguments = @('merge-base', '--is-ancestor', $ExecutionCommit, 'HEAD') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git show execution binding manifest'; executable = $GitExecutablePath; arguments = @('show', ($ExecutionCommit + ':' + $executionBindingManifestPath)) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse execution main-helper blob'; executable = $GitExecutablePath; arguments = @('rev-parse', ($ExecutionCommit + ':' + $mainHelperPath)) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git rev-parse execution diagnostic-helper blob'; executable = $GitExecutablePath; arguments = @('rev-parse', ($ExecutionCommit + ':' + $diagnosticHelperPath)) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git hash-object current main-helper'; executable = $GitExecutablePath; arguments = @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git hash-object current diagnostic-helper'; executable = $GitExecutablePath; arguments = @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --name-only execution-commit HEAD'; executable = $GitExecutablePath; arguments = @('diff', '--name-only', ($ExecutionCommit + '..HEAD')) },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git log -1 --format=%s'; executable = $GitExecutablePath; arguments = @('log', '-1', '--format=%s') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git status --short --branch'; executable = $GitExecutablePath; arguments = @('status', '--short', '--branch') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --cached --name-status'; executable = $GitExecutablePath; arguments = @('diff', '--cached', '--name-status') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --name-status'; executable = $GitExecutablePath; arguments = @('diff', '--name-status') },
        [pscustomobject]@{ scope = 'precondition/baseline'; name = 'git diff --check'; executable = $GitExecutablePath; arguments = @('diff', '--check') }
    )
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

    $stdout = New-Object System.Collections.Generic.List[string]
    $stderr = New-Object System.Collections.Generic.List[string]
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo.FileName = $entry.Executable
    $process.StartInfo.Arguments = [string]::Join(' ', $entry.Arguments)
    $process.StartInfo.UseShellExecute = $false
    $process.StartInfo.RedirectStandardOutput = $true
    $process.StartInfo.RedirectStandardError = $true
    $process.StartInfo.CreateNoWindow = $true
    $process.add_OutputDataReceived({ param($sender, $eventArgs) if ($null -ne $eventArgs.Data) { $stdout.Add($eventArgs.Data) } })
    $process.add_ErrorDataReceived({ param($sender, $eventArgs) if ($null -ne $eventArgs.Data) { $stderr.Add($eventArgs.Data) } })
    $started = [DateTime]::UtcNow
    try {
        $startedProcess = $process.Start()
        if (-not $startedProcess) { return New-LocalObservation -Name $entry.Name -Started $started -ExitCode 1 -Stdout '' -Stderr 'Trusted allowlisted process did not start.' }
        $process.BeginOutputReadLine()
        $process.BeginErrorReadLine()
        $process.WaitForExit()
        $process.WaitForExit()
    } catch {
        return New-LocalObservation -Name $entry.Name -Started $started -ExitCode 1 -Stdout '' -Stderr ($_ | Out-String)
    }
    return [pscustomobject]@{
        name = $entry.Name; filePath = $entry.Executable; arguments = $entry.Arguments; timestampUtc = $started.ToString('o')
        exitCode = $process.ExitCode; stdout = ($stdout -join [Environment]::NewLine); stderr = ($stderr -join [Environment]::NewLine)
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
$gitDerivedRepositoryRoot = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse --show-toplevel' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', '--show-toplevel') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$gitDerivedCanonicalRepositoryRoot = ConvertTo-CanonicalWindowsDirectoryPath -Path $gitDerivedRepositoryRoot
if (-not [string]::Equals($expectedCanonicalRepositoryRoot, $gitDerivedCanonicalRepositoryRoot, [StringComparison]::OrdinalIgnoreCase)) { throw 'BASELINE_GATE_FAILED: repository root mismatch.' }
$repositoryRoot = $gitDerivedCanonicalRepositoryRoot
$branch = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git branch --show-current' -GitExecutablePath $gitExecutablePath -Arguments @('branch', '--show-current') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$head = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$parent = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse HEAD^' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD^') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$subject = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git log -1 --format=%s' -GitExecutablePath $gitExecutablePath -Arguments @('log', '-1', '--format=%s') -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$resolvedExecutionCommit = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse execution commit' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($ExecutionCommit + '^{commit}')) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
if ($resolvedExecutionCommit -ne $ExecutionCommit) { throw 'BASELINE_GATE_FAILED: execution commit is not a full immutable commit identity.' }
[void](Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git merge-base --is-ancestor execution-commit HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('merge-base', '--is-ancestor', $ExecutionCommit, 'HEAD') -WorkingDirectory $expectedCanonicalRepositoryRoot)
$bindingManifest = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git show execution binding manifest' -GitExecutablePath $gitExecutablePath -Arguments @('show', ($ExecutionCommit + ':' + $executionBindingManifestPath)) -WorkingDirectory $expectedCanonicalRepositoryRoot) | ConvertFrom-Json
if ($bindingManifest.schema -ne 'ET-108-execution-binding/v1' -or $bindingManifest.mainHelperPath -ne $mainHelperPath -or $bindingManifest.diagnosticHelperPath -ne $diagnosticHelperPath -or $bindingManifest.allowedGovernanceSuccessorPath -ne $allowedGovernanceSuccessorPath) { throw 'BASELINE_GATE_FAILED: execution binding manifest is invalid.' }
$executionMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse execution main-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($ExecutionCommit + ':' + $mainHelperPath)) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$executionDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git rev-parse execution diagnostic-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($ExecutionCommit + ':' + $diagnosticHelperPath)) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$currentMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git hash-object current main-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$currentDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git hash-object current diagnostic-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim()
$successorPaths = @((Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --name-only execution-commit HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--name-only', ($ExecutionCommit + '..HEAD')) -WorkingDirectory $expectedCanonicalRepositoryRoot).Trim() -split "`r?`n" | Where-Object { $_.Length -gt 0 })
$status = Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git status --short --branch' -GitExecutablePath $gitExecutablePath -Arguments @('status', '--short', '--branch') -WorkingDirectory $expectedCanonicalRepositoryRoot
$staged = Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --cached --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--cached', '--name-status') -WorkingDirectory $expectedCanonicalRepositoryRoot
$unstaged = Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--name-status') -WorkingDirectory $expectedCanonicalRepositoryRoot
[void](Get-AllowlistedGitBaselineStdout -Allowlist $baselineCommandRecords -Name 'git diff --check' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--check') -WorkingDirectory $expectedCanonicalRepositoryRoot)
if ($branch -ne 'main') { throw 'BASELINE_GATE_FAILED: branch mismatch.' }
if ($executionMainHelperBlob -ne $currentMainHelperBlob -or $executionDiagnosticHelperBlob -ne $currentDiagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: current helper identity does not match the execution commit.' }
if ($successorPaths.Count -gt 0 -and (@($successorPaths | Where-Object { $_ -ne $allowedGovernanceSuccessorPath }).Count -gt 0)) { throw 'BASELINE_GATE_FAILED: unauthorized committed drift after the execution commit.' }
if ($staged.Trim().Length -ne 0 -or $unstaged.Trim().Length -ne 0) { throw 'BASELINE_GATE_FAILED: tracked drift present.' }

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
    branch = $branch; head = $head; parent = $parent; subject = $subject; executionCommit = $ExecutionCommit; executionCommitIsAncestor = $true
    executionMainHelperBlob = $executionMainHelperBlob; executionDiagnosticHelperBlob = $executionDiagnosticHelperBlob; currentMainHelperBlob = $currentMainHelperBlob; currentDiagnosticHelperBlob = $currentDiagnosticHelperBlob; successorPaths = $successorPaths; status = $status; staged = $staged; unstaged = $unstaged
    diffCheckExitCode = 0; retainedManagerLogSha256 = $actualLogHash; gitExecutablePath = $gitExecutablePath
    gitExecutableCandidatePaths = $gitResolution.CandidatePaths; gitExecutableCandidateCount = $gitResolution.CandidateCount
}
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'context.json' -Value $context
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'repository-baseline.json' -Value $baseline
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'external-command-scope.json' -Value ([pscustomobject]@{
    preconditionBaselineCommands = $baselineCommandRecords
    et105ObservationProcessAllowlist = $processAllowlist
})
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'local-observations.json' -Value $observations
Write-JsonFile -EvidenceRoot $evidenceRoot -Name 'final-classification.json' -Value ([pscustomobject]@{
    timestampUtc = [DateTime]::UtcNow.ToString('o'); classification = $finalClassification
    historicalConclusion = 'ET-103 records BITS WinError 12002 followed by WinHTTP WinError 12007; this capture makes no causal attribution.'
    failedObservationNames = $failedObservationNames; requiredObservationCount = $requiredObservationCount; successfulObservationCount = $successfulObservationCount
    outboundNetworkRequestsIntentionallyIssued = $false
})
