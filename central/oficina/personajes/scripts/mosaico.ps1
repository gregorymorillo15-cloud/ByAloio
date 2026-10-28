# Junta varias fotos en una cuadrícula sobre fondo claro.
# Uso: powershell -File mosaico.ps1 -Salida <png> -Columnas 3 -Ancho 400 -Alto 400 -Fotos a.png,b.png,...
param([string]$Salida, [int]$Columnas = 2, [int]$Ancho = 450, [int]$Alto = 450, [string[]]$Fotos)
Add-Type -AssemblyName System.Drawing
$Fotos = @($Fotos | ForEach-Object { $_ -split ',' } | Where-Object { $_ })
$filas = [math]::Ceiling($Fotos.Count / $Columnas)
$lienzo = New-Object System.Drawing.Bitmap ($Columnas * $Ancho), ($filas * $Alto)
$g = [System.Drawing.Graphics]::FromImage($lienzo)
$g.Clear([System.Drawing.Color]::FromArgb(236, 236, 238))
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
for ($i = 0; $i -lt $Fotos.Count; $i++) {
    $img = [System.Drawing.Image]::FromFile($Fotos[$i])
    $esc = [math]::Min($Ancho / $img.Width, $Alto / $img.Height)
    $w = [int]($img.Width * $esc); $h = [int]($img.Height * $esc)
    $x = ($i % $Columnas) * $Ancho + [int](($Ancho - $w) / 2)
    $y = [math]::Floor($i / $Columnas) * $Alto + [int](($Alto - $h) / 2)
    $g.DrawImage($img, $x, $y, $w, $h)
    $img.Dispose()
}
$lienzo.Save($Salida, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $lienzo.Dispose()
