# Roda o piloto automático (autopiloto.rpy) no modo avulso para cada rota e
# modo, um processo do jogo por vez, e resume os relatórios JSON.
# Exemplo, da raiz do projeto:
#   powershell -File game/tests/autopiloto.ps1
#   powershell -File game/tests/autopiloto.ps1 -Rotas startup -Modos primeira,aleatorio:3
#   powershell -File game/tests/autopiloto.ps1 -Mapa pular     (pula todo tempo livre)
param(
    [string[]]$Rotas = @("saude", "startup", "corporativo"),
    [string[]]$Modos = @("primeira", "ultima", "aleatorio:1", "aleatorio:2", "aleatorio:3"),
    [string]$Sdk = "C:\Program Files (x86)\renpy-8.5.3-sdk",
    [string]$Saida = "",
    [ValidateRange(1, 86400)]
    [int]$TimeoutSeg = 900,
    # Estratégia do tempo livre: prioridade, ultima, aleatorio ou pular.
    # Vazio = padrão de cada modo (ver autopiloto.rpy).
    [string]$Mapa = ""
)

# "powershell -File" entrega "a,b" como um texto só.
$Rotas = @($Rotas | ForEach-Object { $_ -split "," } | Where-Object { $_ } | Select-Object -Unique)
$Modos = @($Modos | ForEach-Object { $_ -split "," } | Where-Object { $_ } | Select-Object -Unique)

$ErrorActionPreference = "Stop"
if (!$Rotas -or ($Rotas -cnotmatch '^(saude|startup|corporativo)$') -or
    !$Modos -or ($Modos -cnotmatch '^(primeira|ultima|aleatorio(:[+-]?[0-9]+)?)$') -or
    $Mapa -cnotin @("", "prioridade", "ultima", "aleatorio", "pular")) {
    throw "Rota, modo ou estratégia do mapa inválidos."
}

function Remove-PastaDoPiloto([string]$pasta) {
    if (!(Test-Path -LiteralPath $pasta)) { return }
    if ($pasta -notin @($projeto, "$projeto\perfil", "$projeto\game\saves") -or
        (Resolve-Path -LiteralPath $pasta).Path -ne $pasta -or
        (Get-Item -LiteralPath $pasta -Force).LinkType -or
        (Get-ChildItem -LiteralPath $pasta -Recurse -Force -Attributes ReparsePoint)) {
        throw "Confira a pasta antes de remover: $pasta"
    }
    Remove-Item -LiteralPath $pasta -Force -Recurse
}

$origem = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")).Path
if (-not $Saida) { $Saida = "X:\dev-tmp\requirements-whisper" }
$base = New-Item -ItemType Directory -Force -Path $Saida
for ($pasta = $base; $pasta; $pasta = $pasta.Parent) {
    if ($pasta.FullName -eq $origem -or ($pasta.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw "Escolha uma pasta de saída fora de game e sem links ou junções."
    }
}
$Saida = (New-Item -ItemType Directory -Path (Join-Path $base.FullName ("autopiloto-" + [guid]::NewGuid().ToString("N")))).FullName
$projeto = (New-Item -ItemType Directory -Path (Join-Path $Saida "projeto")).FullName
$python = Join-Path $Sdk "lib\py3-windows-x86_64\python.exe"
$renpy = Join-Path $Sdk "renpy.py"
$falhas = 0
"Relatórios em $Saida"
try {
    # O SDK desktop também grava em game/saves, mesmo com --savedir.
    robocopy $origem "$projeto\game" /E /XD saves cache __pycache__ /XJ /R:1 /W:1 /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "Falha ao copiar o jogo (robocopy $LASTEXITCODE)." }
    foreach ($rota in $Rotas) {
        foreach ($modo in $Modos) {
            $nome = "$rota-$($modo -replace ':', '')"
            if ($Mapa) { $nome = "$nome-$Mapa" }
            $saves = Join-Path $projeto "perfil"
            $json = Join-Path $Saida "$nome.json"
            $p = $null
            New-Item -ItemType Directory -Path $saves | Out-Null
            try {
                $inicio = [Diagnostics.ProcessStartInfo]::new($python, "`"$renpy`" `"$projeto`" --savedir `"$saves`"")
                $inicio.UseShellExecute = $false
                $inicio.CreateNoWindow = $true
                $inicio.WorkingDirectory = $projeto
                $inicio.EnvironmentVariables["RW_AUTOPILOTO"] = "${rota}:$modo"
                $inicio.EnvironmentVariables["RW_AUTOPILOTO_RELATORIO"] = $json
                $inicio.EnvironmentVariables["RW_AUTOPILOTO_MAPA"] = $Mapa
                $inicio.EnvironmentVariables["RENPY_PATH_TO_SAVES"] = $saves
                $inicio.EnvironmentVariables["SDL_AUDIODRIVER"] = "dummy"
                $p = [Diagnostics.Process]::Start($inicio)
                if (-not $p.WaitForExit($TimeoutSeg * 1000)) {
                    "$nome TIMEOUT"
                    $falhas++
                    continue
                }
                if (-not (Test-Path -LiteralPath $json)) {
                    "$nome SEM RELATÓRIO (código $($p.ExitCode))"
                    $falhas++
                    continue
                }
                $r = Get-Content -LiteralPath $json -Raw -Encoding UTF8 | ConvertFrom-Json
                $imagens = @($r.imagens_ausentes).Count + @($r.imagens_nao_encontradas).Count
                if ($p.ExitCode -ne 0 -or $r.motivo -ne "ok" -or !$r.chegou_epilogo -or
                    $r.chosen_job -ne $rota -or @($r.cenas_faltando).Count -or
                    $r.final_cena -ne $r.final_rota -or $r.final_cena -notin @($null, "excelente", "bom", "ok") -or
                    @($r.erros).Count -or $imagens -or @($r.audios_ausentes).Count) {
                    $falhas++
                    "$nome FALHA (código $($p.ExitCode), motivo $($r.motivo))"
                }
                "{0,-26} epilogo={1} final={2}/{3} registros={4} erros={5} img={6} audio={7} tempo_livre={8} mentoria={9} pistas={10} genericos={11} {12}s" -f `
                    $nome, $r.chegou_epilogo, $r.final_cena, $r.final_rota, $r.resumo_registros, `
                    @($r.erros).Count, $imagens, @($r.audios_ausentes).Count, $r.intermissoes, `
                    $r.mentoria, @($r.pistas).Count, @($r.conteudo_generico).Count, $r.segundos
            } finally {
                if ($p) {
                    if (!$p.HasExited) { $p.Kill(); $p.WaitForExit() }
                    $p.Dispose()
                }
                Remove-PastaDoPiloto $saves
                Remove-PastaDoPiloto "$projeto\game\saves"
            }
        }
    }
} finally {
    Remove-PastaDoPiloto $projeto
}
if ($falhas) { throw "$falhas partida(s) com falha. Veja os relatórios em $Saida." }
