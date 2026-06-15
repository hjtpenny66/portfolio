$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = Join-Path $root ".venv\Scripts\python.exe"
$app = Join-Path $root "Portfolio_Clean.py"
$appOut = Join-Path $root "app-out.log"
$appErr = Join-Path $root "app-err.log"
$tunnelOut = Join-Path $root "tunnel-out.log"
$tunnelErr = Join-Path $root "tunnel-err.log"

if (!(Test-Path $python)) {
    throw "Python virtual environment was not found at $python"
}

$existing = Get-NetTCPConnection -LocalPort 8550 -ErrorAction SilentlyContinue
if (!$existing) {
    Start-Process -FilePath $python -ArgumentList "`"$app`"" -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $appOut -RedirectStandardError $appErr
    Start-Sleep -Seconds 5
}

$sshArgs = @(
    "-o", "StrictHostKeyChecking=no",
    "-R", "80:localhost:8550",
    "nokey@localhost.run"
)

Start-Process -FilePath "ssh" -ArgumentList $sshArgs -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $tunnelOut -RedirectStandardError $tunnelErr
Start-Sleep -Seconds 6

$latestUrl = Select-String -Path $tunnelOut -Pattern "https://[a-z0-9]+\.lhr\.life" -AllMatches |
    Select-Object -Last 1 |
    ForEach-Object { $_.Matches.Value } |
    Select-Object -Last 1

if ($latestUrl) {
    Write-Host "Your public portfolio link is:"
    Write-Host $latestUrl
    Write-Host ""
    Write-Host "Keep this computer connected to the internet. Use stop_public_portfolio.ps1 when finished."
} else {
    Write-Host "Started the app/tunnel. If the link is not visible yet, open tunnel-out.log after a few seconds."
}
