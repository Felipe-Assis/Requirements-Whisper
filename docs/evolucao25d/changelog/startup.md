# Registro da branch evolucao25d-startup

Base: `26e1753e` (evolucao25d-integracao). O mais novo fica no topo. O SHA de cada linha entra no commit
seguinte, porque um commit não contém o próprio SHA.

Data e hora | SHA | cenas | arquivos compartilhados tocados | pendências
---|---|---|---|---
2026-12-23 09:08 -03 | (este) | nenhuma; verificação | nenhum | revisão da entrega e integração
2026-12-23 08:58 -03 | `7f9bcca7` | nenhuma; `fotos_startup.rpy` e verificação | nenhum | `cena_olhar`: repetir as duas esperas estouradas em scene_2 e st_01
2026-12-23 04:02 -03 | `f5f022c6` | nenhuma; merge da main (`dd2e5aac`) | nenhum | conferir saves antigos
2026-12-23 03:40 -03 | `e7e130b7` | todas (`st_lugar`) | nenhum | piloto da rota
2026-12-23 02:58 -03 | `5538c08d` | índices; merge de `6b80c6bc` (integração) feito antes desta linha, `fusoes.py` sem achados na rota | `emotes_cenas.json` e `audio_voice_cues.json`: só o número da linha de 59 falas da rota | suítes e piloto da rota
2026-12-23 02:54 -03 | `cfad8ab9` | st_18; tempo livre no terraço | nenhum | suítes e piloto da rota
2026-12-23 02:40 -03 | `6261862d` | st_18 | nenhum | tempo livre, suítes e piloto da rota
2026-12-23 02:17 -03 | `6dcdf403` | st_17 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `9c3b466c` | s01 a s08, mentoria e retornos | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `00859849` | st_04, st_05, st_09, st_11, st_14 a st_16 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `2893ecc8` | st_03, st_08, st_12 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `954036c4` | st_18 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `279842c1` | st_13 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `68f08f5d` | st_10 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `ed1d05da` | st_07 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `cf8d0cfa` | st_06 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `10086f17` | st_02 | nenhum | conferir a gravação; suítes e piloto da rota
2026-12-23 02:17 -03 | `9a57d3a6` | base dos planos | `camera25d.rpy`: num plano com móvel, o quadro e o telão recuam com a parede (1 linha) | conferir a gravação; suítes e piloto da rota
2026-12-23 01:26 -03 | `365c80f7` | st_15 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `1457ecdd` | st_05 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `ab012eea` | st_14 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `c621fb72` | st_17 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `00d8e596` | st_16 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `b3aaad4a` | st_11 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `16abf6e2` | st_09 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `30742c65` | st_04 (coworking aberto, parede de vidro e mesa); base de todas as cenas em `game/data/planos_startup.rpy` | `audio_local.rpy`: o plano próximo usa o som do lugar aberto (2 linhas em `rw_audio_resolve`); `quadros_cena.rpy`: a triagem desenha no vidro do plano em cena; `conteudos_localidades.rpy`: "coworking" aceita todos os planos do coworking; `informacoes_cenarios.rpy`: telão visto da coxia; `rostos.json` e `emotes_cabecas.json`: 10 poses novas; `tests/cenario_frente.rpy`: 2 fundos novos na lista esperada | suítes e piloto da rota
2026-12-23 00:30 -03 | `136efb8d` | nenhuma; escolhas por cena em `docs/evolucao25d/startup.md` | nenhum | produzir

## Rostos e movimento por cena

Todas as poses usadas nestas cenas têm entrada em `rostos.json`, menos o bocejo do colega de república na `st_03`: os
olhos já estão fechados e a mão cobre a boca. Ele fica só na chegada e troca para uma pose com rosto vivo ao falar.
Com transições desligadas, os planos e os lugares continuam e a câmera vai direto ao ponto.

