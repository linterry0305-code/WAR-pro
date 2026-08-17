[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$pattern = '\A<!-- successor-policy-canonical-verdict/v1\r?\ndocument-type: organization-independent-review\r?\nverdict: (?<verdict>Approved|Approved with Observation|Rejected|STOP)\r?\n-->(?:\r?\n|\z)'

function Test-CanonicalVerdict {
    param([string]$Content, [bool]$ExpectedPass, [string]$ExpectedVerdict)
    $headerMarkers = [regex]::Matches($Content, '(?m)^<!-- successor-policy-canonical-verdict/v1\r?$')
    $matched = $headerMarkers.Count -eq 1 -and $Content -cmatch $pattern
    if ($matched -ne $ExpectedPass) { throw 'REGRESSION_FAILED: canonical verdict acceptance mismatch.' }
    if ($ExpectedPass -and $Matches['verdict'] -cne $ExpectedVerdict) { throw 'REGRESSION_FAILED: canonical verdict value mismatch.' }
}

function Test-ReconciliationAuthorization {
    param([string]$Content, [bool]$ExpectedAuthorized)
    $headerMarkers = [regex]::Matches($Content, '(?m)^<!-- successor-policy-canonical-verdict/v1\r?$')
    $matched = $headerMarkers.Count -eq 1 -and $Content -cmatch $pattern
    $authorized = $matched -and $Matches['verdict'] -cmatch '^(Approved|Approved with Observation)$'
    if ($authorized -ne $ExpectedAuthorized) { throw 'REGRESSION_FAILED: reconciliation authorization mismatch.' }
}

$approved = "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Approved`n-->"
$approvedWithObservation = "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Approved with Observation`n-->"
$rejected = "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Rejected`n-->"
$stop = "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: STOP`n-->"
Test-CanonicalVerdict $approved $true 'Approved'
Test-CanonicalVerdict $approvedWithObservation $true 'Approved with Observation'
Test-CanonicalVerdict $rejected $true 'Rejected'
Test-CanonicalVerdict $stop $true 'STOP'
Test-ReconciliationAuthorization $approved $true
Test-ReconciliationAuthorization $approvedWithObservation $true
Test-ReconciliationAuthorization $rejected $false
Test-ReconciliationAuthorization $stop $false
Test-ReconciliationAuthorization ($approved + "`nQuoted example: <!-- successor-policy-verdict: Approved -->") $true

foreach ($content in @(
    '<!-- successor-policy-verdict: Approved -->',
    'Example: <!-- successor-policy-verdict: Approved -->',
    '```text`n<!-- successor-policy-verdict: Approved -->`n```',
    '> <!-- successor-policy-verdict: Approved -->',
    'The verdict is not <!-- successor-policy-verdict: Approved -->',
    "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: approved`n-->",
    "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review `nverdict: Approved`n-->",
    "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Approved `n-->",
    "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Approved`nverdict: Approved`n-->",
    "<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Approvedly`n-->",
    ($approved + "`n<!-- successor-policy-canonical-verdict/v1`ndocument-type: organization-independent-review`nverdict: Approved`n-->")
)) { Test-CanonicalVerdict $content $false ''; Test-ReconciliationAuthorization $content $false }

$workingTreeContent = $rejected
$committedBlobContent = $approved
Test-CanonicalVerdict $committedBlobContent $true 'Approved'
if ($workingTreeContent -ceq $committedBlobContent) { throw 'REGRESSION_FAILED: committed-blob precedence fixture is invalid.' }

$root = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
foreach ($helperPath in @('evidence\et-105\run-native-context-b-local-configuration-observation.ps1', 'evidence\et-105\run-native-context-b-pre-observation-diagnostic.ps1')) {
    $helper = Get-Content -LiteralPath (Join-Path $root $helperPath) -Raw
    if ($helper -notmatch "git show review verdict" -or $helper -notmatch "Get-CanonicalSuccessorPolicyVerdict") { throw 'REGRESSION_FAILED: helper does not bind committed-object canonical parsing.' }
}

'ET-113 canonical verdict regression passed.'
