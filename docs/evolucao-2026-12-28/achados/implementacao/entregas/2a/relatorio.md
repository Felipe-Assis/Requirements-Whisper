# Frente 2A · celular, mapa, favores e fim da semana

Modelo: Claude Opus 5.6, esforço high. Branch `evo/2a`.

## O que mudou

| Código | O que a pessoa vê | Onde |
|---|---|---|
| C01, C09 | Aparelho com tela inicial, avisos que somem, arrumação por arrastar ou por teclado e papel de parede | `celular_home.rpy` |
| C02 | Papo com grupos, resposta citada, foto, áudio e mensagens novas. As cenas continuam chamando `chat_with_backend` | `chat_screen.rpy`, `contacts_screen.rpy` |
| C05 | Contatos (Ligações no Corporativo) com a aba Recentes, Agenda e Notas | `contacts_screen.rpy`, `celular_agenda_notas.rpy` |
| C12 | Uma linha embaixo do nome, diferente conforme a semana | `contacts_screen.rpy`, `CEL_RECADOS` |
| C16 | Mapa no celular e em tela cheia. No trabalho é só consulta; no tempo livre, "Ir para lá" faz a viagem | `mapa_screen.rpy`, `intermissao_fluxo.rpy` |
| C13 | O favor diz o que falta, onde, com quem, até quando e quanto custa. "Ver no mapa" mostra o lugar sem gastar nada | `favores_screen.rpy`, `mapa_screen.rpy` |
| P09 | O celular da mochila abre o aparelho. O objeto a devolver aparece no alto do favor | `inventory_screen.rpy`, `favores_screen.rpy` |
| P10 | Fim da semana com uma imagem e uma frase. Continuar em destaque; Salvar, Voltar ao menu e Ver o resumo sempre à vista | `mapa_screen.rpy`, `IM_GANCHOS` |

## Ganchos do fim da semana

São nove. A conferência independente de engajamento manda sobre a tabela da ideia 1:

- Startup 1: dois lançamentos de um biscoito só, e não dois lanches.
- Startup 3: a mensagem do Otávio usa a frase da conferência, sem a caneca e sem horário.
- Startup 5: sem gancho. A cena da semana já fecha o assunto, e o protótipo só é anunciado na 6.
- Startup 6: fora por enquanto. "Onze acessos. Nove são nossos." só entra quando a 3A escrever a resposta, com uma linha em `IM_GANCHOS`.
- Saúde 5: a mensagem da Nathalia não conta os dez minutos.
- Saúde 7: o teste para às 3h, e não às 2h59.
- Corporativo 4: Jorge fica até março, então a mesa não aparece vazia. O gancho é quem sabe as regras.
- Corporativo 7: a lista da portaria com o seu nome.

Semana sem resposta na história mostra só "Fim da semana N" e os botões.

## Diferenças para os esboços

- O mapa em tela cheia mostra os prédios e nomes que o jogo já desenha, em vez de etiquetas novas.
- No favor não há artigo antes dos nomes ("Com Lia e Guto").
- A lista de compras citada na rodada 8 não existe na história. Notas mostra receitas, a conta a lápis e o que a pessoa escrever.

## Encaixes para outras frentes

| Arquivo | O que fazer | Quem |
|---|---|---|
| Cenas de chegada das três rotas, `co_04:155` e favores Copa, página da Joice, conta da sopa, portal, primeiro favor e convite do Rafa | Chamar `rw_app_apresentar(...)` quando o aplicativo é apresentado; sem isso o ícone não aparece | 1C, 2C, 2D, 2E, 2F |
| Cenas com dia conhecido | `$ cel_dia = (semana, "terca")` para o alto do celular mostrar o dia e a previsão | 1C |
| `logic/inventory.rpy:59-66` e `hud_faixa.rpy:258-263` | Último objeto e "Kit preparado" num só aviso e som | 1D ou 2B |
| `logic/audio_local.rpy:662-666` | Som de abrir e guardar o celular | 1E |
| `scripts/mechanics/tutorial_guiado.rpy` | O tutorial ainda fala da lista de contatos | 1C |
| `ui/styles/chat_styles.rpy` | Só `chat_assunto_button` ainda é usado | 1B |
| `conversa_entregar` | Usar as chaves de `CEL_GRUPOS` nos grupos | 2C |
| Ligações na história | `rw_ligacao_registrar(...)` alimenta Recentes | 3E |
| Lugares onde não se fotografa | `rw_nota_guardar(titulo, corpo)` no botão "Escrever em Notas" | 2B, 2D |
| Notebook | Guardar o resumo da semana, que hoje abre por "Ver o resumo" | 2B |
| `app_tocador` | Ao existir, o botão "receber o tocador" sai da mochila sozinho; `music_player` tem um caso que clica nele | 2F |
