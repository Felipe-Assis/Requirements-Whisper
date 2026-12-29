# Avaliação do kit de Ren’Py

28/12/2026 · Requirements Whisper 1.8.2. Comparei o kit com o checkout, o código do SDK 8.5.3 e a instalação local de áudio. A avaliação é estática. A verificação dos links externos fica com a outra frente.

## 1. Por onde começar

- **Já temos — Git, lint, testes e refatoração em partes.** `game/tests/rotas.rpy:2`, `game/tests/autopiloto.ps1:1` e `tools/build-windows.ps1:36` dão a base. Preserve os contratos descritos em `docs/restricoes-e-decisoes.md:10`.
- **Adaptar — mapa de rotas e variáveis.** Comece pelo despacho em `game/script.rpy:7`, pelo registro em `game/data/routes.rpy:14`, pelas cadeias de cada rota e pelas chamadas de agenda e intermissão. Um grafo externo só vale para uma dúvida concreta.
- **Adaptar — continuidade, UI e áudio.** Use `docs/personagens.md:3`, o código de Preferências e `tools/audio/README.md:30`. Faça a revisão de áudio das falas escolhidas quando o texto delas estiver estável.
- **Adaptar — uma skill por vez.** Instale ou teste uma por vez se houver lacuna e tarefa concreta. Use as ferramentas existentes no restante.

## 2. Refatoração e revisão de código

| Recomendação | Decisão para o projeto |
| --- | --- |
| Renomear labels com `config.label_overrides` | **Adaptar.** Preserve labels, `call … from` e nomes salvos. O override atua na resolução do label (`SDK renpy/script.py:1207,1232`). O `store` e a pilha de chamadas são contratos próprios (`docs/restricoes-e-decisoes.md:14–27`). |
| Editar ou mover falas antes de traduzir/gravar | **Adaptar.** O ID automático depende do label e do código da fala. Preserve com `id` o vínculo existente e revise tradução e áudio quando a fala mudar. Mover o arquivo preservando o mesmo label é outra operação (`SDK renpy/translation/__init__.py:317–383`, `docs/APRENDIZADOS.md:161–163`). |
| Migrar variável renomeada em `after_load` | **Adaptar.** Preserve o nome, sempre que possível. Se uma mudança de formato for necessária, use a via de compatibilidade do projeto e teste um save sintético anterior. Alguns ajustes precisam acontecer antes da primeira instrução retomada (`docs/APRENDIZADOS.md:105–107`). |
| Usar `default` e rodar lint ao mexer em imagens | **Já temos.** Declare estado salvo uma vez, use `define` para constantes e preserve as tags e atributos usados. Remova compilado órfão confirmado, pois o motor ainda pode carregá-lo durante o lint (`docs/APRENDIZADOS.md:3–5`, `docs/restricoes-e-decisoes.md:10–32`). |
| Guardar versão antiga, `.rpyc` e saves de vários pontos | **Adotar** para mudança com risco a saves. Guarde uma versão e saves de teste de pontos afetados. Use uma cópia exclusiva sem o perfil do jogador. `--savedir` sozinho deixa o motor acessar `game/saves` (`docs/APRENDIZADOS.md:15–17,89–91,137–139`). |
| Lint e teste mínimo de rota | **Já temos.** O SDK aceita `test rotas` (`SDK renpy/test/testexecution.py:931–939`). Use os casos reais em `game/tests/rotas.rpy:2`; selecione também as suítes de compatibilidade ou áudio conforme o impacto. Leia o relatório inteiro do lint. |
| Extensão do VS Code e Launch and Sync | **Adaptar.** Extensão é opcional para quem usa VS Code. O salto direto serve para prévia visual; para validar o estado da cena, chegue pelo fluxo real ou monte o estado em teste. |
| `renpy-graphviz` e `renpy-lint-action` | **Adaptar.** Experimente o grafo se houver pergunta que a leitura das cadeias não responda, incluindo condicionais e chamadas indiretas. Só acrescente lint no GitHub se for desejado como gate. O workflow atual é de iOS (`.github/workflows/ios.yml:1–3`). |
| RenForge e `renpy-skills` | **Não usar nesta rodada.** O kit anuncia escrita em `.rpy` e instalação da versão mais recente. O motor e os testes cobrem a tarefa; eventual avaliação deve revisar código e permissões em cópia isolada. |
| Pastas `characters/`, `systems/`, `screens/`, `voice/` e `tools/vozes_ref/` | **Adaptar.** Preserve `game/data/`, `game/logic/`, `game/ui/styles/`, `game/scripts/mechanics/`, `game/story/`, `game/audio/local/` e `tools/audio/`. Referências e masters ficam em `X:/audio-local`. Há fichas e bíblias em `docs/personagens.md` e `docs/rotas/`; conserve o guia de arte em `docs/arte/README.md`. |
| Branch, teste antes, mover, centralizar, extrair e verificar | **Adaptar.** Mantenha a sequência de proteção. Reaproveite a cobertura existente, acrescente teste para lacuna concreta e extraia uma função, tela ou transform só quando houver repetição real. Preserve as decisões já avaliadas em `docs/restricoes-e-decisoes.md:34–57`. |

