# 获取当前用户信息的PowerShell脚本

# 获取当前用户名
$username = $env:USERNAME

# 获取用户域信息
$userDomain = $env:USERDOMAIN

# 获取完整的用户标识
$fullName = whoami

# 获取用户的主目录
$userProfile = $env:USERPROFILE

# 获取计算机名称
$computerName = $env:COMPUTERNAME

# 获取操作系统信息
$osInfo = Get-CimInstance -ClassName Win32_OperatingSystem | Select-Object Caption, Version

# 获取当前用户的SID
try {
    $userSid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
} catch {
    $userSid = "无法获取SID"
}

# 获取当前用户所属的组
try {
    $userGroups = whoami /groups
} catch {
    $userGroups = "无法获取组信息"
}

# 显示收集到的信息
Write-Host "========== 当前用户信息 ==========" -ForegroundColor Green
Write-Host "用户名: $username"
Write-Host "用户域: $userDomain"
Write-Host "完整用户标识: $fullName"
Write-Host "用户主目录: $userProfile"
Write-Host "计算机名称: $computerName"
Write-Host "操作系统: $($osInfo.Caption)"
Write-Host "系统版本: $($osInfo.Version)"
Write-Host "用户SID: $userSid"
Write-Host "==================================" -ForegroundColor Green

Write-Host "`n用户所属组信息:" -ForegroundColor Yellow
$userGroups