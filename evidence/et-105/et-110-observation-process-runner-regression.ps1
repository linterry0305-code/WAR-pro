[CmdletBinding()]
param([int]$Iterations = 10)

$ErrorActionPreference = 'Stop'

function Get-ShippedDefinitionsPrefix {
    param([string]$Path)
    $bytes = [IO.File]::ReadAllBytes($Path)
    if ($bytes.Length -lt 3 -or $bytes[0] -ne 0xEF -or $bytes[1] -ne 0xBB -or $bytes[2] -ne 0xBF) { throw ('REGRESSION_GATE_FAILED: ' + $Path + ' is not UTF-8 with BOM.') }
    $text = [Text.Encoding]::UTF8.GetString($bytes, 3, $bytes.Length - 3)
    $markerIndex = $text.IndexOf('# --- ET-109 DEFINITIONS END ---')
    if ($markerIndex -lt 0) { throw ('REGRESSION_GATE_FAILED: definitions marker not found in ' + $Path) }
    $definitionsText = $text.Substring(0, $markerIndex)
    $tempFile = [IO.Path]::GetTempFileName() + '.ps1'
    [IO.File]::WriteAllText($tempFile, $definitionsText, [Text.UTF8Encoding]::new($true))
    $parseErrors = $null
    [Management.Automation.Language.Parser]::ParseFile($tempFile, [ref]$null, [ref]$parseErrors) | Out-Null
    if ($parseErrors.Count -gt 0) { throw ('REGRESSION_GATE_FAILED: definitions prefix failed to parse: ' + ($parseErrors | Out-String)) }
    return [pscustomobject]@{
        tempFile = $tempFile
        fileSha256 = (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash
        definitionsSha256 = (Get-FileHash -LiteralPath $tempFile -Algorithm SHA256).Hash
        byteLength = $bytes.Length
    }
}

$repositoryRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$mainHelperPath = Join-Path $repositoryRoot 'evidence\et-105\run-native-context-b-local-configuration-observation.ps1'
$mainHelperBlob = '(recorded separately via git hash-object outside this harness to avoid native-command console codepage capture of the Chinese repository path)'

$prefix = Get-ShippedDefinitionsPrefix -Path $mainHelperPath
. $prefix.tempFile

$trustedExecutables = Get-TrustedObservationExecutablePaths
$processAllowlist = New-ObservationProcessAllowlist -TrustedExecutables $trustedExecutables

$commands = @(
    @{ Name = 'netsh winhttp show proxy'; FilePath = $trustedExecutables.'netsh.exe'; Arguments = @('winhttp', 'show', 'proxy') },
    @{ Name = 'ipconfig /all'; FilePath = $trustedExecutables.'ipconfig.exe'; Arguments = @('/all') },
    @{ Name = 'ipconfig /displaydns'; FilePath = $trustedExecutables.'ipconfig.exe'; Arguments = @('/displaydns') },
    @{ Name = 'sc query bits'; FilePath = $trustedExecutables.'sc.exe'; Arguments = @('query', 'bits') }
)

$results = New-Object System.Collections.Generic.List[object]
foreach ($command in $commands) {
    for ($i = 1; $i -le $Iterations; $i++) {
        $observation = Invoke-AllowedProcess -Name $command.Name -FilePath $command.FilePath -Arguments $command.Arguments
        $results.Add([pscustomobject]@{
            name = $observation.name
            iteration = $i
            exitCode = $observation.exitCode
            stdoutLength = $observation.stdout.Length
            stderrLength = $observation.stderr.Length
        })
    }
}

$summary = [pscustomobject]@{
    regression = 'ET-110 observation-phase process-runner regression'
    shippedMainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
    shippedMainHelperBlob = $mainHelperBlob
    shippedMainHelperFileSha256 = $prefix.fileSha256
    shippedMainHelperByteLength = $prefix.byteLength
    definitionsPrefixSha256 = $prefix.definitionsSha256
    iterationsPerCommand = $Iterations
    totalRuns = $results.Count
    allExitCodesZero = -not (@($results | Where-Object { $_.exitCode -ne 0 }).Count)
    allNonEmptyStdout = -not (@($results | Where-Object { $_.stdoutLength -eq 0 }).Count)
    hostSurvivedEntireRun = $true
    results = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 6
