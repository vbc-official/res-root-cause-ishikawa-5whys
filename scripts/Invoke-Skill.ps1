<#
.SYNOPSIS
PowerShell runner for standalone skill repository res-root-cause-ishikawa-5whys.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/res-root-cause-ishikawa-5whys'
)

$ErrorActionPreference = 'Stop'
$SkillId = '473'
$SkillSlug = 'res-root-cause-ishikawa-5whys'
$RepoUrl = 'https://github.com/vbc-official/res-root-cause-ishikawa-5whys.git'

$RequiredInputs = @(
    @{ Field = 'Problem Statement'; Detail = 'Specific, measurable defect, incident, or performance gap (what, where, when, magnitude).' },
    @{ Field = 'Incident Timeline & Evidence'; Detail = 'Logs, metrics, operator observations, or defect records.' },
    @{ Field = 'System Domain'; Detail = 'Software/SRE, manufacturing, service operations, or business process (selects Fishbone categories).' },
    @{ Field = 'Scope Boundary'; Detail = 'Whether corrective actions cover immediate containment, systemic fixes, or both.' }
)
$Checklist = @(
    'Measurable problem statement and containment summary.',
    'Structured Fishbone (Ishikawa) diagram across 6 categories.',
    'Evidence-backed 5-Whys chains for all validated contributing branches.',
    'Prioritized CAPA action plan with owners, deadlines, and verification checks.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis'
            Category = 'Research, Learning & Critical Thinking'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
