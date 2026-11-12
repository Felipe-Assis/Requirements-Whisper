# Auditoria técnica de cenários e mapeamento — 11/11/2026

Base conferida: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Auditoria por leitura de fontes, inspeção dos PNGs originais e SHA-256; sem gerar, editar, copiar ou redimensionar arte e sem executar SDK. Este documento propõe trabalho futuro; nenhum remapeamento descrito aqui foi implementado.

## Decisões que devem preceder nova arte

1. **Separar o escritório de Saúde da baia corporativa antes de pedir acabamento específico por rota.** Hoje são exatamente os mesmos aliases e arquivos, inclusive a festa. Os prédios no mapa são diferentes, mas as chegadas também compartilham a mesma fachada de cinco pavimentos.
2. **Tratar recepção, atendimento e reunião do Instituto como funções distintas.** Hoje o POI `ambulatorio` herda um só fundo para cenas que descrevem ambientes diferentes. Conservar a sala atual como referência da entrevista/apresentação e da CG S6; preparar a recepção como expansão, sem substituir silenciosamente todos os usos do alias.
3. **Excluir arquivos legados da fila de melhoria até confirmar uso.** `escritorio_festa.png` e `transito_dia.png` citados como fracos não são os arquivos chamados pelo roteiro atual. Os equivalentes ativos foram vistos separadamente.
4. **Separar cor pintada de cor aplicada pelo motor.** Não há um filtro global que explique todos os interiores quentes ou cinzentos. Há variantes pintadas e filtros noturnos específicos.
5. **Preservar a riqueza dos exemplos recentes.** Preferência expressa do usuário: “Eu particularmente gostei dos mais recentes”. Melhorar seletivamente os antigos usando o acabamento recente como referência; não simplificar academia, galeria, transições ou coworking para nivelar o conjunto.

## Inventário e limites da leitura

O JSON com o mesmo nome contém **87 declarações `image bg`, 63 PNGs distintos usados nessas declarações e 97 arquivos conferidos no conjunto ampliado**. Os 34 restantes são 6 transições carregadas por caminho construído, 18 sprites de lugares do mapa, 7 bases antigas sem referência encontrada e 3 objetos de interiores que não são fundos. Cada entrada registra caminho, dimensão nativa, SHA-256, aliases, definição/linha, expressão e ocorrências com label quando há um label lexical.

“Declarado”, “referenciado” e “alcançável” não são sinônimos. A busca estática exclui testes, não executa gates e não prova todos os percursos; ocorrências por substring no JSON são pistas de rastreio, não uma análise de fluxo. Os seletores dinâmicos importantes foram lidos manualmente abaixo. Um PNG sem referência não foi apagado nem declarado seguro para remoção.

O arquivo `game/data/backgrounds.rpy:8-16` aplica `bg_cobrir`: bases 1536×1024 viram crop central 1536×864 e depois 1920×1080. As bases 1672×941 cortam aproximadamente uma linha vertical. Favores, campus e Joice usam `Transform(... fit="cover")`; a maioria dos favores também parte de 1536×1024. Uma mudança de proporção ou de enquadramento altera a posição dos objetos aparentes mesmo sem mudar os pixels das coordenadas do runtime.

## Prova de compartilhamento: baia, mesa e fachadas

| Contexto | Prova no dado/roteiro | Alias e arquivo efetivo |
| --- | --- | --- |
| Saúde: Mesa da equipe | `game/data/intermissoes_saude.rpy:20-21`: POI `mesa`, lugar `predio_projeto`, 3º andar | `escritorio_interior_tarde` → `game/images/bg/escritorio_interior_tarde.png`, definição `backgrounds.rpy:52` |
| Corporativo: Baia do Compasso | `game/data/intermissoes_corporativo.rpy:24-26`: POI `baia`, lugar `torre_vertice`, 12º andar; semana 8 registra noite | Mesmo alias e mesmo arquivo da linha anterior; SHA idêntico porque é o mesmo caminho |
| Saúde: chegada | label `scene_2_escritorio`, `game/story/act1_descoberta/scene_2_escritorio.rpy:3-15`; relógio 13h30, exterior chamado como manhã, depois interior tarde | `empresa_exterior_manha` → `game/images/bg/empresa_exterior_manha.png`; interior compartilhado |
| Corporativo: chegada | label `co_01_chegada`, `game/story/rota_corporativo/co_01_chegada.rpy:5-35`; 8h50, texto diz torre de vidro e 12º andar | Exatamente `empresa_exterior_manha` e `escritorio_interior_manha`, não uma fachada específica da torre |
| Corporativo: saída | label `co_18_implantacao_avaliacao`, `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:237` | `empresa_exterior_noite` → `game/images/bg/empresa_exterior_noite.png` |
| Festa Saúde e Corporativo | `scene_15_aniversario_surpresa:73` e `co_14_comemoracao:51` nos respectivos arquivos de história | Ambos `escritorio_interior_festa` → `game/images/bg/escritorio_interior_festa.png`; não `escritorio_festa.png` |
| Prédio da equipe no mapa | `game/data/mapa_cidade.rpy:51-54`: `predio_projeto`, Cidade Universitária, âncora (1960,585), largura300 | Loader `game/scripts/mechanics/mapa_screen.rpy:93-105` constrói `images/mapa/lugares/<id>.png`: `game/images/mapa/lugares/predio_projeto.png`, 330×216 |
| Torre no mapa | `game/data/mapa_cidade.rpy:79-81`: `torre_vertice`, Centro, âncora(1180,600), largura270, meio interno elevador | `game/images/mapa/lugares/torre_vertice.png`, 270×420, outro arquivo/hash e outra silhueta |

Os dois sprites do mapa foram vistos: prédio baixo com jardim versus torre alta com heliponto. **Não são cópias.** A fachada narrativa compartilhada vista é baixa, com cerca de cinco pavimentos; não dá suporte visual ao 12º andar corporativo descrito. Portanto, a divergência está na imagem de chegada, e não em duplicação do sprite do mapa.

A seleção de período também importa: `game/logic/intermissao.rpy:169-185` consulta `bg_noite`, depois `bg_semana`, e troca sufixos manhã/tarde/noite se existir o alias correspondente. Assim, a família compartilhada do escritório inclui manhã/tarde/noite, não só a tarde configurada no POI. A override de semana não deve ser interpretada como horário irrevogável: um alias terminado em período ainda passa pela troca de `time_period()`. Os limites são <6/≥18 noite, <12 manhã, demais tarde (`game/logic/state_time.rpy:23-27`).

Compartilhamentos adicionais já existentes: café de Saúde/Startup/Corporativo, café público do casarão e da torre e mesa de Joice usam `empresa_cafe_tarde`/manhã; sala de reuniões e refeitório também são reutilizados. Fontes: `intermissoes_saude.rpy:22-27`, `intermissoes_startup.rpy:22-31`, `intermissoes_corporativo.rpy:30-41`, `cidade_aberta.rpy:13-18`, `joice.rpy:23-25`. Isso não transforma os respectivos lugares num único edifício.

## O que está gravado no PNG e o que o motor acrescenta

