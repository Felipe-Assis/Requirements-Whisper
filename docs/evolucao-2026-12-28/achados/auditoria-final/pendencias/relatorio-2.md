# Relatório · pendências, depois da revisão · 01/01/2027

Branch `evo/pendencias`, commit `65bc661e`, com `evo/junta` `6a797e51` já dentro. Junta sem conflito com a `evo/junta` mais nova (`459569bf`), que ainda não está aqui. Modelo `claude-opus-5-6`, esforço high.

## O que mudou

| Commit | Mudança |
|---|---|
| `3d13ebda` | "Onde eu parei": a agenda pendente segura o "Vem agora" na virada da semana e no tempo livre, e também em save já gravado. Frases da Saúde e da semana 6 com os textos da revisão |
| `2d3147fd` | Notebook do epílogo: a nota fica, com o botão "Abrir a Mesa". Ele abre na Mesa mesmo para quem saiu do notebook em Documentos |
| `fe8e8403` | "da Joice" em nove linhas de cena e três narrações trocadas |
| `4f52a2c0` | Saúde e Startup usam a tela única do bilhete. Na Startup, colar devolve `True` |
| `65bc661e` | Joguinhos: a leitura em voz não repete as regras ao voltar da pausa |

## Diferente do que a revisão dizia

**Joguinhos.** A revisão achava que não havia o que mudar. O teste que ela sugeriu falhou nos seis casos: depois de "De volta ao jogo.", a voz lia as regras inteiras. Agora diz só onde a pessoa está. Começar outra partida lê as regras de novo. Mexe em `scripts/mechanics/joguinhos.rpy`, que não estava no pedido.

## Vozes

Nenhuma das 12 linhas trocadas nas cenas está em `voz_cena.json`. As duas que têm tradução já tinham `id` fixo.

## Provas

- **Falhavam antes:** com os testes novos e o código antigo, `evo_retomada` deu 10 falhas (agenda, semana 6 nas duas rotas, abertura da semana 2 e frases). A volta da pausa deu 6 em 6.
- **Agora:** lint limpo; `evo_retomada` 26, `epilogo_vivo` 10, `evo_notebook` 67, `evo_jogos` 39, `evo_lancamento` 17, `evo_saude` 109 e `evo_corporativo` 46, sem falha.
- `epilogo_vivo`, `evo_notebook` e `evo_saude` rodaram antes do conserto da voz nos joguinhos, e `evo_lancamento` antes do último ajuste dele. De lá para cá só mudaram `joguinhos.rpy` e testes. As outras rodaram na versão final.
- **Um caso oscilou:** `evo_corporativo::arquivo_por_teclado_com_texto_maior`. Falhou uma vez na suíte e uma vez sozinho: a seta para baixo não chegou a "Perguntar ao Jorge". Depois passou 9 seguidas sozinho e mais uma na suíte inteira. Na base passou 6 de 6. As duas falhas foram em rodadas lentas, com a máquina ocupada, e nada desta branch mexe nessa tela. A causa exata não está provada.
- Python: 79 de 86 módulos. Os outros 7 são os mesmos de antes, por arquivos de `docs/arte`, `docs/catalogo` e `docs/validacao` que não vêm no worktree. Rodaram antes do conserto dos joguinhos. `test_full_catalog` não rodou, como pedido.
- Nenhuma cena perdeu palavra (123236 antes, 123237 agora). Linhas citadas conferidas.
- Não fiz capturas novas: as do bilhete e do epílogo, da rodada anterior, mostram o mesmo desenho.

## Falta

- `movimento_ambientes.rpy`, da coordenação: `encaixes.md`, com `encaixes.py`.
- Inglês dos textos: `textos-novos.md`, já com as frases desta rodada.
- Esta pasta está mais nova que a cópia em `docs/evolucao-2026-12-28/achados/auditoria-final/pendencias/`. Não mexi na cópia.
