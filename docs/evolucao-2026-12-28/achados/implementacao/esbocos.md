# Que esboço cada frente segue

O dono aprovou o que viu nas páginas. **Quem implementa abre a página e as imagens antes de escrever a tela, e entrega uma captura do jogo ao lado do esboço.** A tela do jogo não precisa ser igual ponto a ponto, porque o Ren'Py desenha diferente. Precisa ter as mesmas partes, a mesma ordem, a mesma identidade e o mesmo capricho. Diferença grande é explicada no relatório.

- **Vale** é a versão aprovada por último. **Origem** serve só para entender de onde veio: se divergir, vence a coluna Vale, e acima dela o texto de [decisoes.md](../../decisoes.md).
- As imagens ficam em `X:/dev-tmp/requirements-whisper/evolucao/referencias/`. O nome começa pelo protótipo. Para refazer: `python docs/evolucao-2026-12-28/achados/implementacao/ferramentas/fotografa.py <saída> <porta> <página>`.
- Para mexer no protótipo, abra a página no navegador. O código está em `prototipos/`.
- As imagens de cenário e de pessoas usadas nos esboços estão em `telas/` e saíram do próprio jogo.

## 1A Movimento

| Código | O que é | Vale | Origem |
|---|---|---|---|
| M01 | Oito cenas vivas | `vivo:onibus` ([R4](../../rodada-4.html), 3 imagens), `vivo:casarao` ([R4](../../rodada-4.html), 3 imagens), `vivo:terraco` ([R4](../../rodada-4.html), 3 imagens), `vivo:republica` ([R4](../../rodada-4.html), 3 imagens), `vivo:servidores` ([R4](../../rodada-4.html), 3 imagens), `vivo:quarto` ([R4](../../rodada-4.html), 3 imagens), `vivo:escritorio` ([R4](../../rodada-4.html), 3 imagens), `vivo:final` ([R4](../../rodada-4.html), 3 imagens) | — |
| M02 | Seis chegadas | `vivo6:torre` ([R6](../../rodada-6.html), 3 imagens), `vivo6:saude` ([R6](../../rodada-6.html), 3 imagens), `vivo6:mercado` ([R6](../../rodada-6.html), 3 imagens), `vivo6:cineclube` ([R6](../../rodada-6.html), 3 imagens), `vivo5:cafe` ([R5](../../rodada-5.html), 3 imagens), `vivo5:copa` ([R5](../../rodada-5.html), 3 imagens) | `vivo5:torre` ([R5](../../rodada-5.html), 3 imagens), `vivo5:saude` ([R5](../../rodada-5.html), 3 imagens), `vivo5:mercado` ([R5](../../rodada-5.html), 3 imagens), `vivo5:cineclube` ([R5](../../rodada-5.html), 3 imagens) |
| M05 | Telas acesas, com luz para a frente a 150%, e vapor do café | `vivo7:saude7` ([R7](../../rodada-7.html), 3 imagens), `vivo7:startup7` ([R8](../../rodada-8.html), 3 imagens), `vivo7:central7` ([R7](../../rodada-7.html), 3 imagens), `vivo7:compasso7` ([R7](../../rodada-7.html), 3 imagens), `vivo6:cafe-vapor` ([R6](../../rodada-6.html), 3 imagens) | `vivo6:telas` ([R6](../../rodada-6.html), 3 imagens) |

## 1B Telas

| Código | O que é | Vale | Origem |
|---|---|---|---|
| T01 | Uma cara por empresa | `marca4` ([R4](../../rodada-4.html), 2 imagens) | `defeitos` ([R3](../../rodada-3.html), 6 imagens) |
| T02 | Telas do sistema | `cara` ([R3](../../rodada-3.html), 6 imagens) | — |
| T03 | Preferências de voz e movimento | `prefs4` ([R4](../../rodada-4.html), 1 imagens) | — |
| T04 | Carregar que explica | `volta` ([R3](../../rodada-3.html), 4 imagens) | — |
| T05 | Onde eu parei | `parei7` ([R7](../../rodada-7.html), 3 imagens) | `volta5` ([R5](../../rodada-5.html), 2 imagens) |
| J10 | Palavra difícil | `toque` ([R3](../../rodada-3.html), 3 imagens) | — |

## 1C História

