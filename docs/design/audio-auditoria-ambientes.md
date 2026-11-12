# Auditoria de trilhas, ambientes e transições — 1.6.1-audio

Data: 11/11/2026. Auditoria de leitura; nenhum SDK, sintetizador ou jogo foi executado. Nenhum roteiro, runtime ou áudio foi alterado por esta auditoria. A pouca variedade relatada pelo autor tem explicação concreta nas prioridades do resolver e na seleção por lugar. Há material instalado para melhorar parte importante disso antes de gerar novas faixas.

Checklist (TodoWrite indisponível):

- [x] Conferir direção, inventário instalado e seleção.
- [x] Cruzar roteiros, chamadas/retornos e traces das três rotas.
- [x] Separar correções com o banco existente de produção adicional.

## Evidência e limites

Fontes: `game/logic/audio_local.rpy`, `game/data/audio_local.json`, todos os `.rpy` de `game/story`, `audio_library.rpy`, `docs/design/audio-direcao.md`, `audio-inventario.md`, `audio-ligacoes-cenarios.json` e os três `docs/validacao/audio-runtime/trace-final-*.json`. Consultados também mecanismos de favores e metadados externos em `X:/audio-local/producao/requirements-whisper-20261111`.

As contagens foram obtidas reaplicando **somente a função Python pura `rw_audio_resolve`** aos contextos históricos da versão auditada. Não são segundos de exposição, logs de início/fim de reprodução nem audição humana. O trace agrega ocorrências: não permite reconstruir toda a cronologia. Um contexto novo pode manter a mesma faixa por `if_changed=True`. Os resultados explicam seleção e concentração, não qualidade perceptiva. Ausência nos traces de campanha não significa sidequest inacessível. As conclusões descrevem o estado anterior às correções feitas em paralelo pelo coordenador.

## Instalado, selecionável e observado

Todos os 36 caminhos de música e 60 de ambiente do manifesto existem. Famílias são chaves do manifesto, não julgamentos de diferença musical percebida.

| Camada | Instaladas | Selecionáveis pelo resolver auditado | Identificadas nos três traces |
| --- | ---: | ---: | ---: |
| Música | 36 | 33 | 18 |
| Ambiente/detalhe | 60 | 52 | 21 de local; mais ônibus e metrô nos eventos de viagem |

“Selecionável” verifica domínio das regras, não percurso: combinação dos 87 fundos, três rotas e labels/etapas relevantes. Menu também tem gatilho próprio (`config.main_menu_music`), fora dos contextos históricos. Não transformar a diferença 36–18 em meta de usar tudo.

Músicas ausentes dos contextos históricos: `academia`, `ambulatorio`, `cineclube`, `estudo`, `feira`, `galeria`, `jardim`, `joice`, `joice_chuva`, `joice_noite`, `menu`, `metro`, `onibus`, `orla_parque`, `patio_animal`, `pontes`, `startup_apresentacao`, `varal`. Muitas pertencem a conteúdo opcional. `estudo` está ligada à sala diurna do campus; à noite a exceção seleciona `campus_noite`. `ambulatorio` é substituída por `saude_escuta` em `escritorio_medica` na Saúde, mas permanece prevista para `saude_consultorio_noite`.

Sem seleção musical pelo resolver: `metro`, `onibus`, `patio_animal`. Os primeiros não precisam necessariamente entrar: conservar o motivo durante travessias pode ser correto. O último exige uma decisão contextual para o Pátio Animal, hoje compartilhando ambientes de Pontes.

Sem seleção de ambiente pelo resolver: `campus_noite`, `chuva_abrigo`, `galeria`, `metro`, `office_gathering`, `onibus`, `patio_animal`, `varal`. Ônibus/metrô têm gatilho separado no transporte; `chuva_abrigo` é sobreposta pelo abrigo pós-chuva; `galeria` possui alternativas por sala. As lacunas mais úteis são `office_gathering` e a escolha para o pátio. O ambiente `campus_noite` foi produzido como pátio externo noturno: não deve substituir automaticamente a sala interna de estudo.

| Percurso | Ocorrências de contexto | Concentração musical resolvida |
| --- | ---: | --- |
| Saúde | 180 (98 chaves distintas) | `saude_escuta`: 112; `campus`: 22; `casa_noite`: 12; `saude_escritorio`: 11 |
| Startup | 147 (92 chaves distintas) | `startup`: 73; `refeitorio`: 36; `campus_noite`: 8; `casa_noite`: 8 |
| Corporativo | 151 (105 chaves distintas) | `corporativo`: 69; `corporativo_plantao`: 24; `arquivo`: 18 |

Visitas repetidas ao bandejão pesam no contador Startup; não são 36 faixas ou 36 minutos. Nenhum contexto dos três traces resolve silêncio musical: esses percursos não cobrem os silêncios opcionais dos favores.

## Prioridade 1 — seleção e continuidade com o banco existente