| Caso | Resultado da inspeção | Evidência e consequência |
| --- | --- | --- |
| Escritório de festa antigo | Véu esverdeado/cinza, textura mais plana e bandeirolas com texto em inglês estão no próprio `escritorio_festa.png` | Sem ocorrência do caminho/stem nos `.rpy` atuais fora de nomes diferentes. Arquivo legado; não corrigir esperando mudar a festa ativa |
| Festa ativa | `escritorio_interior_festa.png` tem acabamento mais definido, luz dourada e bandeirolas sem texto; computadores repetem gráficos genéricos | Alias `backgrounds.rpy:50` não aplica matriz de cor. O dourado é pintado. Refinar trabalho específico nas telas tem mais sentido que recolorir o legado |
| Trânsito antigo | `transito_dia.png` tem véu cinza/verde e letreiro “GÁVEA” pintados | Sem referência encontrada nos `.rpy`; `backgrounds.rpy:34-36` define outros três arquivos. Não é filtro runtime desse arquivo |
| Trânsito ativo | `transito_manha.png` é mais claro e definido, com letreiro abstrato; tarde/noite são outros PNGs | Separar a crítica ao legado da avaliação das variantes ativas. POI Aterro e ponto ainda reutilizam trânsito, problema de local descrito, não de filtro |
| Cozinha da república | Armários, azulejo, piso e grande estante estão em cinza-azulado no PNG `republica_cozinha_tarde.png`; luz quente da janela preserva contraste | Alias diurno `game/data/favores_mundo.rpy:28` não usa `matrixcolor`. A predominância cinza já é baked; uma correção de filtro não recupera materiais que nunca foram diferenciados |
| Consultório atual | Parede quase branca verde-água, laminado claro e piso cinza estão no arquivo do piloto já integrado | `backgrounds.rpy:23-24`: só crop/escala, sem matriz. Esta é a versão clara atual, não a antiga madeira homogênea; não pedir outra revisão de materiais sem considerar S6 recém-ajustada |
| Cinema aceso | Tela branca luminosa, paleta vinho/madeira e cinco espectadores de costas estão pintados em `cine_sala_acesa.png` | `favores_mundo.rpy:11` não colore. A tela vazia é área disponível para conteúdo variável, não prova de falta de filme na história |
| Noite dos favores | 21 aliases aplicam `TintMatrix("#aab8ff") * BrightnessMatrix(-0.12)` sobre arquivos diurnos/tarde | `game/data/favores_mundo.rpy:52-72`. O arquivo mantém seu sol/claridade pintados; a matriz não apaga um sol, não acende iluminação local e pode azular a projeção branca |
| Chuva do jardim | `TintMatrix("#c4d2dc") * SaturationMatrix(0.7) * BrightnessMatrix(-0.1)` | `favores_mundo.rpy:38`; base `jardim_joice.png` compartilhada. Não atribuir a dessaturação desse alias ao PNG seco |
| Mapa | Manhã usa base; tarde/noite preferem `cidade_tarde.png`/`cidade_noite.png`; só no fallback da base se aplica matriz. Os sprites dos lugares recebem `im_mapa_luz()` | `mapa_screen.rpy:55-82`. Matriz tarde #ffe2b8 + brilho0.02, noite #aab8ff −0.12. Não se propaga automaticamente ao fundo de uma cena de diálogo |
| Prédio fechado / pessoa longe | Dessaturação e escurecimento locais no mapa | `mapa_screen.rpy:444-449,532,599`: `im_fechado`/`im_apagado`. Comunicam estado, não o material do ambiente |
| Modais | Escurecimento por `Solid` sem mudar a imagem base | Exemplos `mapa_screen.rpy:855,886,942`, `interiores_integracao.rpy:73`, `oficina_trocado.rpy:73`. Comparar base com o modal fechado |
| Objetos e falante | Brilho de hover ou objeto noturno; escurecimento de sprite que não fala | `scripts/mechanics/interiores_integracao.rpy:8-12`, `interiores_exploracao.rpy:4-8`, `ui/styles/fala_destaque.rpy:58-63`. Não é filtro geral do cenário |
| CGs noturnas | Matriz azul só se CGS habilita noite e relógio está à noite | `scripts/mechanics/cgs.rpy:13-14,54-55`, `data/cgs.rpy:29-35`. S6 não tem essa flag; a luz dela está no PNG |

As transições atuais são carregadas dinamicamente por `game/logic/intermissao.rpy:517`; `mapa_screen.rpy:340-344` prefere o PNG existente e usa `Transform(...fit="cover")` sem `im_mapa_luz`. Logo, calçada e escada ficam douradas porque essa luz está pintada, inclusive quando usadas em outro horário. Elevador e campus também têm somente uma base por meio, sem variantes horárias próprias. A boa qualidade desses quatro não garante continuidade de luz em todos os trajetos.

## Comparação de acabamento: o que aproveitar e o que preservar vazio

Foram vistos os oito exemplos bons solicitados, os cinco fracos e os equivalentes ativos dos dois legados. A avaliação abaixo é visual e localizada, não uma nota matemática de qualidade.

| Família vista | Qualidade útil como referência | Limite para futura edição |
| --- | --- | --- |
| `transicao_calcada` | Materiais distinguíveis (pedra, reboco, ferro, folhagem), luz recortada, objetos urbanos específicos, pessoas pequenas em profundidade | Conservar linguagem ilustrada; não copiar morro/cristo ou impor geografia literal a outro bairro. O detalhe não depende de encher o primeiro plano |
| `transicao_campus` | Concreto com marcas suaves, esquadrias, bicicletário e circulação legível, sombra fria sob céu claro | Boa referência de luz diurna sem filtro laranja. Não prova existência de biblioteca/lab nem equivale à fachada específica do Polo |
| `transicao_elevador` | Vidro, metal e pedra diferenciados, reflexos dirigidos, controle de acesso e porteiro distante | Referência de acabamento corporativo; não reutilizar automaticamente como recepção clínica |
| `transicao_escada` | Tijolo, azulejo, reboco gasto e madeira com funções distintas; percurso claro | O calor faz sentido neste casarão, mas está associado ao pôr do sol pintado |
| Academia manhã/tarde | Mesmo espaço e perspectiva, materiais coerentes, verde e azul locais, luz variando; boa área livre de circulação | Mural vazio e piso livre são apoios para objetos/porta; não devem ser preenchidos com cartazes, banco fixo ou figurantes sobre o clique |
| Galeria corredor | Vidro, metal ornamentado, azulejo e pedra bem separados; profundidade e identidade do comércio | Conservar arco, vitrine, piso e os objetos variáveis. Riqueza já suficiente; não precisa de novo “banho quente” |
| Coworking tarde | Tijolo exposto, venezianas, luminárias, bicicleta e mobiliário tornam o lugar reconhecível | Telas gráficas são genéricas; três celulares de demonstração pintados podem contradizer os usos específicos da história. Preservar arquitetura; conteúdo funcional deve ser camada |
| Festa ativa | Mais definida que o legado, mas múltiplas telas repetem gráficos de pizza/barra | Priorizar especificidade do trabalho, sem inventar celebração/resultado na interface. Se separar rotas, revisar S4/C2 junto |
| Cozinha | Boa geometria simples e apoios livres, mas grandes massas iguais cinza-azul deixam o uso coletivo impessoal | Diferenciar materiais/uso fixo discretamente (esmalte, azulejo, armário laminado, desgaste, pequenas variações). Panela e bilhete do favor são camadas existentes; não pintá-los no fundo |
| Consultório atual | Limpo e luminoso, texturas sutis e apoios preservados; problema maior é a função da sala | Não torná-lo hospital genérico por adicionar maca/armário novo. Recepção exige um ambiente próprio baseado no texto, não reestruturação indiscriminada deste |
| Cinema aceso | Legibilidade de plateia/tela e luz local, mas desenho ambiental simples frente à galeria | Refinamento possível em tecido, acústica, iluminação e desgaste mantendo perspectiva/assentos. A prioridade narrativa é projetar a imagem certa na tela, quando a etapa permite |

