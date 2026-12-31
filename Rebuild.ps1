<#
.SYNOPSIS
Rebuild the local Liars at a Funeral files from the saved model and geometry.
.DESCRIPTION
Quick makes the standalone HTML using deck.json, platform.json, skins.json and the saved poster.
Study also regenerates skin coordinates from skinlayout.py, renders in Edge,
updates the stills and the stick list, then assembles the shop PDF.
Full does all of the above and re-encodes the guided MP4.
Run from a clean working tree. Generated files are replaced after a successful run.
The original plans are never opened. A rebuild never commits or pushes anything.
.EXAMPLE
.\Rebuild.ps1 -Target Quick
.EXAMPLE
.\Rebuild.ps1 -Target Study
.EXAMPLE
.\Rebuild.ps1 -Target Full
#>
[CmdletBinding()]
param(
    [ValidateSet('Quick','Study','Full')]
    [string]$Target = 'Quick',
    [string]$CacheRoot = (Join-Path $env:TEMP 'LAAF-build'),
    [string]$PythonExe
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

function Invoke-LAAFCommand {
    param([string]$Program,[string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Program exited with code $LASTEXITCODE while running $($Arguments -join ' ')"
    }
}

$repo = $PSScriptRoot
$work = Join-Path $repo 'work'
$runtime = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies'
$node = (Get-Command node.exe -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
Invoke-LAAFCommand $node @('-e',"if (Number(process.versions.node.split('.')[0]) < 20) throw Error('Node 20 or newer required')")
$common = @('build.cjs','model.tpl','deck.json','layout.json','platform.json','skins.json','house.jpg')
$study = @('package.json','package-lock.json','test.cjs','movie.cjs','dispo.py','skinlayout.py',
           'platformlayout.py','platform.py','layout.py','flatangles.json','recovery.py','skinpdf.py','skinpages.py','walls.py','final.py')
$inputs = $common
if ($Target -ne 'Quick') {
    $inputs += $study
    foreach ($font in 'segoeui','segoeuib','consola','georgia') {
        if (!(Test-Path -LiteralPath "C:\Windows\Fonts\$font.ttf" -PathType Leaf)) {
            throw "Windows font $font.ttf is needed by the drawing scripts."
        }
    }
}
foreach ($file in $inputs) {
    if (!(Test-Path -LiteralPath (Join-Path $work $file) -PathType Leaf)) { throw "Missing work/$file" }
}

# Different checkouts and dependency revisions use separate staging folders.
$digest = [Security.Cryptography.SHA256]::Create()
try { $key = [BitConverter]::ToString($digest.ComputeHash([Text.Encoding]::UTF8.GetBytes($repo))).Replace('-','').Substring(0,12) }
finally { $digest.Dispose() }
$bank = Join-Path ([IO.Path]::GetFullPath($CacheRoot)) $key
$stage = Join-Path $bank 'quick'
if ($Target -ne 'Quick') {
    $lockHash = (Get-FileHash -LiteralPath (Join-Path $work 'package-lock.json')).Hash.Substring(0,12)
    $stage = Join-Path $bank "render-$lockHash"
}
$jobs = Join-Path $stage 'work'
$out = Join-Path $stage 'outputs'
foreach ($path in $jobs,$out) { [void][IO.Directory]::CreateDirectory($path) }
$guard = [IO.File]::Open((Join-Path $bank 'running.lock'), 'OpenOrCreate', 'ReadWrite', 'None')
$previousUtf8 = $env:PYTHONUTF8
$previousOptimize = $env:PYTHONOPTIMIZE
Push-Location -LiteralPath $stage
try {
    Write-Host "Building $Target in $stage"
    foreach ($file in $inputs) { Copy-Item -LiteralPath (Join-Path $work $file) -Destination $jobs -Force }
    $deliver = @('outputs/Liars-Set-Walkthrough.html')
    $env:PYTHONUTF8 = '1'
    $env:PYTHONOPTIMIZE = '0'
    if ($Target -eq 'Quick') {
        $three = Join-Path $jobs 'node_modules\three'
        [void][IO.Directory]::CreateDirectory((Join-Path $three 'build'))
        foreach ($file in 'LICENSE','build\three.min.js') {
            Copy-Item -LiteralPath (Join-Path $repo "vendor\three\$file") -Destination (Join-Path $three $file) -Force
        }
    } else {
        # Never run npm ci in the synced project or change the global Python.
        if (!(Test-Path -LiteralPath (Join-Path $jobs '.installed'))) {
            $npm = (Get-Command npm.cmd -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
            Invoke-LAAFCommand $npm @('ci','--prefix',$jobs,'--cache',(Join-Path $CacheRoot 'npm'),
                                      '--no-audit','--no-fund','--ignore-scripts','--prefer-offline')
            Set-Content -LiteralPath (Join-Path $jobs '.installed') -Value $lockHash
        }
        $req = Join-Path $repo 'requirements.txt'
        $reqHash = (Get-FileHash -LiteralPath $req).Hash.Substring(0,12)
        $venv = Join-Path $bank "python-$reqHash"
        $privatePy = Join-Path $venv 'Scripts\python.exe'
        $bundledPy = Join-Path $runtime 'python\python.exe'
        $pkgCheck = "import importlib.metadata as m,pathlib,sys; pins=[s.split('==') for s in pathlib.Path(sys.argv[1]).read_text().splitlines() if '==' in s];sys.exit(0 if all(m.version(k)==v for k,v in pins) else 1)"
        if (!$PythonExe -and (Test-Path -LiteralPath $bundledPy)) {
            & $bundledPy -c $pkgCheck $req
            if ($LASTEXITCODE -eq 0) { $PythonExe = $bundledPy }
        }
        if (!$PythonExe) {
            if (!(Test-Path -LiteralPath $privatePy)) {
                if (Get-Command py.exe -CommandType Application -ErrorAction SilentlyContinue) {
                    Invoke-LAAFCommand 'py.exe' @('-3.12','-m','venv',$venv)
                } else {
                    Invoke-LAAFCommand 'python.exe' @('-m','venv',$venv)
                }
            }
            if (!(Test-Path -LiteralPath (Join-Path $venv '.installed'))) {
                Invoke-LAAFCommand $privatePy @('-m','pip','install','--cache-dir',(Join-Path $CacheRoot 'pip'),
                    '--disable-pip-version-check','--only-binary=:all:','-r',$req)
                Set-Content -LiteralPath (Join-Path $venv '.installed') -Value $reqHash
            }
            $PythonExe = $privatePy
        }
        Invoke-LAAFCommand $PythonExe @('-c',$pkgCheck,$req)
        Invoke-LAAFCommand $PythonExe @('-B','work/skinlayout.py')
        Invoke-LAAFCommand $PythonExe @('-B','work/platformlayout.py')
        Invoke-LAAFCommand $PythonExe @('-B','work/layout.py')
    }
    Invoke-LAAFCommand $node @('work/build.cjs')
    if ($Target -ne 'Quick') {
        Invoke-LAAFCommand $node @('work/test.cjs')
        # Refresh the offline poster after rendering the current house view.
        Invoke-LAAFCommand $node @('work/build.cjs')
        foreach ($file in 'walls.py','dispo.py','skinpages.py','platform.py','recovery.py','final.py') {
            Invoke-LAAFCommand $PythonExe @('-B',"work/$file")
        }
        $deliver += @('outputs/Liars-Carpentry-Study.pdf','work/skins.json','work/sticks.json',
                       'work/layout.pdf','work/layout.json','work/recovery.pdf','work/platform.pdf','work/platform.json','work/walls.pdf','work/deck.pdf','work/skins.pdf','work/intro.pdf')
        foreach ($view in 'house','high','framing','platform','secret','entrance','seat','side','ui','mobile') {
            $deliver += "work/$view.jpg"
        }
    }
    if ($Target -eq 'Full') {
        $start = [DateTime]::UtcNow.AddSeconds(-2)
        Invoke-LAAFCommand $node @('work/movie.cjs')
        $movie = Get-Item -LiteralPath (Join-Path $jobs 'walk-v2.mp4')
        if ($movie.LastWriteTimeUtc -lt $start -or $movie.Length -lt 1024) { throw 'No fresh video was produced.' }
        $ffmpeg = Join-Path $jobs 'node_modules\@ffmpeg-installer\win32-x64\ffmpeg.exe'
        Invoke-LAAFCommand $ffmpeg @('-v','error','-xerror','-i',$movie.FullName,'-map','0:v:0','-f','null','-')
        Copy-Item -LiteralPath $movie.FullName -Destination (Join-Path $out 'Liars-Guided-Walk.mp4') -Force
        $deliver += 'outputs/Liars-Guided-Walk.mp4'
        foreach ($still in (Get-ChildItem -LiteralPath $jobs -Filter 'v*.jpg' -File)) {
            if ($still.Name -match '^v[0-9]+\.jpg$' -and $still.LastWriteTimeUtc -ge $start) {
                $deliver += "work/$($still.Name)"
            }
        }
    }
    foreach ($file in $deliver) {
        if ((Get-Item -LiteralPath (Join-Path $stage $file)).Length -eq 0) { throw "Empty result $file" }
    }
    [void][IO.Directory]::CreateDirectory((Join-Path $repo 'outputs'))
    foreach ($file in $deliver) {
        Copy-Item -LiteralPath (Join-Path $stage $file) -Destination (Join-Path $repo $file) -Force
    }
    Write-Host "Completed $Target. Open $(Join-Path $repo 'outputs')"
} finally {
    $env:PYTHONUTF8 = $previousUtf8
    $env:PYTHONOPTIMIZE = $previousOptimize
    Pop-Location
    $guard.Dispose()
}
