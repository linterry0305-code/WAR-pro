# ET-103 Human Context B executor. Do not run from an elevated process.
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$ExpectedBranch = 'main'
$ExpectedHead = '4595e1cee428a4810bf5b064fb46c3e9c432a68e'
$ManifestUri = 'https://www.python.org/ftp/python/3.14.7/windows-3.14.7.json'
$PackageId = 'pythoncore-3.14-64'
$ExpectedVersion = '3.14.7'
$ExpectedPayloadUri = 'https://www.python.org/ftp/python/3.14.7/python-3.14.7-amd64.zip'
$ExpectedPayloadSha256 = 'ac1a727a71738e11de80b76e975f9b8a258aea6412bfc31696b929d59c6aafd0'
$ExpectedPackageName = 'PythonSoftwareFoundation.PythonManager'
$ExpectedPackagePublisher = 'CN=Python Software Foundation, O=Python Software Foundation, L=Beaverton, S=Oregon, C=US'
$RepositoryRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..'))
$Target = Join-Path $RepositoryRoot '.et103\candidate-a\python3147'
$EvidenceRoot = Join-Path $RepositoryRoot 'evidence\et-103'
$EvidenceDirectory = $null
$PathBefore = $env:PATH
$RegistryBefore = $null
$ProtectedBefore = $null
$AfterSnapshotCompleted = $false
$MaterializationAttempted = $false

function ConvertTo-CanonicalJson([object]$Value) {
    $json = $Value | ConvertTo-Json -Depth 100 -Compress
    return $json
}

function Write-Evidence([string]$Name, [object]$Value) {
    if ($null -eq $EvidenceDirectory) { return }
    ConvertTo-CanonicalJson $Value | Set-Content -LiteralPath (Join-Path $EvidenceDirectory $Name) -Encoding UTF8 -NoNewline
}

function Stop-Closed([string]$Classification, [string]$Message) {
    Write-Evidence 'final-classification.json' ([ordered]@{
        timestampUtc = [DateTime]::UtcNow.ToString('o'); classification = $Classification; message = $Message
        materializationAttempted = $MaterializationAttempted; afterSnapshotCompleted = $AfterSnapshotCompleted
    })
    Write-Error "${Classification}: $Message"
    exit 1
}

function Quote-ProcessArgument([string]$Value) {
    if ($Value -notmatch '[\s"]') { return $Value }
    return '"' + ($Value -replace '(\\*)"', '$1$1\"' -replace '(\\*)$', '$1$1') + '"'
}

function Invoke-CapturedProcess([string]$FilePath, [string[]]$Arguments, [string]$WorkingDirectory) {
    $info = New-Object System.Diagnostics.ProcessStartInfo
    $info.FileName = $FilePath
    $info.Arguments = (($Arguments | ForEach-Object { Quote-ProcessArgument $_ }) -join ' ')
    $info.WorkingDirectory = $WorkingDirectory
    $info.UseShellExecute = $false
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $info.CreateNoWindow = $true
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo = $info
    if (-not $process.Start()) { throw "Could not start $FilePath" }
    $stdoutTask = $process.StandardOutput.ReadToEndAsync()
    $stderrTask = $process.StandardError.ReadToEndAsync()
    $process.WaitForExit()
    [Threading.Tasks.Task]::WaitAll(@($stdoutTask, $stderrTask))
    $stdout = $stdoutTask.Result
    $stderr = $stderrTask.Result
    return [ordered]@{ filePath = $FilePath; arguments = $Arguments; exitCode = $process.ExitCode; stdout = $stdout; stderr = $stderr }
}

function Get-Sha256Bytes([byte[]]$Bytes) {
    $algorithm = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($algorithm.ComputeHash($Bytes))).Replace('-', '').ToLowerInvariant() }
    finally { $algorithm.Dispose() }
}