Áreas vazias intencionais continuam necessárias: entrada de sprites, caixas de fala, painel de interior, mural da academia, mesas que recebem prancheta/bloco/garrafa e espaços do quarto com objetos coletáveis. Aumentar detalhe significa melhorar material e sinais do uso do espaço, não cobrir essas áreas. O consultório e o quarto têm posições fixas medidas em `docs/validacao/interiores-hotspots-impacto.md`; esse documento também distingue cinco portas reais dos treze atalhos de navegação hoje corrigidos. Não reabrir uma porta pintada para coincidir com um atalho.

## Telas genéricas: conteúdo canônico disponível e futura composição

Já existe um padrão simples, sem nova dependência: `game/data/cgs.rpy:24-25,45-65` compõe **C1** com `images/artifacts/co_sgc_legado.png` em um retângulo medido dentro do monitor, seguindo a escala/corte da CG e `fit="contain"`. O roteiro chama a mesma arte em plano legível quando não há CG (`co_01_chegada.rpy:65-71`). É precedente para discutir futuras camadas de tela, não autorização para programá-las nesta auditoria.

| Local/base | O que o roteiro diz estar exibindo | Recurso real que já existe / proposta para futura camada |
| --- | --- | --- |
| Escritório corporativo, chegada, C1 | SGC cinza, abas azuis, chamado48213 “Resolvido”, solução vazia | `game/images/artifacts/co_sgc_legado.png`; `co_01_chegada.rpy:65-75`. C1 já resolve. No BG, usar só num monitor narrativamente focalizado, nunca copiar o chamado em todos |
| Baia em co04/co09 | Preparação e requisitos a partir do legado | Mesmo artefato já mostrado em `co_04_preparacao.rpy:23` e `co_09_historias.rpy:22`. Gráficos decorativos do BG não substituem essa informação |
| Sala de reunião, co13 | SGC/JSF/Oracle → camada anticorrupção/API → Compasso | `images/artifacts/co_farol_arquitetura.png`, mostrado em `co_13_arquitetura.rpy:77-79`; manter diagrama legível separado, ou futura projeção no quadro quando houver superfície válida |
| Central/baia, co16–18 | Validação, perfis, linha do tempo, solução registrada, reabertura “Em atendimento” | `scripts/mechanics/oficina_farol.rpy:2,41`, `artefatos_vivos.rpy:98`; arte `images/artifacts/co_farol_consulta.png` em `co_18_implantacao_avaliacao.rpy:189-193`. Estado vem da etapa/cópia, não da decoração do BG |
| Coworking e reunião Startup | Quadro de descoberta/entrega; depois interface de gastos GranaGo | `images/artifacts/st_quadro_kanban.png` em `st_02_reuniao_ciclo.rpy:42`; `st_interface_previa` em `oficina_trocado.rpy:39`. Um painel de métricas fixo não representa a entrevista nem todos os momentos |
| Coworking no lançamento U5 | Painel de métricas e, na demo, composição incorporada à entrega | `images/artifacts/st_painel_metricas.png`, `st_18_lancamento.rpy:100`; `projeto_painel` e `st_produto_previa` em :247-253. Usar snapshot entregue, sem substituir por “sucesso” inventado |
| Entrevista médica, scene6 | Roteiro da entrevista + formulário de história clínica | `scene_6_entrevista_stakeholders.rpy:27`. Não existe evidência nesta leitura de uma UI fiel pronta para todo o formulário legado; usar folhas/quadros existentes quando adequados, marcar lacuna e não fingir que a bancada nova é o sistema antigo |
| Atendimento, semanas3/4/6/8 | Formulário perdido; papel HAD; erro0x80004005; depois “Salvo às10:42”, parcial HAD e quase clique Cancelar | `s03.rpy:75-88`, `s04.rpy:140-149`, `s06.rpy:50-59`, `s08.rpy:59-72` em `story/intermissoes/saude/`. Os estados são diferentes; não gravar uma mesma tela “moderna” em todos. Texto legível é camada; amostras não recebem dados reais |
| Apresentação S6 | Funcionalidades, relatórios e demonstração; avaliação vem depois | `scene_21_avaliacao_final.rpy:57-65`: S6 sai antes de abrir `projeto_painel("saude",...publicar=True)`. Notebook abstrato da CG evita veredito prematuro; futura UI fiel deve usar a cópia efetivamente demonstrada, não bancada corrente |
| Cadastro Saúde nas oficinas | Ordem dos passos e casos fictícios de cadastro | `scripts/mechanics/oficina_saude.rpy:26-61`, `artefatos_vivos.rpy:66`; reaproveitar componentes/cópia existentes, sem transformar a inspeção antiga em implementação aprovada |
| Portfólio e Joice | Prévia sanitizada do projeto escolhido | `story/favores/10_portfolio.rpy:87` passa `interface=fh_previa`; `scripts/mechanics/joice_previa.rpy:58` e `story/joice.rpy:325`. Já existe UI real na folha. Não precisa pintar dados do projeto numa mesa ou celular |
| Cinema | “Quando a rua acorda”: portão, toalha, frutas, ônibus; só depois, se autorizado, conversa da parada | `story/favores/06_cineclube.rpy:9,25,36`; `data/favores_mundo.rpy:304` resolve quatro quadros. PNGs `images/favores/artefatos/cine_quadro_{portao,toalha,frutas,onibus}.png` e `cine_quadro_conversa_parada.png`. Futura projeção deve acompanhar etapa/formato, com tela preta/créditos quando o texto manda, sem reproduzir longa inexistente |
| Cinema, formato roda | Foto identificada como fotografia, cadeiras em roda | `06_cineclube.rpy:28-31`. Não projetar automaticamente o trecho autorizado nem tratar a roda como exibição da longa; se mudar geometria da plateia para roda, será nova cena deliberada, não edição de acabamento |
| Celular do quarto / contatos | Objeto coletável e contatos/mensagens do jogo | `scripts/mechanics/quarto_objetos.rpy:7-17,43`, `contacts_screen.rpy`. Celular do jogador é objeto separado, não deve ser pintado no quarto. Não trocar chat funcional por uma tela genérica criada no BG |

Para cada futura sobreposição: medir a área interna da tela na base nativa, conservar borda/apoio, seguir o mesmo cover/crop, usar `contain` para preservar o documento e testar leitura normal/ampliada. Telas muito oblíquas ou pequenas podem continuar abstratas no fundo, com o artefato em plano legível existente. Evitar um requisito de deformação em perspectiva só para preencher todas as telas. Nenhuma biblioteca, exportação automática de UI ou sistema novo é necessário para fazer essa seleção; eventual implementação será outro trabalho.

