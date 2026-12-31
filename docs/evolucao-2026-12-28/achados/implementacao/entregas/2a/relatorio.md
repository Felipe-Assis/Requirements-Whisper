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

## Conversa nova: o que a coordenação pediu em 30/12

- Todo caminho abre a conversa nova: Papo, Contatos, `chat_amigo`, volta ao carregar e tutorial usam a mesma tela. `ui/styles/chat_styles.rpy` ficou sem uso e saiu.
- A área de resposta tem a altura do que mostra, até 430 pixels, e depois rola. A conversa fica com o resto.
- `rw_placa` desenha placa e contorno numa peça só. A espessura é igual no canto e na linha, com 3 pixels, ou 6 no foco. Sem shader, sobra a cor lisa sem cantos. `rw_marcas` não mudou.
- O sinal fica no canto de cima da foto, no cabeçalho e, com mensagem nova marcada, na lista do Papo. Sem marca não há sinal. `CHAT_EMOTES_ROTEIRO` marca respostas do roteiro; `CHAT_SINAIS[(conversa, entrega)] = "nome"` marca mensagens da história. Vale qualquer desenho da pasta `emotes/`.
- No mapa, "Teto de amizade atingido" e o motivo de uma ação fechada escurecem quando o botão ganha foco.

## Correções da revisão de `bc44f752`

Cada caso novo falhou no código anterior pelo defeito descrito e passa agora. Os registros das falhas estão em `evolucao/provas/2a/correcoes-antes`.

| Ponto | O que mudou |
|---|---|
| Conversa que trocava de pessoa | `chat_amigo` guarda o contato da cena e só abre a conversa depois da fala. O celular devolve o contato da cena ao fechar. Testado com Tainá e Davi nos dois sentidos, respondendo ou não no meio, com salvar e carregar, voltar e avanço rápido. O guia de uso não tinha o defeito; ganhou um caso que confere isso |
| Mensagem do fim de semana | Entra antes de a agenda virar e guarda a semana de origem. O teste passa por `im_ponto_parada` |
| Mapa | O lugar sai do fundo da cena, em qualquer rota. Na rua, no ônibus ou sem fundo não há "Você", origem nem trajeto. O texto lido em voz é o mesmo do cartão |
| Favores | A próxima etapa sai da mesma regra que a abre no mapa. O motivo de não poder ir aparece no cartão, inclusive sem energia |
| Papo | Com mensagem nova, a lista mostra a última recebida por ler. Sem nova, mostra a última de qualquer pessoa, com "Você:" quando for sua. No balão de quem joga, um tique é enviada e dois é lida |
| Mochila (achado durante os testes, já existia na main) | Na borda do desenho, com o mouse parado, a mochila abria e fechava sem parar: a imagem aberta tem outro contorno. O clique passou a usar sempre o contorno da fechada |

Voltar a fala desfaz tudo o que aconteceu durante ela. Se a pessoa respondeu a Davi no meio da fala e voltou, a resposta e a amizade com ele saem juntas, e o assunto fica disponível de novo.

### Favores sem destino

Percorri por programa todos os favores, em todas as ordens possíveis de etapas, da semana 3 à 8. Quatro tinham defeito, e agora nenhum tem:

- `concurso_joice`: relato da semana 8, para quem confirmou e faltou.
- `varal_chuva`: conversa sobre a impressão, semanas 6 a 8.
- `foto_joice`: "Um canto para a lembrança", semanas 5 a 8.
- `pagina_joice`: o cartão mandava para uma etapa que não abria mais, nas semanas 7 e 8.

A segunda revisão achou dois casos que essa busca não via. Ela agora confere também o cartão desenhado e repete tudo numa noite de quinta. Antes do conserto falhava nos 20 favores.

- **Cartão de favor concluído:** a próxima etapa aparece mesmo depois da conclusão. Se falta o retorno ou há algo a devolver, a linha diz "Agora:". Se só sobrou a visita extra, diz "Se der vontade:".
- **Noite:** a etapa sai das regras do tempo livre principal, e a noite só explica por que não dá para ir. Etapa feita não volta.

`chat_amigo` usa o ID de `amigo_selecionado` se `chat_cid` faltar na retomada. Não testei com save antigo, como combinado.

### Sinais (1F)

`chat_sinal(cid)` serve ao teste da 1F. Para Emily, Tainá e Davi, com a resposta da apresentação entregue, devolve o desenho com 56 por 56. O teste precisa entregar a mensagem na conversa antes de chamar.

**Já aplicado em `2be0ae3b`.** Antes disso, `evo_emotes::retratos` ainda usava as funções da conversa antiga e falhava com a nova. O patch tinha três pontos e só mudava o teste.

### Testes em Python

- `test_chat_contextual`, `test_chat_roteiro` e `test_autopiloto_prioridades` não carregavam `logic/conversas.rpy`. Era teste velho; agora usam o módulo de verdade.
- Um caso cobrava a regra antiga, em que a resposta chegava mesmo com a pessoa indisponível. A regra atual, já conferida por `evo_conversas`, guarda a resposta e entrega uma vez quando a pessoa volta. O caso passou a cobrar isso.
- `test_world_routine`: os dois casos de luz do mapa quebravam por minha causa e foram acertados.
- O autopiloto decide em `teste_animado_tela`, como pedia o encaixe da 1D. O caso cobre primeira, última e sorteada.
- Depois de juntar a main de 30/12 à noite, rodei todos os arquivos. Só `test_identidades_ui` falha (contraste dos botões, 1B). `test_tampos` não roda no Python que usei, que não tem `cv2`.
- Sete testes leem `docs/arte`, `docs/catalogo` ou `docs/validacao`, que este worktree não traz. Passaram numa cópia completa em X:.
- De `test_full_catalog` rodei 24 casos, que passaram. Não rodei a classe `CurrentCheckoutTests`, que exige um checkout inteiro; a coordenação já a rodou na main. `test_build_itch_web` se pula sozinho sem o FFMPEG.

