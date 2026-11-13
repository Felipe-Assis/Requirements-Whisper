# Revisão final - favores, fachadas e quarto

Aceito no escopo localizado, sem P1 encontrado. Revisão sobre o congelamento comunicado em `msg_a27284057407`, após o SDK do integrador encerrar. Nenhuma arte, fonte do jogo, UI ou áudio foi alterada; o SDK não foi executado por este revisor.

## Evidência conferida

O [snapshot final](../arte/mainquests-progresso-2026-11-13/snapshot-qa-cgs-final.json) coincide com os arquivos atuais: **19 imagens, 23 fontes e 216 evidências**, sem divergência SHA-256. Os quatro logs `test.txt`, lidos como UTF-16, confirmam **146 casos/679 asserções**, zero falhas: 96/507 CGs dedicadas, 9/24 reusos, 31/107 integração e 10/41 mecanismo. O lint preservado foi gerado às 03h33m26 e não contém diagnósticos. São execuções do integrador, não uma nova execução desta revisão.

Os **35 checks** da matriz foram revalidados independentemente contra imagem, fontes, teste e capturas no registro de ocorrências. Nenhum check depende apenas de declaração ou de evidência superada. Os quatro hashes do fechamento documental (duas bases JS e matriz JSON/MD) também coincidem. Os resultados de 55 testes Python, links e determinismo são do integrador; esta revisão conferiu os artefatos resultantes, sem repetir esses testes.

## Cobertura dos 14 favores

| Favor | CG | Gancho e limite |
|---|---|---|
| Mostra | `favor_mostra` | evento: somente dupla; retirada antes da fala seguinte |
| Prova | `favor_prova` | retorno: antes da decisão de revisão; sem nota pintada |
| Concurso | `j3` | reuso antes da escolha/resultado; sem prêmio antecipado |
| Feira | `favor_feira / favor_feira_noite` | preparar após aceite; luminária ainda de Nair |
| Jantar | `favor_jantar` | preparar antes do cardápio; pote fechado e passagem livre |
| Cineclube | `favor_cineclube` | preparar: envelope antes da confirmação |
| Varal | `favor_varal_chuva / favor_varal_chuva_noite` | preparar antes da composição; exposição por estado no retorno |
| Campus pelo avesso | `favor_campus_avesso` | selecionar exige três quadros; versos não fixam ordem/destino |
| Foto de Joice | `j2_orla / j2_cafe / j2_cafe_noite` | reuso conforme local e período; retirada antes de prosseguir |
| Portfólio | `favor_portfolio` | preparar antes da ordem das obras |
| Catálogo | `favor_catalogo` | retorno: decisão sobre condição continua no roteiro |
| Academia | `favor_academia` | preparar antes do formato de visita; Antônio visível |
| Voluntariado | `favor_voluntariado` | preparar antes do calendário; sem disponibilidade confirmada |
| Animais | `favor_animais` | preparar após aceite; Pingo distinto de Jujuba; sem adoção |

São 12 famílias dedicadas e dois reusos relevantes. O lote 2 contém cinco famílias, duas variantes noturnas e um BG de abrigo; não são oito famílias de CG. As três substituições do primeiro lote permanecem rastreadas no manifesto original. Estados de produção "runtime pendente" nesses manifestos são históricos: a prova de integração é o snapshot posterior, sem reescrever a proveniência.

A leitura dos consumidores e do mecanismo de CG não encontrou cobrança/recompensa adicional nem resultado concedido pela ilustração. Entrada após aceite/pré-condição e retirada antes das escolhas permanecem explícitas; Campus exige três quadros. Recusa, retorno, cancelamento, ausência de fotos, save/load/rollback e Skip têm testes localizados registrados. Horários preparados de teste não demonstram que toda agenda seja acessível em qualquer semana/rota.

## Inspeção visual

Foram abertas 16 capturas atuais com fonte ampliada, listadas e vinculadas por hash no JSON desta revisão: uma de cada família dedicada, os reusos J2 café noturno/J3 e dois estados do Varal. Cineclube mostra envelope e mãos acima da caixa; Animais mostra a pata de Pingo; Catálogo mantém livro/gesto legíveis. Nome **Antônio** aparece corretamente e os IDs legados permanecem preservados. Joice conserva cabelo preto e roupa correspondente ao momento observado.

Feira e Varal noturnos têm luz do ambiente e exterior escuro. Jantar funciona como contracampo interno sem janela. Folhas e versos sem texto decisivo não inventam nota, resultado ou ordem. No Varal confirmado, fotos e pregadores estão ligados à corda acima do diálogo; no estado pendente, não aparecem fotos. O cartão de Voluntariado tem a borda inferior coberta, mas a retirada da fita - gesto narrado - permanece legível; isso não exige nova arte.

## Fachadas, quarto e catálogo

As oito famílias somam 16 arquivos: República manhã/noite; Aceleradora, Bandejão, Café, Mercado, Cineclube, Galeria e Academia dia/noite. Todas têm check de execução vigente. O seletor e a chegada usam caminhos ativos; não foi encontrada referência `_deprecated` nesses consumidores ou no registro de CGs. A fachada identifica chegada, sem conceder acesso ao interior nem custo novo. Reuso diurno entre manhã/tarde é intencional; não faltam variantes obrigatórias.

O quarto conserva seus consumidores e composição por estado. As duas bases aparecem como referência estética, **sem check atual**, porque `favores_mundo.rpy` mudou após a execução anterior. Os 14 casos/84 asserções anteriores continuam históricos; não há evidência de novo defeito funcional e não se transfere seu aceite a uma fonte diferente. Notebook/celular e mural/lembranças continuam descritos como camadas; não se solicita repintura nem remapeamento nesta revisão.

A matriz final contabiliza 785 arquivos: 35 execuções, 644 referências estáticas, 99 reservas e sete arquivados. O abrigo noturno está associado ao Aterro. Há uma limitação documental menor: seis famílias de fachada (12 arquivos) e o abrigo noturno ainda têm ocupação `nao_classificado`; o check confirma execução, não ocupação. República/Aceleradora estão como vazio intencional e quarto como base de composição. Os manifestos/roteiro explicam os espaços vazios e as camadas do abrigo; não há imagem faltante demonstrada por isso.

Outra precisão documental: a tabela de QA chama J3 de "momento de resultado"; o consumidor real exibe a apresentação antes da escolha/resultado. A captura confirma ausência de prêmio antecipado. Nenhuma das duas observações bloqueia esta entrega.

## Limites e fechamento

Esta é revisão de consumidores, hashes e amostras visuais, não campanha completa, teste web ou audição artística. O revisor participou da produção anterior das fachadas/quarto; a revisão de integração é separada, mas não constitui segunda autoria estética independente desses assets. Não foram criados temporários, assets ou mudanças opcionais.

Checklist concluído: consumidores dos 14 favores; capturas finais; hashes e checks; fachadas/quarto; relatório. A ferramenta TodoWrite não estava disponível nesta sessão. Restam consolidação e commit seletivo pelo coordenador, fora da ownership deste worker.