## Recepção clínica, sala de atendimento e S6: remapeamento proposto

**Hoje:** `game/data/intermissoes_saude.rpy:29-30` dá ao POI `ambulatorio` o alias `escritorio_medica` de dia e `saude_consultorio_noite` de noite. Os dois arquivos atuais são `game/images/evolucao/interiores/saude_consultorio_{dia,noite}.png`. O nome do alias não aponta para o PNG legado `images/bg/escritorio_medica.png`.

| Uso atual | Ambiente escrito / label | Destino visual proposto, ainda não implementado |
| --- | --- | --- |
| Entrevista inicial | `scene_6_entrevista_stakeholders`, cena explícita em :7 | Conservar sala atual, mesas/estantes/janela e iluminação de entrevista. Não tem maca prevista no texto |
| Apresentação final | `scene_21_avaliacao_final:47-61` diz sala de reuniões do Instituto; entra S6 | **Conservar sala atual e S6.** Não chamar esta sala de recepção só para aproveitar o alias; S6 atual já tem os laminados/paredes aprovados |
| Recepção e sala de espera | `im_saude_s2_observar_ambulatorio`, `s02.rpy:73-105`; `im_saude_s5_observar_ambulatorio`, `s05.rpy:137-166` | Nova recepção derivada do texto: cadeiras azuis, bebedouro, TV sem som, balcão com computador/telefone. Superfícies livres para papéis/agenda em camada, sem ficha de paciente pintada |
| Mentoria3 | `im_saude_mentoria_3`, `mentoria_encontros.rpy:85-124` passa pela recepção e pela sala das médicas | Mudanças pontuais de ambiente dentro do encontro; agenda/permissões em camada, restauração do fundo do POI ao terminar |
| Consultas observadas | `im_saude_s3_observar_ambulatorio`, `s03.rpy:72-101`; semana4 :136-163; semana6 :46-73; semana8 :52-83 | Sala de atendimento: cadeira de paciente, posto clínico e estante conforme texto. A atual pode continuar provisoriamente; novo ângulo/sala precisa de seleção própria, não substituir a reunião/S6 |
| Pesquisa das médicas | `im_saude_s7_observar_ambulatorio`, `s07.rpy:108-135` | Sala das médicas atual, planilha e pilha de fichas somente como conteúdo temporário, sem dados legíveis identificáveis |
| Inspeção de papel e objetos | Semana4 chama `interior_examinar("saude_ficha")` em `s04.rpy:163`; `INTERIOR_SALAS["ambulatorio"]` e objetos da sala | Conservar a base atual enquanto as posições são as atuais. Não herdar o clipboard/bloco/garrafa numa recepção sem o tampo correspondente |
| Entrada pública | POI `cidade_instituto`, `data/cidade_aberta.rpy:10-12`; label `cidade_visita_cidade_instituto` | Fachada, explicitamente sem acesso aos consultórios. Não dar acesso clínico às outras rotas por acrescentar uma recepção pública |

**Sequência segura proposta:** primeiro selecionar a recepção e seus usos narrativos; manter a sala atual e seus aliases/POI/gates intactos. Numa futura integração, trocar fundo apenas nos trechos de recepção e devolver o fundo do POI ao sair. Só considerar POI novo/sala de atendimento nova depois de mapear o contexto de exploração de objetos e a disponibilidade das médicas. Não é seguro simplesmente mudar o `bg` de `ambulatorio` para recepção: a exploração atual continuaria desenhando objetos em coordenadas de mesa.

Apoios fixos de `scripts/mechanics/interiores_integracao.rpy:3`: prancheta em(490,746), tamanho260×86; `data/interiores_exploracao.rpy:66`: bloco(780,735), garrafa(940,675). São pixels de tela, sujeitos ao crop da base. Recepção futura precisa de zonas próprias, sem mover a mesa da sala aprovada para fazer os cliques caberem.

## Dependências de CG: seleção por família, sem refazer o conjunto

Os 17 IDs atuais estão declarados em `game/data/cgs.rpy:16-36`. O gancho define o momento; a semelhança da sala e a ficha de produção definem quais materiais precisam continuar reconhecíveis. Não há motivo para revisar as 17 por uma mudança isolada de cozinha ou fachada.

| Família / eventual mudança | CGs a comparar na entrada e saída | Limite |
| --- | --- | --- |
| Escritório compartilhado (5 variantes) | S1, S4, C1, C2, C3 | Se separar rotas, comparar cada CG à base da sua rota; C1 também depende do retângulo do monitor (`data/cgs.rpy:24-25`) |
| Sala de reuniões compartilhada | U2 | `st_05_entrevista.rpy:9` chama `sala_reunioes_tarde`; não presumir que U2 mostra sala de vidro só pelo contexto Startup |
| Coworking | U1, U5 | Conservar arquitetura e cores locais; nova tela focal não autoriza reencenar CG |
| Sala do Instituto atualmente chamada consultório | S6 | A versão atual de S6 já foi ajustada aos acabamentos do piloto; manter, revisar só se uma nova mudança realmente a afetar |
| Nova recepção clínica | Nenhuma CG existente identificada como recepção clínica | S6 é reunião/apresentação; não mover S6 para a recepção |
| Quarto | T1 | Base tem camadas e superfícies livres; revisão de T1 pertence ao lote coordenador, fora desta tarefa |
| Jardim da casa | J1_seco, J1_chuva | Comparar também a combinação de chuva/noite do runtime |
| Café | J2_cafe | Mesma família serve vários endereços; camada/cenário de um deles não deve aparecer nos demais |
| Orla / mureta | J2_orla | Novo ponto de vista na areia não substitui automaticamente a mureta fotografada |
| Ateliê/mostra do mercado | J3 | Preservar o local e figurino/peça correspondente à etapa; não inferir aprovação ou resultado |
| Casa de Joice | J5_casa | Alternativa da semana 8 mantém geometria própria |
| Sala do campus | J5_campus | Não converter a sala em biblioteca/lab; a mudança exigiria decisão para essa alternativa |
| Cozinha, cinema, fachadas narrativas | Nenhuma CG específica identificada nessas bases | Risco principal é roteiro/navegação/UI; não gera obrigação automática de refazer CG |

## Locais e horários futuros: o que já existe

