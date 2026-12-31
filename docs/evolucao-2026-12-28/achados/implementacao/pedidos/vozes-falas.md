# Vozes: escolher as falas (4A e 4C)

**Voto, 31/12/2026:** "a narração não tem voz por enquanto. as cenas propostas estão ok. pode pensar em alguma interação com voz para os demais personagens, não? […] Importante todo mundo falar ao menos algumas vezes (3 falas talvez? […] no caso de cenas nao estarem totalmente voiced e para npcs secundarios como nos favores)."

Só em português. Quem joga, a narração, as opções e as mensagens escritas não têm voz.

**Entregue a lista das falas, pronta para gravar. Não grave: a placa de vídeo está com os testes, e a gravação é da coordenação.**

1. **Três cenas inteiras:** a entrevista com as doutoras (Saúde), a entrevista da Bia (Startup) e a ligação do incidente, com Kauã e Jorge (Corporativo, V03). Todo ramo da cena entra.
2. **A primeira fala de cada personagem principal,** quando a pessoa aparece em cada rota.
3. **Todo mundo fala pelo menos 3 vezes.** São as 50 vozes de `docs/vozes/elenco.json`, mais Yasmin e Samuel. Para cada pessoa, escolha falas que quem joga encontra de verdade: chegada, reação e despedida no favor dela, por exemplo. Se só uma visita mostra a pessoa, as três cabem ali. Prefira falas do caminho comum às de um ramo raro. Quem já fala nas três cenas conta com elas.
4. **Interação com voz.** Proponha até quatro ideias pequenas, sem personagem nem cena nova, usando o que o jogo já tem: cumprimento ao chegar num lugar conhecido, áudio no Papo (o balão com transcrição já existe), a Vó, a retomada em "Onde eu parei". Diga onde entra e o que custa. A coordenação escolhe.

**Regras**
- Leia antes `docs/vozes/README.md`, `diretrizes-higgs.md` e `fichas.md`. Toda frase com `!` ou `?` leva emoção do catálogo; a comum vai `neutral`.
- Fala com nome de quem joga ou texto montado na hora fica sem voz. Não reescreva fala do jogo: se uma soa mal em voz alta, liste e escolha outra.
- Uma fala com voz no meio de outras sem voz não pode parecer defeito. Escolha as que abrem ou fecham a presença da pessoa, e evite duas pessoas alternando em que só uma tem som.
- O texto vem da `main` de hoje. Saúde (`evo/3b`), Startup (`evo/3a`) e a gente da cidade (`evo/gente-historia`) ainda mudam: marque como "espera texto" as falas desses arquivos que a branch altera.

**Arquivos**
- `game/data/voz_cena.json`: uma entrada por fala, com a chave igual ao identificador de tradução da fala: `quem`, `texto` exato da tela, `arquivo` (`audio/voz/<quem>/<id>.ogg`) e `grupo` (`cena`, `apresentacao`, `presenca`). Contrato combinado com a frente do tocador; mudança se combina com ela.
- `docs/vozes/lotes/<nome>.json`: os pedidos no formato do `gera.py`, com o mesmo id. Um lote por cena e um por grupo de pessoas.
- `docs/vozes/quem-fala.md`: tabela por pessoa, com as falas, onde aparecem e em que rota.
- `tools/test_voz_cena.py`: toda pessoa do elenco com pelo menos 3 falas; identificador existe no roteiro; texto igual ao da tela, para acusar fala reescrita depois da gravação; nenhuma com nome de quem joga; emoção onde há `!` ou `?`.
- **Yasmin e Samuel:** ficha em `fichas.json` e descrição para o desenho da voz, a partir de `docs/personagens.md`, sem inventar biografia. O áudio e a escuta ficam para depois.

Quem faz: Opus. Quem revisa: Astra.

## Ideias escolhidas, 31/12

Propostas em `docs/vozes/quem-fala.md` (`e0d3bda0`), escolhidas pela coordenação a pedido do dono:

- **Entra: o áudio da Vó fica no celular** (ideia 1). Quem faz é a 3E, junto com H04.
- **Entra: "Onde eu parei" com a voz de quem orienta a rota** (ideia 2). Depois do tocador, com chave própria.
- **Entra: um áudio curto por rota no Papo** (ideia 3): Davi, Mateus e Jorge. O botão Ouvir obedece ao volume da voz.
- **Fica guardada: cumprimento ao voltar a um lugar** (ideia 4). Pede texto novo, e as chegadas já têm nome e movimento.
