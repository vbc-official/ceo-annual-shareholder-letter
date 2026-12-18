<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-annual-shareholder-letter.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-annual-shareholder-letter'
)

$ErrorActionPreference = 'Stop'
$SkillId = '498'
$SkillSlug = 'ceo-annual-shareholder-letter'
$RepoUrl = 'https://github.com/vbc-official/ceo-annual-shareholder-letter.git'

$RequiredInputs = @(
    @{ Field = 'Số liệu tài chính & Vận hành cả năm'; Detail = 'Doanh thu, lợi nhuận, dòng tiền, số lượng khách hàng, chỉ số giữ chân và các cột mốc lớn.' },
    @{ Field = 'Top 3 thành tựu & Top 3 sai lầm/chưa đạt'; Detail = 'Những quyết định đúng đắn nhất và những bài học đắt giá nhất trong năm qua.' },
    @{ Field = 'Bối cảnh ngành & Chiến lược năm tới'; Detail = 'Xu hướng thị trường năm mới và 3-4 ưu tiên chiến lược trọng tâm (từ OGSM).' },
    @{ Field = 'Đối tượng nhận thư'; Detail = 'Viết bản chính cho Cổ đông/Nhà đầu tư, hay bản điều chỉnh phù hợp để gửi toàn thể Nhân viên và Đối tác chiến lược.' }
)
$Checklist = @(
    'Bản thảo hoàn chỉnh Thư gửi Cổ đông / Nhà đầu tư (đầy đủ số liệu tài chính & chiến lược).',
    'Phiên bản điều chỉnh gửi Toàn thể Nhân sự & Đối tác (bảo mật số liệu nhạy cảm).',
    'Bảng đối chiếu số liệu trong thư với Báo cáo tài chính năm.',
    'Kế hoạch phát hành (Email, Town Hall meeting, Báo cáo thường niên).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