## 3. Roteiro, personagens e consistência

- **Adaptar — `story-skills`, `game-narrative`, `novel-kit` e Game Studios.** Use seus tipos de revisão como pauta. Instalações e os comandos `story import`, `check` e `knowledge` ficam fora da adoção até verificação. O Ren’Py continua sendo a fonte. O export é estático. Separe caminhos e preserve condição, semana e contexto; separar só por arquivo ou por rota ainda mistura escolhas incompatíveis.
- **Adaptar — Twine, Obsidian/Canvas, Trello/Miro e Ren’Edit.** Twine pode servir a um rascunho descartável. Os guias do projeto já cumprem o papel de bíblia e mapa textual. Quadro externo só se cobrir um fluxo pedido. Para Ren’Edit, confirme a necessidade de beta e como os comentários serão coletados antes de integrar.
- **Já temos — fichas.** `docs/personagens.md:3–28,30–43` reúne falas, limites, ritmo, notas de continuidade e decisões do dono. Acrescente o que a pessoa sabe, intenção e referência vocal quando a cena exigir. Separe fato do roteiro, sugestão de direção e fala inventada como contraste. Cruze o visual com `docs/arte/README.md:14,107–108`.
- **Adotar — escuta ou leitura cega de trecho curto.** Compare pessoas da mesma cena ou papéis equivalentes de rotas diferentes. Se ninguém as distingue, revise intenção, vocabulário e ritmo na ficha antes de gerar mais tomadas.

## 4. Mecânicas e direção de cena

- **Já temos — ATL, transforms e câmera 2.5D.** Reuse `game/ui/styles/vida_transforms.rpy:63` e `game/ui/styles/camera25d.rpy:108` para experimentar luz, vento, chuva ou paralaxe. Respeite a preferência de movimento e ofereça quadro estático. Confira saves com fundo/pose anteriores em mudanças desses recursos (`docs/APRENDIZADOS.md:89–95`).
- **Adaptar — ActionEditor3 e skills de direção.** Considere o editor só se a câmera atual deixar um enquadramento sem solução simples. Aplique as perguntas de intenção, pausa, expressão, movimento e efeito na revisão de uma cena. Aplique clareza, consequência e leitura das variáveis à revisão de escolhas. Preserve reencontros deliberados de caminhos.
- **Não usar — instalação genérica em lote, Encyclopaedia e renpy-storyboard.** A direção já dispõe de cenas e protótipos. A explicação de termo aprovada deve aparecer na própria fala e no notebook (`propostas-rodada-3.md:209–216`).

## 5. Recursos visuais

- **Adaptar — Krita e visualizadores de expressão.** Recursos opcionais de edição/inspeção. Use referências e proporções aprovadas para luz, escala, altura dos olhos, traço, paleta, tags e atributos (`docs/arte/README.md:14,107–108`, `game/data/characters.rpy`).
- **Adaptar — `layeredimage`.** O princípio de combinar peças vale para uma necessidade nova. Preserve as imagens, poses e composição de rostos já em uso. Trocar o sistema de sprites por convenção genérica cria migração visual e risco de load (`docs/APRENDIZADOS.md:133–135`).
- **Não usar nesta rodada — Material Maker, VNCCS, sprite-kit e troca de Qwen Image Edit para GGUF.** O kit apresenta estimativa de VRAM que não foi medida aqui. Se surgir uma lacuna de arte, reuse a imagem âncora para variações, combine o uso da referência e confira a licença dos pesos separadamente.

