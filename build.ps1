<#
build.ps1 - assemble the Simulated Flames for Embers XD package.

    build.ps1 [-Version X.Y.Z] [-OutRoot <folder>]

The version comes from the VERSION file (written by version-gate.ps1 - never by hand). The textures in data\ are made
by tools\build_textures.py from our own simulated campfire (see README.md); this script only copies them, so the
package is reproducible from the repo alone. The package lands in
"7. current test builds\Skyrim - Simulated Flames for Embers XD\Simulated Flames for Embers XD <version>\":

    textures\EmbersHD\mx_fireatlas06.dds             flame shapes (512x4096 strip, BC7)
    textures\EmbersHD\gradients\mx_gradflame01.dds   flame colour palette (512x128, BC3)
    README.txt, CHANGELOG.md
#>
param(
    [string]$Version,
    [string]$OutRoot
)
$ErrorActionPreference = 'Stop'
$repo = $PSScriptRoot
if (-not $Version) { $Version = (Get-Content -LiteralPath (Join-Path $repo 'VERSION') -Raw).Trim() }
if ($Version -notmatch '^\d+\.\d+\.\d+$') { throw "VERSION file holds '$Version', not X.Y.Z" }
if (-not $OutRoot) {
    $place = (& py -3 'D:\Claude output\.MD\resolvers\resolve.py' find stage-test-builds 2>$null | Select-Object -First 1)
    if (-not $place -or -not (Test-Path -LiteralPath $place.Trim())) { throw "role stage-test-builds did not resolve" }
    $OutRoot = Join-Path $place.Trim() 'Skyrim - Simulated Flames for Embers XD'
}
$pkg = Join-Path $OutRoot "Simulated Flames for Embers XD $Version"
if (Test-Path -LiteralPath $pkg) { Remove-Item -LiteralPath $pkg -Recurse -Force }
New-Item -ItemType Directory -Force -Path $pkg | Out-Null

$files = @('textures\EmbersHD\mx_fireatlas06.dds', 'textures\EmbersHD\gradients\mx_gradflame01.dds')
foreach ($f in $files) {
    $src = Join-Path (Join-Path $repo 'data') $f
    if (-not (Test-Path -LiteralPath $src)) { throw "missing $src - run tools\build_textures.py first" }
    $dst = Join-Path $pkg $f
    New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null
    Copy-Item -LiteralPath $src -Destination $dst
}
$readme = (Get-Content -LiteralPath (Join-Path $repo 'README.md') -Raw) -replace '\{VERSION\}', $Version
Set-Content -LiteralPath (Join-Path $pkg 'README.txt') -Value $readme -Encoding utf8
Copy-Item -LiteralPath (Join-Path $repo 'CHANGELOG.md') -Destination $pkg
Get-ChildItem -LiteralPath $pkg -Recurse -File | ForEach-Object { '{0,10}  {1}' -f $_.Length, $_.FullName.Substring($pkg.Length + 1) }
"PACKAGE $pkg"
exit 0