## Ganchos do fim da semana

São nove. A conferência independente de engajamento manda sobre a tabela da ideia 1:

- Startup 1: dois lançamentos de um biscoito só, e não dois lanches.
- Startup 3: a mensagem do Otávio usa a frase da conferência, com o lanche das 19h40 e sem a caneca.
- Startup 5: sem gancho. A cena da semana já fecha o assunto, e o protótipo só é anunciado na 6.
- Startup 6: fora por enquanto. "Onze acessos. Nove são nossos." só entra quando a 3A escrever a resposta, com uma linha em `IM_GANCHOS`.
- Saúde 5: a mensagem da Nathalia não conta os dez minutos.
- Saúde 7: o teste para às 3h, e não às 2h59.
- Corporativo 4: Jorge fica até março, então a mesa não aparece vazia. O gancho é quem sabe as regras.
- Corporativo 7: a lista da portaria com o seu nome.
- As mensagens de Otávio (Startup 3) e Nathalia (Saúde 5) também chegam ao Papo, como novas.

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
| `conversa_entregar` | Usar as chaves de `CEL_GRUPOS` nos grupos | 2C |
| Ligações na história | `rw_ligacao_registrar(...)` alimenta Recentes | 3E |
| Lugares onde não se fotografa | `rw_nota_guardar(titulo, corpo)` no botão "Escrever em Notas" | 2B, 2D |
| Notebook | Guardar o resumo da semana, que hoje abre por "Ver o resumo" | 2B |
| `app_tocador` | Ao existir, o botão "receber o tocador" sai da mochila sozinho; `music_player` tem um caso que clica nele | 2F |

## Suítes antigas que mudaram

- `dispositivos`: o ícone simulado saiu. O caso do histórico vazio agora confere `chat_sinal`: sem mensagem, última mensagem de quem joga, mensagem sem marca e nome que não existe na pasta.
- `inspecao::chat`: digitava num campo que não existe mais. Agora escolhe um assunto, responde e confere as quatro mensagens.
- `evo_telas`: contava as três peças internas da placa. Agora mede a placa inteira.
- `destaque_nomes`: ganhou o caso do fundo claro. O fundo escuro continua com a mesma cor de antes.

## Encaixes cumpridos

- Autopiloto decide no teste animado (1D).
- `test_chat_contextual`, `test_chat_roteiro` e `test_autopiloto_prioridades` rodam com a conversa nova.
- A foto tirada no jogo aparece como papel de parede (patch da 2F para `celular_home.rpy`). O álbum já oferecia o botão, e a tela não mudava.
- "R$" e o valor ficam na mesma linha na conversa, também no Texto maior.
- A letra dos aparelhos (D14) ainda não foi ligada no celular; está na lista como trabalho à parte.

## Verificação final

Numa cópia limpa, pela fila, com até 20 minutos por suíte.

- Com a câmera (2F) e os aplicativos das empresas (2D) já juntos: lint limpo, `evo_celular` 108, `evo_apps` 7, `evo_produtos` 61, `evo_publicacao` 11, `evo_camera` 77, `dispositivos` 10, `chat_contextual` 9, `evo_conversas` 7, `favores` 7 e `evo_emotes` 50, este com o patch da 1F.
- Com os sinais (1F) juntos, antes da câmera: `contatos_completos` 45, `chat_roteiro` 13, `chat_presenca` 4, `mapa_convites` 13, `agenda_semanal` 61, `intermissoes` 47, `tutorial_guiado` 9, `inspecao` 27, `emotes_personagens` 27 e `reacoes_visuais` 6.
- Com a main até `efafcc08`: `celular_feedback` 9, `mapa_presenca` 19, `dispositivos_capturas` 27, `mundo_rotina` 26 e `teste_animado` 16.
- No código final, com a versão para navegador junta: lint limpo, `autosave_marcos` 4, `evo_retomada` 13 e `evo_telas` 8, duas vezes. Numa rodada anterior, `evo_telas::segunda_palavra_pelo_teclado` estourou os 5 segundos de espera uma vez; nas três seguintes passou.
- Em rodada anterior a essas junções, também `namoro` 33 e `evo_lugar_titulo` 17.
- Depois dos consertos nos favores, a partir de `2be0ae3b`: lint limpo, `evo_celular` 112, `favores` 7, `mapa_convites` 13, `agenda_semanal` 61, `intermissoes` 47 e `chat_contextual` 9.
- Não roda: `temas_restantes_save` pede um save da versão `80b1ce68`, que não existe aqui.
- Não rodei o autopiloto pelas rotas inteiras; o encaixe dele foi conferido pelo teste em Python.

**Em aberto:** em duas rodadas de `evo_celular`, alguns casos seguidos pararam porque o clique do teste não fez efeito: quatro de `fim_da_semana` numa, e `arrumar_com_mouse` e `papel_de_parede_e_save` na outra. Os mesmos casos passaram nas outras rodadas, e o caso só de teclado entre os dois últimos passou. Não achei a causa. Suspeito da janela do teste perder o mouse com a máquina em uso, mas não confirmei. Quando um caso falha, o log agora mostra os últimos seis cliques, com alvo, posição e foco. Na rodada completa dos consertos nenhum clique falhou.

`evo_conversas` e o teste da luz usavam o mesmo nome, `evo_grupo`, e o primeiro falhava ao salvar. Dei outro nome no teste da conversa.

Também mexi, fora da lista reservada, em `agenda_semanal.rpy` (tela), que recebeu o parâmetro opcional `voltar`.
