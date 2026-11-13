# Fachadas dos prédios visitáveis — 13/11

**Atualização de entrega:** inventário abaixo registra a situação antes da produção. As oito lacunas foram autorizadas em msg_7112eeb7a735, alinhadas em `contrato-fachadas.md` e produzidas em 16 vistas diurnas/noturnas. Arquivos, inspeções e hashes em `fachadas-lacunas.json/md`. Integração e QA no motor continuam com o integrador.

Inventário de `MAPA_LUGARES` em `game/data/mapa_cidade.rpy`, `game/data/favores_mundo.rpy` e `game/data/joice.rpy`, cruzado com `cenario_fachada`, aliases e consumidores. São 14 prédios visitáveis; sprite do mapa não equivale a fundo de chegada. Nenhuma fachada nova foi gerada nesta etapa: horários e pontos de inserção precisam do alinhamento com o integrador.

| ID / bairro | Consumidor ou alias existente | Exterior disponível | Lacuna / plano |
|---|---|---|---|
| republica / Laranjeiras | MAPA_CASA; favor_quarto; favor_republica_porta | Nenhum: republica_porta é hall INTERNO | Fachada estreita verde-clara, ornamentos creme, telhado cerâmico, varanda/roupas; conferir chegada manhã e retornos noturnos |
| predio_projeto / Cidade Universitária | cenario_fachada; chegada Polo | empresa_exterior_manha/tarde/noite | Reutilizar família completa; concreto/brises e torre de escada |
| instituto / Cidade Universitária | cenario_fachada | fachada_instituto_manha/tarde/noite | Reutilizar família completa; marquise verde curva e rampa |
| bandejao / Cidade Universitária | im_startup_s2/s3/s4/s5/s7/s8_observar_bandejao | Nenhum; bandejao_universitario é interior | Pavilhão moderno azul/branco, colunas, mural geométrico e bicicletas; s6 fechado à noite, não generalizar fechamento às outras semanas |
| casarao / Botafogo | cenario_fachada; rota Startup | casarao_exterior_manha/tarde/noite | Reutilizar família completa; amarelo, arcos e escada |
| cafe_esquina / Botafogo | Joice semana2; favor foto; visitas ao café | Nenhum; cafe_esquina_* são interiores | Loja de esquina, toldo listrado verde/creme e mesas externas; confirmar dia/noite/chuva realmente usados na chegada |
| torre_vertice / Centro | cenario_fachada; rota Corporativo | torre_vertice_exterior_manha/tarde/noite | Reutilizar família completa; torre alta compatível com 12º andar |
| aceleradora / Cais da Maré | cidade_oficina; Startup s6/s7/s8; st_18_lancamento | Nenhum; demo_day_auditorio é interior | Galpão de tijolo no cais, cobertura curva cinza, porta teal, mural lateral; tarde/noite candidatos, s6 começa18h; manhã só com consumidor |
| mercado / Botafogo | favor_mercado_atelie; favor_mercado_salao | Nenhum; salão/ateliê são interiores | Mercado aberto de estrutura verde, telhado cerâmico e toldos; agenda do concurso determina faixa |
| cineclube / Centro | favor_cine_foyer; preparo semanas5–6; sessões | Nenhum; foyer/sala são interiores | Prédio histórico vermelho/creme, marquise curva e caixas de cartaz; conteúdo de cartaz em camada, confirmar preparação e sessões |
| galeria / Centro | favor_galeria_corredor/balcao/bancada; portfólio s3–7, catálogo s4–8 | Nenhum; corredor/balcão são interiores | Fachada histórica creme, portal verde e cobertura de vidro; confirmar horários de visita/agenda |
| academia / Laranjeiras | favor_academia_recepcao; preparo s3–7 e agendamento | Nenhum; recepção/estúdio são interiores | Prédio verde com varandas, térreo envidraçado e toldo; preservar escala do sprite; não presumir funcionamento universal |
| pontes / Laranjeiras | favor_pontes_entrada; voluntariado/animais | game/images/favores/bg/pontes_exterior.png | Reutilizar exterior diurno existente; alias noite é tint, não prova de noite real; só produzir variante se chegada noturna confirmada |
| casa_joice / Laranjeiras | favor_jardim_joice; convites e JOICE_ROTINA s3/5/6/8 | game/images/favores/bg/jardim_joice.png | Jardim mostra casa salmão/venezianas verdes/portão: reutilização como chegada diurna possível; noite/chuva atuais são tint e precisam avaliação de consumidor |

