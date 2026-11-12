# Parque do Aterro — fundo do POI corporativo

Produção de 12/11/2026 para o destino já existente `aterro`, antes associado indevidamente a `transito_tarde`. Foram criados `game/images/bg/aterro_parque_dia.png`, `aterro_parque_tarde.png` e `aterro_parque_noite.png`. Nenhuma imagem anterior foi sobrescrita. Originais das referências permanecem nos caminhos registrados, com hashes; prompts, saídas nativas e hashes finais estão em `aterro-parque.json`.

## Consumidores e períodos

O integrador `dispatch:ctx_025ed6959295` confirmou antes das variantes, na mensagem `msg_211660d429ae`: POI aberto desde semana 2, sem fechamento, descanso de 75 minutos. Semana 4 ocorre de 13h a 16h; semana 2, de 16h30 a 19h30; semana 8, de 18h a 21h. Nomes aprovados: dia até 15h59, tarde 16h–17h59, noite 18h+. Não foi criada manhã sem consumidor.

Foram lidos os labels `im_corporativo_s2_descansar_aterro` até `im_corporativo_s8_descansar_aterro`, além de `intermissoes_corporativo.rpy` e `mapa_cidade.rpy`. O roteiro pede gramado, árvores largas, banco, calçadão, mureta, areia, baía e Pão de Açúcar. A noite pede postes no caminho e reflexos de luzes distantes. Não foi criada sidequest ou interação nova.

## Referências e revisão visual

Mapa `game/images/mapa/lugares/aterro.png` aprovado como referência de identidade: parque verde e caminhos curvos na beira da água. `orla_tarde.png` e `transicao_calcada.png` foram usados para acabamento de vegetação, pedra, madeira e água. `transito_tarde.png` foi visto para confirmar o reuso indevido; `aterro_abrigo.png` foi visto para manter separada sua cena coberta/chuvosa. Ambos permanecem intactos.

- Dia: âncora aprovada antes das variantes, com primeiro plano de caminho/árvore, banco e gramado à esquerda, mureta/areia à direita e baía com marcos distantes. Luz neutra e seca, sem poente universal.
- Tarde: mesma câmera e marcos, sombras alongadas e reflexos mais baixos na baía, céu ainda azul e vegetação verde.
- Noite: postes acesos, luz localizada no piso seco, baía escura com reflexos distantes e copas sombreadas; sem faixas solares ou simples filtro azul.

Três saídas inspecionadas, todas 1536×1024, decodificação e hashes iguais aos nativos confirmados. Sem redimensionamento, filtro ou outro processamento raster. Pequenos pontos de luminárias distantes ficam mais evidentes à noite; continuidade visual não significa igualdade pixel a pixel.

## Áreas sugeridas ao integrador

Coordenadas em pixels da imagem nativa, estimadas visualmente, ainda sem teste no motor:

| Uso | Posição/área | Restrição |
| --- | --- | --- |
| Atores em pé no caminho | pés em `(760,820)` ou `(1090,850)` | Ajustar escala/perspectiva e evitar poste ao fundo. |
| Banco | assento entre `(260,640)` e `(470,626)` | Exige pose sentada/deitada, máscara do banco e sombra local. |
| Descanso no gramado | apoio aproximado `(150,735)` ou `(570,570)` | Poses próprias; respeitar raízes e profundidade. |
| Altinha na areia | polígono `(1210,611), (1450,630), (1495,678), (1260,639)` | Faixa estreita, em plano médio; mureta oculta parte dos corpos e requer máscara. Não cabe grupo frontal grande. |

Não há bola, rede, pessoa nomeada, figurante, bicicleta ou objeto pessoal fixo. Atividades distintas do roteiro continuam narradas ou precisam de camadas condicionais. Estas posições são sugestões de composição, não hotspots funcionais nem autorização para nova interação.

## Limites e entrega

A representação conserva a identidade geográfica visual de parque/baía/Pão de Açúcar; não é levantamento topográfico. A torre citada como estando atrás do personagem fica fora desta câmera, sem inventar um andar iluminado permanente. A faixa de areia não substitui um enquadramento próximo caso se queira mostrar uma partida detalhada.

`bg_cobrir` pode recortar o quadro 3:2 em 16:9; validar atores, áreas de apoio, fontes grandes e diálogo no motor. Cabe ao integrador trocar o reuso de trânsito, remover a exceção semanal antiga quando adequado e validar os horários. Não alterei runtime, HTML, áudio, abrigo, outras localidades, CGs ou commits, nem executei SDK. Sem temporários descartáveis nesta rodada.

- [x] Referências/roteiro inspecionados e horários confirmados.
- [x] Âncora aprovada antes das variantes.
- [x] Três PNGs produzidos, inspecionados e hashes conferidos.
- [x] Prompts, referências, limites e slots registrados.
- [ ] Integração e QA com interface/atores: integrador.
