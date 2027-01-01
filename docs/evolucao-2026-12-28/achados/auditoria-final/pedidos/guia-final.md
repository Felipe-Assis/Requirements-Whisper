# Guia visual: preparar a atualização final

O dono pediu o guia visual completo atualizado no fim ("Adicione as coisas sem remover o q ainda faz sentido"). Prepare agora tudo o que não depende das últimas fotos, na sua branch, a partir da `evo/junta` atual (junte antes).

1. Textos do guia que citam falas, telas ou cenas antigas: `tools/guia/quadros.json` (1359, 2050, 4864, 5581), `curadoria/saude.json` (317–319), `startup.json` (304, 828, 832, 836), `corporativo.json` (85, 179, 294, 515, 686, 690), `joice.json`, `mundo.json` (cerca de 5854–6018 e `final_joice.png`), `tools/aplica_falas.py:42-44`. As linhas podem ter andado. Procure outras do mesmo tipo: compare cada citação do guia com o roteiro de hoje por ferramenta.
2. Entradas que faltam para o que foi implementado: joguinhos e missão do robô, Copa, aulas na ladeira, ligações, recados, curtir, fotos e reações, areia com a Joice, chegadas e letreiros, "Onde eu parei", comparação das vagas, só o texto, sinais novos, vozes, cenas vivas (céu, vento, luz nas pessoas, bondinho). Use `votos.md`, `encaixes.md` e o `CHANGELOG.md` da cópia principal como lista.
3. Lista das fotos a tirar na versão final, com o comando pronto e o nome de cada arquivo, para rodar de uma vez. Não tire agora: três frentes ainda vão mudar as cenas.
4. Nada do que ainda vale sai do guia. Diga o que saiu e por quê.

Textos humanos, simples, em português. `merge_ready` com SHA e `X:/dev-tmp/requirements-whisper/evolucao/guia-final/relatorio.md`.

## Avisos desta rodada

- Pedido do dono agora (01/01/2027): "pode retomar e continuar full speed com o maximo de subagentes" e "Lembrando-se dos planos ja passados e aprovados para nao se perder ou haver regressao".
- Base: `evo/junta`, a versão conjunta. A main está atrás. Três frentes ainda vão entrar: ladeira (`evo/ar-ladeira`), lugares abertos e Aterro (`evo/abertos`) e luz nas pessoas (`evo/luz-gente`). Falta que estiver nelas não é perda: aponte a branch.
- Leia a cópia principal dos documentos em `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/`. **Voto mais novo vale sobre o antigo**: confira `votos.md` e as linhas "Trocado: não volta atrás" antes de chamar algo de perda. Não refaça nem mude composição aprovada.
- Nunca abra o jogo direto. Use sempre `bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <python do SDK> <renpy.py> <projeto> test <suite> --savedir <pasta>`: ele espera a vez e abre no Desktop 1. No máximo dois jogos seus ao mesmo tempo. A CPU já está cheia: tempo estourado se repete antes de virar defeito.
- Ponha relatório e listas em `X:/dev-tmp/requirements-whisper/evolucao/<frente>/`, aos poucos, não só no fim. Antes de rodar ferramenta que grava arquivos, confira para onde ela grava e não sobrescreva evidência de outra tarefa.
- Termine com `merge_ready` (se houver commit) e `worker_done`, citando SHA e caminho do relatório.
