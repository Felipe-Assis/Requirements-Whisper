# Cobertura das 24 fichas originais — atualização dos quatro lotes

**Todas as fichas ativas têm atendimento parcial; nenhuma está encerrada integralmente.** Contagem atual: **21 parciais, zero fichas sem entrega/intervenção e três legados triados**. As quatro anteriormente sem entrega receberam bases; camadas contextuais e QA continuam pendentes. As contagens anteriores permanecem no relatório histórico.

Galeria: **97 saídas, 89 fundos e oito CGs; 63 caminhos novos e 34 substituições**. Os quatro lotes somam 18: Polo6, coworking3, foyer/ateliê/Pontes6 e Aterro3, com oito caminhos novos e dez substituições. Hashes, dimensões, igualdade com fontes nativas e dez originais preservados conferidos. Um arquivo pode atender mais de uma ficha; não somar as entregas das linhas como produção independente.

[Galeria antes/depois](../../catalogo/cenarios-direcao-arte.html#acompanhamento) · [matriz estruturada e hashes do código](matriz-24-fichas.json). Consumidores abaixo são até oito ocorrências, priorizando roteiro/lógica; JSON conserva todas. Rastreio estático não comprova alcançabilidade, e snapshot concorrente não é freeze.

## Feedback posterior do usuário — em revisão, não aprovado

As comparações e capturas anteriores são histórico das versões entregues, não aprovação desta revisão. As frentes foram enviadas; nenhuma próxima versão foi declarada produzida. A contagem permanece 97 saídas documentadas e 21 fichas parcialmente atendidas/3 legados; não há fechamento de QA.

| Ponto | Feedback | Frente responsável | Próximo passo |
| --- | --- | --- | --- |
| republica-cozinha | A cozinha da República ainda parece vazia. | `ctx_5f233e1f0587` | Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos. |
| copa-polo | A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. | `ctx_5f233e1f0587` | Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados. |
| festa | A festa está sem pessoas e sem conteúdo nas telas. | `ctx_c50e343fe49c` | Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs. |
| coworking | As telas do coworking estão vazias. | `ctx_9a56a628d0ef` | Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial. |
| onibus-letreiro | O letreiro do ônibus está ilegível. | `ctx_9a56a628d0ef` | Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue. |
| cinema-publico | O cinema precisa de variante com público. | `ctx_c50e343fe49c` | Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos. |

Após cada entrega, registrar versão e antes/depois, conferir consumidores e repetir o QA afetado. Uma substituição de arquivo não herda aprovação visual ou testes da versão anterior. Runtime, arte e áudio não foram alterados pela documentação.

## Atualização das CGs e do QA parcial

As oito CGs foram integradas e capturadas com diálogo normal/ampliado; C1 já usa overlay SGC e J2 já seleciona dia/noite. [Acompanhar comparações e capturas](../../catalogo/cenarios-direcao-arte.html#cgs-atual). [Relatório atual](integracao-localidades.md): lint parcial limpo12:39, cinema37/85, localidades15/48, cenários15/39, favores13/34; portas teve quatro timeouts na ampla e repetição isolada14/84 aprovada. J2/U2 mantêm limite de mãos/objetos sob caixa ampliada. Maré entregue/testado; seis quadros Ponte/Cidade em produção e áudio em coordenação. O restante das notas abaixo registra o snapshot anterior; esta atualização prevalece para integração das CGs e programação, sem fechar requisitos espaciais.

## Pendências atuais e responsáveis

- **Coworking:** três bases sem dashboards entregues; quad inclinado mantido para artefato/UI legível. Conteúdo por etapa e 1.0/quarta, seleção diurna até15h e emissão precisam de integração/QA. U1/U5 foram inspecionadas pelo produtor e mantidas, sem edição.
- **Polo:** copa e reunião manhã/tarde refinadas mais duas noites entregues após acesso confirmado. Props, pauta/quadro, vidro/reflexos, apoios, poses e máscaras ainda precisam de composição e QA; nove cadeiras permanecem na reunião.
- **Foyer/ateliê/Pontes:** seis bases diurnas/noturnas entregues; moldura/mesas/bancada livres não são cartaz, peça ou caderno concluído. Presença, ferramentas, envelope, reflexos dinâmicos e poses sentadas seguem condicionais.
- **Aterro:** três bases novas para POI existente, sem substituir abrigo, praia da orla ou criar missão. Manhã não foi produzida sem consumidor confirmado. Banco/gramado exigem poses; areia estreita atrás da mureta não comporta partida frontal detalhada sem máscara e escala próprias.
- **Campus:** mantém ajustes de notebook/retrato/sprites no piso e QA amostral da primeira onda; sem aceite geral de objetos pessoais versus pintados, poses sentadas ou máscaras de oclusão.
- **Cinema:** coordenador aprovou amostralmente o encaixe dentro da moldura em cinema2/cine_quadro_portao_maior.png. Isso não é aceite global: texto de abertura no fluxo alternativo foi enviado para correção. **Maré de Estrelas passa a sessão opcional em revisita/outro dia, não abertura antes da missão.** Preservar Portão/Quando a rua acorda; três quadros de Maré aguardam entrega final e não entram na contagem97. Cabine, roda, presença e luz por estado continuam com limites próprios.
- **Owners:** camadas ctx_23a0fb0ed56e em implementação; integrador ctx_025ed6959295 com SDK exclusivo; coordenação no aceite. Documentação não iniciou SDK. QA final, áudio final e freeze/determinismo continuam pendentes.

## Matriz completa

| ID | Localidade | Decisão | Estado | Entregas vinculadas |
| --- | --- | --- | --- | ---: |
| [escritorio-compartilhado](#escritorio-compartilhado) | Polo Saúde / Torre Compasso | refinar | parcial | 12 |
| [fachada-compartilhada](#fachada-compartilhada) | Polo / Torre Vértice | substituir | parcial | 6 |
| [saude-validacao](#saude-validacao) | Instituto: validação, recepção e atendimento | manter | parcial | 4 |
| [cozinha-republica](#cozinha-republica) | República: duas câmeras da mesma cozinha | refinar | parcial | 3 |
| [cinema-aceso](#cinema-aceso) | Cineclube: auditório aceso | refinar | parcial | 3 |
| [cinema-escuro](#cinema-escuro) | Cineclube: blackout e projeção | refinar | parcial | 3 |
| [festa-legado](#festa-legado) | Acervo: escritório de festa antigo | legado | legado triado | 0 |
| [transito-legado](#transito-legado) | Acervo: trânsito dia antigo | legado | legado triado | 0 |
| [festa-ativa](#festa-ativa) | Festa Polo / celebração Compasso | refinar | parcial | 4 |
| [transito-ativo](#transito-ativo) | Via urbana: trânsito ativo | refinar | parcial | 6 |
| [coworking-telas](#coworking-telas) | Casarão: coworking GranaGo | manter | parcial | 3 |
| [reuniao-compartilhada](#reuniao-compartilhada) | Polo / Casarão / Torre equipe / CAB | manter | parcial | 8 |
| [cafe-compartilhado](#cafe-compartilhado) | Copa Polo / esquina / Casarão térreo / Torre térreo e copa | manter | parcial | 16 |
| [instituto-fachada](#instituto-fachada) | Instituto: entrada pública | refinar | parcial | 3 |
| [campus-estudo](#campus-estudo) | Polo: sala de estudo térrea | manter | parcial | 0 |
| [central-legado](#central-legado) | Acervo: central de atendimento antiga | legado | legado triado | 0 |
| [cinema-foyer](#cinema-foyer) | Cineclube: foyer/bilheteria | refinar | parcial | 2 |
| [mercado-atelie](#mercado-atelie) | Mercado das Oficinas: ateliê | refinar | parcial | 2 |
| [pontes-fazer](#pontes-fazer) | Centro Pontes: sala de fazer | refinar | parcial | 2 |
| [praia-proposta](#praia-proposta) | Orla: areia como sublocal | substituir | parcial | 6 |
| [laboratorio-proposto](#laboratorio-proposto) | Polo: laboratório didático | substituir | parcial | 2 |
| [biblioteca-proposta](#biblioteca-proposta) | Polo: biblioteca de consulta | substituir | parcial | 2 |
| [casarao-fachada-proposta](#casarao-fachada-proposta) | Casarão: fachada e acesso | substituir | parcial | 3 |
| [onibus-ancora](#onibus-ancora) | Ônibus: viagem urbana | refinar | parcial | 3 |

<a id="escritorio-compartilhado"></a>

### escritorio-compartilhado

- **Arquivo/localidade:** [game/images/bg/escritorio_interior_tarde.png](../../../game/images/bg/escritorio_interior_tarde.png) — Polo Saúde / Torre Compasso.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/escritorio_interior_tarde.png](../../../game/images/bg/escritorio_interior_tarde.png); [game/images/bg/compasso_escritorio_manha.png](../../../game/images/bg/compasso_escritorio_manha.png); [game/images/bg/escritorio_interior_manha.png](../../../game/images/bg/escritorio_interior_manha.png); [game/images/bg/escritorio_interior_noite.png](../../../game/images/bg/escritorio_interior_noite.png); [game/images/bg/escritorio_interior_vazio.png](../../../game/images/bg/escritorio_interior_vazio.png); [game/images/bg/escritorio_interior_festa.png](../../../game/images/bg/escritorio_interior_festa.png); [game/images/bg/compasso_escritorio_tarde.png](../../../game/images/bg/compasso_escritorio_tarde.png); [game/images/bg/compasso_escritorio_noite.png](../../../game/images/bg/compasso_escritorio_noite.png); [game/images/bg/compasso_escritorio_festa.png](../../../game/images/bg/compasso_escritorio_festa.png); [game/images/cgs/s1.png](../../../game/images/cgs/s1.png); [game/images/cgs/c1.png](../../../game/images/cgs/c1.png); [game/images/cgs/c3.png](../../../game/images/cgs/c3.png)
- **Consumidores:** [game/story/act1_descoberta/scene_2_escritorio.rpy:14](../../../game/story/act1_descoberta/scene_2_escritorio.rpy#L14); [game/story/act1_descoberta/scene_2_escritorio.rpy:26](../../../game/story/act1_descoberta/scene_2_escritorio.rpy#L26); [game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy:35](../../../game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy#L35); [game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy:12](../../../game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy#L12); [game/story/act2_levantamento/scene_8_cafe_informal.rpy:93](../../../game/story/act2_levantamento/scene_8_cafe_informal.rpy#L93); [game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:8](../../../game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy#L8); [game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:107](../../../game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy#L107); [game/story/act3_especificacao/scene_11_almoco_equipe.rpy:225](../../../game/story/act3_especificacao/scene_11_almoco_equipe.rpy#L225)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json](../../../docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json); [docs/arte/producao-cenarios-2026-11-12/escritorios.json](../../../docs/arte/producao-cenarios-2026-11-12/escritorios.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** S1/C1/C3 integradas e capturadas; C1 já tem overlay SGC no novo monitor. Restam aceite final, todas as falas e conteúdo contextual por etapa; QA parcial em integracao-localidades.md. Feedback posterior: A festa está sem pessoas e sem conteúdo nas telas. Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs.
- **Owner:** ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite

<a id="fachada-compartilhada"></a>

### fachada-compartilhada

- **Arquivo/localidade:** [game/images/bg/empresa_exterior_manha.png](../../../game/images/bg/empresa_exterior_manha.png) — Polo / Torre Vértice.
- **Decisão/estado:** substituir · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/torre_vertice_exterior_manha.png](../../../game/images/bg/torre_vertice_exterior_manha.png); [game/images/bg/empresa_exterior_manha.png](../../../game/images/bg/empresa_exterior_manha.png); [game/images/bg/torre_vertice_exterior_tarde.png](../../../game/images/bg/torre_vertice_exterior_tarde.png); [game/images/bg/torre_vertice_exterior_noite.png](../../../game/images/bg/torre_vertice_exterior_noite.png); [game/images/bg/empresa_exterior_tarde.png](../../../game/images/bg/empresa_exterior_tarde.png); [game/images/bg/empresa_exterior_noite.png](../../../game/images/bg/empresa_exterior_noite.png)
- **Consumidores:** [game/story/interiores/cenarios_novos.rpy:2](../../../game/story/interiores/cenarios_novos.rpy#L2); [game/story/interiores/cenarios_novos.rpy:3](../../../game/story/interiores/cenarios_novos.rpy#L3); [game/story/interiores/cenarios_novos.rpy:5](../../../game/story/interiores/cenarios_novos.rpy#L5); [game/story/interiores/cenarios_novos.rpy:6](../../../game/story/interiores/cenarios_novos.rpy#L6); [game/story/interiores/cenarios_novos.rpy:7](../../../game/story/interiores/cenarios_novos.rpy#L7); [game/story/interiores/cenarios_novos.rpy:8](../../../game/story/interiores/cenarios_novos.rpy#L8); [game/logic/cenarios_novos.rpy:146](../../../game/logic/cenarios_novos.rpy#L146); [game/logic/cenarios_novos.rpy:147](../../../game/logic/cenarios_novos.rpy#L147)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/fachadas.json](../../../docs/arte/producao-cenarios-2026-11-12/fachadas.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Primeira onda tem amostras; repetir continuidade mapa→fachada→andar no checkout final, sem generalizar QA anterior.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="saude-validacao"></a>

### saude-validacao

- **Arquivo/localidade:** [game/images/evolucao/interiores/saude_consultorio_dia.png](../../../game/images/evolucao/interiores/saude_consultorio_dia.png) — Instituto: validação, recepção e atendimento.
- **Decisão/estado:** manter · parcial.
- **Antes/referência:** [game/images/evolucao/interiores/saude_consultorio_dia.png](../../../game/images/evolucao/interiores/saude_consultorio_dia.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/evolucao/interiores/saude_recepcao_dia.png](../../../game/images/evolucao/interiores/saude_recepcao_dia.png); [game/images/evolucao/interiores/saude_recepcao_noite.png](../../../game/images/evolucao/interiores/saude_recepcao_noite.png); [game/images/evolucao/interiores/saude_atendimento_dia.png](../../../game/images/evolucao/interiores/saude_atendimento_dia.png); [game/images/evolucao/interiores/saude_atendimento_noite.png](../../../game/images/evolucao/interiores/saude_atendimento_noite.png)
- **Consumidores:** [game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:7](../../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy#L7); [game/story/act5_implementacao/scene_21_avaliacao_final.rpy:50](../../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy#L50); [game/story/intermissoes/saude/mentoria_encontros.rpy:91](../../../game/story/intermissoes/saude/mentoria_encontros.rpy#L91); [game/story/intermissoes/saude/mentoria_encontros.rpy:105](../../../game/story/intermissoes/saude/mentoria_encontros.rpy#L105); [game/logic/cenarios_novos.rpy:44](../../../game/logic/cenarios_novos.rpy#L44); [game/logic/cenarios_novos.rpy:47](../../../game/logic/cenarios_novos.rpy#L47); [game/logic/cenarios_novos.rpy:155](../../../game/logic/cenarios_novos.rpy#L155); [game/logic/cenarios_novos.rpy:157](../../../game/logic/cenarios_novos.rpy#L157)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Preservar validação/S6; revalidar restauração, privacidade e oclusão dos sprites após integração final, sem acesso clínico às outras rotas.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="cozinha-republica"></a>

### cozinha-republica

- **Arquivo/localidade:** [game/images/favores/bg/republica_cozinha_tarde.png](../../../game/images/favores/bg/republica_cozinha_tarde.png) — República: duas câmeras da mesma cozinha.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/republica_cozinha_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/republica_cozinha_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/favores/bg/republica_cozinha_tarde.png](../../../game/images/favores/bg/republica_cozinha_tarde.png); [game/images/favores/bg/republica_cozinha_noite.png](../../../game/images/favores/bg/republica_cozinha_noite.png); [game/images/bg/cozinha_noite.png](../../../game/images/bg/cozinha_noite.png)
- **Consumidores:** [game/story/act1_descoberta/scene_4_retorno_casa.rpy:57](../../../game/story/act1_descoberta/scene_4_retorno_casa.rpy#L57); [game/story/rota_corporativo/co_03_casa_sem1.rpy:21](../../../game/story/rota_corporativo/co_03_casa_sem1.rpy#L21); [game/story/rota_startup/st_03_casa_sem1.rpy:59](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L59); [game/logic/favores_mundo.rpy:317](../../../game/logic/favores_mundo.rpy#L317); [game/data/backgrounds.rpy:32](../../../game/data/backgrounds.rpy#L32); [game/data/favores_mundo.rpy:28](../../../game/data/favores_mundo.rpy#L28); [game/data/favores_mundo.rpy:71](../../../game/data/favores_mundo.rpy#L71); [game/data/favores_mundo.rpy:104](../../../game/data/favores_mundo.rpy#L104)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Alias noturno amplo ainda usa tarde com matriz no snapshot; ligar noite real, conferir panela/bilhete/tigela e mesa extensível, sem comida fixa nem corredor bloqueado. Feedback posterior: A cozinha da República ainda parece vazia. Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos.
- **Owner:** ctx_5f233e1f0587; integrador valida a próxima entrega antes de novo aceite

<a id="cinema-aceso"></a>

### cinema-aceso

- **Arquivo/localidade:** [game/images/favores/bg/cine_sala_acesa.png](../../../game/images/favores/bg/cine_sala_acesa.png) — Cineclube: auditório aceso.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_acesa.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_acesa.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/favores/bg/cine_sala_acesa.png](../../../game/images/favores/bg/cine_sala_acesa.png); [game/images/favores/bg/cine_sala_escura.png](../../../game/images/favores/bg/cine_sala_escura.png); [game/images/favores/bg/cine_sala_projecao.png](../../../game/images/favores/bg/cine_sala_projecao.png)
- **Consumidores:** [game/story/favores/06_cineclube.rpy:1](../../../game/story/favores/06_cineclube.rpy#L1); [game/logic/favores_mundo.rpy:193](../../../game/logic/favores_mundo.rpy#L193); [game/logic/favores_mundo.rpy:194](../../../game/logic/favores_mundo.rpy#L194); [game/logic/favores_mundo.rpy:195](../../../game/logic/favores_mundo.rpy#L195); [game/data/favores_mundo.rpy:11](../../../game/data/favores_mundo.rpy#L11); [game/data/favores_mundo.rpy:12](../../../game/data/favores_mundo.rpy#L12); [game/data/favores_mundo.rpy:56](../../../game/data/favores_mundo.rpy#L56); [game/data/favores_mundo.rpy:57](../../../game/data/favores_mundo.rpy#L57)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Selecionar acesa antes/depois; retirar tint noturno externo de sala sem janela, rever presença/poses; roda não é fileira de cinema. Amostra cinema2/cine_quadro_portao_maior.png: coordenador aprovou encaixe dentro da moldura, sem aceite global; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas será sessão opcional em revisita/outro dia, não abertura antes da missão; preservar Portão/Quando a rua acorda e aguardar entrega final dos três quadros. Feedback posterior: O cinema precisa de variante com público. Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos.
- **Owner:** ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite

<a id="cinema-escuro"></a>

### cinema-escuro

- **Arquivo/localidade:** [game/images/favores/bg/cine_sala_escura.png](../../../game/images/favores/bg/cine_sala_escura.png) — Cineclube: blackout e projeção.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_escura.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_escura.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/favores/bg/cine_sala_acesa.png](../../../game/images/favores/bg/cine_sala_acesa.png); [game/images/favores/bg/cine_sala_escura.png](../../../game/images/favores/bg/cine_sala_escura.png); [game/images/favores/bg/cine_sala_projecao.png](../../../game/images/favores/bg/cine_sala_projecao.png)
- **Consumidores:** [game/story/favores/06_cineclube.rpy:9](../../../game/story/favores/06_cineclube.rpy#L9); [game/story/favores/06_cineclube.rpy:41](../../../game/story/favores/06_cineclube.rpy#L41); [game/logic/favores_mundo.rpy:193](../../../game/logic/favores_mundo.rpy#L193); [game/logic/favores_mundo.rpy:194](../../../game/logic/favores_mundo.rpy#L194); [game/logic/favores_mundo.rpy:195](../../../game/logic/favores_mundo.rpy#L195); [game/data/favores_mundo.rpy:11](../../../game/data/favores_mundo.rpy#L11); [game/data/favores_mundo.rpy:12](../../../game/data/favores_mundo.rpy#L12); [game/data/favores_mundo.rpy:56](../../../game/data/favores_mundo.rpy#L56)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Ligar base projeção ao filme autorizado portão→toalha→frutas→ônibus, encaixar quadrilátero/letterbox e trocar luz no fim; cabine ainda usa auditório, não existe câmera própria entregue. Amostra cinema2/cine_quadro_portao_maior.png: coordenador aprovou encaixe dentro da moldura, sem aceite global; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas será sessão opcional em revisita/outro dia, não abertura antes da missão; preservar Portão/Quando a rua acorda e aguardar entrega final dos três quadros. Feedback posterior: O cinema precisa de variante com público. Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos.
- **Owner:** ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite

<a id="festa-legado"></a>

### festa-legado

- **Arquivo/localidade:** [game/images/_deprecated/bg/escritorio_festa.png](../../../game/images/_deprecated/bg/escritorio_festa.png) — Acervo: escritório de festa antigo.
- **Decisão/estado:** legado · legado triado.
- **Antes/referência:** [game/images/_deprecated/bg/escritorio_festa.png](../../../game/images/_deprecated/bg/escritorio_festa.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** Nenhuma nova imagem vinculada; consultar intervenção/decisão descrita.
- **Consumidores:** Nenhum consumidor exato encontrado.
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Sem consumidor exato encontrado; conservar acervo, reabrir somente se uso aparecer. Festa ativa tratada em ficha separada.
- **Owner:** Coordenação: manter acervo.

<a id="transito-legado"></a>

### transito-legado

- **Arquivo/localidade:** [game/images/_deprecated/bg/transito_dia.png](../../../game/images/_deprecated/bg/transito_dia.png) — Acervo: trânsito dia antigo.
- **Decisão/estado:** legado · legado triado.
- **Antes/referência:** [game/images/_deprecated/bg/transito_dia.png](../../../game/images/_deprecated/bg/transito_dia.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** Nenhuma nova imagem vinculada; consultar intervenção/decisão descrita.
- **Consumidores:** Nenhum consumidor exato encontrado.
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Sem consumidor exato encontrado; não apagar nem confundir com manhã/tarde/noite ativos.
- **Owner:** Coordenação: manter acervo.

<a id="festa-ativa"></a>

### festa-ativa

- **Arquivo/localidade:** [game/images/bg/escritorio_interior_festa.png](../../../game/images/bg/escritorio_interior_festa.png) — Festa Polo / celebração Compasso.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/escritorio_interior_festa.png](../../../game/images/bg/escritorio_interior_festa.png); [game/images/bg/compasso_escritorio_festa.png](../../../game/images/bg/compasso_escritorio_festa.png); [game/images/cgs/s4.png](../../../game/images/cgs/s4.png); [game/images/cgs/c2.png](../../../game/images/cgs/c2.png)
- **Consumidores:** [game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:73](../../../game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy#L73); [game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:83](../../../game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy#L83); [game/story/rota_corporativo/co_14_comemoracao.rpy:51](../../../game/story/rota_corporativo/co_14_comemoracao.rpy#L51); [game/story/rota_corporativo/co_14_comemoracao.rpy:53](../../../game/story/rota_corporativo/co_14_comemoracao.rpy#L53); [game/data/backgrounds.rpy:50](../../../game/data/backgrounds.rpy#L50); [game/data/cenarios_novos.rpy:4](../../../game/data/cenarios_novos.rpy#L4); [game/data/cgs.rpy:19](../../../game/data/cgs.rpy#L19); [game/data/cgs.rpy:26](../../../game/data/cgs.rpy#L26)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json](../../../docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json); [docs/arte/producao-cenarios-2026-11-12/escritorios.json](../../../docs/arte/producao-cenarios-2026-11-12/escritorios.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** S4/C2 integradas e capturadas. Aniversário Saúde e 25 anos Compasso preservados; captura não certifica toda a campanha nem solução do chamado. Feedback posterior: A festa está sem pessoas e sem conteúdo nas telas. Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs.
- **Owner:** ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite

<a id="transito-ativo"></a>

### transito-ativo

- **Arquivo/localidade:** [game/images/bg/transito_manha.png](../../../game/images/bg/transito_manha.png) — Via urbana: trânsito ativo.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/transito_manha.png](../../../game/images/bg/transito_manha.png); [game/images/bg/transito_tarde.png](../../../game/images/bg/transito_tarde.png); [game/images/bg/transito_noite.png](../../../game/images/bg/transito_noite.png); [game/images/bg/aterro_parque_dia.png](../../../game/images/bg/aterro_parque_dia.png); [game/images/bg/aterro_parque_tarde.png](../../../game/images/bg/aterro_parque_tarde.png); [game/images/bg/aterro_parque_noite.png](../../../game/images/bg/aterro_parque_noite.png)
- **Consumidores:** [game/story/act1_descoberta/scene_4_retorno_casa.rpy:8](../../../game/story/act1_descoberta/scene_4_retorno_casa.rpy#L8); [game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy:25](../../../game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy#L25); [game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy:10](../../../game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy#L10); [game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy:8](../../../game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy#L8); [game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy:128](../../../game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy#L128); [game/story/act5_implementacao/scene_21_avaliacao_final.rpy:37](../../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy#L37); [game/story/rota_corporativo/co_03_casa_sem1.rpy:10](../../../game/story/rota_corporativo/co_03_casa_sem1.rpy#L10); [game/story/rota_corporativo/co_08_casa_sem2.rpy:11](../../../game/story/rota_corporativo/co_08_casa_sem2.rpy#L11)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/aterro-parque.json](../../../docs/arte/producao-cenarios-2026-11-12/aterro-parque.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md); [docs/arte/producao-cenarios-2026-11-12/transito.json](../../../docs/arte/producao-cenarios-2026-11-12/transito.json)
- **Pendência concreta:** Trânsito ativo refinado e família própria Aterro dia/tarde/noite entregue para POI existente. Remapeamento, exceção semanal antiga, corte e horários precisam de QA; Aterro é parque, não abrigo nem nova missão, manhã não produzida sem consumidor confirmado. Feedback posterior: O letreiro do ônibus está ilegível. Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue.
- **Owner:** ctx_9a56a628d0ef; integrador valida a próxima entrega antes de novo aceite

<a id="coworking-telas"></a>

### coworking-telas

- **Arquivo/localidade:** [game/images/bg/startup_coworking_tarde.png](../../../game/images/bg/startup_coworking_tarde.png) — Casarão: coworking GranaGo.
- **Decisão/estado:** manter · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/startup_coworking_manha.png](../../../game/images/bg/startup_coworking_manha.png); [game/images/bg/startup_coworking_tarde.png](../../../game/images/bg/startup_coworking_tarde.png); [game/images/bg/startup_coworking_noite.png](../../../game/images/bg/startup_coworking_noite.png)
- **Consumidores:** [game/story/intermissoes/startup/s01.rpy:11](../../../game/story/intermissoes/startup/s01.rpy#L11); [game/story/intermissoes/startup/s02.rpy:8](../../../game/story/intermissoes/startup/s02.rpy#L8); [game/story/intermissoes/startup/s03.rpy:8](../../../game/story/intermissoes/startup/s03.rpy#L8); [game/story/intermissoes/startup/s04.rpy:8](../../../game/story/intermissoes/startup/s04.rpy#L8); [game/story/rota_startup/st_01_chegada.rpy:18](../../../game/story/rota_startup/st_01_chegada.rpy#L18); [game/story/rota_startup/st_01_chegada.rpy:108](../../../game/story/rota_startup/st_01_chegada.rpy#L108); [game/story/rota_startup/st_02_reuniao_ciclo.rpy:42](../../../game/story/rota_startup/st_02_reuniao_ciclo.rpy#L42); [game/story/rota_startup/st_04_preparacao.rpy:9](../../../game/story/rota_startup/st_04_preparacao.rpy#L9)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md](../../../docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md); [docs/arte/producao-cenarios-2026-11-12/coworking-telas.json](../../../docs/arte/producao-cenarios-2026-11-12/coworking-telas.json)
- **Pendência concreta:** Três bases sem dashboards entregues; quad inclinado preservado e artefato legível na UI conforme decisão do integrador. Camadas por etapa, seleção diurna até15h e estado 1.0/quarta seguem com ctx_23a0fb0ed56e; QA pendente. U1/U5 inspecionadas pelo produtor, mantidas sem edição. Feedback posterior: As telas do coworking estão vazias. Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial.
- **Owner:** ctx_9a56a628d0ef; integrador valida a próxima entrega antes de novo aceite

<a id="reuniao-compartilhada"></a>

### reuniao-compartilhada

- **Arquivo/localidade:** [game/images/bg/sala_reunioes_tarde.png](../../../game/images/bg/sala_reunioes_tarde.png) — Polo / Casarão / Torre equipe / CAB.
- **Decisão/estado:** manter · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/casarao_reuniao_dia.png](../../../game/images/bg/casarao_reuniao_dia.png); [game/images/bg/torre_reuniao_dia.png](../../../game/images/bg/torre_reuniao_dia.png); [game/images/bg/torre_cab_dia.png](../../../game/images/bg/torre_cab_dia.png); [game/images/bg/torre_cab_noite.png](../../../game/images/bg/torre_cab_noite.png); [game/images/cgs/u2.png](../../../game/images/cgs/u2.png); [game/images/bg/sala_reunioes_tarde.png](../../../game/images/bg/sala_reunioes_tarde.png); [game/images/bg/sala_reunioes_manha.png](../../../game/images/bg/sala_reunioes_manha.png); [game/images/bg/sala_reunioes_noite.png](../../../game/images/bg/sala_reunioes_noite.png)
- **Consumidores:** [game/story/act1_descoberta/scene_3_reuniao_inicial.rpy:4](../../../game/story/act1_descoberta/scene_3_reuniao_inicial.rpy#L4); [game/story/intermissoes/saude/s01.rpy:24](../../../game/story/intermissoes/saude/s01.rpy#L24); [game/story/intermissoes/saude/s02.rpy:55](../../../game/story/intermissoes/saude/s02.rpy#L55); [game/story/intermissoes/saude/s03.rpy:52](../../../game/story/intermissoes/saude/s03.rpy#L52); [game/story/intermissoes/saude/s04.rpy:80](../../../game/story/intermissoes/saude/s04.rpy#L80); [game/story/intermissoes/saude/s05.rpy:77](../../../game/story/intermissoes/saude/s05.rpy#L77); [game/story/intermissoes/saude/s06.rpy:24](../../../game/story/intermissoes/saude/s06.rpy#L24); [game/story/intermissoes/saude/s07.rpy:87](../../../game/story/intermissoes/saude/s07.rpy#L87)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md](../../../docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md); [docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json](../../../docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json); [docs/arte/producao-cenarios-2026-11-12/polo-refinos.json](../../../docs/arte/producao-cenarios-2026-11-12/polo-refinos.json); [docs/arte/producao-cenarios-2026-11-12/reunioes.json](../../../docs/arte/producao-cenarios-2026-11-12/reunioes.json)
- **Pendência concreta:** U2 integrada e capturada; celular de costas preservado. Caixa ampliada cobre parte das mãos/objetos inferiores. Pauta contextual, poses sentadas, reflexos e máscaras não ficam certificados por esse teste.
- **Owner:** Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite.

<a id="cafe-compartilhado"></a>

### cafe-compartilhado

- **Arquivo/localidade:** [game/images/bg/empresa_cafe_tarde.png](../../../game/images/bg/empresa_cafe_tarde.png) — Copa Polo / esquina / Casarão térreo / Torre térreo e copa.
- **Decisão/estado:** manter · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/cafe_esquina_manha.png](../../../game/images/bg/cafe_esquina_manha.png); [game/images/bg/cafe_esquina_tarde.png](../../../game/images/bg/cafe_esquina_tarde.png); [game/images/bg/cafe_esquina_noite.png](../../../game/images/bg/cafe_esquina_noite.png); [game/images/bg/cafe_esquina_chuva.png](../../../game/images/bg/cafe_esquina_chuva.png); [game/images/bg/cafe_casarao_tarde.png](../../../game/images/bg/cafe_casarao_tarde.png); [game/images/bg/cafe_casarao_dia.png](../../../game/images/bg/cafe_casarao_dia.png); [game/images/bg/cafe_casarao_noite.png](../../../game/images/bg/cafe_casarao_noite.png); [game/images/bg/cafe_torre_terreo_dia.png](../../../game/images/bg/cafe_torre_terreo_dia.png); [game/images/bg/cafe_torre_terreo_noite.png](../../../game/images/bg/cafe_torre_terreo_noite.png); [game/images/bg/copa_torre_tarde.png](../../../game/images/bg/copa_torre_tarde.png); [game/images/cgs/j2_cafe.png](../../../game/images/cgs/j2_cafe.png); [game/images/cgs/j2_cafe_noite.png](../../../game/images/cgs/j2_cafe_noite.png); [game/images/bg/cafe_esquina_chuva_noite.png](../../../game/images/bg/cafe_esquina_chuva_noite.png); [game/images/bg/empresa_cafe_tarde.png](../../../game/images/bg/empresa_cafe_tarde.png); [game/images/bg/empresa_cafe_manha.png](../../../game/images/bg/empresa_cafe_manha.png); [game/images/bg/empresa_cafe_noite.png](../../../game/images/bg/empresa_cafe_noite.png)
- **Consumidores:** [game/story/act2_levantamento/scene_8_cafe_informal.rpy:5](../../../game/story/act2_levantamento/scene_8_cafe_informal.rpy#L5); [game/story/act5_implementacao/scene_20_deploy_final.rpy:85](../../../game/story/act5_implementacao/scene_20_deploy_final.rpy#L85); [game/story/favores/09_foto_joice.rpy:15](../../../game/story/favores/09_foto_joice.rpy#L15); [game/story/favores/09_foto_joice.rpy:32](../../../game/story/favores/09_foto_joice.rpy#L32); [game/story/rota_corporativo/co_07_cafe.rpy:11](../../../game/story/rota_corporativo/co_07_cafe.rpy#L11); [game/story/rota_startup/st_07_social.rpy:9](../../../game/story/rota_startup/st_07_social.rpy#L9); [game/logic/cenarios_novos.rpy:16](../../../game/logic/cenarios_novos.rpy#L16); [game/logic/cenarios_novos.rpy:17](../../../game/logic/cenarios_novos.rpy#L17)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md](../../../docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md); [docs/arte/producao-cenarios-2026-11-12/cafes.json](../../../docs/arte/producao-cenarios-2026-11-12/cafes.json); [docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json](../../../docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json); [docs/arte/producao-cenarios-2026-11-12/polo-refinos.json](../../../docs/arte/producao-cenarios-2026-11-12/polo-refinos.json)
- **Pendência concreta:** J2 dia/noite integrada, seletor sem matriz e restauração de fundo documentados. Caixa ampliada cobre parte das mãos/objetos inferiores; fotografias e composição de todos os cafés continuam sem aceite global. Feedback posterior: A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados.
- **Owner:** ctx_5f233e1f0587; integrador valida a próxima entrega antes de novo aceite

<a id="instituto-fachada"></a>

### instituto-fachada

- **Arquivo/localidade:** [game/images/bg/fachada_instituto_tarde.png](../../../game/images/bg/fachada_instituto_tarde.png) — Instituto: entrada pública.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/fachada_instituto_tarde.png](../../../game/images/bg/fachada_instituto_tarde.png); [game/images/bg/fachada_instituto_manha.png](../../../game/images/bg/fachada_instituto_manha.png); [game/images/bg/fachada_instituto_noite.png](../../../game/images/bg/fachada_instituto_noite.png)
- **Consumidores:** [game/story/interiores/cidade_aberta.rpy:1](../../../game/story/interiores/cidade_aberta.rpy#L1); [game/logic/cenarios_novos.rpy:146](../../../game/logic/cenarios_novos.rpy#L146); [game/data/backgrounds.rpy:21](../../../game/data/backgrounds.rpy#L21); [game/data/cidade_aberta.rpy:10](../../../game/data/cidade_aberta.rpy#L10); [game/data/cidade_aberta.rpy:12](../../../game/data/cidade_aberta.rpy#L12); [game/data/mapa_cidade.rpy:135](../../../game/data/mapa_cidade.rpy#L135)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/fachadas.json](../../../docs/arte/producao-cenarios-2026-11-12/fachadas.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Confirmar continuidade dos três períodos e acessos no checkout final; fachada não concede acesso clínico. QA disponível é amostral da primeira onda.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="campus-estudo"></a>

### campus-estudo

- **Arquivo/localidade:** [game/images/evolucao/campus/campus_mesa.png](../../../game/images/evolucao/campus/campus_mesa.png) — Polo: sala de estudo térrea.
- **Decisão/estado:** manter · parcial.
- **Antes/referência:** [game/images/evolucao/campus/campus_mesa.png](../../../game/images/evolucao/campus/campus_mesa.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** Nenhuma nova imagem vinculada; consultar intervenção/decisão descrita.
- **Consumidores:** [game/logic/cenarios_novos.rpy:60](../../../game/logic/cenarios_novos.rpy#L60); [game/logic/cenarios_novos.rpy:61](../../../game/logic/cenarios_novos.rpy#L61); [game/logic/cenarios_novos.rpy:104](../../../game/logic/cenarios_novos.rpy#L104); [game/logic/cenarios_novos.rpy:105](../../../game/logic/cenarios_novos.rpy#L105); [game/logic/interiores_exploracao.rpy:18](../../../game/logic/interiores_exploracao.rpy#L18); [game/logic/interiores_exploracao.rpy:183](../../../game/logic/interiores_exploracao.rpy#L183); [game/logic/interiores_exploracao.rpy:189](../../../game/logic/interiores_exploracao.rpy#L189); [game/logic/intermissao.rpy:335](../../../game/logic/intermissao.rpy#L335)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Notebook e sprites no piso têm ajuste/amostra anterior; não há pose sentada/máscara completa entregue. Revalidar objetos pessoais vs pintados, contatos com mesa, todas as composições e J5_campus em fonte maior.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="central-legado"></a>

### central-legado

- **Arquivo/localidade:** [game/images/_deprecated/bg/central_atendimento_tarde.png](../../../game/images/_deprecated/bg/central_atendimento_tarde.png) — Acervo: central de atendimento antiga.
- **Decisão/estado:** legado · legado triado.
- **Antes/referência:** [game/images/_deprecated/bg/central_atendimento_tarde.png](../../../game/images/_deprecated/bg/central_atendimento_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** Nenhuma nova imagem vinculada; consultar intervenção/decisão descrita.
- **Consumidores:** Nenhum consumidor exato encontrado.
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Sem consumidor exato encontrado; não renomear para Compasso nem apagar por inferência.
- **Owner:** Coordenação: manter acervo.

<a id="cinema-foyer"></a>

### cinema-foyer

- **Arquivo/localidade:** [game/images/favores/bg/cine_foyer_tarde.png](../../../game/images/favores/bg/cine_foyer_tarde.png) — Cineclube: foyer/bilheteria.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/cine_foyer_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/cine_foyer_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/favores/bg/cine_foyer_tarde.png](../../../game/images/favores/bg/cine_foyer_tarde.png); [game/images/favores/bg/cine_foyer_noite.png](../../../game/images/favores/bg/cine_foyer_noite.png)
- **Consumidores:** [game/logic/favores_mundo.rpy:290](../../../game/logic/favores_mundo.rpy#L290); [game/data/favores_mundo.rpy:10](../../../game/data/favores_mundo.rpy#L10); [game/data/favores_mundo.rpy:55](../../../game/data/favores_mundo.rpy#L55); [game/data/favores_mundo.rpy:116](../../../game/data/favores_mundo.rpy#L116); [game/data/favores_mundo.rpy:157](../../../game/data/favores_mundo.rpy#L157); [game/data/favores_mundo.rpy:183](../../../game/data/favores_mundo.rpy#L183); [game/data/favores_mundo.rpy:245](../../../game/data/favores_mundo.rpy#L245); [game/data/favores_mundo.rpy:246](../../../game/data/favores_mundo.rpy#L246)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md](../../../docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md); [docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json](../../../docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json)
- **Pendência concreta:** Foyer diurno refinado e noite real entregues; cartaz contextual e envelope no balcão ainda exigem camada/apoio. Celina por presença, porta e teclado, crop e fonte maior pendentes com ctx_23a0fb0ed56e/integrador.
- **Owner:** Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite.

<a id="mercado-atelie"></a>

### mercado-atelie

- **Arquivo/localidade:** [game/images/favores/bg/mercado_atelie_tarde.png](../../../game/images/favores/bg/mercado_atelie_tarde.png) — Mercado das Oficinas: ateliê.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/mercado_atelie_tarde.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/mercado_atelie_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/favores/bg/mercado_atelie_tarde.png](../../../game/images/favores/bg/mercado_atelie_tarde.png); [game/images/favores/bg/mercado_atelie_noite.png](../../../game/images/favores/bg/mercado_atelie_noite.png)
- **Consumidores:** [game/logic/favores_mundo.rpy:275](../../../game/logic/favores_mundo.rpy#L275); [game/data/favores_mundo.rpy:17](../../../game/data/favores_mundo.rpy#L17); [game/data/favores_mundo.rpy:62](../../../game/data/favores_mundo.rpy#L62); [game/data/favores_mundo.rpy:112](../../../game/data/favores_mundo.rpy#L112); [game/data/favores_mundo.rpy:156](../../../game/data/favores_mundo.rpy#L156); [game/data/favores_mundo.rpy:179](../../../game/data/favores_mundo.rpy#L179); [game/data/favores_mundo.rpy:180](../../../game/data/favores_mundo.rpy#L180); [game/data/favores_mundo.rpy:249](../../../game/data/favores_mundo.rpy#L249)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md](../../../docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md); [docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json](../../../docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json)
- **Pendência concreta:** Ateliê diurno refinado e noite real entregues; peça/cadeira/retalho/carretel dependem do estado e de apoio/oclusão. Espelho não cria reflexos dinâmicos; J3 permanece no salão, outra sala. Camadas em implementação e QA pendente.
- **Owner:** Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite.

<a id="pontes-fazer"></a>

### pontes-fazer

- **Arquivo/localidade:** [game/images/favores/bg/pontes_sala_fazer.png](../../../game/images/favores/bg/pontes_sala_fazer.png) — Centro Pontes: sala de fazer.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/pontes_sala_fazer.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/pontes_sala_fazer.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/favores/bg/pontes_sala_fazer.png](../../../game/images/favores/bg/pontes_sala_fazer.png); [game/images/favores/bg/pontes_sala_fazer_noite.png](../../../game/images/favores/bg/pontes_sala_fazer_noite.png)
- **Consumidores:** [game/data/favores_mundo.rpy:22](../../../game/data/favores_mundo.rpy#L22); [game/data/favores_mundo.rpy:66](../../../game/data/favores_mundo.rpy#L66); [game/data/favores_mundo.rpy:163](../../../game/data/favores_mundo.rpy#L163)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md](../../../docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md); [docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json](../../../docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json)
- **Pendência concreta:** Pontes dia refinado e noite real entregues; bancada/varal livres não representam caderno concluído. Materiais condicionais, ferramenta, reserva/chave e presença de Aline continuam com camadas em implementação; montagem sentada exige pose/oclusão e QA.
- **Owner:** Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite.

<a id="praia-proposta"></a>

### praia-proposta

- **Arquivo/localidade:** [game/images/favores/bg/orla_tarde.png](../../../game/images/favores/bg/orla_tarde.png) — Orla: areia como sublocal.
- **Decisão/estado:** substituir · parcial.
- **Antes/referência:** [game/images/favores/bg/orla_tarde.png](../../../game/images/favores/bg/orla_tarde.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/evolucao/cidade/praia_areia_tarde.png](../../../game/images/evolucao/cidade/praia_areia_tarde.png); [game/images/evolucao/cidade/praia_areia_manha.png](../../../game/images/evolucao/cidade/praia_areia_manha.png); [game/images/evolucao/cidade/praia_areia_noite.png](../../../game/images/evolucao/cidade/praia_areia_noite.png); [game/images/bg/aterro_parque_dia.png](../../../game/images/bg/aterro_parque_dia.png); [game/images/bg/aterro_parque_tarde.png](../../../game/images/bg/aterro_parque_tarde.png); [game/images/bg/aterro_parque_noite.png](../../../game/images/bg/aterro_parque_noite.png)
- **Consumidores:** [game/logic/cenarios_novos.rpy:65](../../../game/logic/cenarios_novos.rpy#L65); [game/logic/cenarios_novos.rpy:68](../../../game/logic/cenarios_novos.rpy#L68); [game/logic/cenarios_novos.rpy:113](../../../game/logic/cenarios_novos.rpy#L113); [game/logic/cenarios_novos.rpy:114](../../../game/logic/cenarios_novos.rpy#L114); [game/logic/mundo_rotina.rpy:10](../../../game/logic/mundo_rotina.rpy#L10); [game/data/cenarios_novos.rpy:30](../../../game/data/cenarios_novos.rpy#L30); [game/data/cenarios_novos.rpy:32](../../../game/data/cenarios_novos.rpy#L32); [game/data/cenarios_novos.rpy:44](../../../game/data/cenarios_novos.rpy#L44)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/aterro-parque.json](../../../docs/arte/producao-cenarios-2026-11-12/aterro-parque.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md); [docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json)
- **Pendência concreta:** Areia da orla mantém visita opcional da primeira onda. Novo Aterro é outra localidade: faixa de areia estreita com mureta, sem bola/atores ou partida detalhada. Altinha exige máscara/escala/poses ou relato; não cria passeio Joice nem interação automaticamente.
- **Owner:** Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite.

<a id="laboratorio-proposto"></a>

### laboratorio-proposto

- **Arquivo/localidade:** [game/images/evolucao/campus/campus_mesa.png](../../../game/images/evolucao/campus/campus_mesa.png) — Polo: laboratório didático.
- **Decisão/estado:** substituir · parcial.
- **Antes/referência:** [game/images/evolucao/campus/campus_mesa.png](../../../game/images/evolucao/campus/campus_mesa.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/evolucao/campus/laboratorio_noite.png](../../../game/images/evolucao/campus/laboratorio_noite.png); [game/images/evolucao/campus/laboratorio_dia.png](../../../game/images/evolucao/campus/laboratorio_dia.png)
- **Consumidores:** [game/story/interiores/cenarios_novos.rpy:90](../../../game/story/interiores/cenarios_novos.rpy#L90); [game/story/interiores/cenarios_novos.rpy:91](../../../game/story/interiores/cenarios_novos.rpy#L91); [game/story/interiores/cenarios_novos.rpy:92](../../../game/story/interiores/cenarios_novos.rpy#L92); [game/story/interiores/cenarios_novos.rpy:96](../../../game/story/interiores/cenarios_novos.rpy#L96); [game/story/interiores/cenarios_novos.rpy:105](../../../game/story/interiores/cenarios_novos.rpy#L105); [game/logic/cenarios_novos.rpy:4](../../../game/logic/cenarios_novos.rpy#L4); [game/logic/cenarios_novos.rpy:65](../../../game/logic/cenarios_novos.rpy#L65); [game/logic/cenarios_novos.rpy:70](../../../game/logic/cenarios_novos.rpy#L70)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Aula alternativa/revisão integradas; telas de exercício/aplicação devem seguir estado real, sem certificar produto; QA final e combinações de atores não cobertos integralmente.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="biblioteca-proposta"></a>

### biblioteca-proposta

- **Arquivo/localidade:** [game/images/evolucao/campus/campus_mesa.png](../../../game/images/evolucao/campus/campus_mesa.png) — Polo: biblioteca de consulta.
- **Decisão/estado:** substituir · parcial.
- **Antes/referência:** [game/images/evolucao/campus/campus_mesa.png](../../../game/images/evolucao/campus/campus_mesa.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/evolucao/campus/biblioteca_dia.png](../../../game/images/evolucao/campus/biblioteca_dia.png); [game/images/evolucao/campus/biblioteca_noite.png](../../../game/images/evolucao/campus/biblioteca_noite.png)
- **Consumidores:** [game/story/favores/02_prova.rpy:56](../../../game/story/favores/02_prova.rpy#L56); [game/story/favores/02_prova.rpy:57](../../../game/story/favores/02_prova.rpy#L57); [game/story/interiores/cenarios_novos.rpy:28](../../../game/story/interiores/cenarios_novos.rpy#L28); [game/story/interiores/cenarios_novos.rpy:39](../../../game/story/interiores/cenarios_novos.rpy#L39); [game/story/interiores/cenarios_novos.rpy:45](../../../game/story/interiores/cenarios_novos.rpy#L45); [game/story/interiores/cenarios_novos.rpy:49](../../../game/story/interiores/cenarios_novos.rpy#L49); [game/story/interiores/cenarios_novos.rpy:50](../../../game/story/interiores/cenarios_novos.rpy#L50); [game/story/interiores/cenarios_novos.rpy:51](../../../game/story/interiores/cenarios_novos.rpy#L51)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json](../../../docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Consulta/revisita/convite integrados em recorte; companhia é narrada sem pose sentada nova. Pendentes QA final de objetos, fonte maior e slots avançados fora do recorte.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="casarao-fachada-proposta"></a>

### casarao-fachada-proposta

- **Arquivo/localidade:** [game/images/mapa/lugares/casarao.png](../../../game/images/mapa/lugares/casarao.png) — Casarão: fachada e acesso.
- **Decisão/estado:** substituir · parcial.
- **Antes/referência:** [game/images/mapa/lugares/casarao.png](../../../game/images/mapa/lugares/casarao.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/casarao_exterior_manha.png](../../../game/images/bg/casarao_exterior_manha.png); [game/images/bg/casarao_exterior_tarde.png](../../../game/images/bg/casarao_exterior_tarde.png); [game/images/bg/casarao_exterior_noite.png](../../../game/images/bg/casarao_exterior_noite.png)
- **Consumidores:** [game/story/interiores/cenarios_novos.rpy:2](../../../game/story/interiores/cenarios_novos.rpy#L2); [game/story/interiores/cenarios_novos.rpy:3](../../../game/story/interiores/cenarios_novos.rpy#L3); [game/story/interiores/cenarios_novos.rpy:5](../../../game/story/interiores/cenarios_novos.rpy#L5); [game/story/interiores/cenarios_novos.rpy:6](../../../game/story/interiores/cenarios_novos.rpy#L6); [game/story/interiores/cenarios_novos.rpy:7](../../../game/story/interiores/cenarios_novos.rpy#L7); [game/story/interiores/cenarios_novos.rpy:8](../../../game/story/interiores/cenarios_novos.rpy#L8); [game/logic/cenarios_novos.rpy:147](../../../game/logic/cenarios_novos.rpy#L147)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/fachadas.json](../../../docs/arte/producao-cenarios-2026-11-12/fachadas.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Fachada 3períodos entregue e chamada; manter custo único/acesso correto, revalidar continuidade com escada/interior após novos cafés e reuniões.
- **Owner:** Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte.

<a id="onibus-ancora"></a>

### onibus-ancora

- **Arquivo/localidade:** [game/images/bg/transicao_onibus.png](../../../game/images/bg/transicao_onibus.png) — Ônibus: viagem urbana.
- **Decisão/estado:** refinar · parcial.
- **Antes/referência:** [docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png](../../../docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png); pode ser contexto anterior, não substituição da mesma câmera.
- **Entregas:** [game/images/bg/transicao_onibus.png](../../../game/images/bg/transicao_onibus.png); [game/images/bg/transicao_onibus_dia.png](../../../game/images/bg/transicao_onibus_dia.png); [game/images/bg/transicao_onibus_noite.png](../../../game/images/bg/transicao_onibus_noite.png)
- **Consumidores:** [game/story/rota_corporativo/co_01_chegada.rpy:16](../../../game/story/rota_corporativo/co_01_chegada.rpy#L16); [game/story/rota_startup/st_01_chegada.rpy:14](../../../game/story/rota_startup/st_01_chegada.rpy#L14); [game/logic/cenarios_novos.rpy:127](../../../game/logic/cenarios_novos.rpy#L127); [game/logic/cenarios_novos.rpy:139](../../../game/logic/cenarios_novos.rpy#L139); [game/logic/cenarios_novos.rpy:143](../../../game/logic/cenarios_novos.rpy#L143); [game/logic/intermissao.rpy:452](../../../game/logic/intermissao.rpy#L452); [game/logic/intermissao.rpy:495](../../../game/logic/intermissao.rpy#L495); [game/logic/intermissao.rpy:507](../../../game/logic/intermissao.rpy#L507)
- **Evidência:** [docs/arte/producao-cenarios-2026-11-12/transicoes.json](../../../docs/arte/producao-cenarios-2026-11-12/transicoes.json); [docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md](../../../docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md)
- **Pendência concreta:** Âncora e variantes entregues, duas amostras root aprovadas no lote transições; rever crop/chegada e teste relógio real: captura19h antiga não prova avanço20min. Luminárias entre variantes não são igualdade pixel a pixel. Feedback posterior: O letreiro do ônibus está ilegível. Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue.
- **Owner:** ctx_9a56a628d0ef; integrador valida a próxima entrega antes de novo aceite


### Complemento estável cozinhas/cafés

[16 bases por estado](matriz-estados-cozinhas-cafes.json): seis cozinhas/copas e dez cafés reinspecionados, sem aceite integral de ficha. As ausências de louça/vitrine/atendimento destes arquivos foram supersedidas; QA motor e continuidade J2/J2noite permanecem pendentes. Produzido não equivale a aceito; contagem das 24 fichas preservada.