| Pedido / conexão | Existência atual comprovada | Lacuna / plano proposto |
| --- | --- | --- |
| Praia com areia e mar | Lugar `orla` em `mapa_cidade.rpy:71-74`; mureta/calçadão `favor_orla` em `favores_mundo.rpy:109-110`; fundos `orla_manha.png`/`orla_tarde.png`, noite por matriz. Aterro tem abrigo pós-chuva | O fundo visto mostra mureta, banco, vitrine e baía; **não é ponto de vista na areia**. Uma praia na areia seria novo sublocal futuro ligado a orla ou Aterro, com caminho de ida/volta e horário definidos, sem novo bairro ou fato canônico presumido |
| Personagens já mencionam praia | `intermissoes/startup/s01.rpy:75` usa mureta; `intermissoes/corporativo/s05.rpy:251` descreve altinha na areia | Candidatos escritos para escolher o uso da praia. Não mover o encontro de Joice semana7 da praça para praia só porque há roupa de praia: `data/joice.rpy:16,29-31` mantém passeio na praça |
| Faculdade | POI `campus_sala` no térreo de `predio_projeto`, `campus_rotina.rpy:10-20`; bases dia/noite `evolucao/campus/campus_mesa.png`/`campus_noite_mesa.png`; labels `campus_aula`/`campus_grupo` em `mundo_rotina.rpy:1,5` | Existe sala de estudo, não inventário separado de biblioteca/laboratório. Entrada visual ampla usa `transicao_campus.png`; não é fachada particular do bloco |
| Biblioteca | Comentário explícito `data/favores_mundo.rpy:84-85`: Biblioteca das Palmeiras ficou fora; histórias02/08 usam sala existente, prédio não produzido | Nova biblioteca seria expansão, não “asset que falta restaurar”. Propor ligação interna a campus após definir uso escrito; não renomear os eventos atuais nem migrar estados sem decisão |
| Laboratório | Nenhum alias/PNG de fundo com biblioteca/laboratório foi encontrado no conjunto de imagens/rpy. Menções a “biblioteca” de software não são lugar | Planejar como futuro sublocal universitário somente com cena/atividade escolhida. Não pintar laboratório e dizer que a aula atual já ocorre nele |
| Fachada Prédio da equipe | `empresa_exterior_manha.png`/noite; usada em Saúde e Corporativo. Sprite próprio no mapa já existe | Precisará de família própria manhã/tarde/noite se separar identidades. Saúde já chega13h30 usando manhã; priorizar tarde coerente sem converter tudo em pôr do sol |
| Fachada Torre Vértice | Sprite alto no mapa e hall de elevador `transicao_elevador.png`; roteiro chama fachada baixa compartilhada | Maior benefício de fachada distinta, coerente com torre/12º andar e recepção. Planejar dia/tarde/noite após escolher arquitetura, mantendo o sprite do mapa reconhecível |
| Fachada Instituto | Somente `fachada_instituto_tarde.png`, `backgrounds.rpy:21`; entrada pública/saída da entrevista | Manhã e noite seriam novas variantes futuras, mesma estrutura; não usar recepção interna como fachada |
| Casarão GranaGo | Sprite `mapa/lugares/casarao.png`, transição escada; coworking3horários, terraço noturno | Não há BG de fachada separado declarado. Uma família exterior seria expansão, mantendo casarão amarelo, café térreo e acesso ao segundo andar; não reutilizar a Torre |
| Demais fachadas (galeria, cinema, academia etc.) | Há sprites de mapa e interiores; Pontes tem exterior como fundo | Só produzir fachadas novas depois de usos selecionados; não confundir sprite de lugar com cenário de diálogo. Identidade já aprovada deve ser referência |

## Prioridades concretas, dependências e critérios

| Ordem | Seleção proposta | Variantes / dependências | Risco e decisão necessária |
| --- | --- | --- | --- |
| P0 | Fixar lista ativa e o significado de cada lugar; escolher se Saúde e Compasso terão escritórios distintos | Escritório5bases (manhã/tarde/noite/vazio/festa) + fachada manhã/noite compartilhadas; ver inventário abaixo | Não editar a família compartilhada com uma identidade exclusiva sem remapear os usos. CGs S1/S4 e C1/C2/C3 reproduzem partes dela; C1 possui retângulo de monitor medido |
| P1 | Recepção clínica como cena adicional baseada no texto | Inicialmente dia; noite apenas se usos/gates justificarem. Sala atual dia/noite e S6 ficam preservadas | Separação funcional traz mais benefício que repetir o piloto de acabamento. Manter entrada pública sem acesso clínico |
| P1 | Identidade do exterior Torre versus Polo | Selecionar dois ambientes antes de variar período. Fachada da torre é lacuna real | Torre de 12º andar não combina com fachada narrativa de cinco. Não mudar o sprite do mapa para acomodar a imagem errada |
| P1 | Cozinha coletiva, somente materiais/acabamento e sinais fixos | `republica_cozinha_tarde.png` + alias noite filtrado; sem CG específica identificada | Preservar apoios da panela/bilhete e grande prateleira. Não pintar escolha/resultado do favor. Rever filtro noite junto da base, sem geração nesta tarefa |
| P2 | Cinema: conteúdo projetado e acabamento seletivo | Acesa/escura + aliases noite; quatro quadros e conversa autorizada existentes | Não projetar longa não recebida nem converter roda em sessão de filme. Portas da cabine são atalhos; não redesenhar tela para coincidir com eles |
| P2 | Telas-chave em escritório/coworking/reuniões | Recursos reais já listados; C1 resolvido serve de precedente | Evitar repetir gráficos decorativos em telas focais. Escolher um monitor legível por cena; respeitar etapa, cópia entregue e ausência de aprovação |
| P2 | Corrigir adequação de horário dos deslocamentos | Seis transições só têm uma base cada; quatro são referências de boa qualidade | Decidir antes se precisam variantes. Luz dourada da escada/calçada já é baked; não aplicar azul por cima como solução geral |
| P3 | Praia na areia, biblioteca, laboratório e fachadas restantes | Ainda planejamento de novos sublocais, não ativos existentes | Primeiro escolher cena/atividade escrita e ligação/retorno, depois arte e CG. Não gerar novos lugares para preencher catálogo |

**Critérios antes de nova produção:** (a) alias e arquivo alvo atuais confirmados por hash; (b) estrutura, perspectiva e áreas de clique conservadas para edições de acabamento; (c) se for ambiente novo, revisão explícita dos usos e da navegação; (d) superfícies destinadas a objetos/UI continuam livres; (e) comparar a variante contra sua própria âncora e contra uma referência boa de luz/material; (f) só depois rever CGs realmente afetadas e testar a entrada/saída da CG, normal/ampliado. Nenhuma dessas prioridades autoriza geração neste documento.

## Referências vistas e evidência de arquivos

Hashes integrais, tamanhos, aliases e referências individuais estão no JSON adjacente. As tabelas abaixo foram emitidas a partir desse inventário; o hash abreviado serve apenas para leitura, o JSON guarda o completo. Os caminhos são relativos à raiz canônica.



### Hashes integrais dos compartilhamentos centrais

| Evidência | Caminho | SHA-256 |
| --- | --- | --- |
| mesa_saude_e_baia_compasso | `game/images/bg/escritorio_interior_tarde.png` | `fcbec3927ff2a5e8f77afa61910414a64d415a7e2c2bfd48a5dfe22049930e45` |
| fachada_narrativa_compartilhada | `game/images/bg/empresa_exterior_manha.png` | `7424bfa7c2910096680c45087eff75b64d8238998045d05f34068968c95d6ad3` |
| mapa_polo | `game/images/mapa/lugares/predio_projeto.png` | `dd1edbfbf370f674fdd95de2b4fc838ae8b990d146e8528a0769ae6365ecb5f6` |
| mapa_torre | `game/images/mapa/lugares/torre_vertice.png` | `cbb42426eac90233d5af4a79f346c25219a011d37cdd3ecf05d16ea86ce0e409` |

### Todas as bases declaradas como bg (63 arquivos / 87 aliases)

Uso mostra até dois labels com comando de cena encontrado; POIs e seletores dinâmicos estão nas seções acima e nas referências completas do JSON. Ausência nesta coluna não significa ausência de uso.

