# Simulação: Ravi

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** retomar um assunto com Joice, achar a próxima etapa de um favor aceito e entender quem está indisponível e por quê. **Visto:** versão 1.8.2, percursos favores-a (Saúde) e convite (Startup), telas de contatos, chat, mapa, agenda e mensagens. **Evidências:** falas das folhas, cerca de 15 imagens e leitura pontual do código. Não há captura da aba Favores; o que digo sobre ela vem do código. Não testei teclas, som nem salvamento.

## Conseguiu o objetivo?

Em parte.
- **Joice:** sim. Conversa fácil de achar, e ela lembra cor, desenho e convite recusado.
- **Próxima etapa:** Ravi acha a lista, mas não onde ir. A aba diz só "pendente · semanas X a Y". O mapa marca "Combinado" quando dá para fazer agora (`game/logic/mapa_convites.rpy:11-16`); é preciso ligar as duas telas.
- **Indisponível:** vê quem (retrato cinza e texto), não o porquê. A pista está no balão do mapa ("em reunião", "atendendo"), não no celular.

## Diário

1. `folhas/favores-a/05_jantar-1.jpg` (33 a 44). "Sete pessoas, macarrão para três. Adorei. Mas passo várias falas só olhando."
2. `capturas/favores-a/00039.png`. "Aceitar este favor... qual mesmo? A fala sumiu. Volto de uma pausa e preciso abrir o Histórico."
3. `capturas/favores-a` 112 a 135, folha `00_comum-1.jpg`. "Lembrança, visita, lembrança, visita. Helena e Lia viram formulário. 'Vocês anotam o pedido.' Quando é?"
4. `folhas/favores-a/joice_celular-1.jpg` (89 a 100). "Joice no viva-voz e Joseph entrando na conversa: quero mais disso."
5. `folhas/convite/22_um_convite-1.jpg` (8 a 19). "O vestido é da cor que eu disse! Agora sinto que ela me ouviu."
6. `telas/inspecao/atual/contatos_startup.png`. "Lorena, Vinícius e Bia estão cinza. Estão onde? Volto quando?"
7. `folhas/favores-a/15_epilogo-1.jpg` (191 a 193). "A cozinha e o mural lembraram o que fiz. Bom. Mas é uma frase por história, sem rosto."
8. `folhas/favores-a/joice_projetos-1.jpg`. "César e Joice juntos, ótimo. 'Juntar os dois cafés' ou ficar em casa não é bem uma escolha."

## Achados

| Achado | Evidência | Efeito (hipótese) | Gravidade | Como conferir |
|---|---|---|---|---|
| A aba Favores não diz local, pessoa nem o que falta para a etapa abrir. O bloqueio tem motivo interno (espera, ordem, encontro), que não aparece | `game/logic/favores_mundo.rpy:544-555` e `:78-128` | Viaja para procurar ou desiste | alta | Aceitar o jantar, abrir a aba na mesma semana e tentar dizer aonde ir |
| "Indisponível agora" sem motivo nem previsão | `game/scripts/mechanics/contacts_screen.rpy:84`; `contatos_startup.png` | Acha que é defeito ou castigo | média | Perguntar por que Vinícius está cinza |
| Menus sem a pergunta na tela (convite, lembrança, visita) | `00039.png`, quadros 59 e 121; `favores/00_comum.rpy:204` | Decide sem lembrar o pedido | média | Salvar no menu, carregar depois |
| Lembrança e visita seguem o mesmo molde em favores diferentes; textos como "A reserva depende da agenda; o passe sozinho não abre a área" soam a regulamento | quadros 79, 114, 120 a 135 | Tédio; passa a pular | média | Fazer três favores seguidos e observar o avanço rápido |
| Escolhas da visita de Joice aos projetos só rendem uma fala na semana 8 (já documentado) | `docs/roteiros/joice.md`, "Visita aos projetos" | Sente que tanto faz | baixa | Comparar duas partidas |
| Elenco: Danilo (122 falas, 3 arquivos), Bento (109, 4) e Guto (152, 5) só existem em favores e reencontros; Joseph (157) e Vinícius (189) têm cena própria de evolução. Jorge e Kauã já têm muito palco | `docs/guia/falas-por-falante.csv`; `evolucao_joseph.rpy`; `evolucao_vinicius.rpy` | Quem recusa ou não acha o favor nem conhece os três | média | Jogar sem favores e listar quem apareceu |
| Cabeçalho do chat mostra "sem fatos compartilhados registrados" | `game/logic/chat_contexto.rpy:61` | Quebra o tom de conversa | baixa | Abrir o chat no começo |

Sobre o centro da cena: Joice fala com quem joga e sempre há resposta. No jantar e no café, há trechos de 8 a 12 falas entre NPCs antes da próxima escolha. Comparado ao que histórias ramificadas costumam oferecer, há boa memória de escolhas pequenas e poucas escolhas que excluem outra coisa.

## O que Ravi adorou

1. A memória de Joice: vestido amarelo, lápis, convite que ficou no ar.
2. A noite depois do encontro: ônibus, ligação, mensagem de manhã, reação de Rafa e Tainá.
3. Humor concreto: "Pequena com sete pessoas".

## Três oportunidades

1. **"Próximo passo" em cada favor.** Uma linha com lugar, pessoa e quando: "Cozinha da República, com Lia, a partir da semana 4". Se bloqueado, o motivo em palavra de gente.
2. **O cinza que conta algo.** No contato indisponível, "Vinícius está em reunião no casarão. Volta à noite", usando o que o mapa já sabe. Quando a pessoa está na sala, "está aqui do lado".
3. **Ousada: um sábado, dois pedidos.** Na semana 6, Danilo precisa de alguém no jogo e Guto na cozinha, no mesmo horário. Quem joga escolhe um. O outro conta depois como foi, sem punição, com cena e foto diferentes; na semana 8 cada um lembra quem apareceu. Vale repetir com Bento, Joseph e Vinícius para dar motivo de nova partida. Antes, conferir se a agenda já cria essa exclusão em algum par; não encontrei.
