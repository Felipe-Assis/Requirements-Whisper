# Integração de áudio dos cenários — 12/11/2026

Correções técnicas concluídas nesta janela; aceite artístico por audição permanece separado. SDK liberado após lint das 17:11:38. Não foi feito commit nesta sessão compartilhada.

Rastreio (TodoWrite indisponível): investigação/baseline concluídos; bindings e testes CPU concluídos; SDK, copas, lint e evidências concluídos. Nenhuma etapa desta correção permanece em execução.

## Alterações delimitadas

- `audio_local.json`: 87 → 150 bindings, reutilizando o acervo. Cafés, copas internas, refeitórios ocupados/vazios, Compasso, Saúde, reuniões, laboratório, biblioteca, praia e cinema recebem contextos explícitos. Copa interna não recebe automaticamente multidão comercial; refeitório vazio deixa de receber almoço cheio.
- `audio_local.rpy`: identidade de fundo dinâmico somente quando o tag `bg` está realmente presente e sem atributos nomeados; Compasso participa dos predicados existentes de foco, tensão, recuperação, homenagem silenciosa e celebração; chuva dos cafés conserva detalhe de janela.
- Projeção usa estado de escopo salvo/reversível, independente da etapa de favor. Entrada, cancelamento e retorno desligam o projetor e restauram o ambiente. Os três labels existentes de cinema foram ajustados sem substituir trabalho do integrador.
- 21 referências de linha em metadados de cues atualizadas (11 voz, 8 SFX, 2 transição); textos e nomes dos cues preservados. Nenhum arquivo de música, voz ou efeito foi editado: **1.028 arquivos comparados, zero alterações/adições** durante esta janela.
- Testes novos em `tools/test_audio_cenarios.py` e `game/tests/audio_cenarios.rpy`. Deltas contra a baseline da janela, inclusive para o arquivo de cinema anteriormente não rastreado, estão em [manifesto-audio-contextos.json](manifesto-audio-contextos.json) e na pasta de evidências. Não atribuir o arquivo inteiro do integrador a esta correção.

## Verificação

| Evidência atual | Casos | Asserções | Resultado |
|---|---:|---:|---|
| [audio_cenarios](evidencias-audio-contextos/contextos-verificado.txt) | 19 | 55 | passou |
| [audio_direction](evidencias-audio-contextos/direction.txt) | 10 | 26 | passou |
| [audio_local](evidencias-audio-contextos/local.txt) | 10 | 25 | passou |
| [CPU](evidencias-audio-contextos/cpu.txt) | 55 | — | passou |

Cobertura: resolução de aliases/dinâmicos, silêncio e recuperação Compasso, música/ambiente, mute, skip, transporte, save/load, rollback e cancelamento/fim da sessão Maré. O teste de mixer registrou PCM inicializado e posição avançando, sem `SDL_AUDIODRIVER` ou `RENPY_SOUND` forçado; [registro](evidencias-audio-contextos/mixer.json). Não houve audição subjetiva nem identificação do dispositivo físico: não significa aceite artístico de trilhas, voz ou mix. As outras duas entradas de cinema receberam o mesmo estado de escopo, mas esta rodada não percorreu cada quadro delas.

[Lint final](evidencias-audio-contextos/lint-final.txt): sem erros/avisos; 6.115 blocos, 366 menus, 493 imagens, 129 screens. A tentativa intermediária falhou por comparação de screenshot com dimensão antiga; a repetição usa `--overwrite-screenshots` e passou. Os testes usam `--savedir X:/dev-tmp/requirements-whisper/audio-contextos/saves`, sem alterar volume do sistema ou saves pessoais.

## Copas: inspeção nos consumidores atuais

Hashes das duas bases e originais conferidos contra `vida-copas-internas.json`. As quatro capturas finais foram abertas e inspecionadas, com inventário correspondente à etapa (notebook/celular coletados); os objetos escuros da primeira fixture eram esses itens ainda não coletados, não defeito da arte.

- Casarão, `st_10_almoco`, 12h30: [normal](evidencias-audio-contextos/copa_startup_False.png), [ampliada](evidencias-audio-contextos/copa_startup_True.png). Louça/utensílios na bancada; Tainá encobre parte esquerda; passagem livre e rosto legível. HUD ampliado cobre boa parte inferior da mesa. **Lacuna concreta:** roteiro descreve bufê/marmitas/bolo, mas a mesa está vazia neste consumidor; o produtor reservou essa área para props. Requer decisão da coordenação antes de ampliar escopo, não fechada por esta captura.
- Torre, `co_07_cafe`, 15h30: [normal](evidencias-audio-contextos/copa_corporativo_False.png), [ampliada](evidencias-audio-contextos/copa_corporativo_True.png). Xícaras e escorredor apoiados, personagens e texto legíveis; Silvio encobre parte do escorredor. Aceite visual limitado às duas configurações capturadas.

## Pendências separadas

Audição/aceite artístico e consolidação documental global continuam com coordenação; esta janela não congela a campanha. As cinco questões espaciais anteriores não são resolvidas pelos testes sonoros: pauta/objetos Polo, material didático da sala de aula, apoio de validação Saúde, abrigo Aterro e layout da sessão na sala de fazer. Existe consulta contextual de Pontes em `conteudos_localidades.rpy` (condicionada à chave emprestada, imagem `pontes_arranjo_oficina_menor`), mas isso não comprova objetos apoiados no cenário; não reabrir arte aprovada nem confundir consulta com prop espacial. Os novos materiais de laboratório/recepção e placas de serviço em `informacoes_cenarios.rpy` são implementações distintas, não prova das cinco pendências. Nenhum conteúdo espacial foi alterado aqui.

Lista seletiva dos oito arquivos de código/metadados/testes e hashes das evidências no manifesto. Preservados arquivos autorais, fontes de catálogo e trabalho sonoro externo. A lista documental global de 58 caminhos deve ser reconciliada pelo proprietário na consolidação, sem interpretar este manifesto como freeze de outros workers.

Limpeza: tentativa de remover somente X:/dev-tmp/requirements-whisper/audio-contextos rejeitada pela política automática; não repetida. Evidências duráveis já copiadas; pasta contém baseline/logs/saves isolados e fica indicada à coordenação para limpeza autorizada.