## 6. UI e acessibilidade

- **Adaptar — guias da NomnomNami, Feniks e `renpy-ui-screens`.** Use referências de projeto de tela quando houver uma dúvida. A implementação segue as telas atuais. Reuse a estrutura entre apps e preserve o verde e os ícones da GranaGo e as identidades do Compasso e do ByeByeFumo (`propostas-rodada-3.md:167–176`, brief da rodada 4).
- **Não usar como base — Easy Ren’Py GUI e Accessibility Add-On.** Primeiro teste o que já existe. Se faltar descrição ou legenda necessária, implemente a lacuna no fluxo atual.
- **Adaptar — atalhos.** São ferramentas de inspeção no SDK e de leitura de tela. Teste em configuração de desenvolvimento apropriada; os atalhos de desenvolvimento dependem dela. A leitura, o foco e os rótulos ainda precisam de verificação na tela afetada.
- **Adotar — checklist nas telas alteradas.** Contraste sobre fundos claros e escuros, opção marcada além da cor, `alt` informativo, foco e acionamento por teclado/controle, texto longo e controles de movimento/transições. O jogo mede 1920×1080 e já tem Texto maior desligado por padrão e volume separado (`game/gui.rpy:12`, `game/screens.rpy:11–16,1069–1087,1133–1140`). Contatos já têm `alt` com disponibilidade e amizade (`contacts_screen.rpy:40–56`). Confira também web em janela pequena, como 1280×720, e toque quando a entrega o alcançar.

## 7. Voz, música e efeitos

- **Já temos — produção local com Qwen3-TTS 1.7B.** Há VoiceDesign, Base e uma `.venv` em `X:/audio-local/repos/Qwen3-TTS`; `X:/audio-local/LEIA-ME.md:46–65` registra amostras e SDPA. `tools/audio/README.md:30–76,124–140` descreve casting, lotes, escuta, masterização e conferência. Reuse esse ambiente e as referências aprovadas; mantenha um modelo por vez na GPU. Não há motivo para reinstalar com Conda/pip ou adicionar ElevenLabs, API de voz ou Kokoro para este piloto. A data comercial citada no kit fica sem confirmação nesta frente.
- **Adaptar — direção, Audacity, FFmpeg e efeitos.** Use a ficha e uma planilha pequena para intenção, subtexto, intensidade, rota, contexto, texto e tomada. Audacity serve à inspeção/edição pontual. Reuse o acervo antes de recorrer a Freesound/Kenney e confira a licença de cada arquivo. Se houver referência humana, obtenha autorização escrita e transcrição fiel.
- **Adaptar — cobertura.** Escolha um trecho importante de cada rota. Comece pequeno, ouça dentro do jogo e só amplie após aprovar entonação, volume, transições, repetição, skip e autoavanço. Deixe narração, mensagens e interpolação aberta em texto no piloto. Avalie onde uma reação existente deve ceder lugar à fala completa. A primeira fala de toda cena e o lote de 5.000 do kit extrapolam o pedido.

### Exportação, IDs e integração