**Trabalho e escuta convergem na Saúde.** O resolver auditado (`audio_local.rpy:126–129`) ignora a música de todo binding `bg escritorio_interior*` e escolhe por rota: Saúde → `saude_escuta`, Startup → `startup`, Corporativo → `corporativo`. Os cinco fundos de escritório, embora indiquem `saude_escritorio` no JSON, perdem essa faixa. A exceção inclui festa e escritório vazio. A consulta em `escritorio_medica` também recebe `saude_escuta`.

Os roteiros ainda expressam concentração/foco/relaxamento: `scene_10_criacao_casos_uso`, `scene_12_especificacao_requisitos`, `scene_14_discussao_arquitetura`, `scene_16_reuniao_gerenciamento` e `scene_18_codificacao_implementacao`, entre outros. O observador reconhece as 11 músicas legadas e as substitui pelo resultado de lugar. Trocar apenas um alias `music_office_*` no roteiro não recupera variedade no runtime atual.

**O tema de apresentação não chega ao demo day comprovado.** `st_18_lancamento.rpy:134` chama `im_intermissao(8)` antes do auditório em `:145`. O callback guarda o último label e não o restaura no `return`; a exceção exige `label.startswith("st_18")`. Prova: `trace-final-startup.json:105` registra `('bg demo_day_auditorio', 'startup', 'im_intermissao.fim', None, None)`. Resolve `startup`, não `startup_apresentacao`. A escolha pelo fundo do auditório, usado para esse evento, elimina a dependência do label persistido.

Nos favores, `favor_historia_convite`, `favor_historia_presente` e `favor_historia_acesso` também substituem o label da história, sem restauração. O convite pode apagar a identificação na preparação da prova/cineclube; o presente pode retirar a condição especial durante a visita. É risco demonstrável pelo fluxo, sem reprodução nova no motor; distinguir do defeito do demo day observado no trace.

**Festa recebe expediente apesar de haver ambiente próprio.** `bg escritorio_interior_festa` usa `ambience/saude_escritorio.ogg`; `office_gathering.ogg` está instalado e sem seleção. A festa aparece nos traces Saúde/Corporativo. O metadado da revisão descreve reunião pequena de aniversário, conversa distante indistinta e sem aplauso/música. Ligar esse ambiente ao fundo é ganho imediato.

### Escolhas concretas por atividade/fase

Aplicar contexto narrativo de atividade quando ele existir e sobreviver a subrotinas; usar o lugar como base estável. Não trocar por número de cena, resultado aleatório ou a cada fala.

| Atividade/fase | Escolha existente | Limite de aplicação |
| --- | --- | --- |
| Trabalho Saúde: mesa, análise, especificação, implementação | `saude_escritorio` | Substituir o override universal para `saude_escuta`; conservar identidade ByeByeFumo. |
| Entrevista e escuta clínica Saúde | `saude_escuta` | Consulta/escuta real; não todo diálogo no escritório. |
| Ambulatório noturno | `ambulatorio` | Usar a família do consultório quando esse lugar estiver confirmado. |
| Trabalho cotidiano GranaGo | `startup` | Preservar entre coworking e vidro; ambientes diferentes já identificam salas. |
| Apresentação/demo day | `startup_apresentacao` | Fundo `demo_day_auditorio`; não depender do último label após intermissão. |
| Trabalho cotidiano Compasso | `corporativo` | Conservar assinatura regular; sem trocar automaticamente por emoção inferida. |
| Reunião de mudança/CAB Compasso | `cab` | Reunião de decisão compatível; não importar como tema universal para todas as rotas. |
| Consulta de arquivo Compasso | `arquivo` | O próprio arquivo já tem música/ambiente; conservar. |
| Servidores | `servidores` | Drone discreto no lugar correspondente, ou só ventilação quando a conversa exigir. |
| Plantão Compasso | `corporativo_plantao` | Central/escritório noturno confirmado; não usar como suspense em qualquer erro. |
| Estudo interno campus | `estudo`; à noite `campus_noite` musical se o arranjo servir | Ambiente interno `estudo`; o ambiente `campus_noite` é externo, não correspondente à sala. |
| Pausa social em café/refeitório | `cafe` / `refeitorio` | Lugar/atividade real; não usar como celebração de entrega por conveniência. |
| Festa/aniversário no escritório | Ambiente `office_gathering`; música opcional/silêncio | Não há tema explícito de celebração de equipe aprovado. Melhor só conversa de fundo do que forçar uma faixa de trabalho. |
| Reflexão doméstica | `casa_noite`, com pausas musicais | Não mudar arbitrariamente a cada semana. |
| Encerramento/reflexão final | `epilogo_reflexivo` | Não equivale a fanfarra de vitória; preservar resultado misto. |
| Prova/evento e projeção | Sem música; sala/projetor conforme ação | Preservar silêncio intencional e distinguir início/fim da projeção. |
| Pontes/Pátio Animal | `pontes`; `patio_animal` quando atividade Bento/Pingo confirmada | Não inserir animais ou trocar música só porque a sala tem nome semelhante. |

