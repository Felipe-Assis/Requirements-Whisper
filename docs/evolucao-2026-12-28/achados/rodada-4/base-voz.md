# Voz das cenas nas três rotas

Proponho começar com as entrevistas e a primeira passagem do relato à especificação em cada rota. Isso dá uma experiência dublada a quem escolher Saúde, Startup ou Corporativo. As outras seis cenas ampliam o piloto para revisão, tensão e desfecho. Modelo do despacho GPT-6.2-Sol, esforço Medium.

## Cenas e contagem

A ordem em cada rota indica prioridade. **Falas** são ocorrências candidatas de personagens com identidade no banco. **Com variável** conta linhas com qualquer interpolação. **Com nome** é o subconjunto com `[player_name]`. **Min** divide os caracteres por 900, a 15 caracteres por segundo.

Os caminhos da tabela partem de `game/story/`. O primeiro número de linha localiza o label ou o conjunto de labels. As demais linhas situam o motivo da seleção.

| Rota e ordem | Label e arquivo:linha | Por que dublar | Quem fala | Falas | Caracteres | Min | Com variável | Com nome |
|---|---|---|---|---:|---:|---:|---:|---:|
| Saúde 1 | `scene_6_entrevista_stakeholders` · `act2_levantamento/scene_6_entrevista_stakeholders.rpy:1,55–62,79–86` | Os relatos de perda de registro dão peso ao plantão. O desacordo entre as doutoras pede duas vozes distintas. | Emily, Dra. Michelle, Dra. Nathalia | 39 | 4.880 | 5,42 | 6 | 5 |
| Saúde 2 | `scene_10_criacao_casos_uso` · `act3_especificacao/scene_10_criacao_casos_uso.rpy:1,21–28,82–94` | A equipe passa do relato ao fluxo testável. O exemplo do CPF mostra por que uma exceção merece atenção. | Emily, Lucas, Heitor, César, Daiana | 20 | 3.268 | 3,63 | 4 | 1 |
| Saúde 3 | `scene_12_especificacao_requisitos` · `act3_especificacao/scene_12_especificacao_requisitos.rpy:1,127–153,244–259` | A inspeção vira conversa sobre decisões concretas, e Emily devolve à pessoa estagiária a tarefa de escrever o critério. | Emily, Daiana, Lucas, Dra. Nathalia | 38 | 3.713 | 4,13 | 3 | 2 |
| Saúde 4 | `scene_21_avaliacao_final` e `scene_21_foto` · `act5_implementacao/scene_21_avaliacao_final.rpy:1,94–136,144–171,199` | A reação da equipe clínica distingue confiança, pendência e recusa. A despedida muda com o que aconteceu na partida. | Robert, Emily, Dra. Michelle, Dra. Nathalia, Joseph, César | 37 | 3.597 | 4,00 | 5 | 1 |
| Startup 1 | `st_05_entrevista` · `rota_startup/st_05_entrevista.rpy:4,77–92,141–200` | Bia conta o susto com o almoço duplicado. Tainá aproxima a confiança da usuária e a preocupação de Vinícius com retenção. | Bia, Tainá, Vinícius | 49 | 3.970 | 4,41 | 6 | 2 |
| Startup 2 | `st_09_historias` · `rota_startup/st_09_historias.rpy:5,49–97,149–167` | Tainá e Davi transformam a exclusão do gasto em um teste com números. A voz ajuda a marcar situação, ação e resultado. | Tainá, Davi, Bia | 46 | 4.376 | 4,86 | 4 | 3 |
| Startup 3 | `st_11_inspecao` · `rota_startup/st_11_inspecao.rpy:6,24–36,148–176` | Lorena torna a revisão uma conversa e Tainá passa da correção em grupo ao exercício individual. | Lorena, Tainá, Otávio | 39 | 3.890 | 4,32 | 1 | 0 |
| Startup 4 | `st_18_lancamento` e `st_18_foto` · `rota_startup/st_18_lancamento.rpy:5,112–171,314–370,470` | A cautela da liberação, a reação ao pico e a avaliação pública pedem ritmos e intensidades diferentes. | Tainá, Otávio, Davi, Vinícius, Bia, Lorena | 70 | 7.076 | 7,86 | 3 | 2 |
| Corporativo 1 | `co_05_entrevista` · `rota_corporativo/co_05_entrevista.rpy:6,78–82,123–177` | Edson perdeu um dia de campo. Rosângela cede quando percebe que a falta de descrição já enche a fila. A mudança aparece no tom da conversa. | Valéria, Rosângela, Edson | 55 | 4.641 | 5,16 | 6 | 2 |
| Corporativo 2 | `co_09_historias` · `rota_corporativo/co_09_historias.rpy:6,82–134,159–171` | Valéria e Kauã discutem o que a pessoa precisa ver num chamado resolvido. O protótipo permite ouvir a passagem da regra para a consulta. | Valéria, Kauã | 47 | 4.681 | 5,20 | 15 | 3 |
| Corporativo 3 | `co_16b_incidente`, `co_16b_contencao`, `co_16b_chamado`, `co_16b_aviso` e `co_16b_regra` · `rota_corporativo/co_16b_incidente.rpy:30,132,152,188,254` | A pressa de Kauã, a calma de Jorge e a responsabilidade assumida por Rosângela variam ao longo do incidente e da conversa com a central. | Kauã, Jorge, Edson, Rosângela, Ingrid, Valéria | 54 | 4.695 | 5,22 | 0 | 0 |
| Corporativo 4 | `co_18_implantacao_avaliacao` e `co_18_foto` · `rota_corporativo/co_18_implantacao_avaliacao.rpy:9,93–143,299–358,373` | A janela apertada de madrugada e a avaliação em equipe deixam a tensão baixar aos poucos. | Valéria, Jorge, Kauã, Ingrid, Rosângela, Edson | 58 | 5.008 | 5,56 | 8 | 5 |