| Arquivo | Nativa | SHA-256 (12) | Aliases e linhas da definição | Exemplo de label |
| --- | --- | --- | --- | --- |
| `game/images/bg/cozinha_noite.png` | 1536×1024 | `79a9bfc09a22` | `cozinha_noite` (backgrounds.rpy:32) | `scene_4_retorno_casa` (scene_4_retorno_casa.rpy:57); `co_03_casa_sem1` (co_03_casa_sem1.rpy:21) |
| `game/images/bg/demo_day_auditorio.png` | 1536×1024 | `d612e9ab8bc2` | `demo_day_auditorio` (backgrounds.rpy:60) | `st_18_lancamento` (st_18_lancamento.rpy:145) |
| `game/images/bg/empresa_cafe_manha.png` | 1536×1024 | `dfafc31621aa` | `empresa_cafe_manha` (backgrounds.rpy:26) | POI/seletor/dado; ver JSON |
| `game/images/bg/empresa_cafe_tarde.png` | 1536×1024 | `57e6a14c4fba` | `empresa_cafe_tarde` (backgrounds.rpy:27) | `scene_8_cafe_informal` (scene_8_cafe_informal.rpy:5); `scene_20_deploy_final` (scene_20_deploy_final.rpy:85) |
| `game/images/bg/empresa_exterior_manha.png` | 1536×1024 | `7424bfa7c291` | `empresa_exterior_manha` (backgrounds.rpy:46) | `scene_2_escritorio` (scene_2_escritorio.rpy:8); `co_01_chegada` (co_01_chegada.rpy:10) |
| `game/images/bg/empresa_exterior_noite.png` | 1536×1024 | `9fa2d3f6c2a8` | `empresa_exterior_noite` (backgrounds.rpy:47) | `co_18_implantacao_avaliacao` (co_18_implantacao_avaliacao.rpy:237) |
| `game/images/bg/escritorio_interior_festa.png` | 1536×1024 | `8a59463d05ba` | `escritorio_interior_festa` (backgrounds.rpy:50) | `scene_15_aniversario_surpresa` (scene_15_aniversario_surpresa.rpy:73); `co_14_comemoracao` (co_14_comemoracao.rpy:51) |
| `game/images/bg/escritorio_interior_manha.png` | 1536×1024 | `f6e5e83ccd4d` | `escritorio_interior_manha` (backgrounds.rpy:51) | `scene_5_preparacao_entrevista` (scene_5_preparacao_entrevista.rpy:34); `scene_10_criacao_casos_uso` (scene_10_criacao_casos_uso.rpy:8) |
| `game/images/bg/escritorio_interior_noite.png` | 1536×1024 | `3871134fcc9a` | `escritorio_interior_noite` (backgrounds.rpy:53) | `scene_12_especificacao_requisitos` (scene_12_especificacao_requisitos.rpy:233); `scene_14_discussao_arquitetura` (scene_14_discussao_arquitetura.rpy:214) |
| `game/images/bg/escritorio_interior_tarde.png` | 1536×1024 | `fcbec3927ff2` | `escritorio_interior_tarde` (backgrounds.rpy:52) | `scene_2_escritorio` (scene_2_escritorio.rpy:15); `scene_7_avaliacao_requisitos` (scene_7_avaliacao_requisitos.rpy:11) |
| `game/images/bg/escritorio_interior_vazio.png` | 1536×1024 | `f1a175085cb3` | `escritorio_interior_vazio` (backgrounds.rpy:54) | POI/seletor/dado; ver JSON |
| `game/images/bg/fachada_instituto_tarde.png` | 1536×1024 | `90472f245374` | `fachada_instituto_tarde` (backgrounds.rpy:21) | `scene_6_entrevista_stakeholders` (scene_6_entrevista_stakeholders.rpy:161); `scene_21_avaliacao_final` (scene_21_avaliacao_final.rpy:44) |
| `game/images/bg/refeitorio_tarde.png` | 1536×1024 | `51eb13d350b0` | `refeitorio_tarde` (backgrounds.rpy:30) | `scene_11_almoco_equipe` (scene_11_almoco_equipe.rpy:8); `co_10_almoco` (co_10_almoco.rpy:11) |
| `game/images/bg/sala_arquivo_tarde.png` | 1536×1024 | `651365c8a60d` | `sala_arquivo_tarde` (backgrounds.rpy:67) | `co_04_preparacao` (co_04_preparacao.rpy:96) |
| `game/images/bg/sala_reunioes_manha.png` | 1536×1024 | `b8f31dc6b791` | `sala_reunioes_manha` (backgrounds.rpy:38) | `co_05_entrevista` (co_05_entrevista.rpy:11); `co_13_arquitetura` (co_13_arquitetura.rpy:12) |
| `game/images/bg/sala_reunioes_tarde.png` | 1536×1024 | `2f39a2006228` | `sala_reunioes_tarde` (backgrounds.rpy:39) | `scene_3_reuniao_inicial` (scene_3_reuniao_inicial.rpy:4); `co_02_ciclo_legado` (co_02_ciclo_legado.rpy:11) |
| `game/images/bg/sala_servidores.png` | 1536×1024 | `5ea60f073943` | `sala_servidores` (backgrounds.rpy:66) | `co_02_ciclo_legado` (co_02_ciclo_legado.rpy:124); `co_18_implantacao_avaliacao` (co_18_implantacao_avaliacao.rpy:34) |
| `game/images/bg/startup_coworking_manha.png` | 1536×1024 | `b9e78ca2d315` | `startup_coworking_manha` (backgrounds.rpy:56) | `st_01_chegada` (st_01_chegada.rpy:16); `st_04_preparacao` (st_04_preparacao.rpy:9) |
| `game/images/bg/startup_coworking_noite.png` | 1536×1024 | `92a3ac793002` | `startup_coworking_noite` (backgrounds.rpy:58) | `st_11_inspecao` (st_11_inspecao.rpy:165); `st_16_codificacao` (st_16_codificacao.rpy:238) |
| `game/images/bg/startup_coworking_tarde.png` | 1536×1024 | `5acfd65bf3e7` | `startup_coworking_tarde` (backgrounds.rpy:57) | `im_startup_abertura_1` (s01.rpy:11); `im_startup_abertura_2` (s02.rpy:8) |
| `game/images/bg/startup_terraco_noite.png` | 1536×1024 | `7938c9321537` | `startup_terraco_noite` (backgrounds.rpy:59) | `st_14_comemoracao` (st_14_comemoracao.rpy:10) |
| `game/images/bg/tela_conquistas.png` | 1536×1024 | `d06451cb2aa6` | `tela_conquistas` (backgrounds.rpy:18); `creditos` (backgrounds.rpy:19) | `scene_epilogo_conquistas_final` (scene_epilogo_conquistas_final.rpy:2); `creditos_finais` (scene_epilogo_conquistas_final.rpy:97) |
| `game/images/bg/transito_manha.png` | 1536×1024 | `169873ce7a7b` | `transito_manha` (backgrounds.rpy:34) | `scene_5_preparacao_entrevista` (scene_5_preparacao_entrevista.rpy:24); `st_01_chegada` (st_01_chegada.rpy:7) |
| `game/images/bg/transito_noite.png` | 1536×1024 | `64ea01b5890e` | `transito_noite` (backgrounds.rpy:36) | `scene_4_retorno_casa` (scene_4_retorno_casa.rpy:8); `scene_9_retorno_casa_sem2` (scene_9_retorno_casa_sem2.rpy:10) |
| `game/images/bg/transito_tarde.png` | 1536×1024 | `e3d5f2e2523c` | `transito_tarde` (backgrounds.rpy:35) | `scene_21_avaliacao_final` (scene_21_avaliacao_final.rpy:37); `st_18_lancamento` (st_18_lancamento.rpy:138) |
| `game/images/evolucao/campus/campus_mesa.png` | 1672×941 | `a7b67b597395` | `campus_sala_dia` (campus_rotina.rpy:19) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/campus/campus_noite_mesa.png` | 1672×941 | `ff16b1b15e89` | `campus_sala_noite` (campus_rotina.rpy:20) | `agenda_noite` (agenda_semanal.rpy:153) |
| `game/images/evolucao/interiores/farol_central_dia.png` | 1672×941 | `2a6c9a67b0b4` | `central_atendimento_manha` (backgrounds.rpy:61); `central_atendimento_tarde` (backgrounds.rpy:62) | `co_04_preparacao` (co_04_preparacao.rpy:80); `co_17_testes_seguranca` (co_17_testes_seguranca.rpy:201) |
| `game/images/evolucao/interiores/farol_central_noite.png` | 1672×941 | `12e4d7964efb` | `central_atendimento_noite` (backgrounds.rpy:63) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/interiores/saude_consultorio_dia.png` | 1672×941 | `6b7ad2081c28` | `escritorio_medica` (backgrounds.rpy:23) | `scene_6_entrevista_stakeholders` (scene_6_entrevista_stakeholders.rpy:7); `scene_21_avaliacao_final` (scene_21_avaliacao_final.rpy:50) |
| `game/images/evolucao/interiores/saude_consultorio_noite.png` | 1672×941 | `226457c86d1d` | `saude_consultorio_noite` (backgrounds.rpy:24) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/interiores/trocado_entrevista_dia.png` | 1672×941 | `adbd5e6d5e7e` | `startup_sala_vidro_dia` (backgrounds.rpy:64) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/interiores/trocado_entrevista_noite.png` | 1672×941 | `506801a9642d` | `startup_sala_vidro_noite` (backgrounds.rpy:65) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/joice/casa_chuva.png` | 1672×941 | `0bdcdb972715` | `joice_casa_chuva` (joice.rpy:83) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/joice/casa_dia.png` | 1672×941 | `1e7626d5ccbb` | `joice_casa_dia` (joice.rpy:80) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/joice/casa_noite.png` | 1672×941 | `31f558b82e71` | `joice_casa_noite` (joice.rpy:82) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/joice/casa_tarde.png` | 1672×941 | `8a9a57990f8a` | `joice_casa_tarde` (joice.rpy:81) | POI/seletor/dado; ver JSON |
| `game/images/evolucao/quarto/quarto_manha_base.png` | 1672×941 | `c5f976784a97` | `quarto_manha` (backgrounds.rpy:42) | `scene_1_quarto` (scene_1_quarto.rpy:6); `scene_5_preparacao_entrevista` (scene_5_preparacao_entrevista.rpy:12) |
| `game/images/evolucao/quarto/quarto_noite_base.png` | 1672×941 | `f6af891b1d8a` | `quarto_noite` (backgrounds.rpy:43) | `scene_4_retorno_casa` (scene_4_retorno_casa.rpy:20); `scene_4_retorno_casa` (scene_4_retorno_casa.rpy:66) |
| `game/images/favores/bg/academia_estudio.png` | 1536×1024 | `593d7aeb616c` | `favor_academia_estudio` (favores_mundo.rpy:6); `favor_academia_estudio_noite` (favores_mundo.rpy:52) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/academia_recepcao_manha.png` | 1536×1024 | `6a9fbeda832b` | `favor_academia_recepcao_manha` (favores_mundo.rpy:7) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/academia_recepcao_tarde.png` | 1536×1024 | `cee0bd69846c` | `favor_academia_recepcao_tarde` (favores_mundo.rpy:8); `favor_academia_recepcao_noite` (favores_mundo.rpy:53) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/aterro_abrigo.png` | 1536×1024 | `9635b11c8d52` | `favor_aterro_abrigo` (favores_mundo.rpy:9); `favor_aterro_abrigo_noite` (favores_mundo.rpy:54) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/cine_foyer_tarde.png` | 1536×1024 | `e74c7542d143` | `favor_cine_foyer` (favores_mundo.rpy:10); `favor_cine_foyer_noite` (favores_mundo.rpy:55) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/cine_sala_acesa.png` | 1536×1024 | `920c235dea3e` | `favor_cine_sala_acesa` (favores_mundo.rpy:11); `favor_cine_sala_acesa_noite` (favores_mundo.rpy:56) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/cine_sala_escura.png` | 1536×1024 | `cbc0dde6e5e6` | `favor_cine_sala_escura` (favores_mundo.rpy:12); `favor_cine_sala_escura_noite` (favores_mundo.rpy:57) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/galeria_balcao_tarde.png` | 1536×1024 | `451c40e0510c` | `favor_galeria_balcao` (favores_mundo.rpy:13); `favor_galeria_balcao_noite` (favores_mundo.rpy:58) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/galeria_bancada.png` | 1536×1024 | `8d2f4be5a73e` | `favor_galeria_bancada` (favores_mundo.rpy:14); `favor_galeria_bancada_noite` (favores_mundo.rpy:59) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/galeria_corredor_tarde.png` | 1536×1024 | `c171effe99f5` | `favor_galeria_corredor` (favores_mundo.rpy:15); `favor_galeria_corredor_noite` (favores_mundo.rpy:60) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/jardim_joice.png` | 1536×1024 | `01d2c24456d6` | `favor_jardim_joice` (favores_mundo.rpy:16); `favor_jardim_joice_chuva` (favores_mundo.rpy:38); `favor_jardim_joice_noite` (favores_mundo.rpy:61) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/mercado_atelie_tarde.png` | 1536×1024 | `681b8241f49f` | `favor_mercado_atelie` (favores_mundo.rpy:17); `favor_mercado_atelie_noite` (favores_mundo.rpy:62) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/mercado_salao.png` | 1536×1024 | `0820a9c75e9d` | `favor_mercado_salao` (favores_mundo.rpy:18); `favor_mercado_salao_noite` (favores_mundo.rpy:63) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/orla_manha.png` | 1536×1024 | `ac70e2a84a30` | `favor_orla_manha` (favores_mundo.rpy:19) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/orla_tarde.png` | 1536×1024 | `c6edbf003ab0` | `favor_orla_tarde` (favores_mundo.rpy:20); `favor_orla_noite` (favores_mundo.rpy:64) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/pontes_exterior.png` | 1536×1024 | `d8b5392cfc9c` | `favor_pontes_entrada` (favores_mundo.rpy:21); `favor_pontes_entrada_noite` (favores_mundo.rpy:65) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/pontes_sala_fazer.png` | 1536×1024 | `ab69a0d443b5` | `favor_pontes_sala_fazer` (favores_mundo.rpy:22); `favor_pontes_sala_fazer_noite` (favores_mundo.rpy:66) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/pontes_sala_manha.png` | 1536×1024 | `bb4f5af1d03f` | `favor_pontes_sala_janela` (favores_mundo.rpy:23); `favor_pontes_sala_janela_noite` (favores_mundo.rpy:67) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/pontes_sala_tarde.png` | 1536×1024 | `f9b666fd89c9` | `favor_pontes_sala_plantao` (favores_mundo.rpy:24); `favor_pontes_sala_plantao_noite` (favores_mundo.rpy:68) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/praca_feira.png` | 1536×1024 | `495f56766d7b` | `favor_praca_feira` (favores_mundo.rpy:25); `favor_praca_feira_noite` (favores_mundo.rpy:69) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/praca_manha.png` | 1536×1024 | `d88efca4daea` | `favor_praca_manha` (favores_mundo.rpy:26) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/praca_tarde.png` | 1536×1024 | `a036c09f84c0` | `favor_praca_tarde` (favores_mundo.rpy:27); `favor_praca_noite` (favores_mundo.rpy:70) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/republica_cozinha_tarde.png` | 1536×1024 | `7ed6a3837acf` | `favor_republica_cozinha` (favores_mundo.rpy:28); `favor_republica_cozinha_noite` (favores_mundo.rpy:71) | POI/seletor/dado; ver JSON |
| `game/images/favores/bg/republica_porta.png` | 1536×1024 | `4cb18579ac05` | `favor_republica_porta` (favores_mundo.rpy:29); `favor_republica_porta_noite` (favores_mundo.rpy:72) | POI/seletor/dado; ver JSON |

