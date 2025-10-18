# PowerShell script to build NSIS installer on Windows runner
param(
  [string]$DistDir = "dist",
  [string]$OutputDir = "dist-installer"
)

if (-not (Test-Path $DistDir)) { Write-Error "Dist directory not found: $DistDir"; exit 1 }

# Ensure makensis is installed (CI workflow installs choco nsis)
$nsisScript = Join-Path $PSScriptRoot "installer.nsi"
Copy-Item (Join-Path $PSScriptRoot "..\..\dist\epub2pdf.exe") -Destination (Join-Path $PSScriptRoot "$PSScriptRoot\epub2pdf.exe") -Force

# Call makensis
& makensis $nsisScript

if (Test-Path "epub2pdf-installer.exe") {
  New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
  Move-Item epub2pdf-installer.exe (Join-Path $OutputDir "epub2pdf-installer.exe") -Force
}
