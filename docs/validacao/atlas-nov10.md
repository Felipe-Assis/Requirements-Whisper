# Atlas — revisão de 10 de novembro

O atlas reúne a consulta da cidade pública, a oficina com Daiana, os artefatos das três rotas e a comparação entre os originais preservados e a arte atual de Joice, Rayane e Ítalo. O pacote Windows 1.4 de 9/11 aparece como histórico; não certifica esta revisão.

## Escopo

As referências anteriores ficam em `docs/arte/referencias-2026-11-10`, fora do inventário de mídias do jogo. O comparador usa caminhos exatos e hashes em `artRevisions`. O retrato de Joice permanece igual. Rayane mantém o cabelo loiro escuro; o estudo intermediário arquivado não entra como arte atual.

As quatro capturas da cidade e as seis dos artefatos são saídas reais de fixtures do motor. Elas mostram estados preparados, sem representar uma partida completa. As duas capturas do Farol têm 1920 × 1080 px e o rótulo “Caso correspondente à amostra atual”; foram copiadas sem redimensionar da rodada final em `X:/dev-tmp/requirements-whisper/cidade-arte-qa/revisao/capturas/final`.

## Verificação

O inventário foi gerado após os 17 sprites de Joice e suas referências entrarem no índice. Há 30 pares: 18 de Joice, incluindo o retrato igual, seis de Rayane e seis de Ítalo. As referências anteriores e o estudo intermediário não contam como mídias do jogo. A cidade tem 49 pontos de interesse, incluindo os quatro espaços públicos replicados nas três rotas.

| Verificação | Resultado |
| --- | --- |
| `python -m unittest tools.test_full_catalog` | 26 testes passaram |
| Chromium 131, `file://` | 30 pares carregaram; sem erros JavaScript ou requisições HTTP |
| Firefox 159, `file://` | 30 pares carregaram |
| Retrato de Joice | Mesmo arquivo nos dois lados, identificado em texto |
| Cidade no Chromium | Três entradas públicas por rota, custo de 15 min; oficina disponível na semana 2, custo de 45 min |
| Teclado e modal | Seletor nativo operável no Chromium; Esc fecha e devolve foco ao cartão nos dois navegadores |
| Tela estreita | 390 px nos dois navegadores; um par empilhado, sem rolagem horizontal da página ou imagens quebradas entre as carregadas |

O Firefox recebeu o viewport de 390 px por WebDriver BiDi, pois a janela nativa mantém largura mínima de 500 px. A inspeção visual conferiu escala, legendas, caminhos e hashes dos pares. As capturas documentais estão em [Joice no desktop](atlas-nov10/joice-desktop.png), [Rayane no desktop](atlas-nov10/rayane-desktop.png), [Ítalo no desktop](atlas-nov10/italo-desktop.png) e [Joice em 390 px no Firefox](atlas-nov10/joice-mobile-firefox.png). São capturas do atlas no navegador; as composições no motor estão em [revisao-arte-nov10](capturas/revisao-arte-nov10/).

A revisão não certifica todos os filtros ou diálogos de uma partida. O último commit que alterou `game/` e o digest das fontes atuais têm rótulos separados. Alterar fontes ou documentos após a geração exige atualizar novamente o inventário.

Os scripts, perfis e capturas intermediárias ficam em `X:/dev-tmp/requirements-whisper/cidade-arte-qa/atlas`, para revisão e limpeza pelo coordenador. Foram reutilizados o Chromium/Playwright e o Firefox/Selenium locais. Nenhum navegador ou dependência foi instalado, nenhum servidor foi aberto e nenhum recurso Docker foi criado.