### Transições carregadas por caminho, sem alias bg próprio

| Arquivo | Nativa | SHA-256 (12) | Ligação atual |
| --- | --- | --- | --- |
| `game/images/bg/transicao_calcada.png` | 1536×1024 | `e5205f5f9d9d` | `MAPA_MEIOS` / `pasta_transicoes` → `im_transicao_fundo` |
| `game/images/bg/transicao_campus.png` | 1536×1024 | `9754346fc89d` | `MAPA_MEIOS` / `pasta_transicoes` → `im_transicao_fundo` |
| `game/images/bg/transicao_elevador.png` | 1536×1024 | `9db96a467cc5` | `MAPA_MEIOS` / `pasta_transicoes` → `im_transicao_fundo` |
| `game/images/bg/transicao_escada.png` | 1536×1024 | `b833e103e486` | `MAPA_MEIOS` / `pasta_transicoes` → `im_transicao_fundo` |
| `game/images/bg/transicao_metro.png` | 1536×1024 | `fdcf2026a9d5` | `MAPA_MEIOS` / `pasta_transicoes` → `im_transicao_fundo` |
| `game/images/bg/transicao_onibus.png` | 1536×1024 | `1867ca98b46a` | `MAPA_MEIOS` / `pasta_transicoes` → `im_transicao_fundo` |

