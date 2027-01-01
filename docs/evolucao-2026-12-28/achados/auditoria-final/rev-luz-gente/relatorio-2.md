# P01 e P02 • Segunda revisão independente

**Peço uma correção antes da versão final.** Em `313147b9f` de `evo/junta`, as sombras de Nair, Dora e Iara ficam atrás da calçada. A luz das três funciona. Aprovo os outros itens revistos.

## P02 — calçada

`game/story/gente/caminho.rpy:117,134,151` limpa cada cena com `scene black`. `gente_calcada` acrescenta o fundo sem remover a imagem preta. Em `game/ui/styles/sombra_planos.rpy:217–218`, `behind` inclui `black`. A ordem registrada no Ren’Py é `planos_sombra → black → bg → pessoa`, inclusive com a câmera ligada em Nair. A projeção existe e fica coberta.

| Cena | Roteiro reproduzido | Controle sem a imagem preta | Pixels escurecidos no controle |
|---|---|---|---:|
| Nair de manhã | [Com projeção](rodada2/capturas/real-nair-com.png) e [sem](rodada2/capturas/real-nair-sem.png) | [Controle](rodada2/capturas/via-manha-com.png) | 15.159 |
| Dora à tarde | [Com](rodada2/capturas/real-dora-com.png) e [sem](rodada2/capturas/real-dora-sem.png) | [Controle](rodada2/capturas/via-centro_tarde-com.png) | 8.235 |
| Iara na chuva | [Com](rodada2/capturas/real-iara-com.png) e [sem](rodada2/capturas/real-iara-sem.png) | [Controle](rodada2/capturas/via-chuva-com.png) | 9.196 |
| Nair à noite | [Com](rodada2/capturas/real-noite-com.png) e [sem](rodada2/capturas/real-noite-sem.png) | [Controle](rodada2/capturas/via-noite-com.png) | 14.408 |

Nos quatro pares do roteiro, com o movimento desligado e o quadro limpo, os PNGs têm SHA-256 idêntico. A [contagem](rodada2/pisos.tsv) considera queda superior a 4 em pelo menos um canal RGB. O controle usa os mesmos fundos e poses, com `scene` vazio antes de mostrar a rua.

**Encaixe para luz-gente.** Remover a imagem preta nas três entradas, preservando o fade e a saída, ou garantir que a projeção fique entre o fundo e a pessoa. Em `game/tests/evo_luz.rpy`, o teste da calçada só conta as solas. Conferir também a ordem em `master` e repetir os pares com os pés à vista. [Prova reproduzível](rodada2/prova/rv_ordem.rpy) em conjunto com [os auxiliares de captura](rodada2/prova/rv_luz2.rpy).

## Correções conferidas

- **Ladeira.** A [laje](rodada2/capturas/laje2-com.png) projeta no piso, raio (330, 96), sem faixa vertical mesmo com [Samuel](rodada2/capturas/laje-s2-com.png) ou [Yasmin](rodada2/capturas/laje-y2-com.png) apontando. A [escada](rodada2/capturas/escada2-com.png) projeta para baixo e à direita (150, 330), como a bicicleta. Na tabela de pixels, `laje2` e `escada2` reproduzem a entrada com `bg`. Os dois primeiros pares tinham uma imagem preta de preparo que ocultava a sombra. Repeti esse controle para confirmar a causa.
- **Joões.** O retorno de `camisas` usa `favor_aterro`, o abrigo do Aterro (`game/data/favores_mundo.rpy:176,220`). Conferi as duas tags com `rw.luz`, as três imagens com solas e a projeção durante a [corrida](rodada2/capturas/joao-fim.png), com a camisa [verde](rodada2/capturas/joao-0.png), [vinho](rodada2/capturas/joao-1.png) e com o atrasado sozinho. A mancha oval do [primeiro parecer](capturas/joao-dia.png) saiu. O [Bandejão à tarde](rodada2/capturas/joao-2.png) e [à noite](rodada2/capturas/joao-3.png) foi uma montagem de controle.
- **Celina e Kauã.** Na [plateia](rodada2/capturas/cine-com.png) só Celina projeta no corredor. Testei acolher e conferir, com Ademar de pé e sentado. Nos [servidores](rodada2/capturas/rack-com.png) só Kauã projeta, junto dos tênis. O rack fica à frente.
- **Mesas.** No [arquivo](rodada2/capturas/arquivo-com.png) a projeção aparece quando Valéria entra na escala 0,56 (`co_04_preparacao.rpy:131`). A sola de quem está na escala 0,62 já sai do quadro. No Compasso, usei Kauã na posição de `co_09_historias.rpy:38` de [manhã](rodada2/capturas/compasso-manha-com.png), à tarde e ao pôr do sol, e Valéria na posição de `co_11_inspecao.rpy:198` à [noite](rodada2/capturas/compasso-noite-com.png). O contato é mais discreto à noite, quando o móvel cobre quase tudo. A sombra fica atrás da mobília.

## Rostos em luz baixa

Comparei a [referência sem luz ambiente](rodada2/capturas/pele-ref.png) com as [78 configurações distintas](rodada2/tons.tsv) dos 302 fundos com luz. São 312 comparações nas capturas de 1920 × 1080. Usei a pose neutra a 70%, sem movimento nem escurecimento de fala, quatro pessoas juntas só para medição. Calculei L* a partir do sRGB linearizado, mediana da pele numa região definida pelos olhos da arte, com os mesmos pixels para cada par. A [rotina de medição](rodada2/medir.py) registra também a distância da mediana ao percentil 4 da região do rosto, uma aproximação do contraste dos traços.

