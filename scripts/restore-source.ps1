$ErrorActionPreference = "Stop"

$RepoRoot = Get-Location
$SourceDir = Join-Path $RepoRoot "source"
$ProjectDir = Join-Path $RepoRoot "project"
$ArchivePath = Join-Path $env:TEMP "Gladiators-Source-v0.2.2.tar.xz"

$Parts = Get-ChildItem -Path (Join-Path $SourceDir "archive.b64.part-*") -File | Sort-Object Name
if ($Parts.Count -ne 13) {
    throw "Expected 13 archive segments (aa, ab, ab1 through ab5, ac through ah), found $($Parts.Count)."
}

$Builder = [System.Text.StringBuilder]::new()
foreach ($Part in $Parts) {
    [void]$Builder.Append((Get-Content -Raw -Encoding ascii $Part.FullName).Trim())
}

$Bytes = [Convert]::FromBase64String($Builder.ToString())
$ActualHash = [Convert]::ToHexString([System.Security.Cryptography.SHA256]::HashData($Bytes)).ToLowerInvariant()
$ExpectedHash = "39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff"
if ($ActualHash -ne $ExpectedHash) { throw "Source archive SHA-256 mismatch: $ActualHash" }
[System.IO.File]::WriteAllBytes($ArchivePath, $Bytes)
New-Item -ItemType Directory -Force -Path $ProjectDir | Out-Null

tar -xJf $ArchivePath -C $ProjectDir
if ($LASTEXITCODE -ne 0) {
    throw "tar failed to extract the source archive. Install a tar build with XZ support or use Git Bash."
}

$PatchScript = Join-Path $RepoRoot "patches/apply_v024_patch.py"
python $PatchScript $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.2.4 source patch failed." }
$PatchScriptV025 = Join-Path $RepoRoot "patches/apply_v025_patch.py"
python $PatchScriptV025 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.2.5 source patch failed." }
$PatchScriptV026 = Join-Path $RepoRoot "patches/apply_v026_patch.py"
python $PatchScriptV026 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.2.6 source patch failed." }
$PatchScriptV030 = Join-Path $RepoRoot "patches/apply_v030_patch.py"
python $PatchScriptV030 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.3.0 source bundle restore failed." }
$PatchScriptV030A = Join-Path $RepoRoot "patches/apply_v030a_patch.py"
python $PatchScriptV030A $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.3.0 follow-up patch failed." }
$PatchScriptV040 = Join-Path $RepoRoot "patches/apply_v040_patch.py"
python $PatchScriptV040 $ProjectDir $RepoRoot
if ($LASTEXITCODE -ne 0) { throw "v0.4.0 weapons patch failed." }
$PatchScriptV041 = Join-Path $RepoRoot "patches/apply_v041_patch.py"
python $PatchScriptV041 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.1 arena/shop patch failed." }
$PatchScriptV041A = Join-Path $RepoRoot "patches/apply_v041a_compilefix.py"
python $PatchScriptV041A $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.1 compile compatibility patch failed." }
$PatchScriptV042 = Join-Path $RepoRoot "patches/apply_v042_patch.py"
python $PatchScriptV042 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.2 arena lifecycle patch failed." }
$PatchScriptV042B = Join-Path $RepoRoot "patches/apply_v042b_validator_fix.py"
python $PatchScriptV042B $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.2 validator fix failed." }
$PatchScriptV043 = Join-Path $RepoRoot "patches/apply_v043_patch.py"
python $PatchScriptV043 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.3 weapon pose/creative tab patch failed." }
$PatchScriptV044 = Join-Path $RepoRoot "patches/apply_v044_patch.py"
python $PatchScriptV044 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.4 spawn/shop patch failed." }
$PatchScriptV045 = Join-Path $RepoRoot "patches/apply_v045_patch.py"
python $PatchScriptV045 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.5 held pose patch failed." }
$PatchScriptV046 = Join-Path $RepoRoot "patches/apply_v046_patch.py"
python $PatchScriptV046 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.6 weapon/shop patch failed." }
$PatchScriptV047 = Join-Path $RepoRoot "patches/apply_v047_patch.py"
python $PatchScriptV047 $ProjectDir
if ($LASTEXITCODE -ne 0) { throw "v0.4.7 staged reinforcement patch failed." }
python (Join-Path $ProjectDir "tools/validate_assets.py")
if ($LASTEXITCODE -ne 0) { throw "Asset validation failed." }
python (Join-Path $ProjectDir "tools/validate_arena_features.py")
if ($LASTEXITCODE -ne 0) { throw "Asset validation failed." }

Write-Host "Gladiators v0.4.7 source restored to: $ProjectDir"
