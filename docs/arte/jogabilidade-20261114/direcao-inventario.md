# Direção e inventário de arte

O quarto usa madeira quente, tecidos azuis, luz suave e objetos ilustrados com contorno marrom fino. Os sprites combinam formas claras, cores suaves e sombras discretas. As reações mantêm silhuetas simples e contraste para leitura a 112 px.

- Mochila: `mochila_aberta_completa.png` apresenta os cinco itens essenciais; para posse parcial, usar `items/mochila_aberta_vazia.png` e resumo textual. Os 12 pixels de borda com alpha 1/255 desaparecem ao reduzir para 128 px.
- Notebook de cenário: `notebook_mesa_manha.png` e `notebook_mesa_noite.png` compartilham recorte e proporção; a segunda imagem foi produzida como edição da iluminação da primeira. O posicionamento e a escala no quarto precisam de validação no motor.
- Portal: reutilizar `images/brands/{byebyefumo,granago,compasso}_icon.png` e retratos existentes. Texto, navegação e molduras dos dispositivos ficam no código, conforme pedido da frente de dispositivos.
- Tutorial: usa telas reais e elementos em código; sem bitmap novo solicitado.
- Transportes: quatro fundos opacos de ônibus/metrô, com períodos e enquadramentos distintos, em `game/images/evolucao/jogabilidade/transicoes/`. [Manifesto e proveniência](transicoes-manifesto.json) e [folha comparativa](transicoes-folha.png). A revisão independente aprovou os assets; seleção nos trajetos e contraste da HUD ainda precisam de ensaio no motor.
- Emotes: os 15 IDs pedidos têm PNG individual em `game/images/evolucao/jogabilidade/emotes/`. A folha `emotes-folha.png` reúne as imagens na ordem do contrato sobre fundos claro, escuro e cenário; a verificação na cabeça e em cenas reais permanece pendente.

A composição com alpha real mostrou que o aparente halo escuro de prévias era RGB em pixels totalmente transparentes. Referências examinadas: mochila aberta e fechada, cinco objetos, quarto de manhã/noite, notebook fechado na mesa e folha de sprites em `docs/arte/convivencia-2026-11-14/qa/sprite-1.png`. Manifestos e verificações estão em `manifesto.json`, `emotes-piloto.json` e `notebooks.json`; revisão humana e verificação no motor não foram realizadas nesta frente.
