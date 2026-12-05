# GUI smoke test: start Bar, wait for its main window, screenshot it, close it.
#   powershell -ExecutionPolicy Bypass -File tools\smoke_gui.ps1 [-Exe build\debug\bin\Bar.exe] [-Out shot.png]
# Exit code 0 = window appeared with the expected title.
param(
    [string] $Exe = 'build\debug\bin\Bar.exe',
    [string] $Out = "$env:TEMP\bar_smoke.png",
    [int] $TimeoutSec = 15
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System; using System.Runtime.InteropServices;
public static class BarWin {
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint flags);
}
'@
$p = Start-Process $Exe -PassThru
try {
    $deadline = (Get-Date).AddSeconds($TimeoutSec)
    do { Start-Sleep -Milliseconds 300; $p.Refresh() } until ($p.HasExited -or $p.MainWindowTitle -or (Get-Date) -gt $deadline)
    if ($p.HasExited) { Write-Host "Bar exited early (code $($p.ExitCode))"; exit 2 }
    if (-not $p.MainWindowTitle) { Write-Host 'No main window within timeout'; exit 3 }
    Start-Sleep -Milliseconds 800   # let the first frame paint
    $r = New-Object BarWin+RECT
    [void][BarWin]::GetWindowRect($p.MainWindowHandle, [ref]$r)
    $bmp = New-Object System.Drawing.Bitmap ([int]($r.Right - $r.Left)), ([int]($r.Bottom - $r.Top))
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $dc = $g.GetHdc(); [void][BarWin]::PrintWindow($p.MainWindowHandle, $dc, 2); $g.ReleaseHdc($dc)
    $bmp.Save($Out); $g.Dispose(); $bmp.Dispose()
    Write-Host "OK title='$($p.MainWindowTitle)' screenshot=$Out"
    if ($p.MainWindowTitle -notlike 'Bar *') { exit 4 }
}
finally {
    if (-not $p.HasExited) { [void]$p.CloseMainWindow(); Start-Sleep -Seconds 1; if (-not $p.HasExited) { $p.Kill() } }
}