Rodei a contagem em Python com `AUDIO_SAY` e `cue_text` de `tools/renpy_text.py`. Por arquivo, o trecho abaixo reproduz as colunas de contagem rodando da raiz do projeto, com o caminho em `sys.argv[1]`.

```python
import json, sys
from pathlib import Path
sys.path.insert(0, "tools")
from renpy_text import AUDIO_SAY, cue_text

cast = json.loads(Path("docs/design/audio-casting-escolhas.json")
                  .read_text(encoding="utf-8"))["selections"]
lines = Path(sys.argv[1]).read_text(encoding="utf-8-sig").splitlines()
says = (AUDIO_SAY.fullmatch(line) for line in lines)
texts = [cue_text(m[3]) for m in says if m and m[1] in cast]
chars = sum(map(len, texts))
print(len(texts), chars, round(chars / 900, 2),
      sum("[" in text for text in texts),
      sum("[player_name]" in text for text in texts))
```

A conta soma os ramos alternativos, inclui as falas com indicação cênica e as mensagens escritas atribuídas a um personagem, preserva espaços internos, retira tags de formatação e conta as interpolações como escritas. Abrange os labels no próprio arquivo, incluindo subcenas da foto e do incidente. Narração, falas do jogador, menus, telas e subrotinas de outros arquivos ficam fora. Falas repetidas em ramos contam por ocorrência. É uma estimativa do material candidato. Pausas, mensagens mantidas só em texto, reaproveitamento de takes e regravações mudam a duração real. A Startup repete as 204 falas e os 19.312 caracteres da rodada 3. A fórmula pedida aqui resulta em 21,46 min.

## Tamanho do lote

| Recorte | Cenas | Falas | Caracteres | Min | Com variável | Com nome | Vozes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Quatro selecionadas da Saúde | 4 | 134 | 15.458 | 17,18 | 18 | 9 | 9 |
| Quatro selecionadas da Startup | 4 | 204 | 19.312 | 21,46 | 14 | 7 | 6 |
| Quatro selecionadas do Corporativo | 4 | 214 | 19.025 | 21,14 | 29 | 10 | 6 |
| Duas por rota, ordens 1 e 2 | 6 | 256 | 25.816 | 28,68 | 41 | 16 | 15 |
| Quatro por rota | 12 | 552 | 53.795 | 59,77 | 61 | 26 | 21 |

