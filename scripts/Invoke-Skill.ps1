<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-pit-capital-dividend-withholding.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-pit-capital-dividend-withholding'
)

$ErrorActionPreference = 'Stop'
$SkillId = '042'
$SkillSlug = 'tax-pit-capital-dividend-withholding'
$RepoUrl = 'https://github.com/vbc-official/tax-pit-capital-dividend-withholding.git'

$RequiredInputs = @(
    @{ Field = 'Loại giao dịch vốn'; Detail = 'Chia cổ tức/lợi nhuận bằng tiền, chia cổ tức bằng cổ phiếu, trả lãi vay cá nhân hay chuyển nhượng vốn.' },
    @{ Field = 'Nghị quyết ĐHĐCĐ / HĐTV'; Detail = 'Quyết định chia cổ tức/lợi nhuận, ngày chi trả thực tế và danh sách cá nhân thụ hưởng.' },
    @{ Field = 'Hợp đồng chuyển nhượng vốn'; Detail = 'Giá chuyển nhượng, giá vốn ban đầu (theo sổ sách/giấy chứng nhận góp vốn) và chi phí chuyển nhượng hợp lệ.' },
    @{ Field = 'Trạng thái cư trú & loại hình DN'; Detail = 'Cá nhân cư trú hay không cư trú; Công ty TNHH 1TV hay 2TV trở lên / Công ty cổ phần.' }
)
$Checklist = @(
    'Bảng tính khấu trừ thuế TNCN 5% đầu tư vốn (cổ tức/lãi vay) và Tờ khai 06/TNCN.',
    'Hồ sơ kê khai chuyển nhượng vốn Mẫu 04/CNV-TNCN (kèm hợp đồng và chứng từ chứng minh giá vốn).',
    'Giấy nộp tiền NSNN đúng tiểu mục (1004 cho đầu tư vốn, 1005 cho chuyển nhượng vốn).',
    'Chứng từ khấu trừ thuế TNCN điện tử (nếu cá nhân yêu cầu).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
