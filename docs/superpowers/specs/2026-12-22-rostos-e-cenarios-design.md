# Rostos vivos e cenários com profundidade no jogo inteiro

Pedido do dono (22/12/2026), depois de avaliar `docs/camadas/comparacao.html`: gostou da variante E
(planta + rostos), da câmera E de `docs/camera25d/` e quer levar isso ao projeto todo.

## O que o dono disse
- Olhos piscam bem; avaliar mais variações.
- Os avatares têm roupas, expressões e gestos diferentes: continuam sendo usados e também ganham animação.
- A planta grande no escritório parece forçada. Cenários não foram desenhados para sobreposição.
- Regerar os cenários pensando em profundidade, reposicionando personagens se preciso.
- Não criar lugares nem interiores novos: recompor o mesmo quadro, mudando a posição de algumas
  coisas, dando profundidade e sobreposições inteligentes e coerentes.
- (Complemento) Pode incluir elementos novos, desde que coerentes e harmônicos com o cenário, e fazer
  ajustes para dar profundidade. Liberdade criativa dentro das diretrizes; não é um overhaul.
- Varrer o projeto inteiro. Avisar quando a primeira cena estiver completa; depois seguir sem avisar.

## Desenho
1. **Rostos:** registro central que troca cada imagem de personagem usada na história (todas as poses,
   roupas e retornos; retratos do telefone ficam fora) por uma composição do desenho original com
   recortes. Sem editar cenas. Piscar em intervalos sorteados, às vezes duplo; quadro intermediário se
   ficar bom. Boca mexe só enquanto a própria personagem fala. `persistent.vida_movimento` desligado
   mostra o desenho original parado.
2. **Cenários:** arquivos novos, originais preservados e troca reversível. Mesmo lugar, ângulo e horizonte.
   O que tem coordenada no código (quadros e telas com material projetado, hotspots, laptop, adereços)
   fica onde está ou tem a coordenada atualizada e conferida. Variações do mesmo local (manhã, tarde,
   noite, ocupado) partem de uma base para continuarem iguais entre si.
3. **Primeiro plano:** objetos do próprio cenário ou elementos novos coerentes com o lugar, em escala plausível, nas laterais, visíveis acima da
   caixa de fala, sem cobrir rosto nem mãos. Camada registrada por cenário, mostrada automaticamente com
   ele e acompanhando a câmera. Some em CG e artefato. Cenário onde isso ficaria forçado fica sem camada.
4. **Câmera:** `cam25_foco`/`cam25_sai` em momentos marcantes de cada cena, com moderação.
5. **Ordem:** piloto `scene_2_escritorio` (chegada da rota de saúde), depois o resto por rota.

## Imagens
Geradas com o Codex (`tools/arte/gerar_codex.py`, que o dono liberou; se a cota acabar, parar e avisar:
o dono reseta). Sem serviço pago.
