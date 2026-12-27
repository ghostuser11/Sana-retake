# Windows x64, PowerShell 5.1+. Do not persist any changes to the shell.
& {
    $ErrorActionPreference = 'Stop'
    $arch = if ($env:PROCESSOR_ARCHITEW6432) { $env:PROCESSOR_ARCHITEW6432 } else { $env:PROCESSOR_ARCHITECTURE }
    if ($arch -ne 'AMD64') { throw 'Sana-retake requires Windows x64.' }
    $base = Join-Path $HOME '.sana-retake'
    $tools = Join-Path $base 'portable-v1'
    $temp = Join-Path $base ('install.' + [guid]::NewGuid().ToString('N'))
    $stage = Join-Path $temp 'tools'
    $tar = Join-Path $env:SystemRoot 'System32\tar.exe'
    $curl = Join-Path $env:SystemRoot 'System32\curl.exe'
    if (!(Test-Path $tar) -or !(Test-Path $curl)) { throw 'Windows system curl.exe and tar.exe are required.' }
    function Get-SanaArchive($Name, $Url, $Hash, $Strip) {
        Write-Host "Sana-retake | Downloading $Name"
        $archive = Join-Path $temp 'download'
        & $curl -fsSL --proto '=https' --proto-redir '=https' --retry 3 --connect-timeout 30 -o $archive $Url
        if ($LASTEXITCODE -ne 0) { throw "Download failed for $Name" }
        if ((Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash -ne $Hash) { throw "Bad SHA-256 for $Name" }
        $dest = Join-Path $stage $Name
        [void][IO.Directory]::CreateDirectory($dest)
        & $tar -xf $archive -C $dest --strip-components $Strip
        if ($LASTEXITCODE -ne 0) { throw "Extraction failed for $Name" }
    }
    $savedPath = $env:Path
    $savedNpm = $env:npm_execpath
    $savedGit = $env:GIT_TERMINAL_PROMPT
    [void][IO.Directory]::CreateDirectory($temp)
    try {
        if (!(Test-Path -LiteralPath $tools)) {
            Get-SanaArchive 'node' 'https://nodejs.org/dist/v26.15.1/node-v26.15.1-win-x64.zip' 'd2547f11d5f9b9d227c73ae32ce7c47ea9acfdf1fe77421268909c5e0c37de1e' 1
            Get-SanaArchive 'git' 'https://github.com/desktop/dugite-native/releases/download/v2.56.1-1/dugite-native-v2.56.1-43cd244-windows-x64.tar.gz' '1f5d4b9bea63233fdf76edd66b5b9555da12e5ca6769fc5bed2937a7d9bd4725' 0
            [IO.Directory]::Move($stage, $tools)
        }
        $env:Path = "$tools\node;$tools\git\cmd;$savedPath"
        $env:npm_execpath = $null
        $env:GIT_TERMINAL_PROMPT = '0'
        $revision = '6c6d1bf9dbc0e766589b3ad62c49ab4db5195192'
        $repo = Join-Path $temp 'repo'
        function Invoke-SanaGit {
            & "$tools\git\cmd\git.exe" @args
            if ($LASTEXITCODE -ne 0) { throw 'Unable to retrieve Sana-retake.' }
        }
        Invoke-SanaGit init -q $repo
        Invoke-SanaGit -C $repo fetch -q '--depth=1' 'https://github.com/ghostuser11/Sana-retake.git' $revision
        Invoke-SanaGit -C $repo -c core.hooksPath=NUL -c core.autocrlf=false checkout -q --detach $revision
        & "$tools\node\node.exe" "$repo\setup.mjs"
        if ($LASTEXITCODE -ne 0) { throw 'Sana-retake setup failed.' }
    } finally {
        $env:Path = $savedPath
        $env:npm_execpath = $savedNpm
        $env:GIT_TERMINAL_PROMPT = $savedGit
        Remove-Item -LiteralPath $temp -Recurse -Force
    }
}