Galeria mantém `galeria` em seis fundos; academia mantém `academia` em cinco. Ambientes por sala já oferecem contraste. Pontes usa `pontes` em oito fundos; sala de fazer, janela, plantão e entrada já possuem ambientes distintos. Essas continuidades não exigem nova música por sala. Cidade/exterior/praça/trânsito convergem em `cidade` em oito fundos; transporte deve continuar usando o meio confirmado, sem inferir ônibus/metrô por imagem compartilhada.

## Prioridade 2 — atmosfera, silêncio e transições

- **Prova:** `favor_historia_prova` em `evento` remove música e conserva sala. É direção correta para atenção; verificar interrupção/retomada, sem preencher para aumentar uso de assets.
- **Cineclube:** sala escura tem música nula; projetor depende de label/etapa/formato. Contudo `evento` inclui aviso antes do filme, projeção, conversa depois dos créditos e presentes (`06_cineclube.rpy`). Etapa inteira não equivale a projeção ativa. Delimitar início/fim; roda de relatos não pede projetor. Filme sem áudio próprio é decisão intencional.
- **Varal:** o texto começa dizendo que a chuva forte já passou. `after_rain_shelter` serve corretamente ao abrigo, sem temporal contínuo; preservar. Não usar `chuva_abrigo` apenas para aproveitar arquivo.
- **Joice/chuva:** `joice_chuva` + ambiente `joice` + detalhe `chuva_janela` formam três camadas; conferir mascaramento na audição. Jardim nublado não ativa temporal automaticamente.
- **Fundo sem binding:** retorno `None` não limpa camadas anteriores no tick. Fundo novo/tela preta pode herdar cômodo anterior. Definir continuidade intencional e verificar saída de chuva/projetor; nenhum vazamento específico comprovado nos três traces.
- **Travessia:** ambiente/detalhe saem, música continua e `rw_travel` toca o meio; chegada limpa esse canal/reavalia destino. O canal tem loop inclusive para WAV de passos/elevador: ouvir se a repetição cabe na duração real antes de gerar novos loops.
- **Fades:** música 1 s; ambiente sai em 0,4 s/entra em 0,7 s; detalhe 0,5/1 s. Direção propõe geralmente 1–2 s entre lugares. Comparar interiores relacionados e portas/transporte, sem alongar todo efeito.

Ducking reduz música/ambiente durante voz, mas detalhe permanece em 0,3. Chuva/projetor podem continuar mascarando interjeições enquanto outras camadas baixam. Os números sozinhos não comprovam mix incorreto; precisa de audição combinada.

## Prioridade 3 — geração após corrigir seleção

| Produção adicional | Requisito concreto | Comparação antes de gerar |
| --- | --- | --- |
| Variante de foco GranaGo | Desenvolvimento/inspeção diferente de conversa social, conservando identidade | `startup` mais enxuta e pausas em revisões. |
| Variante de foco/tensão técnica Compasso | Discussão de mudança diferente da rotina e do plantão | `cab`, `arquivo`, `servidores`, `corporativo_plantao` em seus contextos; não forçar tensão se já atenderem. |
| Celebração contida de equipe | Aniversário/entrega precisam de clima social próprio, sem vitória absoluta | Só `office_gathering` e silêncio musical primeiro; café não é automaticamente celebração. |
| Resolução de entrega por rota, inclusive resultado misto | Direção pede retorno do motivo conforme resultado; sem família explícita por desfecho | `epilogo_reflexivo` e retomada curta dos temas, sem fanfarra automática. |
| Arranjo com menos instrumentos dos temas dominantes | Reduzir fadiga na leitura longa, mantendo identidade | Edição/arranjo dos masters e pausas; gerar só se não atender. |

O metadado `music__startup` registra aproximadamente 61 s de entrega e prompt de arranjo esparso a 102 BPM. A direção pede loops de 60–120 s. Repetição em muitas cenas pode cansar; contador de contexto não mede voltas. Prompts não permitem afirmar que todas as faixas soam iguais. Antes de outro lote, ouvir motivos lado a lado e nas três camadas, medir exposição por tempo e aprovar o contraste desejado.

## Documentação e validação futura

`audio-ligacoes-cenarios.json` mantém 87 registros com `runtime_integrated: false`, caminhos `entrega/...` e intenções divergentes do resolver auditado. Não é espelho confiável da execução. A cobertura de 87 cenários documentada em `audio-integracao-runtime.md` não demonstra variedade nem todas as condições de atividade.

Registrar futuramente escolha efetiva por canal e duração, além do contexto. Conferir Saúde escritório/consulta/festa; Startup antes/depois de intermissão até demo day; Corporativo mesa/CAB/plantão; prova interrompida/retomada; três formatos do cineclube; abrigo pós-chuva e volta ao mapa. Conferir retorno à cena principal após subrotina: não conservar contexto especial antigo. Aceitar continuidade entre salas relacionadas quando apropriada.

Esta auditoria não criou containers, worktrees, temporários ou assets. Não houve escuta integral nem validação nova no Ren’Py; a execução citada é dos traces existentes. Prioridades 1 e 2 dispensam novo lote de síntese; prioridade 3 depende da aprovação auditiva dos contrastes específicos.
