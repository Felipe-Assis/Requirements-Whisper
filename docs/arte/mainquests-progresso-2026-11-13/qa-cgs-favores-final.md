# Integração final dos favores — 13/11

Janela exclusiva 03h20–03h33, autorizada em `msg_172695e3367c`, encerrada com SDK liberado. Os oito arquivos do [manifesto do lote 2](cgs-favores-lote2-manifesto.json) coincidiram com seus hashes antes do SDK. São sete CGs (cinco famílias, duas variantes) e um fundo; Prova já estava integrada, portanto esta rodada acrescenta quatro famílias de CGs, não cinco.

## Resultados atuais

| Suíte | Casos / asserções | Escopo |
|---|---|---|
| `cgs_favores_sete` | 96 / 507 | Doze famílias dedicadas, duas variantes noturnas, normal/ampliada, recusa, cancelamento, ausência de fotos, retorno do Varal e save/load/rollback. |
| `cgs_favores_reuso` | 9 / 24 | J3 e J2 orla/café dia/café noite no consumidor real; Skip do Varal. |
| `favores_integracao` | 31 / 107 | Agenda, custos, salas, aceites, recompensas, interrupção, save/load e rollback. |
| `cgs` | 10 / 41 | Camada, limpeza, preferências, Skip e mecanismo genérico; não confundir com captura de todas as artes. |

Total: **146 casos/679 asserções**, sem falhas na repetição final. Lint **03h33m26 limpo**, 6.160 blocos, 370 menus, 519 imagens e 132 telas. Os 55 testes Python de catálogo, favores e documentos também passaram. [Snapshot por hash](snapshot-qa-cgs-final.json) e [capturas/logs](evidencias-cgs-finais/) preservam 19 imagens verificadas nesta janela: 18 CGs e o abrigo noturno. As capturas normais/ampliadas de cada variante são distintas; uma execução não foi transferida a outra variante.

## Consumidores

| Favor | Imagem e momento | Condição / limite |
|---|---|---|
| Mostra | `favor_mostra`, evento | Somente formato dupla; mesa/seta não usam essa imagem. |
| Prova | `favor_prova`, retorno | Folhas antes da decisão de revisão; não concede nota. |
| Concurso de Joice | `j3`, apresentação da peça no evento | Antes das falas de avaliação e do registro do resultado; não antecipa escolha ou classificação. Reuso da CG existente. |
| Feira | `favor_feira` / `favor_feira_noite`, preparar | Após Mesa de trocas, antes da escolha; luminária ainda pertence a Nair. |
| Jantar | `favor_jantar`, preparar | Depois da consulta à cozinha, antes do cardápio; contracampo interno sem janela, pote fechado e passagem livre. |
| Cineclube | `favor_cineclube`, preparar | Envelope antes da confirmação da sessão. |
| Varal | `favor_varal_chuva` / `favor_varal_chuva_noite`, preparar | Após aceite, antes da composição; painéis vazios e envelope seco. |
| Campus pelo avesso | `favor_campus_avesso`, selecionar | Exige três quadros já feitos; versos não fixam ordem ou destino. |
| Foto de Joice | `j2_orla` / `j2_cafe` / `j2_cafe_noite` | Reuso dos consumidores existentes, conforme local/período. |
| Portfólio | `favor_portfolio`, preparar | Não antecipa aprovação do arranjo. |
| Catálogo | `favor_catalogo`, retorno | Risco/condição continuam decisão do roteiro. |
| Academia | `favor_academia`, preparar | Nome exibido Antônio; IDs legados preservados. |
| Voluntariado | `favor_voluntariado`, preparar | Não confirma disponibilidade de terceiros. |
| Animais | `favor_animais`, preparar | Não concede adoção ou recompensa. |

Esta matriz registra consumidores, não concede check por leitura estática. Cada check no catálogo requer imagem, fontes, teste e captura com hashes atuais. Os testes anteriores permanecem como histórico quando uma fonte compartilhada muda.

## Abrigo e continuidade

`favor_aterro_abrigo_noite` agora aponta para `aterro_abrigo_noite.png`, substituindo a coloração da base diurna. A base diurna permanece. O seletor de exposição diurna e a camada de impressões continuam condicionados às escolhas existentes; nenhuma agenda, custo, conquista ou recompensa foi alterada pelos ganchos.

