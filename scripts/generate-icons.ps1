Add-Type -AssemblyName System.Drawing

function New-Icon($path, [int]$size) {
    $bmp = New-Object System.Drawing.Bitmap $size, $size
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit

    $bg = New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml("#0a0a0a"))
    $g.FillRectangle($bg, 0, 0, $size, $size)

    $pad = [int]($size * 0.094)
    $tile = New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml("#7c3aed"))
    $rect = New-Object System.Drawing.Rectangle $pad, $pad, ($size - 2 * $pad), ($size - 2 * $pad)
    $g.FillRectangle($tile, $rect)

    $fontSize = [int]($size * 0.55)
    $font = New-Object System.Drawing.Font "Segoe UI", $fontSize, ([System.Drawing.FontStyle]::Bold), ([System.Drawing.GraphicsUnit]::Pixel)
    $fg = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::White)
    $sf = New-Object System.Drawing.StringFormat
    $sf.Alignment = [System.Drawing.StringAlignment]::Center
    $sf.LineAlignment = [System.Drawing.StringAlignment]::Center
    $textRect = New-Object System.Drawing.RectangleF 0, ([single]($size * -0.02)), ([single]$size), ([single]$size)
    $g.DrawString("E", $font, $fg, $textRect, $sf)

    $g.Dispose()
    $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose()
}

$dir = Join-Path $PSScriptRoot "..\public"
$dir = (Resolve-Path $dir).Path

New-Icon (Join-Path $dir "icon-192.png") 192
New-Icon (Join-Path $dir "icon-512.png") 512
New-Icon (Join-Path $dir "apple-touch-icon.png") 180
New-Icon (Join-Path $dir "favicon.png") 32

Write-Host "Icons generated in $dir"