As quatro da Startup cobrem do relato ao lançamento com seis vozes e servem de referência de custo para uma rota. Duas por rota somam 52 falas e 7,23 min a mais que essa opção, com nove vozes adicionais, e atendem ao pedido de cobrir as três escolhas. Quatro por rota acrescentam 296 falas e 31,09 min ao piloto de seis cenas. O lote maior permite avaliar também o retorno de cada voz sob pressão e no desfecho.

## O que existe hoje

- O jogo roda `rw_audio_character` no evento `begin` de falas interativas. Recusa pulo e rollback, deduplica por arquivo/linha, personagem e texto, e preserva os efeitos de cena. Reconhece interjeições pela abertura, aplica deixas dirigidas e só depois tenta inferir uma reação. As inferidas têm exclusões por momento, atividade e tela. O código limita a frequência por pessoa e a frequência global das inferidas. [`game/logic/audio_local.rpy:56–57,184–252,300–338,765–780`](../../../../game/logic/audio_local.rpy#L300)
- A reação usa `store.voice(path, tag=cid)`, no canal nativo `voice`. O ID vem do personagem ou da tabela de falantes literais. O jogo já baixa música e ambientes durante a emissão de voz. [`game/logic/audio_local.rpy:200–215,674–690,744–780`](../../../../game/logic/audio_local.rpy#L208)
- No SDK 8.5.3, `config.auto_voice` aceita uma string com `{id}` ou uma função que recebe o identificador de tradução. Na interação, o SDK testa o ID atual, alternativo e adiado, aceita o primeiro caminho carregável e evita reiniciar a voz no mesmo ID sustentado. Uma chamada explícita a `voice()` já fornece o arquivo e impede essa busca. Isso significa que uma interjeição existente pode tomar o lugar da fala completa na mesma linha, mesmo usando o mesmo canal. `voice_tag` identifica a pessoa para mudo e volume por personagem. O tag explícito prevalece sobre o do `Character`, e o tag não escolhe o arquivo. Referências no SDK `renpy/common/00voice.rpy:64,87–115,334–386,489–522,542–547` e `renpy/character.py:1518–1519`.
- A tela de Preferências tem volume de música, efeitos e voz, botões **Testar**, **Silenciar tudo** e tempo de avanço automático. A amostra de voz atual é o `certo.wav` de Emily. O rodapé tem **Voltar**, **Pular** e **Auto**. Pular considera **Texto não lido** e **Após escolhas**. Faltam controles independentes para as falas completas e para as reações curtas. [`game/screens.rpy:500–503,1038–1042,1110–1147`](../../../../game/screens.rpy#L1110) [`game/options.rpy:55–61`](../../../../game/options.rpy#L55)

## Regras propostas para produção e jogo

1. **Uma identidade por personagem.** Fixar ID do banco, WAV e hash da referência, transcrição conferida, modelo/versão, pronúncias e direção de timbre, projeção e ritmo de base. A direção do casting pede português brasileiro natural e sotaque carioca discreto nas novas gerações. Manter as particularidades do elenco, como o «Égua» de Bia. Usar intensidade, pausas e entonação para a cena. Sussurro e telefone conservam a identidade. Gravar o take limpo e aplicar tratamento de telefone na edição. Equalizar nível percebido entre cenas e ouvir as trocas com a música e o ambiente ligados. O Qwen Base do fluxo atual não recebe `instruct` emocional. Usar os campos de direção como guia de interpretação e escuta. [Fichas do elenco](../../../design/audio-personagens.md) [Direção final](../../../design/audio-casting-direcao-final.md) [Processo local](../../../../tools/audio/README.md)
2. **Um vínculo por fala e idioma.** Usar IDs estáveis de tradução, conferidos no SDK, e um catálogo de clips por idioma. Manter labels e saves compatíveis. Registrar o texto-fonte de cada clip e bloquear o uso de áudio desatualizado. Resolver nomes fixos `NOME_*` na versão portuguesa aprovada. Para `[player_name]`, números e resumos gerados, como `[_sa_evid]`, manter a linha em texto no primeiro lote. Só gravar variantes finitas quando a chave representar exatamente o valor em tela. Os números fixos de roteiro podem ser lidos normalmente. Mensagens escritas continuam em texto. Rubricas como «(baixinho)» orientam a atuação e «(risos)» pode entrar no próprio take.
3. **Uma emissão por linha.** Centralizar a escolha no evento de fala, depois dos efeitos de cena e antes da seleção de reações. Se uma fala completa estiver habilitada, corresponder ao texto e tiver clip disponível, enviar só esse clip a `voice()` no canal nativo. Se não houver clip elegível, manter a reação existente quando habilitada. Essa é a implementação proposta para o piloto. Se depois for usado `config.auto_voice`, compartilhar a resolução de IDs, idioma e disponibilidade com o bloqueio da reação, pois a reação explícita tem precedência no SDK. Reservar o canal de voz para uma emissão por vez e evitar `voice sustain` entre falas distintas. Manter as transições, notificações e efeitos já independentes.
4. **Voltar, carregar e avançar.** Em avanço manual, cortar a emissão anterior ao sair da fala. Ao voltar ou carregar, descartar qualquer emissão que sobrou e manter a linha restaurada silenciosa até novo avanço ou acionamento de **Repetir fala**. Vincular a repetição ao clip elegível da linha visível. O `VoiceReplay` do SDK usa o último arquivo guardado. Sua disponibilidade sozinha não garante que a linha e as preferências ainda permitam tocá-lo (`renpy/common/00voice.rpy:133–151,315–326,489–506`). Se reiniciar uma interação dentro da mesma linha, conservar a emissão atual sem disparar outra. Limpar o estado transitório no carregamento, junto do tratamento de `rw_audio_after_load` (`game/logic/audio_local.rpy:692–698,771`).
5. **Pular e Auto.** Pular corta a voz em curso e não inicia clips enquanto o pulo estiver ativo. Ao terminar, a fala elegível seguinte pode tocar. Em Auto, manter a espera nativa pelo término do clip audível. `wait_voice` vem ligado no SDK, e a espera usa o canal `voice` mais `afm_voice_delay` de 0,5 s. Quando o lote estiver desabilitado, a fala não tiver clip ou o volume/mudo tornar o áudio inaudível, a espera deve seguir o texto quando não houver reação audível. Conferir a combinação de Auto e mudo, pois o callback nativo consulta reprodução no canal. Referências no SDK `renpy/preferences.py:121` e `renpy/common/00voice.rpy:497–540`.
6. **Preferências persistentes.** Na área de som, acrescentar **Voz das cenas** (desligada por padrão no piloto) e **Reações curtas** (ligadas por padrão para preservar o comportamento atual). Escrever o estado no controle e respeitar a configuração em desktop e web. Usar o mesmo **Volume da voz** e o **Silenciar tudo** existentes para ambas. **Testar** pode oferecer uma amostra de fala e uma de reação, cada uma respeitando o controle correspondente. Se desligar uma categoria durante a emissão, interromper o clip daquela categoria imediatamente. Guardar as preferências por perfil, inclusive para saves antigos.

## Amostra e conferência

[`falas-amostra.json`](falas-amostra.json) tem 12 falas do jogo, quatro por rota. Em cada grupo, as três primeiras fazem parte de uma mesma troca entre duas pessoas. A quarta é uma fala emocional separada. Os oito WAVs usados foram abertos para verificar o cabeçalho e conferidos por SHA-256 contra as escolhas do projeto e os metadados de produção. `ref_text` reproduz o texto solicitado no job de casting escolhido. A correspondência com a gravação precisa de conferência por escuta antes de usar como transcrição no modelo.

Na integração, conferir as quatro combinações dos controles e volume zero, a entrada e a saída de uma cena com voz, uma fala variável, arquivo ausente, texto em inglês, Pular normal e rápido, Auto, voltar, carregar um save antigo e repetir a linha. Incluir computador e web, com o primeiro carregamento de clip e a perda de foco. Conferir também uma linha que já disparava interjeição, uma escolha após fala completa e a volta do volume da música. A análise foi estática. Duração de takes, inteligibilidade, contraste entre locutores, transições e carregamento em execução ainda precisam ser testados.
