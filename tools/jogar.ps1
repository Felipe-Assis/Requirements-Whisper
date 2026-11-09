# Abre somente a copia completa autorizada. SDK e projeto sao caminhos distintos.
param([switch]$Verificar, [string]$SdkPath = '')
$ErrorActionPreference = 'Stop'
$canonical = Join-Path $env:USERPROFILE 'Documents\GitHub\Renpy Projects\Requirements-Whisper'
$project = (Resolve-Path -LiteralPath (Split-Path $PSScriptRoot -Parent)).Path
if ($project -ne [IO.Path]::GetFullPath($canonical)) {
    throw "Esta e uma copia de trabalho. Para testar a entrega, abra $canonical\Jogar.cmd"
}
if (-not (Test-Path -LiteralPath (Join-Path $project 'game/script.rpy'))) {
    throw 'A copia completa precisa conter game/script.rpy.'
}
$candidates = @($SdkPath,
    (Join-Path $env:USERPROFILE '.cache\requirements-whisper-tools\renpy-8.5.3-sdk'),
    'C:\Program Files (x86)\renpy-8.5.3-sdk') | Where-Object { $_ }
$sdk = $candidates | Where-Object { Test-Path -LiteralPath (Join-Path $_ 'renpy.exe') } | Select-Object -First 1
if (-not $sdk) { throw 'SDK nao encontrado. Use -SdkPath com a pasta do RenPy 8.5.3.' }
$revision = & git -C $project rev-parse --short HEAD
if ($LASTEXITCODE -ne 0) { throw 'Nao foi possivel identificar a revisao do projeto.' }
[pscustomobject]@{Projeto=$project; Revisao=$revision; SDK=$sdk} | Format-List
if (-not $Verificar) {
    # Esta janela e o jogo solicitado pelo usuario, nao um processo auxiliar.
    Start-Process -FilePath (Join-Path $sdk 'renpy.exe') -ArgumentList ('"' + $project + '"') -WorkingDirectory $project
}