| Código | O que é | Vale | Origem |
|---|---|---|---|
| H01 | A blusa | `blusa5` ([R5](../../rodada-5.html), 3 imagens) | — |
| H03 | Pausas | `silencio5` ([R5](../../rodada-5.html), 3 imagens), `pausa7` ([R7](../../rodada-7.html), 4 imagens) | `silencio4` ([R4](../../rodada-4.html), 1 imagens) |
| V03 | A ligação inteira | `ligacao4` ([R4](../../rodada-4.html), 4 imagens) | — |

## 1D Bancadas

| Código | O que é | Vale | Origem |
|---|---|---|---|
| J07, J08 | Régua das 72 horas e desafio do Kauã | `limite` ([R3](../../rodada-3.html), 6 imagens) | — |
| C07 | Teste animado | `teste7` ([R7](../../rodada-7.html), 7 imagens) | — |
| D12 | Tela do GranaGo com verde e ícones | `fases6` ([R6](../../rodada-6.html), 12 imagens), `marca4` ([R4](../../rodada-4.html), 2 imagens) | `defeitos` ([R3](../../rodada-3.html), 6 imagens) |

## 2A Celular

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C01, C09 | Tela inicial, arrumação, Guardados e papel de parede | `celular8` ([R8](../../rodada-8.html), 7 imagens), `celular7` ([R7](../../rodada-7.html), 8 imagens) | `celular4` ([R4](../../rodada-4.html), 6 imagens) |
| C02, C03 | Papo | `papo5` ([R5](../../rodada-5.html), 7 imagens), `celular4` ([R4](../../rodada-4.html), 6 imagens) | — |
| C05, C13 | Mapa e aonde ir | `mapa5` ([R5](../../rodada-5.html), 3 imagens), `aonde` ([R3](../../rodada-3.html), 3 imagens) | — |
| C16 | Tempo de hoje | `celular8` ([R8](../../rodada-8.html), 7 imagens) | — |

## 2B Notebook

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C10 | Mesa do notebook | `notebook4` ([R4](../../rodada-4.html), 5 imagens) | — |
| H06 | Livro do estágio | `frases5` ([R5](../../rodada-5.html), 2 imagens) | — |
| H07 | Tem exceção? | `volta5` ([R5](../../rodada-5.html), 2 imagens) | — |

## 2C Mensagens

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C03, C04 | Uma conversa só e mensagens que chegam | `papo5` ([R5](../../rodada-5.html), 7 imagens) | `celular4` ([R4](../../rodada-4.html), 6 imagens) |

## 2D Empresas

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C07 | O aplicativo que evolui, quatro momentos | `fases6` ([R6](../../rodada-6.html), 12 imagens) | `fases5` ([R5](../../rodada-5.html), 5 imagens) |

## 2E Outros aplicativos

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C09 | Copa, Contas, Portal do Aluno, Joice, tocador, Vagas e wiki | `apps6` ([R6](../../rodada-6.html), 12 imagens) | `apps5` ([R5](../../rodada-5.html), 3 imagens) |

## 2F Câmera

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C14 | Câmera e álbum | `camera8` ([R8](../../rodada-8.html), 6 imagens) | — |

## 2G Joguinhos

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C15 | Cabe Mais Um | `joguinho8` ([R8](../../rodada-8.html), 5 imagens) | — |
| C17 | Frescobol, Xô, Pombo! e menu | `pombo10` ([R11](../../index.html), 6 imagens), `frescobol10` ([R10](../../rodada-10.html), 6 imagens), `jogos10` ([R10](../../rodada-10.html), 4 imagens) | `jogos9` (sem imagem), `frescobol9` (sem imagem), `pombo9` (sem imagem) |

## 3A Startup

| Código | O que é | Vale | Origem |
|---|---|---|---|
| J01 | Plantão | `plantao` ([R3](../../rodada-3.html), 8 imagens) | — |
| J03 | Sábado | `sabado` ([R3](../../rodada-3.html), 6 imagens) | — |
| J05 | Leitura | `leitura` ([R3](../../rodada-3.html), 5 imagens) | — |
| J06 | A Bia responde | `bia` ([R3](../../rodada-3.html), 7 imagens) | — |
| J09 | Comece fazendo | `comece` ([R3](../../rodada-3.html), 6 imagens) | — |
| J12 | Ao pé da letra | `letra4` ([R4](../../rodada-4.html), 2 imagens) | — |
| C06 | GranaGo com o Rafa | `celular` ([R3](../../rodada-3.html), 9 imagens) | — |
| J14 | Bastão | `bastao5` ([R5](../../rodada-5.html), 3 imagens) | `bastao4` ([R4](../../rodada-4.html), 3 imagens) |

## 3B Saúde

