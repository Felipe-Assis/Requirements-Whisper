# Celina e letreiros — entrega de arte

12/11/2026 · task_8a85e8273cf2 · recuperação ctx_39b8f9182fe3.

Produção concluída, integração e QA no motor a cargo do integrador. Sem alterações de runtime, áudio, HTML, SDK ou commits. Não foram usados Python, filtros raster, normalização de alfa ou redimensionamento. Os PNGs são cópias dos arquivos nativos de `image_gen`.

## Recuperação e fontes

O coordenador confirmou encerramento da tentativa anterior e exclusividade desta recuperação em msg_532bec0400fe. Foram preservados byte a byte os três sprites de preparo e sessão/acolher. Os dois gestos restantes e o retrato foram gerados com referências abertas desses sprites, mantendo a identidade já definida. As cinco chamadas novas de image_gen concluíram sem HTTP400.

Lidos `favores-nucleo.md`, `regioes-favores.md`, `audio-casting-direcao-final.md` e as falas de `game/story/favores/06_cineclube.rpy`. Celina organiza o cineclube, confere duração/cópias/autorização e assume a correção do programa. O texto não fixa idade numérica nem aparência. A direção de voz A pede articulação brilhante e curta, sem inventar biografia. A restrição histórica sem_sprite foi substituída pelo contrato autorizado `contrato-celina-runtime.md`.

Revisão visual das referências Emily (`developer_requirements/neutral`), César (`developer_test/confident`), Tainá (`st_mentora/neutral`) e Joice (`joice/campus_neutral`): Celina mantém bob castanho-avermelhado e óculos retangulares verdes, distintos dos cabelos/figurinos dessas referências. A recuperação não redesenhou a âncora.

## Arquivos e consumidores

Todos em `game/images/favores/personagens/`:

| Arquivo | Consumidor acordado no contrato | Canvas | Base dos pés, alfa ≥128 |
| --- | --- | --- | --- |
| celina_preparo_acolher.png | Convite de preparação | 1024×1536 | y1514 |
| celina_preparo_conferir.png | Descoberta da duração; arquivos autorizados na continuidade | 1024×1536 | y1514 |
| celina_preparo_explicar.png | Correção do cartaz; explicação na cabine | 1024×1536 | y1514 |
| celina_sessao_acolher.png | Abertura/acolhimento do evento | 1024×1536 | y1511 |
| celina_sessao_conferir.png | Autorização e apresentação da cópia | 1024×1536 | y1511 |
| celina_sessao_explicar.png | Retorno e visita acompanhada | 1024×1536 | y1511 |
| celina_portrait.png | Retrato derivado disponível para integração | 1254×1254 | Não se aplica |

Roupa utilitária teal/creme/carvão para preparação e cabine; blusa ameixa/calça clara para sessão e retorno. São horários/etapas existentes, sem nova quest. Três gestos distintos em cada roupa: palma aberta, programa nas duas mãos e indicador erguido em explicação contida. O retrato é uma derivação por image_gen, não recorte pixel a pixel; a ferramenta entregou 1254×1254 apesar do pedido de 1024×1024. Identidade visual conferida, cabelo inteiro e ombros no limite inferior próprios de retrato.

Canvas e proporções uniformes; diferença de três pixels na sola entre roupas deve ser absorvida pelo transform do integrador. Não usar o y1480 proposto antes da medição. Medidas e SHA-256 completos em `celina-transito-medidas.json`; arquivos nativos das sete artes de Celina localizados por igualdade de hash em `celina-proveniencia.json`.

## Inspeção e limites

As sete imagens de Celina foram vistas. Rosto, óculos, cabelo, roupa, mãos e sapatos mantêm continuidade. Alfa lido em todos os pixels com System.Drawing, sem editar imagens: os sprites têm entre 1,16 e 1,19 milhão de pixels totalmente transparentes; não são fundo preto/chessboard pintado. O gerador usa alfa 252–253 nas amostras interiores de rosto/camisa e suavização nas bordas; isso foi preservado. O preview mostra cores residuais no exterior, mas os pontos externos conferidos têm alfa zero. Conferir a composição final sobre o cenário no motor.

Contrato reenviado ao integrador ctx_025ed6959295 em msg_922e681f3813. Falta a ele confirmar composição com piso/oclusão real no balcão, porta/cartaz livres, ausência durante projeção, limpeza na saída/cancelamento e save/load/rollback. Nenhum desses testes foi alegado como realizado por esta produção.

## Letreiros autorizados

`game/images/bg/transito_tarde.png` e `transito_noite.png` foram editados com image_gen, usando cada original aberto como referência. Ambos permanecem 1536×1024. URBANO está legível nos dois. Revisão visual confirmou tarde ensolarada e noite chuvosa com reflexos, preservando composição, ônibus, motorista, tráfego, palmeiras e montanha. Não se alega igualdade pixel a pixel fora do letreiro, pois são edições generativas.

Originais preservados em `celina-transito-originais/`, com hashes no arquivo de medidas. Saídas nativas em `C:/Users/Felipe/.codex/generated_images/01a1d0f8-200a-78e0-be6a-477101fb4fb8/`: tarde `exec-64ed5eb5-6c4a-4aed-8591-bbe9b5d3b1bf.png`; noite `exec-22a1dbc0-abf7-4554-b8ad-4907f27c15cb.png`.

## Prompts desta recuperação

Prompts normalizados; modo built-in image_gen, transparência true nas três artes Celina, false nos fundos:

- Sessão/conferir: editar sessão/acolher, identidade e roupa exatas, mudar apenas braços/expressão para segurar programa aberto com duas mãos e olhar atento; preparo/conferir como referência apenas de gesto; manter escala/canvas e pés, exterior transparente, sem cenário/texto/sombra.
- Sessão/explicar: editar sessão/acolher, preservar identidade/roupa/canvas, mão junto ao peito com indicador erguido e boca falando; preparo/explicar como referência apenas de gesto; outro braço relaxado, exterior transparente.
- Retrato: derivar cabeça/ombros de preparo/acolher, mesmos rosto/bob/óculos/brincos/teal/creme e sorriso fechado, cabeça inteira, margem acima do cabelo, ombros na base, sem moldura/texto/fundo.
- Trânsito/tarde: editar somente letreiro frontal para URBANO em seis letras LED âmbar legíveis, perspectiva natural; preservar tarde quente, motorista, carros, palmeiras, montanha, pedestres e composição.
- Trânsito/noite: substituir somente letreiro ilegível por URBANO LED âmbar; preservar chuva noturna, reflexos, céu azul escuro, iluminação interior/faróis, motorista, tráfego e composição.

Nenhum Docker, worktree ou temporário de teste foi criado. TodoWrite não estava disponível entre as ferramentas desta sessão; verificação registrada neste manifesto próprio.
