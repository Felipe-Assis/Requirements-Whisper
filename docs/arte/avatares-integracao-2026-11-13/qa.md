# Integração dos sete retratos

> Atualização documental pós-commit `2d30817`: integração e sete retratos consolidados; ocorrências e falas reais incorporadas ao catálogo. Os itens abaixo preservam o estado da janela SDK original. O manifesto original continua um snapshot dessa janela, inclusive do texto deste relatório antes desta nota. Coordenação atual: plano mainquests de 13/11.

- [concluído em 2d30817] Integração, verificação dirigida e consolidação.
- [concluído] Manifesto do artista e sete hashes RGBA 1254×1254 conferidos; inspeção visual conjunta.
- [concluído] Identidades dos Characters e consulta de retrato ligados às falas existentes.
- [concluído] Motor 16/79, regressão do seletor 32/146, 11 testes CPU, lint 04:53 limpo e manifesto de deltas.
- [concluído nesta reconciliação documental] Ocorrências do integral com hashes, falas e evidências da versão consolidada.

Manifesto recebido: `../avatares-favores-2026-11-13/avatares.json`, SHA256 `7220d24574e5a3f8b5e57e86a9ca4671f7ad26c7041c92ce65269c30941e9813`. Nenhuma imagem foi modificada. O helper usa a imagem inteira, sem recorte pelo alfa, dentro da coluna já aprovada da moldura de fala.

## Consumidores

| Pessoa | Cena existente | Fala conferida |
|---|---|---|
| Dora | `favor_historia_varal_chuva`, preparar | “Veio ver a mostra?” |
| Iara | `favor_historia_varal_chuva`, preparar | “E o meu trabalho é a parte comprida.” |
| Lia | `favor_historia_jantar`, preparar | “Como assim sete?” |
| Guto | `favor_historia_jantar`, preparar | “Pequena com sete pessoas.” |
| Dona Nair | `favor_historia_feira`, preparar | “Pode olhar. Só o rádio…” |
| Ademar | `favor_historia_cineclube`, evento/roda | “Tiraram a placa para pintar o muro.” |
| Nina | `favor_historia_concurso_joice`, preparar após aceitar | “Posso sentar antes…” |

Os sete `Character` recebem seu próprio `image` tag. `retrato_remoto_na_fala()` consulta a identidade da fala atual e retorna o PNG correspondente; não depende de fundo, CG ou personagem mostrado anteriormente. Não existem novos `show` nem sprites de corpo inteiro. Guto não substitui `npc_roommate`; Ademar continua participante, não funcionário. Nenhuma fala, custo, vínculo, estado de favor ou áudio foi alterado.

Narração e outros falantes não herdam esses sete avatares. CG ativa continua sem retrato adicional. Consulta, saída e retorno ao mapa não mantêm um busto no cenário porque a integração não cria imagem na camada master. Os retratos remotos do telefone mantêm seu caminho anterior de seleção.

## Verificação

O teste CPU falhou antes da implementação por não encontrar o retrato de Dora; após a integração, passou junto dos dez testes do seletor. Duas rodadas iniciais passaram em 15/16 casos: o timeout veio do fixture procurar “Agora não” em vez do botão real “Recusar este favor”. Corrigido apenas o teste, que também confere rollback de Iara para Dora dentro da mesma conversa antes da saída. A entrada de Ademar foi corrigida para `favor_cine_sala`, mantendo o HUD coerente com a etapa evento/roda.

Resultados finais e hashes serão registrados no manifesto desta pasta. Testes dirigidos não equivalem à campanha inteira ou ao pacote web; driver de áudio dummy não comprova audição artística. A galeria integral congelada não foi regenerada: ocorrências ficam pendentes da consolidação expressamente solicitada.

## Fechamento desta janela

Passaram 48 casos e 225 asserções no total; onze testes CPU passaram. Lint limpo em 13/11/2026 04:53:09. Foram inspecionadas as 18 capturas dos avatares (14 pessoa/fonte, narração, CG, consulta e mapa), incluindo Ademar com o HUD correto da sala de projeção. Quatro capturas representativas da regressão remota acompanham o log completo. SDK liberado.

A saída conferida recusa o favor real, retorna ao chamador de teste e abre a screen de mapa; não simula uma campanha inteira nem confirma todas as rotas de deslocamento. O manifesto separa fontes, hashes de assets imutáveis e baseline dos dois arquivos compartilhados; delta-runtime.patch contém apenas esta rodada. Sem commit ou HTML regenerado.

Limpeza: remocao de `X:/dev-tmp/requirements-whisper/avatares-integracao` rejeitada pela politica automatica apos verificacao do caminho e LiteralPath; nenhuma repeticao. Evidencias permanentes ja copiadas; sobra comunicada ao coordenador.
