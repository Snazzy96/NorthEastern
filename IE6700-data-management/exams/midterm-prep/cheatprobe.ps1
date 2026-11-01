# Real page count + page PNGs for a cheat-sheet docx, via VISIBLE Word (pops a Word window; warn Alex first).
# Usage: powershell -ExecutionPolicy Bypass -File cheatprobe.ps1 [path\to\sheet.docx]
# Output: $env:TEMP\cheatprobe\cheatprobe.log ("pages N") + p01.png ... (Read them to eyeball). Works on a COPY, never the original.
param([string]$Src = "$PSScriptRoot\14-cheat-sheet-v2.docx")
$ErrorActionPreference = "Stop"
$sp = Join-Path $env:TEMP "cheatprobe"
$copy = Join-Path $sp "cheatprobe.docx"
$log = Join-Path $sp "cheatprobe.log"
$outDir = Join-Path $sp "cheatpages"
New-Item -ItemType Directory -Force $outDir | Out-Null
Get-ChildItem $outDir -Filter *.png | Remove-Item -Force
Copy-Item $Src $copy -Force
"start $(Get-Date) src=$Src" | Out-File $log -Encoding utf8
$word = New-Object -ComObject Word.Application
$word.Visible = $true
$word.DisplayAlerts = 0
$doc = $word.Documents.Open($copy, $false, $true, $false)
$doc.Repaginate()
$pages = $doc.ComputeStatistics(2)
"pages $pages" | Out-File $log -Append -Encoding utf8
Add-Type -AssemblyName System.Drawing
for ($i = 1; $i -le $pages; $i++) {
  $pg = $doc.ActiveWindow.Panes(1).Pages($i)
  $bits = $pg.EnhMetaFileBits
  $ms = New-Object System.IO.MemoryStream(,$bits)
  $img = [System.Drawing.Image]::FromStream($ms)
  $w = [int]($img.Width / 2.2); $h = [int]($img.Height / 2.2)
  if ($w -lt 600) { $w = [int]$img.Width; $h = [int]$img.Height }
  $bmp = New-Object System.Drawing.Bitmap($w, $h)
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.Clear([System.Drawing.Color]::White)
  $g.DrawImage($img, 0, 0, $w, $h)
  $bmp.Save((Join-Path $outDir ("p{0:D2}.png" -f $i)), [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose(); $img.Dispose()
  "rendered $i ($w x $h)" | Out-File $log -Append -Encoding utf8
}
$doc.Close($false)
$word.Quit()
"done $(Get-Date)" | Out-File $log -Append -Encoding utf8
