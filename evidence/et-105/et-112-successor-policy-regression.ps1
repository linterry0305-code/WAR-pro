[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$certificatePath = Join-Path $root 'evidence\et-105\execution-authority-certificate-et-112.json'
$certificate = Get-Content -LiteralPath $certificatePath -Raw | ConvertFrom-Json

if ($certificate.schema -cne 'ET-112-successor-policy/v1' -or $certificate.mergeCommitsAllowed -ne $false) { throw 'REGRESSION_FAILED: invalid certificate envelope.' }
$templates = @($certificate.successorTemplates)
if ($templates.Count -ne 3) { throw 'REGRESSION_FAILED: successor template count is not three.' }
$expectedCounts = @(1, 6, 1)
for ($i = 0; $i -lt 3; $i++) {
    $template = $templates[$i]
    if ($template.ordinal -ne ($i + 1) -or @($template.paths).Count -ne $expectedCounts[$i] -or $template.status -cne 'A' -or $template.mode -cne '100644') { throw 'REGRESSION_FAILED: ordinal template is malformed.' }
    if (@($template.paths | Select-Object -Unique).Count -ne @($template.paths).Count) { throw 'REGRESSION_FAILED: ordinal template contains duplicate paths.' }
}
if ($templates[0].requiredVerdict -cne 'Approved|Approved with Observation' -or $null -ne $templates[1].requiredVerdict -or $null -ne $templates[2].requiredVerdict) { throw 'REGRESSION_FAILED: verdict gate is malformed.' }

[pscustomobject]@{
    regression = 'ET-112 deterministic successor-policy shape'
    allCasesPass = $true
    ordinalPathCounts = $expectedCounts
    verdictGate = $templates[0].requiredVerdict
    outboundNetworkRequestsIntentionallyIssued = $false
    et105ObservationCommandsExecuted = $false
    formalRepositoryModified = $false
} | ConvertTo-Json -Depth 4
