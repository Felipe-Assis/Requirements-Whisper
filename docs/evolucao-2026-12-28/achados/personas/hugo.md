# Simulação: Hugo

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** entender o final e a letra, achar uma escolha que mudou a partida e decidir se começa outra rota.
**Percurso visto:** desfecho e epílogo das capturas `convite`, `saude` e `corporativo`; abertura, semana 1 e trechos de outras semanas; portal e notebook. Retrospectiva em `telas/`, com estado simulado.
**Limite:** não vi imagem dos quadros "O que vem agora", "O resultado" nem do álbum. O que digo sobre eles vem do código.

## Conseguiu?

Em parte. Sabe começar outra rota e, pelo código, vê a letra explicada. Hesitou sobre qual escolha mudou o final e quanto será repetido.

## Diário

1. `folhas/convite/desfecho-1.jpg` (00092): "Aceitar ou pedir uns dias. É agora que decido?" Não é: o final já estava decidido.
2. `folhas/convite/desfecho.txt` (00095): "28 de 36 decisões de primeira. Boas. Mas quais foram as outras 8?"
3. `telas/catalogo_interacoes_capturas/atual/catalogo_resumo_rota_rolado_simulado.png`: "Seis números. Quero comparar com a próxima, e eles vão sumir."
4. `folhas/saude/scene_epilogo_conquistas_final-1.jpg` (01577): "O portal já me chama para a GranaGo. Bom gancho."
5. `telas/dispositivos_capturas/atual/portal_lista.png`: "Três vagas iguais. Qual eu já fiz? Com que letra?"
6. `folhas/startup/s01-1.jpg` (00121 a 00125): "Tainá está me explicando o mapa que a Emily já explicou. E o Pular não pega, porque a frase é outra."
7. `folhas/corporativo/s01-1.jpg` (00123 a 00144): "Central de atendimento, post-it com risquinhos. Isso é novo. Era o que eu queria."
8. `folhas/corporativo/cartaz_sopa-1.jpg` (01242): "Sopa do Guto. Já vivi."

## Achados

| Achado | Evidência | Efeito (hipótese) | Gravidade | Como conferir |
|---|---|---|---|---|
| A retrospectiva não liga escolhas a consequências. Cita uma decisão acertada e, no máximo, um tropeço. As respostas do desfecho só mudam a conversa. | `game/logic/finais.rpy:168`; `game/story/epilogue/desfecho.rpy:6` | Não acha "a escolha que mudou a partida" e acha que o final é automático. | alta | Terminar duas vezes mudando uma decisão e tentar apontar a diferença no resumo. |
| O quadro do final vem antes do quadro da letra, e o código não mostra neles a regra "entrega + letra". | `finais_tela.rpy:11`; regra só em `docs/guia/ranking-e-finais.md` | Vê "Mais um ciclo" ou "Estágio renovado" sem saber o que faltou para o convite. | média | Perguntar, depois dos dois quadros, por que saiu aquele final. |
| A contagem exibida pode ser "28 de 36", mas a nota considera 30 decisões na Startup. | `folhas/convite/desfecho.txt` 00095; `finais.rpy:59` e `:175` | Quem compete refaz a conta e não fecha. | média | Comparar o quadro de números com a barra "Decisões". |
| O convite final segue ordem fixa e o portal não marca rota feita nem letra. O dado já existe no álbum (`faixas`). | `epilogo_vivo.rpy:44`; `portal_lista.png` | Na terceira partida, pode receber convite para uma rota já jogada. | média | Fazer Saúde, depois Corporativo, e ver o convite e o portal. |
| A semana 1 reescreve a mesma explicação do tempo livre em cada rota. O "Pular" do Ren'Py só atravessa fala já vista. | `folhas/saude/s01.txt` 00096-00100; `startup` 00122-00125; `corporativo` 00115-00119 | Tédio logo na segunda partida. | média | Segunda rota com "Pular" ligado: onde ele para? |
| Já existem "Pular", "Pular guia" e "Pular o tempo livre", mas este último tira também o conteúdo novo. | `screens.rpy:502`; `mapa_screen.rpy` (`im_pular`) | Ou relê tudo, ou pula a parte nova junto. | baixa (descoberta) | Pedir que chegue à primeira cena nova da segunda rota. |
| Conquistas valem só para a partida. O álbum guarda finais e melhor letra. | notebook "Conquistas desta partida"; `finais.rpy:298` | Confunde ou perde a comparação entre registros. | média | Começar nova partida e procurar as conquistas anteriores. |
| As silhuetas não dizem se são desta rota, de favor ou de convivência. Não estragam surpresa, mas também não orientam. | `finais_tela.rpy:215` | "Esperam uma próxima partida", sem saber qual. | baixa | Perguntar onde procuraria uma silhueta. |

**Repetição:** nas falas distintas das `folhas/`, cerca de 12 a 13% de cada rota aparecem em outra (contagem por texto igual; inclui capturas de recursos, não só a campanha principal). Equipe, semana 1 e conversas de Joice no celular são novas. Repetem-se o quarto, o guia, as falas do quadro de cinema/sopa (`cartaz_sopa`), `rede` e a maior parte de `momentos_curtos`. Os favores são um catálogo único (`data/favores.rpy:3`). A história principal justifica a segunda partida; a vida fora do estágio, menos.

**Escolhas que abrem cena:** vaga, favores e convite a Joice.

## Adorou e não quer perder

- Álbum com "?" e pista curta, sem entregar o final (código).
- Semana 1 do Corporativo: mesma estrutura, problema e gente diferentes.
- Convite de outra vaga piscando no quarto escuro, com uma pergunta concreta.

## Três oportunidades

1. **"Suas viradas":** no quadro "O resultado", três linhas com escolha, efeito e o que ficou de fora. Ex.: "Liberou em etapas, na primeira tentativa. Faltou rodar um caso: por isso Estágio renovado, não Convite."
2. **Candidatura de quem já estagiou:** o portal mostra "já feita · letra B", o convite sugere rota não jogada e, na semana 1, a pessoa pode responder a Tainá: "Já conheço o mapa. O que muda aqui?". Ela mostra só a diferença.
3. **Ousada, "Carta do estágio anterior":** uma cena opcional por rota nova, aberta pelo final já visto. Ex.: depois de um convite na Saúde, Emily escreve na semana 5 da GranaGo pedindo opinião sobre uma mudança no ByeByeFumo. O jogador escolhe levar o caso a Tainá, responder do próprio jeito ou dizer que não sabe. Não dá ponto nem item; dá motivo para jogar em outra ordem.
