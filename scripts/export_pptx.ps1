# Xuất một tệp .pptx ra PDF và (tùy chọn) ảnh PNG từng slide bằng PowerPoint COM.
#   powershell -ExecutionPolicy Bypass -File scripts/export_pptx.ps1 -Pptx report/x.pptx [-Pdf report/x.pdf] [-PngDir dir]
param(
    [Parameter(Mandatory = $true)][string]$Pptx,
    [string]$Pdf = "",
    [string]$PngDir = "",
    [int]$Width = 1600
)
$ErrorActionPreference = "Stop"
$pptxPath = (Resolve-Path $Pptx).Path
$app = New-Object -ComObject PowerPoint.Application
try {
    # Mở chỉ đọc, không cửa sổ: ReadOnly=1, Untitled=0, WithWindow=0
    $presentation = $app.Presentations.Open($pptxPath, 1, 0, 0)
    try {
        if ($Pdf -ne "") {
            $pdfPath = [System.IO.Path]::GetFullPath($Pdf)
            $presentation.SaveAs($pdfPath, 32)  # ppSaveAsPDF
            Write-Output "PDF: $pdfPath"
        }
        if ($PngDir -ne "") {
            $dir = [System.IO.Path]::GetFullPath($PngDir)
            New-Item -ItemType Directory -Force -Path $dir | Out-Null
            $height = [int]($Width * $presentation.PageSetup.SlideHeight / $presentation.PageSetup.SlideWidth)
            foreach ($slide in $presentation.Slides) {
                $file = Join-Path $dir ("slide_{0:D2}.png" -f $slide.SlideIndex)
                $slide.Export($file, "PNG", $Width, $height)
            }
            Write-Output "PNG: $dir ($($presentation.Slides.Count) slide)"
        }
    }
    finally {
        $presentation.Close()
    }
}
finally {
    $app.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
