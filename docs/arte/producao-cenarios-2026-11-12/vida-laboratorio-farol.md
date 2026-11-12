# Vida no laboratório e na Central Farol

12/11/2026 · task_979adc08a8d5 · famílias 41 e 43.

Inspeção individual das quatro bases por view_image confirmou lacunas reais: laboratório já tinha computadores, teclados, cadeiras, armário e plantas suficientes, mas telas apagadas e nenhum sinal de uso; Farol tinha baias, terminais, arquivos e plantas, porém não operadores/headsets. Quadro do laboratório, TV e mural da central estavam vazios. Portanto não foram acrescentados móveis ou plantas: quatro variantes de atividade resolvem ocupação, enquanto conteúdo factual permanece separado.

## Entregas e consumidores

| Arquivo | Consumidor confirmado |
| --- | --- |
| game/images/evolucao/campus/laboratorio_dia_ativo.png | Revisita laboratorio_rever, acesso 6–18h a partir da semana 3 |
| game/images/evolucao/campus/laboratorio_noite_ativo.png | Aula reservada: campus_aula, semanas 3/4 após18h via cenario_exibir |
| game/images/evolucao/interiores/farol_central_dia_ocupado.png | Aliases central_atendimento_manha/tarde; co_04, co_17, co_18 e POI central Corporativo |
| game/images/evolucao/interiores/farol_central_noite_ocupado.png | Intermissões Corporativo noturnas; central não está fechada na semana 8 |

Contrato do integrador ctx_025ed6959295: msg_4641fb4b03ab, confirmado antes da produção. Bases originais continuam intactas. [Manifesto](vida-laboratorio-farol.json) registra prompts integrais, hashes, fontes e backups em vida-laboratorio-farol/originais. As imagens geradas originais permanecem nos caminhos registrados.

## Critérios e revisão visual

Laboratório: dois estudantes adultos anônimos nos postos traseiros; telas secundárias com editores/diagramas de exercício sem nota, resultado ou conteúdo do estágio; fones, pequenas caixas e gravura técnica. Professor não foi pintado. Posto frontal do jogador e mesa próxima à direita continuam livres. Monitor frontal e quadro ficam reservados à amostra fictícia Cancelado/lista de três itens antes e dois depois. Esse exemplo ainda depende da camada contextual; não é resultado aprovado do projeto.

Farol: três operadores no dia e dois à noite, headsets e telas secundárias de atendimento; organizadores e uma gravura discreta. São pessoas visíveis no enquadramento, não total factual de funcionários: roteiro menciona sete atendentes/quatorze posições e depois doze. Nenhum figurante representa Rosângela, Paulo ou outro NPC nomeado. Identidade de central por baias/headsets preservada, distinta do escritório Compasso. Ambas as mesas dianteiras permanecem vazias para objetos exploráveis. TV e mural não receberam números de fila, SLA, sucesso ou dados de chamados.

As duas âncoras diurnas foram inspecionadas antes das noites. Todas as quatro saídas e quatro provas de crop foram inspecionadas individualmente. Arquitetura principal, cores, materiais, circulação e fontes de luz permanecem coerentes. Não foi feita simples recoloração azul.

Limites visíveis: fones aparecem em mais postos do laboratório noturno; Farol expõe/eleva monitores secundários antes parcialmente ocultos pelas baias; reflexos das luminárias ficaram mais explícitos nas janelas noturnas. São variações de acessórios/equipamentos, não mudança da planta. Não há garantia pixel a pixel nas edições generativas.

## Geometria para conteúdo factual

Ordem dos pontos: superior esquerdo, superior direito, inferior direito, inferior esquerdo. Coordenadas nativas estimadas visualmente com margem interna, registradas também no JSON:

| Superfície | Quadrilátero |
| --- | --- |
| Quadro laboratório | (590,278), (906,278), (906,403), (590,403) |
| Área do quadro sem oclusão do monitor frontal | (696,280), (904,280), (904,401), (696,401) |
| Monitor frontal laboratório | (575,378), (679,378), (679,445), (575,445) |
| TV Farol | (610,254), (891,254), (891,381), (610,381) |
| Mural Farol | (337,294), (536,294), (536,401), (337,401) |

O monitor frontal oculta parte inferior esquerda do quadro: compor atrás do monitor com máscara ou usar área segura da direita. Evitar desenhar conteúdo por cima do monitor. Conferir bordas após transformação e legibilidade com fonte ampliada. TV/mural dependem de conteúdo verdadeiro do estado do projeto; as telas de fundo são apenas atividade ilustrativa, sem significado factual.

## Verificações e limites de entrega

Laboratório: 1671 × 941, crop (0,1,1671,939). Farol: 1672 × 941, crop (0,0,1672,940). Provas em vida-laboratorio-farol/recortes têm 960 × 540 e reproduzem bg_cobrir; não são capturas do motor. PNGs do jogo não foram redimensionados. Os quatro decodificam, hashes das cópias correspondem às fontes, backups correspondem às bases.

Integração deve usar dimensões reais (laboratório tem um pixel a menos de largura que solicitado), preservar acesso reservado à noite e bases vazias para ausência de atividade. Sprites, objetos exploráveis, camadas factuais, HUD, save/load e rollback precisam de QA do integrador. A decoração adicional só existe nas variantes ativas, logo uma troca visível para base vazia também muda acessórios; usar transição contextual.

Nenhum SDK, runtime, HTML, áudio ou commit foi alterado. Não foram criados temporários descartáveis; backups e recortes são evidências finais. TodoWrite não está disponível: rastreio, contrato, produção, inspeção e manifesto estão concluídos; integração/runtime são externos a esta ownership.