- **Adotar — exportar em cópia de trabalho.** No launcher, **Extract Dialogue** → **Tab-delimited Spreadsheet** → idioma `None` para o original em pt-BR. No CLI, use `& $python $renpy $projeto dialogue None --notags` com o Python do SDK. O comando grava `dialogue.tab` na raiz passada. Deixe `--strings` desligado para o piloto, pois menus e outras strings chegam sem ID de fala. Referência local: `SDK launcher/game/translations.rpy:358–429` e `SDK renpy/translation/dialogue.py:283–384`.
- **Adaptar — leitura do TSV.** As colunas são `Identifier`, `Character`, `Dialogue`, `Filename`, `Line Number`, `Ren'Py Script`. `Character` vem da expressão do script, pode estar vazio na narração e indicar quem precede `extend`; extração inclui o que está nos arquivos, sem saber qual ramo o jogador escolheu. Use lista explícita de IDs/caminhos, valide cabeçalho, duplicatas e idioma, decodifique os escapes da exportação quando necessário e revise as marcas em vez de fazer substituições cegas (`SDK renpy/translation/dialogue.py:240–278,350–383`).
- **Adaptar — voz automática.** `config.has_voice` já está ativo (`game/options.rpy:57–61`). O SDK 8.5.3 aceita string com `{id}` ou uma função; tenta ID principal, alternativo e diferido e só entra nesse caminho quando não há voz explícita na interação (`SDK renpy/common/00voice.rpy:345–381`). `voice_tag` controla a identificação de voz do personagem, enquanto `{id}` vem da tradução. O jogo chama `voice(path, tag=cid)` para reações (`game/logic/audio_local.rpy:200–213,752–780`). Antes de habilitar o automático, defina a prioridade de fala completa sobre a reação e verifique a troca para o inglês parcial, onde um ID pode continuar igual. Uma lista explícita por língua e revisão de texto protege contra o áudio antigo continuar válido só porque o ID foi preservado.
- **Adotar — congelamento por trecho.** Preserve `id` quando houver tradução associada e gere novamente a voz se o texto falado mudar. Para as primeiras amostras, use falas estáveis fora das intervenções; a lista aprovada de cenas pode ser congelada quando o diálogo e as alternativas estiverem fechados.

### Onde o texto ainda muda

| Proposta aprovada | Ponto que afeta a voz |
| --- | --- |
| Plantão e celular GranaGo | Falas novas para a ligação, o defeito, o conserto e as versões. Ajuste nas falas do lançamento, que é um dos alvos originais de dublagem (`propostas-rodada-3.md:7–16,33–42,74–81`). |
| Acertar exige leitura e resposta da Bia | A revisão da semana 3 é alvo de voz e ganha textos de resposta novos. O texto da escrita e suas alternativas precisam ser conferidos com a devolutiva da semana 5; as frases do jogador são dinâmicas (`:100–122`, `:74–81`). |
| Comece fazendo e balcão da clínica | Encurta apresentações da Startup e cria a fala da experiência inicial. Na Saúde, surgem a conversa com Emily e a revisão da ficha perdida na semana 3 (`:20–29,87–96`). |
| Demais cenas e recados novos | Sábado e conversas de domingo, três empresas, desafio do Kauã, recados de retorno, glossário falado e frases de final entram quando escritos. As correções de defeitos incluem textos; confira o diff das falas escolhidas antes de gravar (`:46–66,126–159,209–229`). |

### Revisão do `vozes.py` do kit

| Trecho do kit | Resultado da leitura |
| --- | --- |
| 350–365 e 369–394 | **Assinaturas compatíveis.** `from_pretrained` repassa argumentos ao carregador; `generate_voice_design(text, instruct, language)`, `create_voice_clone_prompt(ref_audio, ref_text)` e `generate_voice_clone(text, language, voice_clone_prompt)` existem. O Base usa referência/transcrição para ICL e não expõe `instruct` como parâmetro de direção. O código local já usa os mesmos métodos (`X:/audio-local/repos/Qwen3-TTS/qwen_tts/inference/qwen3_tts_model.py:83–112,356–398,470–545,592–609,637–678`; `tools/audio/produce.py:95–101,154–182`). |
| 339–348, 360–372 e 415 | **Risco de seleção e reinício.** `e` é exemplo de outro elenco. O gerador escreve `e_1.wav`–`e_3.wav`, mas exige `e.wav` no segundo passo: há renomeação manual no guia, porém falta validação prévia e registro da escolha. Rodar `criar` de novo sobrescreve as três candidatas. A compreensão carrega todas as referências antes de conhecer a seleção, então uma ausente derruba o lote. |
| 374–396 | **Saída sem controle de revisão.** Ler três colunas funciona para o formato previsto, mas gera por ordem do arquivo e pode misturar cenas/alternativas. A expressão regular só retira tags superficiais e o teste de `[` descarta também colchete literal. `destino.exists()` aceita áudio parcial ou de texto antigo se o ID foi preservado. Falta conferir ID, texto, tomada, hash e arquivo íntegro; o fluxo do projeto já valida SHA-256 e registra seed e composição do lote (`tools/audio/README.md:62,128`). |
| 363 e 393 | **Idioma válido, sotaque a aprovar por pessoa.** A API valida `Portuguese` e normaliza o nome do idioma. `pt-BR` é o idioma do roteiro, não o argumento documentado do modelo. Preserve ritmos e sotaques aprovados nas fichas e escute nomes, siglas, números e transições (`Qwen3-TTS/README.md:75–79`, `qwen3_tts_model.py:141–153`, `docs/personagens.md:5–15`). |
| 395 e 436–448 | **Masterização ausente no script.** Grava Ogg direto do modelo; o comando `loudnorm` é um passo separado e `-16 LUFS` é só referência. O pipeline usa `pyloudnorm`, preserva a dinâmica com ganho limitado a cerca de `-2 dBTP` antes do Vorbis e não normaliza por LUFS sons abaixo de 400 ms (`tools/audio/mastering.py:7–26`). Compare tomadas no mix com música, gestos e efeitos; escolha o nível de fala depois de ouvir. Em eventual uso de FFmpeg, compare saída codificada e pico e preserve o WAV original. |