| Pessoa | L* inicial | Δ no [apagão](rodada2/capturas/pele-joice_sofa_apagao.png) | Δ no [cinema escuro](rodada2/capturas/pele-favor_cine_sala_escura.png) | Δ à [luz de vela](rodada2/capturas/pele-joice_casa_vela.png) |
|---|---:|---:|---:|---:|
| Nina | 32,08 | −1,61 | −0,79 | −1,54 |
| Guto | 50,53 | −2,91 | −1,82 | −3,12 |
| Samuel | 51,40 | −2,74 | −1,62 | −2,92 |
| Joana | 55,12 | −2,98 | −1,80 | −3,23 |

A olho, as expressões, os olhos e a boca continuam legíveis. O menor contraste dos traços foi o de Nina no apagão, de 27,99 para 26,62. O limite de queda de 1,7 mencionado na entrega não descreve o conjunto das quatro pessoas. A maior queda foi de Joana à vela. Não vejo motivo para mudar a cor.

## Animações

Nos quatro roteiros há 19 chamadas alteradas. Comparadas com o primeiro pai da junção, todas preservam os argumentos e trocam apenas a chamada para `config.show`. Na [cadeia de transforms](rodada2/capturas/checks.jsonl), conferi 28 aparições em 20 momentos reproduzidos em teste. Cada uma teve um `fala_foco` com `rw.luz`, uma posição ou entrada e uma `vida_respira` quando o movimento estava ligado. Com o movimento desligado, a entrada da praça foi direta e sem respiração.

- `tres_empresas` manteve as escalas de 0,70 na [chegada](rodada2/capturas/emp-a.png) e na troca de pose, e 0,66 na [mesa da Bia](rodada2/capturas/emp-c.png).
- `09_foto_joice` mudou de 0,82 no [banco](rodada2/capturas/foto-banco.png) para 0,74 [em pé](rodada2/capturas/foto-pe.png).
- `22_um_convite` manteve uma entrada na praça, na orla e no ponto. No ponto a escala passou de 0,42 por 0,62 até 0,80 e continuou em 0,80 [após a troca de pose](rodada2/capturas/convite-ponto-d.png).
- `st_tunel` manteve as escalas 0,45 e 0,56 desde o [ônibus claro](rodada2/capturas/tunel-a.png), durante o [escurecimento](rodada2/capturas/tunel-b.png) e na [saída](rodada2/capturas/tunel-d.png), com um só transform de posição e tom por pessoa.

## Verificação

Despacho `ctx_0b6f0fd078ba`, GPT-6.3-Astra High solicitado e confirmado. [Primeiro parecer](relatorio.md) em `e1de2329`. Correção `c6195b56e`, integrada em `313147b9f`. Sem alterações no produto, textos, traduções ou commits. Reproduções focais de roteiro, sem jogar as histórias completas. As três sondas em [prova](rodada2/prova/) terminaram e geraram capturas para análise independente. As medições usam [amostras de pixels](rodada2/amostras.npz). Para reproduzir a tabela de tons, executar `medir.py` a partir da raiz do projeto.
- `evo_luz_lugares` passou nos dois casos, com dez verificações. Em `e1de2329`, a frente registra duas falhas com o mesmo teste novo.
- [Python](rodada2/python.txt) teve 81 dos 87 módulos sem falha, incluindo `test_sombra_solas`, `test_fala_dinamica` e `test_localizacao`. Em `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_revisao_rayane_italo` e `test_varal_serie`, as 44 exceções são arquivos ausentes de docs/arte ou docs/catalogo. A coordenação roda `test_full_catalog` fora desta revisão. Os temporários de dois módulos foram redirecionados em memória.
- Também passaram `evo_luz` (3/3) e `evo_sombra_fluxo` (2/2), com troca de pose, retorno, carga e movimento desligado. Rodadas no Ren’Py 8.5.3, GL2, fora da árvore de trabalho.
- [Recibo das seis execuções](rodada2/renpy.txt). As três sondas de captura não têm asserções de imagem. O veredicto usa os pares e os registros, inclusive onde a suíte passou.

## Limpeza pela coordenação

Em 01/01/2027 a política de execução bloqueou a exclusão dos temporários. Não tentei por outro meio. Restam `X:/dev-tmp/requirements-whisper/evolucao/rev-luz-gente/rodada2/projeto` (2.269,62 MiB), `X:/dev-tmp/requirements-whisper/evolucao/rev-luz-gente/rodada2/saves` (18,08 MiB, testes), `X:/dev-tmp/requirements-whisper/evolucao/rev-luz-gente/rodada2/temp` e `X:/dev-tmp/requirements-whisper/evolucao/rev-luz-gente/rodada2/cobertura`. A coordenação pode remover essas quatro pastas. Preservar o parecer, os resultados, os scripts e as capturas da revisão até a correção da calçada ser conferida. As três sondas foram preservadas fora da cópia com hashes iguais. O worktree do despacho está limpo. Não criei branch, outro worktree nem recursos Docker. Espaço livre na conferência de 01/01/2027 de 67,90 GiB em C e 69,96 GiB em X.