function Get-RegistryKeySnapshot([Microsoft.Win32.RegistryHive]$Hive, [Microsoft.Win32.RegistryView]$View, [string]$SubKey) {
    $baseKey = [Microsoft.Win32.RegistryKey]::OpenBaseKey($Hive, $View)
    try {
        $key = $baseKey.OpenSubKey($SubKey, $false)
        $result = [ordered]@{ hive = [string]$Hive; view = [string]$View; subKey = $SubKey; exists = ($null -ne $key); keys = @() }
        if ($null -eq $key) { return $result }
        try {
            $pending = New-Object Collections.Generic.Queue[object]
            $pending.Enqueue(@('', $key))
            $records = @()
            while ($pending.Count -gt 0) {
                $entry = $pending.Dequeue(); $relative = [string]$entry[0]; $current = [Microsoft.Win32.RegistryKey]$entry[1]
                try {
                    $values = [ordered]@{}
                    foreach ($name in @($current.GetValueNames() | Sort-Object)) { $values[$name] = [string]$current.GetValue($name, $null, [Microsoft.Win32.RegistryValueOptions]::DoNotExpandEnvironmentNames) }
                    $records += [ordered]@{ relativeKey = $relative; values = $values }
                    foreach ($childName in @($current.GetSubKeyNames() | Sort-Object)) {
                        $child = $current.OpenSubKey($childName, $false)
                        if ($null -ne $child) {
                            if ($relative) {
                                $childRelative = "$relative\\$childName"
                            } else {
                                $childRelative = $childName
                            }
                            $pending.Enqueue(@($childRelative, $child))
                        }
                    }
                } finally { if ($current -ne $key) { $current.Dispose() } }
            }
            $result.keys = @($records | Sort-Object { $_.relativeKey })
            return $result
        } finally { $key.Dispose() }
    } finally { $baseKey.Dispose() }
}

function Get-RegistrySnapshot {
    $targets = @(
        'Software\Python\PythonCore\3.14',
        'Software\Python\PyManager',
        'Software\Policies\Python\PyManager'
    )
    $records = @()
    foreach ($hive in @([Microsoft.Win32.RegistryHive]::CurrentUser, [Microsoft.Win32.RegistryHive]::LocalMachine)) {
        foreach ($view in @([Microsoft.Win32.RegistryView]::Registry64, [Microsoft.Win32.RegistryView]::Registry32)) {
            foreach ($targetKey in $targets) { $records += Get-RegistryKeySnapshot $hive $view $targetKey }
        }
    }
    return @($records | Sort-Object hive, view, subKey)
}

function Get-ProtectedTreeInventory([string]$RelativePath) {
    $root = Join-Path $RepositoryRoot $RelativePath
    $result = [ordered]@{ path = $RelativePath; exists = Test-Path -LiteralPath $root; entries = @(); treeDigest = $null }
    if (-not $result.exists) { return $result }
    $rootItem = Get-Item -LiteralPath $root -Force -ErrorAction Stop
    $queue = New-Object Collections.Generic.Queue[object]
    $queue.Enqueue(@('', $rootItem))
    $entries = @()
    while ($queue.Count -gt 0) {
        $node = $queue.Dequeue(); $relative = [string]$node[0]; $item = $node[1]
        $isReparse = (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0)
        if ($item -is [IO.DirectoryInfo]) {
            if ($isReparse) { $entryKind = 'directory-reparse-point' } else { $entryKind = 'directory' }
            $entries += [ordered]@{ relativePath = $relative; kind = $entryKind; attributes = [string]$item.Attributes }
            if ($isReparse) { continue }
            foreach ($child in @($item.EnumerateFileSystemInfos() | Sort-Object Name)) {
                if ($relative) {
                    $childRelative = "$relative\\$($child.Name)"
                } else {
                    $childRelative = $child.Name
                }
                $queue.Enqueue(@($childRelative, $child))
            }
        } elseif ($isReparse) {
            $entries += [ordered]@{ relativePath = $relative; kind = 'file-reparse-point'; attributes = [string]$item.Attributes }
        } else {
            $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
            $entries += [ordered]@{ relativePath = $relative; kind = 'regular-file'; length = [Int64]$item.Length; sha256 = $hash }
        }
    }
    $result.entries = @($entries | Sort-Object relativePath, kind)
    $result.treeDigest = Get-Sha256Bytes ([Text.Encoding]::UTF8.GetBytes((ConvertTo-CanonicalJson $result.entries)))
    return $result
}

