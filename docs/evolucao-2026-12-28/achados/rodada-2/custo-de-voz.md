# Quanto custa pôr voz em todos os personagens?

Consulta: 28/12/2026. Preços em dólar, sem impostos.

## Resposta curta
- **Voz sintética paga:** de US$ 11 a US$ 90 pelas falas dos personagens (até US$ 200 no pior caso da ElevenLabs). Com narração, até US$ 300.
- **Modelo aberto local:** sem licença a pagar. Custa tempo de geração, escuta e correção (não medido).
- **Dublagem humana no Brasil:** estimo R$ 30 mil a R$ 90 mil. Não é orçamento.

**Conta base** (com 1,5x de regravação): personagens = 708 mil caracteres, ~14 h geradas. Com narração = 1,13 milhão, ~22 h.

## 1. Serviços pagos (fatos de preço; custos são conta)

| Serviço | Preço oficial | 472 mil ×1,5 | 751 mil ×1,5 | Vozes para ~46 |
|---|---|---|---|---|
| [ElevenLabs](https://elevenlabs.io/pricing/api) v4 | US$ 0,08/mil; Pro US$ 99/mês | 57 (avulso) ou 99 | 90 ou 99 | Pro: 160 vagas de voz própria |
| [Gemini 3.8 Flash TTS](https://cloud.google.com/text-to-speech/pricing) | saída de áudio US$ 18/milhão de tokens desde 1/1/2027 (9 até 31/12) | ~23 | ~37 | Sim: 30 fixas, biblioteca e criação de voz |
| [Google Chirp 3 HD](https://cloud.google.com/text-to-speech/pricing) | US$ 30/milhão; 1º milhão/mês grátis | 0 a 21 | 4 a 34 | Não: [30](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd) |
| [Azure](https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20'eastus'%20and%20productName%20eq%20'Azure%20Speech'%20and%20contains(meterName,'Characters')) Neural / HD | US$ 15 / 22 por milhão (East US) | 11 / 16 | 17 / 25 | Não: [~23 nomes pt-BR](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts) |
| [OpenAI tts-1-hd](https://developers.openai.com/api/docs/pricing) | US$ 30/milhão | 21 | 34 | Não: [13 ou menos](https://developers.openai.com/api/docs/guides/text-to-speech), pensadas para inglês |
| [Cartesia](https://cartesia.ai/pricing) Sonic | Startup US$ 49/mês, 1,25 milhão de créditos | 49 | 49 | Total pt-BR não confirmado |

Ressalvas:
- **ElevenLabs:** as páginas oficiais divergem. A [geral](https://elevenlabs.io/pricing) dá 600 mil créditos no Pro; a de API, 1,238 milhão de caracteres v4. Se valerem os 600 mil, são dois meses de Pro (US$ 198) ou um de Scale (US$ 299). Uso comercial a partir do Starter (US$ 6); o gratuito não permite.
- **Gemini:** conta a 25 tokens por segundo. A tabela do Google Cloud marca o 3.8 como "Preview". Vozes criadas têm [limite de 200 e expiram](https://aistudio.google.com/docs/speech-generation) após um ano sem uso. A página cita "português", sem dizer pt-BR.
- **Cartesia:** uso comercial só em plano pago.
- **Direitos:** não confirmei os termos de saída de Google, Azure e Cartesia. A [OpenAI exige](https://developers.openai.com/api/docs/guides/text-to-speech) avisar que a voz é de IA.

**Qualidade em pt-BR:** no [Voice Arena](https://voicearena.com/tts-leaderboard/brazilian-portuguese) (voto cego), o resumo da busca põe Gemini 3.8 Flash-Lite (1127) e Flash (1097) na frente, e ElevenLabs v4 em 5º (1070). A tabela não carregou na leitura direta: trate como indicativo. Não achei nota pt-BR confiável de Azure, Chirp ou OpenAI.

## 2. Modelos abertos (16 GB)

| Modelo | Português | Licença para jogo comercial |
|---|---|---|
| [Qwen3-TTS 1.7B](https://github.com/QwenLM/Qwen3-TTS) (já usado) | Sim | Apache 2.0: pode |
| [Chatterbox Multilingual V3](https://github.com/resemble-ai/chatterbox) (já usado) | Sim, com pacote pt-BR | MIT: pode. Sem manutenção desde 8/2026. Põe marca d'água |
| Chatterbox Turbo | Não, só inglês | MIT |
| [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) | Sim | Apache 2.0: pode. ~8 GB |
| [Fish Audio S2 Pro](https://huggingface.co/fishaudio/s2-pro) | Sim | **Proíbe** sem licença paga. Uso em 16 GB não confirmado |
| [Higgs TTS 3](https://huggingface.co/bosonai/higgs-audio-v3-tts-4b) | Sim, nível alto declarado | **Embutir em produto exige licença.** A concessão a criadores cita conteúdo publicado, não claramente jogos. Uso em 16 GB não confirmado |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | Não no oficial | Pesos **CC-BY-NC: proíbe** |
| [VibeVoice 1.5B](https://huggingface.co/microsoft/VibeVoice-1.5B) | Não | MIT, mas só para pesquisa segundo a ficha |
| [IndexTTS-2](https://huggingface.co/IndexTeam/IndexTTS-2) | Não listado | Não confirmada |

**Opinião:** o candidato novo a testar é o VoxCPM2. Não achei ranking independente de modelos abertos em pt-BR. Decida por teste cego com 30 falas do jogo contra Qwen e Chatterbox.

## 3. Dublagem humana

**Referências:**
- Jogos, [SATED-RS](https://satedrs.org.br/jogos-eletronicos): R$ 225 por 30 min, R$ 281 por 1 h, R$ 225 por hora extra. Sem vigência na página e sem valor de diretor.
- São Paulo, [minuta de 2021](https://www.satedsp.org.br/wp-content/uploads/2021/09/Minuta-CCT-de-Dublagem_11_09_21_F.docx-1.pdf): 20 anéis (trechos curtos) por hora; hora entre ~R$ 145 e 160. **Ela exclui jogos.**
- Rio: a [tabela pública](https://www.satedrj.org.br/nova-convencao-coletiva-de-trabalho/) é de 2006–2007. Não serve.
- Não confirmei tabela SP/RJ de 2026 nem preço de estúdio.

**Conta (premissas minhas):** 100 a 150 falas por hora, com 1,5x = 56 a 84 h de gravação.

| Item | R$/h suposto | Total |
|---|---|---|
| Atores | 225–350 | 13–29 mil |
| Diretor | 200–350 | 11–29 mil |
| Estúdio e técnico | 100–300 | 6–25 mil |
| Edição e nomeação dos arquivos | verba | 2–8 mil |
| **Total** | | **~30 a 90 mil** |

Se cobrarem pela regra de anéis, com uma fala por anel, seriam ~280 h sem regravação e o total passaria de R$ 130 mil. Chamadas mínimas para muitos personagens também encarecem. Peça cotação e negocie por hora.

**Internacional** ([guia do Voice Acting Club](https://voiceactingclub.com/rates/), indie, não sindical):
- US$ 3–4 por fala (faixa indicada para visual novel): **US$ 17 a 22 mil**. A US$ 2: US$ 11 mil.
- US$ 125–150 por hora dirigida: US$ 7 a 13 mil só de atores, com as mesmas horas.
- US$ 0,15–0,20 por palavra: US$ 13 a 17 mil, mas o guia não recomenda para personagem.

## 4. Regras e riscos
- **itch.io** ([regras](https://itch.io/docs/creators/quality-guidelines)): todo projeto com material de IA generativa deve marcar "AI Disclosure". A cobrança é rígida em páginas de assets, trilhas, livros e quadrinhos. O texto não cita voz. Pelo texto, as interjeições atuais, geradas por IA, já pedem a marcação.
- **Steam** ([formulário](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)): declarar conteúdo feito com IA que o jogador consome, o que inclui voz gerada antes.
- **Consentimento:** clonar pessoa viva exige autorização explícita ([ElevenLabs](https://elevenlabs.io/use-policy)). Guarde por escrito a origem de cada voz. Não use voz de famoso ou de dublador.
- **Marca d'água:** Chatterbox insere; não remova.
- **Público (indício, não medida de visual novels):** há [boicote de dubladores alemães](https://en.sedaily.com/economy/2026/12/26/german-voice-actors-boycott-netflix-over-ai-voice-training) a contratos de IA. **Opinião:** num jogo educativo gratuito o risco é moderado, mas um botão "desligar vozes" e um aviso claro são o mínimo.

## 5. Nome do jogador e voz parcial
- **Fatos:** [voz parcial](https://vndev.wiki/Voice_acting) é comum: só exclamações, certos personagens ou certas cenas. A série *Our Life* [oferece nomes gravados como extra](https://tvtropes.org/pmwiki/pmwiki.php/VisualNovel/OurLife), o que exige uma lista fechada. O Ren'Py permite [ligar e desligar voz por personagem](https://www.renpy.org/doc/html/voice.html).
- Não achei guia sobre como tirar o nome de falas gravadas.
- **Opinião para as ~510 falas variáveis:** gravar versão sem o nome quando o texto na tela ainda fizer sentido; gravar as duas formas quando só mudar o gênero; deixar sem voz as com números. Começar por uma parte (abertura, cenas-chave de cada rota) e medir a reação antes das 5.570 falas.
