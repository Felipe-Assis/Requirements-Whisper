# Re-review dirigida do catálogo Luna — fix1

15/11/2026 · Sol · task_45a4691e3b6c

**SPEC: APROVADA. QUALIDADE: APROVADA no escopo I1/I2/I3 e contagem.** Nenhum achado bloqueante remanescente nesta rodada. Os aceites das quatro lacunas originais permanecem válidos.

Alvo exato: **`db41fc5a020c36f2b99ee83ff9c66031ecb0ccaa`**, comparado a `7337a4472a910523bcaefb1491d3d71066adf703`. O diff contém somente `docs/catalogo/interacoes-data.js` e `docs/catalogo/interacoes.css`; nenhum jogo, teste, asset ou manifesto foi alterado.

| Achado | Resultado verificado |
|---|---|
| **I1 — fontes inexistentes** | **ADDRESSED.** `joice_previa.rpy` e `scene_epilogo_conquistas_final.rpy` agora têm caminhos ASCII corretos. Ambos existem no Git do alvo e retornaram HTTP 200 no servidor imutável. Todos os links de arquivo dos cards foram conferidos, sem caminho ausente. |
| **I2 — Fechar branco sobre branco** | **ADDRESSED.** Rótulo e borda visíveis em 390×844 e 1440×1000; texto `rgb(16,42,54)`, fundo `rgb(245,242,233)`, contraste calculado **13,338:1**. Abrir por Enter transfere o foco ao botão; Escape fecha e restaura o foco à miniatura, nas duas larguras. O seletor global de foco não foi removido. |
| **I3 — delegações** | **ADDRESSED.** Navegação explícita aos destinos publicados `#rastreabilidade`, `#joice-previa` e `#finais` encontrou as seções e títulos corretos no DOM. Startup tem link nomeado ao guia `produtos-e-artefatos.md#granago`, cujo arquivo e seção GranaGo existem. Planejamento agora inclui as duas imagens de entrega, manifesto e explicação do resultado, sem apresentar o plano como publicação nem a avaliação consistente como aprovação humana. |

**Contagem independente:** avaliação do JS e conferência no DOM confirmaram **31 cards, 133 referências de imagem e 129 caminhos únicos**. Todos os caminhos existem. Não foi usada a regex restrita da rodada anterior.

As duas imagens adicionadas aos vínculos conferem com o manifesto e são byte a byte iguais às da base `7337a44`:

- `entrega_antes.jpg`: 470634 bytes; SHA-256 `6824d998434b6f128d47cf4a3c8e23396a32048cb47e75b17f4cd42af1254d27`.
- `entrega_incorporada.jpg`: 438923 bytes; SHA-256 `70478eb50d0d7d3a7ecb0e6de85d72e6c29744898c179c18769ef15a19267d94`.

## Browser e alvo conferido

Orca Browser em tab próprio, page ID `92df1b1c-712c-4224-9e73-31a67d709530`. Servidor local exclusivo em `http://127.0.0.1:57952/`, lendo objetos Git do alvo, sem checkout ou cópia de assets. HTML, CSS e os dois JS servidos foram comparados byte a byte com Git, com cabeçalho `X-Review-Commit` correto. Nenhuma aba alheia foi usada.

- Desktop: 1440×1000, documento de 1425 px, 31 cards, duas colunas de 578 px.
- Mobile: 390×844, documento de 390 px, 31 cards, sem overflow horizontal da página observado.
- Galeria: rótulo Fechar inspecionado visualmente nas duas larguras; foco ativo e restauração após Escape conferidos. Não trato foco programático como certificação de todo pseudoestado `:focus-visible` em cada modalidade de entrada.
- Delegações: destinos do Atlas carregados por URL exato e IDs/títulos verificados no DOM; guia GranaGo e fontes corrigidas com HTTP 200. Captions de entrega distinguem ensaio pendente de revisão incorporada.
- Console sem erros nas verificações da página e dos destinos. Nenhum SDK ou nova execução de fixtures foi necessário.

Comandos/checagens: `git diff 7337a44 db41fc5`, leitura de blobs, execução de `INTERACOES_CATALOGO` em Node/vm, SHA-256/bytes comparados ao manifesto, requisições GET locais e `orca tab create`, `viewport`, `snapshot`, `fill`, `focus`, `keypress`, `eval`, `screenshot`, `goto`, `console`, `tab close` no page ID próprio.

## Limites e fechamento

Mantidos os limites já aceitos de capturas históricas, resumo com estado simulado e proveniência histórica da instrumentação. Não houve reabertura de Prova, Sônia, áudio ou do gerador de metadados em revisão separada; nenhuma nova família ou campanha foi exigida. Este parecer não declara audição das variantes off nem inspeção humana de todos os eventos.

Tab próprio fechado e servidor PID 54036 encerrado com saída 0 e fechamento em `finally`. Houve uma conexão abortada pelo cliente durante o fechamento do tab, registrada pelo servidor auxiliar como WinError 10053; não é erro de console/produto e o servidor terminou. A porta foi conferida fechada após a execução. Nenhum SDK, save real, edição em checkout ou tentativa de limpeza recusada.

Evidência pequena retida para a coordenação em `X:/dev-tmp/Requirements-Whisper/sol-luna-final-fix1-review-20261115a/`: script do servidor e JPEGs `galeria-390.jpg`/`galeria-1440.jpg`. Originais e hashes documentais preservados. Worktree permaneceu limpo. **Resta integração pela coordenação; não é necessário novo ciclo de capturas para estes achados.**