function Capture-InvariantSnapshots([string]$Stage) {
    $capturedAt = [DateTime]::UtcNow.ToString('o')
    $errors = @()
    try { $registryAfter = Get-RegistrySnapshot; Write-Evidence "registry-$Stage.json" $registryAfter } catch { $registryAfter = $null; $errors += "Registry: $($_.Exception.Message)" }
    try { $pathAfter = $env:PATH; Set-Content -LiteralPath (Join-Path $EvidenceDirectory "path-$Stage.txt") -Value $pathAfter -Encoding UTF8 -NoNewline } catch { $pathAfter = $null; $errors += "PATH: $($_.Exception.Message)" }
    try { $protectedAfter = @('.et096', '.et098', '.et102' | ForEach-Object { Get-ProtectedTreeInventory $_ }); Write-Evidence "protected-paths-$Stage.json" $protectedAfter } catch { $protectedAfter = $null; $errors += "Protected paths: $($_.Exception.Message)" }
    if ($null -ne $registryAfter -and $null -ne $RegistryBefore) { $registryEqual = (ConvertTo-CanonicalJson $RegistryBefore) -ceq (ConvertTo-CanonicalJson $registryAfter) } else { $registryEqual = $false }
    if ($null -ne $pathAfter) { $pathEqual = $PathBefore -ceq $pathAfter } else { $pathEqual = $false }
    if ($null -ne $protectedAfter -and $null -ne $ProtectedBefore) { $protectedPathsEqual = (ConvertTo-CanonicalJson $ProtectedBefore) -ceq (ConvertTo-CanonicalJson $protectedAfter) } else { $protectedPathsEqual = $false }
    $comparison = [ordered]@{
        timestampUtc = $capturedAt
        registryEqual = $registryEqual
        pathEqual = $pathEqual
        protectedPathsEqual = $protectedPathsEqual
        captureErrors = $errors
    }
    Write-Evidence "invariant-comparison-$Stage.json" $comparison
    if ($Stage -eq 'post-materialization') { $script:AfterSnapshotCompleted = ($errors.Count -eq 0) }
    return $comparison
}

