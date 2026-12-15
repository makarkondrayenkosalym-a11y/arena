$ErrorActionPreference = "Stop"

$RepoRoot = Get-Location
$SourceDir = Join-Path $RepoRoot "source"
$ProjectDir = Join-Path $RepoRoot "project"
$ArchivePath = Join-Path $env:TEMP "Gladiators-Source-v0.2.1.tar.xz"

$Parts = Get-ChildItem -Path (Join-Path $SourceDir "archive.b64.part-*") -File | Sort-Object Name
if ($Parts.Count -ne 9) {
    throw "Expected 9 archive segments (aa through ai), found $($Parts.Count)."
}

$Builder = [System.Text.StringBuilder]::new()
foreach ($Part in $Parts) {
    [void]$Builder.Append((Get-Content -Raw -Encoding ascii $Part.FullName).Trim())
}

$Bytes = [Convert]::FromBase64String($Builder.ToString())
[System.IO.File]::WriteAllBytes($ArchivePath, $Bytes)
New-Item -ItemType Directory -Force -Path $ProjectDir | Out-Null

tar -xJf $ArchivePath -C $ProjectDir
if ($LASTEXITCODE -ne 0) {
    throw "tar failed to extract the source archive. Install a tar build with XZ support or use Git Bash."
}

Write-Host "Gladiators source restored to: $ProjectDir"
