$connections = Get-NetTCPConnection -LocalPort 8550 -ErrorAction SilentlyContinue

foreach ($connection in $connections) {
    Stop-Process -Id $connection.OwningProcess -Force -ErrorAction SilentlyContinue
}

Get-Process ssh -ErrorAction SilentlyContinue |
    Where-Object { $_.Path -like "*\OpenSSH\ssh.exe" -or $_.ProcessName -eq "ssh" } |
    Stop-Process -Force -ErrorAction SilentlyContinue

Write-Host "Portfolio app and localhost.run tunnel stopped."