# A. Native Windows PowerShell and non-elevation gate. No self-elevation or UAC code path exists.
if ($env:OS -ne 'Windows_NT' -or [Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) { Stop-Closed 'IDENTITY_GATE_FAILED' 'Native Windows context is required.' }
if ($PSVersionTable.PSEdition -ne 'Desktop' -or $PSVersionTable.PSVersion.Major -ne 5) { Stop-Closed 'IDENTITY_GATE_FAILED' 'Windows PowerShell 5.x Desktop edition is required.' }
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = New-Object Security.Principal.WindowsPrincipal($identity)
$isElevatedAdministrator = $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if ($isElevatedAdministrator) { Stop-Closed 'IDENTITY_GATE_FAILED' 'Elevated or Administrator execution is prohibited by ET-103.' }

# B. Repository baseline gate.
if (([IO.Path]::GetFullPath((Get-Location).Path)).TrimEnd('\') -ne $RepositoryRoot.TrimEnd('\')) { Stop-Closed 'BASELINE_GATE_FAILED' "Current directory must be $RepositoryRoot" }
$git = Get-Command git -CommandType Application -ErrorAction SilentlyContinue
if ($null -eq $git) { Stop-Closed 'BASELINE_GATE_FAILED' 'git.exe is required to bind the formal baseline.' }
$branch = Invoke-CapturedProcess $git.Source @('branch', '--show-current') $RepositoryRoot
$head = Invoke-CapturedProcess $git.Source @('rev-parse', 'HEAD') $RepositoryRoot
$parent = Invoke-CapturedProcess $git.Source @('rev-parse', 'HEAD^') $RepositoryRoot
$subject = Invoke-CapturedProcess $git.Source @('log', '-1', '--format=%s') $RepositoryRoot
$status = Invoke-CapturedProcess $git.Source @('status', '--short', '--branch') $RepositoryRoot
$staged = Invoke-CapturedProcess $git.Source @('diff', '--cached', '--quiet') $RepositoryRoot
$unstaged = Invoke-CapturedProcess $git.Source @('diff', '--quiet') $RepositoryRoot
$diffCheck = Invoke-CapturedProcess $git.Source @('diff', '--check') $RepositoryRoot
if ($branch.exitCode -ne 0 -or $head.exitCode -ne 0 -or $parent.exitCode -ne 0 -or $subject.exitCode -ne 0 -or $status.exitCode -ne 0) { Stop-Closed 'BASELINE_GATE_FAILED' 'Git baseline inspection failed.' }
if ($branch.stdout.Trim() -ne $ExpectedBranch -or $head.stdout.Trim() -ne $ExpectedHead) { Stop-Closed 'BASELINE_GATE_FAILED' 'Branch or HEAD differs from the ET-103 Work Order baseline.' }
if ($staged.exitCode -ne 0 -or $unstaged.exitCode -ne 0 -or $diffCheck.exitCode -ne 0) { Stop-Closed 'BASELINE_GATE_FAILED' 'Tracked drift or whitespace errors are present; no remediation is permitted.' }

# Execution evidence writes begin only after immutable preconditions pass.
$EvidenceDirectory = Join-Path $EvidenceRoot ('context-b-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $EvidenceDirectory -ErrorAction Stop | Out-Null
Write-Evidence 'context.json' ([ordered]@{ timestampUtc = [DateTime]::UtcNow.ToString('o'); username = $identity.Name; sid = $identity.User.Value; nativeWindows = $true; powershellEdition = $PSVersionTable.PSEdition; powershellVersion = [string]$PSVersionTable.PSVersion; elevatedAdministrator = $isElevatedAdministrator; tclLibrary = $env:TCL_LIBRARY; tkLibrary = $env:TK_LIBRARY })
Write-Evidence 'repository-baseline.json' ([ordered]@{ repositoryRoot = $RepositoryRoot; branch = $branch.stdout.Trim(); head = $head.stdout.Trim(); parent = $parent.stdout.Trim(); subject = $subject.stdout.Trim(); status = $status.stdout; stagedDiffExitCode = $staged.exitCode; unstagedDiffExitCode = $unstaged.exitCode; diffCheckExitCode = $diffCheck.exitCode })
if (-not [string]::IsNullOrWhiteSpace($env:TCL_LIBRARY) -or -not [string]::IsNullOrWhiteSpace($env:TK_LIBRARY)) { Stop-Closed 'IDENTITY_GATE_FAILED' 'TCL_LIBRARY and TK_LIBRARY must both be unset.' }

# C. Isolation and protected-path preflight. Reparse points are inventoried but never followed.
if (Test-Path -LiteralPath $Target) { Stop-Closed 'MATERIALIZATION_GATE_FAILED' "Authorized target already exists: $Target" }
$ProtectedBefore = @('.et096', '.et098', '.et102' | ForEach-Object { Get-ProtectedTreeInventory $_ })
Write-Evidence 'protected-paths-before.json' $ProtectedBefore

# D. Bind the authoritative executable to the actual installed Python Install Manager package; py.exe is never consulted.
$managerCommand = Get-Command pymanager -CommandType Application -ErrorAction SilentlyContinue
if ($null -eq $managerCommand) { $genericAliasEvidence = $null } else { $genericAliasEvidence = (Resolve-Path -LiteralPath $managerCommand.Source -ErrorAction Stop).Path }
$managerPackage = Get-AppxPackage -Name $ExpectedPackageName -ErrorAction SilentlyContinue | Where-Object { $_.Publisher -eq $ExpectedPackagePublisher } | Select-Object -First 1
if ($null -eq $managerPackage) { Stop-Closed 'IDENTITY_GATE_FAILED' 'The expected Python Install Manager AppX package and publisher were not found.' }
$aliasRoot = Join-Path $env:LOCALAPPDATA 'Microsoft\WindowsApps'
$managerPath = Join-Path $aliasRoot (Join-Path $managerPackage.PackageFamilyName 'pymanager.exe')
if (-not (Test-Path -LiteralPath $managerPath -PathType Leaf)) { Stop-Closed 'IDENTITY_GATE_FAILED' 'The package-family-specific Python Install Manager App Execution Alias does not exist.' }
$managerVersion = Invoke-CapturedProcess $managerPath @('--version') $RepositoryRoot
if ($managerVersion.exitCode -ne 0) { Stop-Closed 'IDENTITY_GATE_FAILED' 'pymanager --version failed.' }
Write-Evidence 'pymanager-identity.json' ([ordered]@{ authoritativeExecutable = $managerPath; genericPymanagerResolution = $genericAliasEvidence; aliasRoot = $aliasRoot; aliasBinding = 'Authoritative executable is the package-family-specific WindowsApps alias derived from the verified PythonSoftwareFoundation.PythonManager package.'; packageFullName = $managerPackage.PackageFullName; packageFamilyName = $managerPackage.PackageFamilyName; publisher = $managerPackage.Publisher; installLocation = $managerPackage.InstallLocation; version = $managerVersion })

# E. Download official HTTP bytes once directly into the local evidence file, then parse and use that same file.
$LocalManifestPath = Join-Path $EvidenceDirectory 'verified-windows-3.14.7.json'
try {
    $webClient = New-Object Net.WebClient
    try { $webClient.DownloadFile($ManifestUri, $LocalManifestPath) } finally { $webClient.Dispose() }
    $manifestBytes = [IO.File]::ReadAllBytes($LocalManifestPath)
    $manifestHash = Get-Sha256Bytes $manifestBytes
    $manifest = ([Text.Encoding]::UTF8.GetString($manifestBytes) | ConvertFrom-Json -ErrorAction Stop)
    $selected = @($manifest.versions | Where-Object { $_.id -eq $PackageId })
} catch { Stop-Closed 'IDENTITY_GATE_FAILED' "Exact official manifest retrieval or parsing failed: $($_.Exception.Message)" }
if ($selected.Count -ne 1 -or $selected[0].'sort-version' -ne $ExpectedVersion -or $selected[0].url -ne $ExpectedPayloadUri -or $selected[0].hash.sha256 -ne $ExpectedPayloadSha256) { Stop-Closed 'IDENTITY_GATE_FAILED' 'The manifest does not contain the ET-103-pinned package identity and payload hash.' }
if ((Get-FileHash -LiteralPath $LocalManifestPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $manifestHash) { Stop-Closed 'IDENTITY_GATE_FAILED' 'Saved local manifest bytes do not match the verified retrieval hash.' }
Write-Evidence 'manifest-pin.json' ([ordered]@{ sourceUri = $ManifestUri; localVerifiedManifest = $LocalManifestPath; downloadedFileSha256 = $manifestHash; packageId = $PackageId; sortVersion = $selected[0].'sort-version'; payloadUri = $selected[0].url; expectedPayloadSha256 = $ExpectedPayloadSha256; limitation = 'No pre-execution full-document manifest SHA-256 is formally pinned; this run records the exact downloaded file bytes and validates the selected package fields before use.' })

# F. Read-only Registry and PATH snapshots before the one permitted materialization attempt.
$RegistryBefore = Get-RegistrySnapshot
Write-Evidence 'registry-before.json' $RegistryBefore
Set-Content -LiteralPath (Join-Path $EvidenceDirectory 'path-before.txt') -Value $PathBefore -Encoding UTF8 -NoNewline

# G. After this point, finally always captures Registry/PATH/protected-tree after evidence.
$materialization = $null
$attemptError = $null
$afterComparison = $null
try {
    $MaterializationAttempted = $true
    $materialization = Invoke-CapturedProcess $managerPath @('install', "--source=$LocalManifestPath", "--target=$Target", '--by-id', $PackageId) $RepositoryRoot
} catch {
    $attemptError = $_.Exception.Message
} finally {
    $afterComparison = Capture-InvariantSnapshots 'post-materialization'
}
Write-Evidence 'materialization-command.json' ([ordered]@{ filePath = $managerPath; arguments = @('install', "--source=$LocalManifestPath", "--target=$Target", '--by-id', $PackageId); result = $materialization; invocationException = $attemptError })
if ($null -ne $materialization) {
    Set-Content -LiteralPath (Join-Path $EvidenceDirectory 'materialization.stdout.txt') -Value $materialization.stdout -Encoding UTF8 -NoNewline
    Set-Content -LiteralPath (Join-Path $EvidenceDirectory 'materialization.stderr.txt') -Value $materialization.stderr -Encoding UTF8 -NoNewline
}
$executionFailure = $null
$finalComparison = $null
try {
    if (-not $AfterSnapshotCompleted) { throw 'Required post-materialization snapshots could not be completed.' }
    if ($null -ne $attemptError -or $null -eq $materialization -or $materialization.exitCode -ne 0) { throw 'pymanager materialization did not complete with exit code zero.' }
    if (-not $afterComparison.registryEqual -or -not $afterComparison.pathEqual -or -not $afterComparison.protectedPathsEqual) { throw 'Post-materialization invariant differs; no remediation is permitted.' }

    # H and I. Use only the exact target executable, never PATH resolution.
    $targetPython = Join-Path $Target 'python.exe'
    $targetEvidence = [ordered]@{ targetExists = Test-Path -LiteralPath $Target; pythonExists = Test-Path -LiteralPath $targetPython }
    Write-Evidence 'target-existence.json' $targetEvidence
    if (-not $targetEvidence.targetExists -or -not $targetEvidence.pythonExists) { throw 'The exact target or exact target python.exe is missing.' }
    $versionResult = Invoke-CapturedProcess $targetPython @('--version') $RepositoryRoot
    $identityCode = 'import json,platform,struct,sys; print(json.dumps({"version":sys.version.split()[0],"implementation":platform.python_implementation(),"architecture":struct.calcsize("P")*8,"executable":sys.executable,"prefix":sys.prefix,"base_prefix":sys.base_prefix}))'
    $runtimeIdentity = Invoke-CapturedProcess $targetPython @('-c', $identityCode) $RepositoryRoot
    Write-Evidence 'runtime-identity.json' ([ordered]@{ version = $versionResult; identity = $runtimeIdentity })
    if ($versionResult.exitCode -ne 0 -or $runtimeIdentity.exitCode -ne 0) { throw 'Exact target python identity command failed.' }
    $runtime = $runtimeIdentity.stdout | ConvertFrom-Json -ErrorAction Stop
    if ($runtime.version -ne $ExpectedVersion -or $runtime.implementation -ne 'CPython' -or $runtime.architecture -ne 64 -or ([IO.Path]::GetFullPath($runtime.executable) -ne [IO.Path]::GetFullPath($targetPython)) -or ([IO.Path]::GetFullPath($runtime.prefix) -ne [IO.Path]::GetFullPath($Target)) -or ([IO.Path]::GetFullPath($runtime.base_prefix) -ne [IO.Path]::GetFullPath($Target))) { throw 'Exact target identity does not match CPython 3.14.7 x64 isolated-target requirements.' }

    # J. Filesystem-only Tcl/Tk payload inspection. ET-103 predecessor evidence identifies Tcl/Tk 9, but no versioned path is assumed.
    $dllDirectory = Join-Path $Target 'DLLs'; $tclDirectory = Join-Path $Target 'tcl'
    $tclTkDlls = @()
    if (Test-Path -LiteralPath $dllDirectory) {
        $tclTkDlls = @(Get-ChildItem -LiteralPath $dllDirectory -File -Force | Where-Object { $_.Name -match '^(tcl|tk).+\.dll$' -or $_.Name -match '^tcl.+tk.+\.dll$' } | Sort-Object Name | ForEach-Object { [ordered]@{ name = $_.Name; length = $_.Length; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() } })
    }
    $tclTkScriptFiles = @()
    if (Test-Path -LiteralPath $tclDirectory) {
        $tclTkScriptFiles = @(Get-ChildItem -LiteralPath $tclDirectory -File -Recurse -Force | Where-Object { $_.Name -in @('init.tcl', 'tk.tcl') } | Sort-Object FullName | ForEach-Object { [ordered]@{ relativePath = $_.FullName.Substring($Target.Length).TrimStart('\\'); length = $_.Length; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() } })
    }
    $payload = [ordered]@{
        tkinterBinary = [ordered]@{ path = Join-Path $dllDirectory '_tkinter.pyd'; exists = Test-Path -LiteralPath (Join-Path $dllDirectory '_tkinter.pyd') }
        tclDirectory = [ordered]@{ path = $tclDirectory; exists = Test-Path -LiteralPath $tclDirectory }
        tclTkDlls = $tclTkDlls
        scriptFiles = $tclTkScriptFiles
        basis = 'ET-103 requires _tkinter.pyd, Tcl/Tk DLL, tcl tree, init.tcl, and tk.tcl presence inspection. ET-099 through ET-101 evidence identifies Tcl/Tk 9 / tcl90.dll / tcl9tk90.dll, so this inventory discovers actual names without assuming a Tcl 8.6 layout.'
    }
    Write-Evidence 'tcltk-payload-presence.json' $payload
} catch {
    $executionFailure = $_.Exception.Message
} finally {
    $finalComparison = Capture-InvariantSnapshots 'final'
}
if ($null -eq $finalComparison -or $finalComparison.captureErrors.Count -ne 0) { Stop-Closed 'MATERIALIZATION_GATE_FAILED' 'Final invariant snapshots could not be completed.' }
if ($null -ne $executionFailure) { Stop-Closed 'MATERIALIZATION_GATE_FAILED' $executionFailure }
if (-not $finalComparison.registryEqual) { Stop-Closed 'REGISTRY_INVARIANT_FAILED' 'Registry before/final snapshots differ; no revert is attempted.' }
if (-not $finalComparison.pathEqual -or -not $finalComparison.protectedPathsEqual) { Stop-Closed 'MATERIALIZATION_GATE_FAILED' 'PATH or protected-tree before/final invariant differs; no remediation is attempted.' }

Write-Evidence 'final-classification.json' ([ordered]@{ timestampUtc = [DateTime]::UtcNow.ToString('o'); classification = 'MATERIALIZATION_EVIDENCE_COMPLETE'; limitation = 'ET-103 performed payload inspection only; it did not import tkinter or initialize Tcl/Tk.'; materializationAttempted = $MaterializationAttempted; postMaterializationSnapshotCompleted = $AfterSnapshotCompleted; finalInvariantSnapshotCompleted = $true })
Write-Output "MATERIALIZATION_EVIDENCE_COMPLETE: evidence retained at $EvidenceDirectory"
exit 0
