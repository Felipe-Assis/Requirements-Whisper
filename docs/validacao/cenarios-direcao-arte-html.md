# Verificação do caderno de direção de cenários

Documento conferido entre 11 e 12/11/2026. Esta entrega é planejamento: não gera arte nem corrige o motor.

## Primeira passagem no navegador

Chromium isolado via Playwright, abrindo o HTML por `file://`, nas resoluções 1440×900 e 390×844:

- 23 fichas renderizadas em cada resolução.
- Nenhuma imagem com caminho preenchido falhou ao carregar.
- Nenhuma âncora interna sem destino.
- Nenhum erro JavaScript capturado.
- Largura do documento igual à janela, sem rolagem horizontal da página.
- Busca sem resultados mostra o aviso correspondente.
- Filtro P0 mostra somente fichas P0.
- Modal abre; Escape fecha; foco retorna ao botão de origem.
- Capturas de desktop e celular inspecionadas visualmente. A página preserva imagens inteiras e separa referência de proposta.

Essa passagem antecedeu o complemento pedido sobre integração de novos lugares e contagem de transições. A versão ampliada passou pela conferência final abaixo.

## Ampliação de texto

Uma conferência adicional com a fonte raiz passando de 16 para 32 px encontrou largura de 538 px numa janela de 390 px. Textos e nomes de arquivos aumentavam a largura mínima de células da auditoria. A correção de largura mínima das células e quebra de texto reduziu esse problema; um segundo passe identificou o título longo da seção de transições. Ambos foram corrigidos sem esconder o overflow da página. As tabelas continuam com rolagem própria.

## Conferência final da versão ampliada

Nova execução no Chromium, em 1440×900 e 390×844, com movimento reduzido:

- 24 fichas da auditoria, cinco módulos de novos lugares, 15 linhas de integração por rota e 15 linhas de produção renderizados nas duas janelas.
- Nenhuma imagem com caminho preenchido falhou ao carregar; nenhuma âncora interna sem destino; nenhum erro JavaScript.
- Documento com largura de 1440 e 390 px, respectivamente. Depois de dobrar a fonte raiz de 16 para 32 px, nenhuma rolagem horizontal da página em ambas as janelas.
- Busca sem resultados, filtro P0, modal, Escape e retorno de foco conferidos novamente.
- Capturas de início, módulo de novos lugares e matriz de transições inspecionadas. Referências e propostas são identificadas; nenhuma imagem de proposta é apresentada como arte nova produzida.
- 97 arquivos do inventário técnico continuaram com os mesmos SHA-256. O verificador dos 63 arquivos preexistentes do autor não encontrou alterações.
- O plano distingue 17/27 caminhos novos, 26/36 arquivos finais do recorte e substituições condicionais de bases existentes. Os nove caminhos atuais não são apresentados como nove artes aprovadas. O ônibus tem avaliação explícita antes de derivar horários.

As contagens se referem ao recorte documentado, não a todo o acervo do jogo. A necessidade de objetos, poses e recortes de primeiro plano fica fora da soma dos fundos e depende da composição futura.

## Investigações relacionadas

- [Versão, branches e transições](auditoria-versao-transicoes-2026-11-11.md): as seis imagens de transição estão no pacote 1.7.0 com os bytes conferidos; a ausência relatada em uma passagem específica ainda exige reprodução. Preferências e condições do fluxo podem suprimir as imagens.
- [Composição das cenas](auditoria-composicao-cenas-2026-11-11.md): o retrato remoto de Emily usa um transform de corpo inteiro e fica atrás do diálogo. O notebook exige calibração contextual; o campus precisa de tratamento de planos. Nenhuma dessas correções foi aplicada nesta rodada.
- [Mapeamento dos fundos](../design/auditoria-cenarios-mapeamento-2026-11-11.md): aliases, arquivos, filtros e referências são evidência estática, não cobertura completa de todas as partidas.

## Limites

O teste do HTML não é um teste de jogabilidade. Não foi executado SDK nesta rodada documental, nem foram alterados saves, preferências, sprites, fundos, transições, CGs ou arquivos de áudio.

As capturas e o script de conferência desta rodada ficaram em `X:/dev-tmp/requirements-whisper/auditoria-cenarios-html/`. A limpeza desse diretório foi rejeitada pela revisão automática com `blocked by policy`, mesmo com verificação explícita do caminho. Não houve tentativa por outro mecanismo. A pasta foi retida, com responsabilidade desta coordenação; os resultados relevantes estão registrados neste documento. Não foram removidos arquivos ou recursos de outras sessões.
