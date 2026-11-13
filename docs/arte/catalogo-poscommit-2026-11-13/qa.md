# Reconciliação documental após 2d30817

Integração de mainquests, presença e sete avatares consolidada na main local em `2d30817`. O commit posterior `6013fd5` documenta a proposta de campeonato; não acrescenta favor jogável. Esta entrega altera somente catálogo, geradores e documentação. A coordenação documental permanece em andamento no plano mainquests até o commit do coordenador.

## Ocorrências e versões

O catálogo enumera 792 arquivos: 663 com referência estática, 99 em reserva, sete arquivados e 23 com execução amostrada válida por hash. As 99 reservas não são 99 defeitos confirmados. Há 47 ocorrências históricas com evidência superada; seus checks não foram renovados artificialmente. As bases atuais do quarto continuam como referência estática.

Os sete retratos têm 69 falas estáticas nomeadas, sete vínculos dinâmicos ao helper e sete registros de execução, cada qual com captura normal/ampliada. O vínculo exige tanto Character com image id quanto hook de retrato; Guto não se confunde com npc_roommate. São retratos na moldura, não sprites fullbody nem novas CGs.

| Retrato | Localidade | Falas estáticas | Capturas conferidas |
|---|---|---:|---:|
| Dora | Aterro | 7 | 2 |
| Iara | Aterro | 12 | 2 |
| Lia | República | 14 | 2 |
| Guto | República | 7 | 2 |
| Dona Nair | Praça | 18 | 2 |
| Seu Ademar | Cineclube | 6 | 2 |
| Nina | Mercado | 5 | 2 |

Imagem, fontes, consumidores, screen de fala, teste e capturas coincidem com os snapshots da integração e da presença. A fixture executou Saúde, semana 5, 16h, etapa preparar (Nina após aceitar; Ademar evento/roda). Isso não comprova todas as rotas, semanas ou condições de acesso. Falas estáticas mostram as condições locais e não recebem check por regex.

O [manifesto original](../avatares-integracao-2026-11-13/manifesto-integracao.json) permanece intacto. Seu hash do relatório QA refere-se à versão anterior à nota de supersessão acrescentada agora; não é hash da nota posterior. Os 48 casos/225 asserções são da janela SDK histórica, não de uma nova execução nesta tarefa. Nenhum SDK foi iniciado.

## Verificações documentais

- Geradores existentes executados; segunda geração de localidades idêntica por SHA-256.
- `build_full_catalog.py --check` passou após a última regeneração; a primeira conferência havia detectado fontes documentais atualizadas entre as gerações e foi reconciliada. `git diff --check` dos arquivos editados passou.
- `check_locality_catalog`: 792 arquivos/hashes e fontes, 2.875 links HTML, 83 movimentos com integridade e quatro regressões de classificação passaram.
- Seis testes de ocorrências passaram, incluindo invalidação de fonte/captura e separação de referência estática.
- Desktop 1440×900 e mobile 390×844: integral e sidequests sem overflow horizontal; imagens carregadas e proposta de campeonato distinta dos 14 favores jogáveis.
- Lightbox nativo com nome acessível, foco inicial em Fechar, foco contido ao Shift+Tab, Escape fecha e devolve foco ao card. Filtro reserva não retorna Dora; filtro e busca não alteram seus estados de evidência.
- Inspeção visual das duas capturas: retrato íntegro, botão Fechar visível, texto legível e conteúdo rolável. [Desktop](desktop.webp) e [mobile](mobile.webp).

Foi detectado cache antigo do JavaScript no navegador; os dois scripts da página integral receberam versão na URL. A renderização final carregou os 792 registros atuais.

## Preservação e limites

Não foram alterados runtime, imagens do jogo ou áudio, incluindo a prévia sonora externa. Arquivos autorais preexistentes ficaram fora da lista seletiva. Não foram abertos caminhos nativos antigos ausentes em C:; as referências preservadas permanecem no mapa de arquivamento em X: entregue pelo coordenador.

A auditoria antiga de 12/11 e suas matrizes continuam históricas, com link à matriz atual. Não há nova aprovação de campanha inteira, Web ou audição artística. O catálogo conserva as diferenças entre arte entregue, referência estática e execução amostrada.

As duas capturas pequenas foram salvas diretamente como evidência documental: o navegador recusou saída em X: por limitar arquivos à raiz do projeto. Nenhuma captura excessiva ou arte temporária foi criada no repositório.
