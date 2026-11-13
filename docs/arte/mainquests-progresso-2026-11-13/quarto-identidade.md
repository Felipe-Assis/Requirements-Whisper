# Identidade do quarto — 13/11

As duas bases foram editadas com image_gen, inspecionadas e instaladas nos caminhos existentes. Originais preservados em `_deprecated/refs/quarto`; hashes, caminhos nativos e prompts completos em `quarto-identidade.json`. A âncora da manhã foi inspecionada antes de produzir a noite.

Incluídos despertador discreto sem hora legível, três livros na prateleira inferior, pôster botânico, porta-lápis de parede e vista residencial de Laranjeiras. Cama, móveis, circulação, paleta azul/madeira e apoios foram preservados. A noite mantém os objetos nas mesmas posições, com luz prática localizada à esquerda e preenchimento frio da janela. Não há NPC, notebook, celular, conquistas ou papéis de progresso pintados.

O roteiro de abertura e `quarto_objetos.rpy` foram consultados: notebook e celular continuam camadas coletáveis. O alarme decorativo não cria ação. Materiais fixos não substituem o bloco e a caneta azul tirados da mochila.

## Integração e limites

Coordenadas abaixo na fonte 1672×941; não confundir com runtime 1920×1080.

- Mural: quad interno (112,109), (424,143), (424,316), (112,316); retângulo seguro para texto (125,150)–(410,300). Superfície vazia para documentos/entregas reais, nunca progresso presumido pela semana.
- Alarme: (153,533)–(197,578). Celular: (196,568)–(279,584). A proximidade exige teste de hover/coleta; não se afirma validação no motor.
- Mesa livre para notebook em (1371,486)–(1554,520).
- Porta-lápis: (1515,305)–(1575,415), possível conflito com slot decorativo runtime (1770,380).

O integrador recebeu e aceitou o quad real em msg_d98e48a8459a, substituindo a proposta maior. Remapear somente lembranças e texto de mural; preservar coordenadas e lógica dos coletáveis. Testar lembranças simultâneas em vista normal/ampliada. Não foram alterados scripts, UI, HTML, áudio ou SDK.

## Checklist

- [x] Referências, abertura e objetos consultados.
- [x] Originais e hashes preservados.
- [x] Âncora manhã e variante noite geradas e inspecionadas.
- [x] Hashes instalados conferidos.
- [ ] QA no jogo pelo integrador: coletáveis, lembranças e mural.