### Sprites de lugares, distintos de cenários de diálogo

| Caminho | Nativa | SHA-256 (12) |
| --- | --- | --- |
| `game/images/mapa/lugares/academia.png` | 1139×1381 | `5e32dcc91b67` |
| `game/images/mapa/lugares/aceleradora.png` | 320×198 | `d2048dfe64b9` |
| `game/images/mapa/lugares/aterro.png` | 300×133 | `1816f304582b` |
| `game/images/mapa/lugares/bandejao.png` | 290×160 | `51e9744fbcc5` |
| `game/images/mapa/lugares/cafe_esquina.png` | 170×121 | `594ce0969627` |
| `game/images/mapa/lugares/casa_joice.png` | 1254×1254 | `d155277dfba8` |
| `game/images/mapa/lugares/casarao.png` | 330×269 | `5d64d091425e` |
| `game/images/mapa/lugares/cineclube.png` | 1379×1141 | `964e4a2e8092` |
| `game/images/mapa/lugares/galeria.png` | 1411×1115 | `5bc57ee5b867` |
| `game/images/mapa/lugares/instituto.png` | 310×200 | `df7e18567721` |
| `game/images/mapa/lugares/mercado.png` | 1679×937 | `8830867b88d8` |
| `game/images/mapa/lugares/orla.png` | 280×186 | `88195a6b2816` |
| `game/images/mapa/lugares/pontes.png` | 1402×1122 | `a9b3c85b90e5` |
| `game/images/mapa/lugares/praca_campus.png` | 250×172 | `ff19ae4876b9` |
| `game/images/mapa/lugares/predio_projeto.png` | 330×216 | `dd1edbfbf370` |
| `game/images/mapa/lugares/republica.png` | 220×256 | `44f615f94e8e` |
| `game/images/mapa/lugares/subestacao.png` | 260×179 | `f97abcddd309` |
| `game/images/mapa/lugares/torre_vertice.png` | 270×420 | `cbb42426eac9` |

### PNGs sem referência estática encontrada e objetos que não são fundos

| Arquivo | Classificação | Nativa | SHA-256 (12) |
| --- | --- | --- | --- |
| `game/images/_deprecated/bg/central_atendimento_manha.png` | sem_referencia_estatica_encontrada | 1536×1024 | `5c3b3c4fd38e` |
| `game/images/_deprecated/bg/central_atendimento_tarde.png` | sem_referencia_estatica_encontrada | 1536×1024 | `6d4fdbbf3130` |
| `game/images/_deprecated/bg/escritorio_festa.png` | sem_referencia_estatica_encontrada | 1536×1024 | `8e7b9dbaac2d` |
| `game/images/_deprecated/bg/escritorio_medica.png` | sem_referencia_estatica_encontrada | 1536×1024 | `101126c5f777` |
| `game/images/_deprecated/bg/quarto_manha.png` | sem_referencia_estatica_encontrada | 1536×1024 | `a7b2ef70488e` |
| `game/images/_deprecated/bg/quarto_noite.png` | sem_referencia_estatica_encontrada | 1536×1024 | `05869f50d5cc` |
| `game/images/_deprecated/bg/transito_dia.png` | sem_referencia_estatica_encontrada | 1536×1024 | `9c224df48815` |
| `game/images/evolucao/interiores/farol_terminal.png` | objeto_camada_nao_fundo | 1536×1024 | `7cdbd211847d` |
| `game/images/evolucao/interiores/saude_prancheta.png` | objeto_camada_nao_fundo | 2172×724 | `0ace0ddaacee` |
| `game/images/evolucao/interiores/trocado_pasta_recibo.png` | objeto_camada_nao_fundo | 2172×724 | `efcdd86d2900` |

### Entrega e verificação desta auditoria

- Conferidos 87 aliases contra seus caminhos e arquivos existentes, sem duplicar PNG para inventário.
- Hashes, dimensões e exemplos do documento vêm do JSON adjacente; prova de compartilhamento registra o mesmo caminho, não só semelhança visual.
- Inspecionados os PNGs solicitados e seus equivalentes ativos, além dos dois prédios do mapa, fachada compartilhada, escritório tarde, sala do campus e orla.
- Não executados gates/SDK nesta tarefa. As propostas de recepção, praia, biblioteca/lab, novas fachadas e camadas de UI aguardam seleção; nenhuma foi apresentada como implementada.
- Somente este Markdown e o JSON de mesmo nome foram criados para esta tarefa.