## 8. Trabalho com agentes no Orca

- **Adaptar — isolar tarefas e conferir integração.** Separe a responsabilidade por `.rpy` para evitar dois escritores e valide o conjunto integrado se houver interações entre as mudanças. Quantidade de agentes, modelos, Git e limpeza seguem as instruções globais. Confirme que o material de entrada está disponível ao worker, incluindo mudanças locais que ainda não entraram no Git.
- **Adotar nas orientações — proteção de refatoração, consulta a fichas e à rota, continuidade sem inventar fatos e cuidado com IDs.** Limite a aprovação a mudanças que extrapolem a tarefa. A validação existente é proporcional ao impacto. Instalação de ferramenta, fluxo de voz e cronograma ficam na documentação da tarefa.
- **Adaptar — prompt de atualização do guia.** Serve o método de comparar com código, manter regras pertinentes e registrar dúvidas. A entrega desta rodada são propostas paralelas em `orientacoes/`, para o dono aprovar antes de substituir os arquivos ativos.

## 9. Prompts prontos

- **Adaptar — diagnóstico e revisão de diff.** Cite código e contexto, confira risco a saves e IDs. Confirme se a variável aparentemente órfã tem leitura por `getattr` ou compatibilidade antes de sugerir remoção.
- **Adotar — continuidade e voz por pessoa.** Dê a rota, semana, escolhas e ficha. A primeira fala incompatível tem mais valor que um inventário sem contexto.
- **Adotar — direção de cena e voz.** Use os recursos existentes, diga o que a pausa ou o movimento comunica e anote intenção e intensidade da tomada.
- **Adaptar — revisão de UI.** Compare a mesma situação e as mesmas escolhas antes e depois. Indique rota, pessoas, semana e arquivo da tela, inclusive se ela estiver em `game/scripts/mechanics/` (`docs/APRENDIZADOS.md:181–183`).

## 10. Licenças e cuidados

- **Adotar — consentimento de clonagem e proveniência.** Guarde autor, origem, licença, modelo/revisão, referência aprovada e tomada na documentação de produção existente. Decida o formato de créditos públicos com o dono. O texto do kit sobre Steam exige confirmação no formulário aplicável perto da publicação.
- **Adotar — credenciais fora do Git e leitura de skills/MCPs antes de rodar.** Preserve o fluxo local. Se houver necessidade de uma ferramenta executável nova, revise o código e teste em cópia isolada.

## 11. Plano de quatro semanas

- **Adaptar semana 1.** Use o mapa e as fichas existentes; rode as suítes relevantes quando começar a implementação. Se houver trecho estável, faça nele o primeiro piloto de voz.
- **Adaptar semana 2.** Refatore apenas onde uma proposta exigir. Confira saves de teste anteriores nos pontos tocados.
- **Adaptar semanas 3–4.** Resolva alterações de roteiro por trecho, aprove piloto em cada rota e amplie só depois. Valide UI e áudio no jogo e em web quando aplicável. Preserve os originais ao gerar a distribuição leve e a completa. O playtest com 3–5 pessoas é uma amostra sugerida pelo kit; quatro semanas não são um compromisso para as propostas aprovadas.

Não executei o jogo, exportação, lint, testes, modelos ou FFmpeg. Nomes e assinaturas dos comandos vêm do código e da documentação locais; qualidade de voz, reprodução de saves, níveis do mix e comportamento em desktop/web ainda precisam de verificação durante a implementação.
