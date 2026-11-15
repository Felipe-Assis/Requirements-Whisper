# Direção e inventário de arte

O quarto usa madeira quente, tecidos azuis, luz suave e objetos ilustrados com contorno marrom fino. Os sprites combinam formas claras, cores suaves e sombras discretas. Para reações pequenas, simplificar a silhueta, manter contorno quente e uma margem clara para funcionar em fundos claros e escuros; evitar efeitos luminosos e detalhes que desapareçam a 112 px.

- Mochila: gerar estado completo com os cinco itens existentes; usar `items/mochila_aberta_vazia.png` e resumo textual para posse parcial. O original tem fundo marrom; a versão nova é transparente.
- Notebook de cenário: `evolucao/objetos/notebook.png` existe, mas a perspectiva frontal não acompanha a mesa. Duas tentativas geradas de manhã/noite foram rejeitadas: a posição e proporções mudam entre estados, e há pixels opacos até a borda inferior. A ancoragem comum e a aparência no quarto ainda precisam de validação.
- Portal: reutilizar `images/brands/{byebyefumo,granago,compasso}_icon.png` e retratos existentes. Texto, navegação e molduras dos dispositivos ficam no código, conforme pedido da frente de dispositivos.
- Tutorial: usa telas reais e elementos em código; sem bitmap novo solicitado.
- Emotes: gerar família original conforme os 15 IDs pedidos pela frente audiovisual. Duas cartelas e um sinal isolado gerados no piloto apresentaram halo/fundo indesejado; não foram selecionados. Não há atlas ou PNG de emote aprovado nesta entrega.

Referências examinadas: mochila aberta e fechada, cinco objetos, quarto de manhã/noite, notebook fechado na mesa e folha de sprites em `docs/arte/convivencia-2026-11-14/qa/sprite-1.png`. Não há alteração de marcas, originais ou runtime. A revisão humana e a verificação dentro do motor continuam pendentes.

## Continuação do piloto

Após composição com o canal alpha real, verificou-se que o aparente halo escuro das prévias dos emotes era RGB sob alpha zero. Foram selecionados nove emotes e produzido um novo par de notebooks; conferir `emotes-piloto.json`, `notebooks.json`, `emotes-folha.png` e `notebook-qa.png`. As observações de rejeição acima referem-se às primeiras tentativas, não aos arquivos posteriores. Os notebooks têm dimensões iguais e enquadramento próximo, mas ainda precisam de calibração da posição e escala no motor e de revisão humana. Os 15 IDs pedidos têm PNG individual; a folha de conferência apresenta os 15 em ordem do contrato.
