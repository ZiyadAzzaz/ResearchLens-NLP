param([string]$Conda = 'D:\Anaconda\Scripts\conda.exe')
$ErrorActionPreference = 'Stop'
$ProjectRoot = Split-Path $PSScriptRoot -Parent
Set-Location $ProjectRoot
$env:CONDA_PKGS_DIRS = Join-Path $ProjectRoot 'cache\conda'
$env:CONDA_NUMBER_CHANNEL_NOTICES = '0'
if (!(Test-Path '.envs\NLP\python.exe')) {
    & $Conda create --prefix '.\.envs\NLP' python=3.11 pip -y --override-channels -c conda-forge
    if ($LASTEXITCODE -ne 0) { throw 'Environment creation failed.' }
}
. "$PSScriptRoot\environment.ps1"
& $NlpPython -m pip install torch --index-url https://download.pytorch.org/whl/cpu
if ($LASTEXITCODE -ne 0) { throw 'PyTorch installation failed.' }
& $NlpPython -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed.' }
& $NlpPython -m scripts.prepare
if ($LASTEXITCODE -ne 0) { throw 'Dataset/model preparation failed.' }
