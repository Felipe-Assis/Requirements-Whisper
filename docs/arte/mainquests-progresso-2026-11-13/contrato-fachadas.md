# Fachadas: consumidor e cobertura de produção

Contrato estático de integração, sem afirmar execução das fachadas ainda inexistentes. Ownership runtime do integrador; artista somente imagens/manifests. As oito famílias foram autorizadas pelo coordenador. Âncora antes das variantes; base diurna de luz difusa pode atender manhã/tarde somente com revisão visual explícita, sem pintar hora, anúncio ou agenda.

## Entrada compartilhada existente

`game/scripts/mechanics/intermissao_fluxo.rpy`: `im_visitar` valida `im_visita_disponivel`, chama `im_deslocar` e depois `im_mostrar_local`. `im_deslocar` usa deslocamento existente, cobra uma única vez em `im_pagar_deslocamento`, e chama `cenario_chegada` somente se prédio de origem/destino diferem. `game/story/interiores/cenarios_novos.rpy:cenario_chegada` já guarda `(lugar, time_period())` em `cenarios_fachadas_vistas`, mostrando a primeira chegada do período. Ampliar a resolução `cenario_fachada`, sem segundo motor de chegada, sem exibir em cada troca de sala. Consulta no mapa pode reabrir a mesma vista sem custo, sem marcar presença em favor ou cumprir agenda.

## Oito famílias

| ID de prédio | Entrada/consumidores | Períodos e condições existentes |
|---|---|---|
| republica | MAPA_CASA; im_ir_para_casa após trajeto; chegada ao favor_republica_porta/quarto; abertura preservada | Prioridade âncora diurna e retorno noturno. A abertura dentro do quarto não ganha custo nem nova interrupção antes do alarme. Inserção de exterior na saída/retorno existente; não substituir hall interno. |
| aceleradora | cidade_oficina → im_visitar/im_deslocar → cenario_chegada; st_18_lancamento continua interior | Prioridade noite: Startup semana 6 inicia às 18h com 180 min; oficina pública abre semana 2. Diurno: semana 4 e semana 8; respeitar ação/evento selecionado e reserva. Não pintar mostra ou demo day permanente. |
| cafe_esquina | cafe / joice_cafe / favor_cafe_esquina → mesma chegada | Tarde Startup semanas 2–5; noite semana 6 (18h–21h); diurno na semana 7 começa 11h30. Mesas/cena Joice mantêm gates próprios. Chuva não exige nova arquitetura: só variante se chegada real exigir e após âncora. |
| bandejao | bandejao → mesma chegada; observar usa interior existente | Tarde semanas 2–5/7/8, manhã tardia Startup semana 7; noite possível no bloco de semana 5 (16h–19h30) antes do limite de visita. Semana 6 explicitamente fechado, não remover esse gate nem inferir fechado em todas as noites. |
| mercado | favor_mercado_atelie/salao → mesma chegada | Diurno nos blocos de favores; noite em blocos que alcançam 18h, com etapa/convite/reserva válidos. Semana 8 Corporativo começa 18h e mantém continuidades já desbloqueadas; não criar concurso extra para mostrar fachada. |
| cineclube | favor_cine_foyer/sala/cabine → mesma chegada | Preparo semanas 5–6, incluindo Startup semana 6 às 18h; retornos/sessões mantêm convite e agenda. Tarde e noite necessários; cabine restrita continua restrita. Marquise/cartazes sem filme ou horário fixo. |
| galeria | favor_galeria_corredor/balcao/mesa/bancada → mesma chegada | Portfólio semanas 3–7, catálogo retorno 4–8: tarde e noite (Startup semana 6 e Corporativo semana 8 conforme etapa). Mesa/bancada reservadas mantêm autorização, sem transformar fachada em nova sala. |
| academia | favor_academia_recepcao/estudio → mesma chegada | Preparo semanas 3–7 inclui tarde e Startup semana 6 à noite; estúdio/agendamento mantém disponibilidade. Não inventar horário universal de funcionamento nem uma aula só para justificar variante. |

Fontes: `game/data/intermissoes_startup.rpy` (semana 5 16h/210min, 6 18h/180min com bandejão fechado, 7 11h30/180min); `intermissoes_corporativo.rpy` semana 8 18h/180min; `cidade_aberta.rpy` oficina pública; `favores_mundo.rpy` mapa de salas/etapas e `favores` gates. A disponibilidade final sempre usa o predicado atual e orçamento do deslocamento, não apenas essa faixa resumida. Matriz por hora exata será executada na integração, não é cobertura SDK desta rodada documental.

Não gerar automaticamente manhã+tarde+noite para cada família. Produzir diurna compatível e noturna motivada onde descrito; preservar arquitetura/câmera. República e aceleradora têm prioridade acordada. Quatro famílias completas permanecem; Pontes/jardim Joice reutilizáveis dependem inspeção, e tint não comprova noite. Novos caminhos serão mapeados no resolvedor de áudio existente para o mesmo lugar, sem gerar áudio.