| Código | O que é | Vale | Origem |
|---|---|---|---|
| J02 | Balcão | `balcao` ([R3](../../rodada-3.html), 6 imagens) | — |
| H11 | A ficha que volta | `ficha7` ([R7](../../rodada-7.html), 6 imagens) | — |

## 3C Corporativo

| Código | O que é | Vale | Origem |
|---|---|---|---|
| J13 | Por que isso está aqui? | `porque4` ([R4](../../rodada-4.html), 4 imagens) | — |

## 3D Fim e quarto

| Código | O que é | Vale | Origem |
|---|---|---|---|
| J04 | Três empresas | `empresas` ([R3](../../rodada-3.html), 5 imagens) | — |
| J11 | Por que terminou assim? | `porque` ([R3](../../rodada-3.html), 2 imagens) | — |
| H05 | Curta do estágio | `curta6` ([R6](../../rodada-6.html), 7 imagens) | `curta` ([R3](../../rodada-3.html), 3 imagens), `curta4` ([R4](../../rodada-4.html), 5 imagens), `curta5` ([R5](../../rodada-5.html), 4 imagens) |

## 4B Tocador de voz

| Código | O que é | Vale | Origem |
|---|---|---|---|
| V01 | Voz da cena e Repetir fala | `voz` ([R3](../../rodada-3.html), 4 imagens) | — |

## 3E Cenas comuns

| Código | O que é | Vale | Origem |
|---|---|---|---|
| C08 | O aplicativo da outra rota | `vizinho5` ([R5](../../rodada-5.html), 6 imagens) | — |
| H04 | A Vó | `vo7` ([R7](../../rodada-7.html), 6 imagens), `casa6` ([R6](../../rodada-6.html), 7 imagens) | `casa5` ([R5](../../rodada-5.html), 4 imagens) |
| H12 | Ligações | `ligacoes8` ([R8](../../rodada-8.html), 8 imagens) | — |

## Rodada 12 e pedidos de 29 e 30/12

A página é a [rodada 12](../../rodada-12.html), com as imagens em `r12/`. Quando a referência é texto, o texto manda.

| Código | Frente | O que seguir |
|---|---|---|
| P01, P02 | 1E | Seção "luz" e "sombra" da página; votos no fim de [votos.md](../../votos.md) |
| P03 | 1H | Voto: nada de móvel grande; objetos pequenos nas aproximações |
| P05 | 1F | Seção "emotes" e [emotes.md](../rodada-12/emotes.md) |
| P07, P08 | 1G | [som-e-visual.md](../rodada-12/som-e-visual.md), corrigido pelo voto: partir do som de hoje |
| P09 | 1D, 2A, 3D, 1G | As oito escolhas de [som-e-visual.md](../rodada-12/som-e-visual.md) |
| P10, P16 | 1C, 2A, 2B | [Ideia 1](../rodada-12/engajamento.md), "O que eu cortaria" e o roteiro A, da caneca |
| P11 | 3B | [Ideia 4](../rodada-12/engajamento.md) |
| P12 | 3A | [Ideia 2](../rodada-12/engajamento.md) e o roteiro B, do túnel |
| P13 | 3A, 3C | [Ideia 5](../rodada-12/engajamento.md) |
| P14 | 3A | [Ideia 3](../rodada-12/engajamento.md) |
| P15 | 3E, 3D | [Ideia 6](../rodada-12/engajamento.md) |
| M08 | 1A | Mesmo jeito das seis chegadas de M02, uma entrada própria por lugar |
| M09 | 1I | Pedido literal em [votos.md](../../votos.md) |
| J16 | 3C | [Parecer, item 5](../parecer-design-e-aprendizagem.md) |
| J17 | 3H | [Rua da Ladeira](comunidade/final.md) e [arte](comunidade/arte/README.md) |
| H15 | 3B | [Propostas, item 5](../../propostas.md) |
| T06 | 2E | [Propostas](../../propostas.md), marca de rota feita, com o portal de `apps6` |
| H14 | 2C, 3C | [R9](../../propostas-rodada-9.md) e [R10](../../propostas-rodada-10.md) |

## Sem protótipo próprio

J15, C11, C12, D1 a D11, H02, H08, H09, H10, H13, M03, M04, M06, M07 e E01 valem pelo texto de [decisoes.md](../../decisoes.md) e das páginas em texto (`propostas-rodada-*.md`). Os doze momentos de M03 têm os tempos no [parecer de movimento](../rodada-4/parecer-movimento.md).