## Exclusões e cobertura

Praça do campus, orla e Aterro são espaços abertos, não prédios. Subestação está restrita/sem visita e marcada `predio=False`. Biblioteca das Palmeiras não está neste conjunto visitável: não criar obrigação por conceito sem consumidor. Os quatro conjuntos completos estão documentados em `docs/arte/producao-cenarios-2026-11-12/fachadas.json` e não serão regenerados.

Resultado: quatro famílias completas, dois exteriores reutilizáveis com limite temporal e oito lacunas reais de vista externa. Os sprites dos oito prédios foram abertos para confirmar identidade. `republica_porta`, Pontes e jardim de Joice também foram inspecionados para distinguir interior de exterior.

## Plano condicionado aos consumidores

1. Integrador confirma para cada lacuna label de chegada e conjunto de períodos efetivamente alcançáveis; manter horários, custos e agenda atuais. A existência de um local no mapa não autoriza três variantes automaticamente.
2. Priorizar República (abertura/retorno), depois chegada de aceleradora com consumidor noturno explícito. Ordenar os demais conforme inserções confirmadas, sem alterar roteiro para acomodar arte.
3. Antes de cada âncora, abrir sprite e interior final correspondente; preservar escala, acessos, vegetação e bairro. Cena de chegada sem NPC fixo, sem objeto de quest ou anúncio variável pintado.
4. Inspecionar âncora e enviar ao integrador antes de variantes. Produzir apenas períodos necessários, com mesma câmera/arquitetura e luz motivada, não filtro global. Registrar hashes, referências e QA por arquivo.

Esta matriz é inventário e plano, não declaração de produção concluída nem cobertura de horários no motor. Duas bases do quarto já foram entregues separadamente em `quarto-identidade.json/md`.


## Entrega e integração de 13/11 — supersede as oito lacunas de produção

O manifesto `fachadas-lacunas.json` entrega 16 arquivos (oito famílias, dia/noite), todos conferidos por SHA-256. As seis famílias restantes agora usam `cenario_fachada` e o mesmo `cenario_chegada` chamado por `im_deslocar`; a República também participa do retorno para casa. Não se alteraram agendas, preços, tempo ou desbloqueios. Imagens diurnas não prometem posição solar específica em cada hora.

Inspeção comparou os sprites do mapa às doze imagens restantes: concreto/azulejo do Bandejão, toldo/vitrine do Café, galpão verde do Mercado, marquise curva do Cineclube, portal/cobertura de vidro da Galeria e quatro pisos da Academia preservados. O recorte central 16:9 mantém a identidade, mas corta parte da calçada/parte inferior das portas de algumas fachadas; não há hotspot nem ator sobre essas chegadas. Quadros do Cineclube não anunciam sessão pintada. Não extrapolar esta revisão às quatro famílias anteriores ou aos dois exteriores reutilizados.

SDK: 55 casos/392 asserções de chegada/repetição/consulta e identidade sonora; 16/160 de transporte com transições ligadas/desligadas, Escape/Enter, save/load e rollback, entrada no interior e ausência de cobrança duplicada. Horas 9/15/19 são amostras de renderização, não autorização de visita a todas as salas nesses horários; por exemplo, o Bandejão mantém seu fechamento noturno na agenda. Som externo usa acervo cidade/cidade_noite, sem inferir atendimento interno pelo exterior iluminado. Rodada ainda em curso para CGs/quarto, sem freeze.
