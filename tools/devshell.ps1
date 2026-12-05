# Dot-source this to get an x64 MSVC developer environment in the current PowerShell:
#   . .\tools\devshell.ps1
# Locates the newest Visual Studio with the C++ toolset via vswhere, enters its dev shell and
# adds the bundled LLVM tools (clang-format, clang-tidy) and our vcpkg to PATH.
$ErrorActionPreference = 'Stop'
$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
$vs = & $vswhere -latest -prerelease -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath
if (-not $vs) { throw 'Visual Studio with the C++ x64 toolset not found' }
$env:PATH = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer;$env:PATH"   # vsdevcmd needs vswhere on PATH
Import-Module "$vs\Common7\Tools\Microsoft.VisualStudio.DevShell.dll"
Enter-VsDevShell -VsInstallPath $vs -SkipAutomaticLocation -DevCmdArguments '-arch=x64 -host_arch=x64' | Out-Null
$env:PATH = "$vs\VC\Tools\Llvm\x64\bin;$env:PATH"
# Project-owned vcpkg clone (short path, pinned baseline) overrides the VS-bundled one.
$repoVcpkg = Join-Path (Split-Path $PSScriptRoot -Parent) '..\vcpkg'
$repoVcpkg = [System.IO.Path]::GetFullPath($repoVcpkg)
if (Test-Path "$repoVcpkg\vcpkg.exe") { $env:VCPKG_ROOT = $repoVcpkg; $env:PATH = "$repoVcpkg;$env:PATH" }
Write-Host "Dev shell ready: $vs | VCPKG_ROOT=$env:VCPKG_ROOT"