As imagens foram abertas: iluminação noturna vem de spots/postes; não há chuva caindo nem exposição antecipada. As duas variantes da Feira têm largura de 1671 px; as demais CGs deste lote têm 1672 px. O motor encaixa os arquivos sem alterar os originais; isso não promete alinhamento pixel a pixel em dissolução.

Primeira execução: 89 casos passaram e sete falharam. Seis falhas eram uma leitura de música anterior ao fim do crossfade no salto controlado para Campus; a sétima era uma variável do teste perdida no rollback. A fixture agora espera a faixa resolvida e mantém a referência de comparação fora do save. Não houve mudança da implementação sonora.

A inspeção encontrou um defeito visual independente: fotos e pregadores estavam em y≈600, abaixo da corda efetivamente renderizada em y≈385. A camada `varal_exposicao_material` foi reposicionada entre os painéis, com fotos em y≈390 e pregadores em y≈375, preservando seleção e arquivos. As capturas diurna e noturna ampliadas após a correção mostram as três fotos completas acima do diálogo. A matriz de retorno cobre rodízio confirmado, história com uma foto e segunda etapa pendente sem antecipar imagens. [Antes noturno](evidencias-cgs-finais/historico-primeira-tentativa/varal_exposicao_rodizio_h19_maior.png), [depois noturno](evidencias-cgs-finais/cgs_favores_sete/varal_exposicao_rodizio_h19_maior.png) e [pendente sem fotos](evidencias-cgs-finais/cgs_favores_sete/varal_exposicao_segunda_etapa_h19_maior.png).

## Fechamento documental

Revisão documental final: as 12 fachadas de Bandejão, Café da esquina, Mercado, Cineclube, Galeria e Academia estão classificadas como exteriores de chegada intencionalmente sem NPC fixo. O abrigo noturno é base de composição: fotos/pregadores seguem escolha e retorno confirmados; a etapa pendente conserva o varal vazio. Esses estados não concedem check de execução nem inventam ocupação. J3 foi descrita como apresentação anterior à avaliação/resultado, conforme seu consumidor. Nenhum runtime, teste histórico ou hash de fonte do quarto foi alterado nesta revisão.

Geradores reconciliados: **785 arquivos**, 35 com execução amostrada por hash (18 CGs, 16 fachadas e o abrigo noturno), 644 referências estáticas, 99 reservas e sete arquivados. **2.871 links**, 83 movimentos históricos com integridade e quatro regressões de classificação passaram. O abrigo noturno inicialmente aparecia sem localidade; o teste reproduziu a falha e a correção no gerador o associa ao Aterro. Desktop e mobile 390 px: lightbox e evidências acessíveis, sem imagens quebradas ou overflow horizontal. Duas gerações consecutivas da matriz/JS tiveram os mesmos bytes; `build_full_catalog.py --check` também passou. [Verificação documental](verificacao-documental-final.json).

Runtime e documentos desta entrega estão congelados para revisão/consolidação do coordenador. [Lista seletiva e hashes](lista-seletiva-final.json) separa deltas próprios, arquivos compartilhados da correção Unicode e documentos/capturas. Arte e proveniência dos produtores usam seus manifestos próprios. Nenhum commit foi feito pelo worker; a única etapa coordenadora continua em andamento até o commit real.

## Limites de validação

SDL dummy: validar resolução/restauração de música não equivale a audição artística. Não se trata de campanha inteira nem teste web. Quarto e fachadas têm evidências anteriores separadas; somente fontes que ainda coincidam podem sustentar os respectivos checks.

O snapshot dos documentos compactos continua com todas as fontes coincidentes. O snapshot parcial anterior de fachadas/CGs tem cinco fontes compartilhadas superadas (`cgs`, nomes, `favores_mundo`, Academia e suíte de CGs); seus hashes não foram reescritos. A mudança em `favores_mundo` nesta janela é o alias do abrigo, mas o catálogo invalida conservadoramente qualquer evidência que dependa do hash integral desse arquivo. Isso não é um defeito observado no quarto e não motivou repetir sua suíte sem alteração funcional. Os 14 casos/84 asserções anteriores do quarto continuam disponíveis como histórico contextual.
