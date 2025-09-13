# Comprehensive PowerShell script to output current date and time in various formats

Write-Host "=== Current Date and Time Information ===" -ForegroundColor Green
Write-Host ""

# Get the current date and time
$currentDateTime = Get-Date

# Display in default format
Write-Host "Default format:" -ForegroundColor Yellow
Write-Host $currentDateTime
Write-Host ""

# Display in custom formats
Write-Host "Custom formats:" -ForegroundColor Yellow
Write-Host "MM/dd/yyyy: $($currentDateTime.ToString('MM/dd/yyyy'))"
Write-Host "dddd, MMMM dd, yyyy: $($currentDateTime.ToString('dddd, MMMM dd, yyyy'))"
Write-Host "yyyy-MM-dd HH:mm:ss: $($currentDateTime.ToString('yyyy-MM-dd HH:mm:ss'))"
Write-Host ""

# Display UTC time
Write-Host "UTC time:" -ForegroundColor Yellow
Write-Host $(Get-Date).ToUniversalTime()
Write-Host ""

# Display individual components
Write-Host "Individual components:" -ForegroundColor Yellow
Write-Host "Year: $($currentDateTime.Year)"
Write-Host "Month: $($currentDateTime.Month)"
Write-Host "Day: $($currentDateTime.Day)"
Write-Host "Hour: $($currentDateTime.Hour)"
Write-Host "Minute: $($currentDateTime.Minute)"
Write-Host "Second: $($currentDateTime.Second)"