Cena | rostos | movimento | motivo se não
---|---|---|---
st_02 | sim | Vinícius entra andando da porta; corte para a mesa; a câmera segue o ciclo no quadro e troca de foco entre Otávio, Lorena e Tainá; fecha no quadro vazio |
st_03 | sim, menos o bocejo | aproxima no ônibus, no colega e no caderno | sem plano novo: rua e república são da rota de saúde
st_04 | sim | aproxima da parede de papéis, corta para ela de perto, passa da Lorena para a Tainá e volta ao papel colado; mesa com desfoque |
st_05 | sim | Bia entra andando; foco vai dela à equipe; corte para a mesa; alterna quem pergunta e quem responde, com fundo desfocado no relato |
st_06 | sim | corte para o vidro; coluna por coluna; troca de foco para a Lorena; fim de tarde com os papéis já separados |
st_07 | sim | plano aberto do café; corte para a mesinha com a câmera descendo do prato até o rosto; alterna os dois |
st_08 | sim | aproxima no ônibus e no caderno | sem plano novo: rua e quarto são da rota de saúde
st_09 | sim | corte já fechado nos papéis; troca de foco; corte para o computador; volta ao vidro na revisão |
st_10 | sim | passa pela comida em primeiro plano; corte para a mesa; alterna as duas pontas |
st_11 | sim | corte para a mesa; foco em quem aponta o defeito; casarão vazio à noite |
st_12 | sim | deslizamento lento no ônibus e aproximação no caderno | sem plano novo: rua e quarto são da rota de saúde
st_13 | sim | abre fechado no desenho; Vinícius vem andando do fundo; foco nele com desfoque; corte para a mesa; volta ao desenho |
st_14 | sim | percorre as luzes do terraço; corte para a mureta; alterna o par; volta ao plano aberto |
st_15 | sim | foco em quem lê os pedidos e no quadro; Vinícius entra andando; corte para a mesa; coworking à tarde |
st_16 | sim | corte para a janela; alterna quem digita e quem lê; Lorena vem do fundo; mesa à noite com luminária |
st_17 | sim | desliza pela mesa de testes; foco no Otávio; janela à tarde |
st_18 | sim | três planos do coworking; coxia com Vinícius indo ao púlpito; corte para a plateia sem câmera; despedidas com foco próprio | na plateia o telão precisa ficar parado para os números serem lidos
Tempo livre | sim | uma aproximação, abertura ou passagem por conversa, em seis variações | visitas curtas sem fala própria ficam paradas

## Planos originais e planos novos

Nenhuma arte original foi apagada ou alterada. Os planos novos entraram ao lado dos que já existiam.

Cena | escolha
---|---
st_02, st_04, st_05, st_07, st_09, st_10, st_11, st_14, st_15, st_18 | duas perspectivas ou mais: o plano aberto original abre a cena ou volta nela, e o próximo entra na conversa
st_03, st_08, st_12 | só os cenários originais, com câmera
st_06 | abre no original da manhã; o aberto da tarde saiu, porque a equipe aparecia sobre as mesas. No lugar, mesa e vidro no mesmo horário
st_13 | volta ao aberto original quando o Vinícius chega; o aberto da manhã saiu, porque a conversa acontece no desenho do vidro
st_16 | mantém os abertos da manhã e da tarde; o da noite saiu, porque a Lorena testava de pé sobre a mesa
st_17 | mantém os abertos da manhã e da noite; o da tarde saiu, porque o Davi mexe no computador e agora está sentado nele

## Verificação

Depois do merge da main (`dd2e5aac`):

- Piloto da rota: primeira, última e três sorteios até o epílogo, 0 erros, 8 de 8 registros. O piloto desliga as transições.
- Com transições ligadas: gravação de todas as cenas e do tempo livre, 0 erros, ninguém dobrado no meio das trocas.
- Saves antigos: 61 saves feitos em `26e1753e`, em vários pontos de `st_01` a `st_18`, abertos na versão atual e seguidos por
  7 interações, 0 erros. O fundo antigo continua até a próxima troca de plano; nesse trecho algumas pessoas aparecem menores
  ou mais baixas. `compatibilidade_planos.rpy` cobre saúde, corporativo e Joice, que não mudaram aqui, e não rodou nesta branch.
- `cena_olhar` estourou duas esperas de 5 s (`scene_2` e `st_01`) numa rodada; repetida duas vezes, passou inteira.
- Suítes que falham igual em `26e1753e`, sem relação com esta branch: `informacoes_cenarios`, `seis_pontos_espaciais` e
  `mainquest_documentos`.

## Aprendizados

Data | contexto | o que aconteceu | regra prática
---|---|---|---
2026-12-23 | imagens | `gerar_codex.py ... --help` não mostra ajuda: começou uma geração de verdade, e por alguns minutos houve 3 em paralelo (o limite era 2) | ler o cabeçalho do script em vez de chamar `--help`; conferir os processos antes de abrir outra geração
2026-12-23 | transições | no quadro do meio do dissolve a mesma pessoa aparecia duas vezes: a cena trocava a pose ou o lugar dentro do dissolve, ou `cam25_sai()` começava antes do `with dissolve` e misturava dois enquadramentos (67 casos nesta rota) | trocar a pose com `with None` ou tirar a pessoa antes; `cam25_sai` e `cam25_foco` vêm sempre depois do `with`. O corte com `t=0` antes do `with` não tem o problema
2026-12-23 | câmera | `show` seguido de `cam25_foco` e só depois `with dissolve` faz a pessoa aparecer de uma vez e a câmera pular | a ordem é `show`, `with`, `cam25_foco`
2026-12-23 | planos com móvel | o texto do quadro e o telão andavam com os móveis, e não com a parede, porque num plano com `meio` só o `bg` contava como fundo | o que está preso na parede entra na lista de `_cam25_fundo_aplica` (camera25d.rpy) ou em `CAM25_NO_FUNDO`
2026-12-23 | planos com móvel | escurecer só o `bg` deixava a mesa do `cenario_meio` clara no Demo Day | aplicar a mesma luz nas duas camadas (`st_demoday_luz`)
2026-12-23 | sprites novos | pose nova sem rodar `tools/emotes_cabecas.py` deixava o balão de reação no lugar errado | pose nova pede três passos: `rostos.json`, `emotes_cabecas.py` e olhar a folha de conferência
2026-12-23 | escrita no cenário | as setas diagonais viravam emoji na tela; só → ↓ ← ↑ saem na fonte do jogo | usar apenas setas retas em `Text`
2026-12-23 | áudio | `RW_AUDIO` só existe depois do `init 20` | apelidos de som de um plano novo entram em `init 25` ou depois
2026-12-23 | medição | gravar as transições pelo piloto sem ligar `_preferences.transitions` mostra tudo parado, porque ele desliga as transições | religar a preferência depois de `_aplicar_prefs()` antes de julgar movimento
2026-12-23 | medição | gravar uma cena isolada sem o estado das anteriores fazia `av_documento_tela` receber `None`; o piloto ignora o erro, a pilha de telas fica aberta e a exceção aparece várias falas depois | ao ver "non-empty widget/layer stack", procurar o primeiro erro engolido; dar à cena isolada os registros de que ela depende
2026-12-23 | saves antigos | `st_lugar` supunha que o plano novo estava em cena e quebrava num save feito no fundo antigo ou num salto para o meio da cena (a suíte `documentos` pegou) | posição que depende do cenário precisa de saída para outro fundo; testar com saves feitos na versão anterior
2026-12-23 | vagas do jogo | a máquina suspendeu; na volta, vagas em uso pareciam ter mais de 30 min, foram tratadas como sobra e trocaram de dono | ao devolver, conferir se a pasta ainda é a que você criou; depois de uma suspensão, conferir os processos antes de limpar vaga
