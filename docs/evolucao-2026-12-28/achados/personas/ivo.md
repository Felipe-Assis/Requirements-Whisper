# Simulação: Ivo

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** semana 6 da Startup, primeira vez na bancada: cancelar, excluir, desfazer, comparar lista e total e decidir que versão mostrar.
**Visto:** semanas 5 a 7 (campanha, `st_15` a `st_17` e `st_16b`), arquitetura em texto e telas de catálogo da bancada. A semana 8 (`st_18`) não tem capturas e foi lida só no código.
**Limite:** o piloto não operou a bancada na campanha (quadro 01053, guardada pendente). Cancelar, confirmar e desfazer vêm das telas de teste e do código.

## Conseguiu?

Em parte. Cancelar e excluir são diretos. Dúvidas: onde está "Desfazer", por que o ensaio segue "pendente" e o que "Revisar entrega" muda. Comparar lista e total exige rolar.

## Diário

1. `capturas/startup/01040.png` (protótipo): "Isso é um app. Lixeira, Bandejão, Café. Só que 20 + 4,50 + 4,30 + 5 não dá 100."
2. `telas/catalogo_interacoes_capturas/atual/catalogo_startup_entrada.png`: "Cadê o app? Virou AL-18, patch, revisão 0, candidato. E cadê o Desfazer?"
3. `.../catalogo_startup_confirmacao.png`: "Ainda nem confirmei e o total já é 80. Que bug bom, deu raiva de verdade."
4. `.../catalogo_startup_resultado.png`: "Confirmei na versão com defeito e a mensagem diz que só o ID escolhido sai. Passou, então?"
5. `folhas/startup/st_15_gestao-2.jpg` (00942): "A certa é a comprida. Nem preciso ler Downloads."
6. `folhas/startup/st_16b_duas_noites-1.jpg`: "Vinícius programou em duas noites e vazou 212 telefones. Isso eu já quase fiz. Melhor cena da semana."
7. `folhas/startup/st_17_testes_seguranca-1.jpg` (01292): "Carga, token, LGPD, um menu atrás do outro. Quero voltar a mexer em alguma coisa."

## Achados

| Achado | Evidência | Efeito na pessoa (hipótese) | Gravidade | Como conferir em partida |
|---|---|---|---|---|
| A versão escolhida na bancada não muda o lançamento. Lojas, liberação e pico acontecem antes; o painel "Revisar entrega" do demo day vem depois. Só mudam falas (Bia, Tainá), o painel e o resumo. | `game/story/rota_startup/st_18_lancamento.rpy:16-171` (lançamento) e `:314-370` (painel e falas) | "Publiquei com defeito e o app saiu igual? Então era enfeite." | Alta | Incorporar a versão anterior e seguir até o fim da semana 8. |
| Quem vai direto ao candidato vê os três casos passarem e o botão continua "Guardar pendente". Falta rodar a versão anterior; o passo 1 está na instrução, mas a mensagem pós-ensaio não diz o que falta. | `game/logic/oficina_trocado.rpy:129-135`, `:172-180`; `game/scripts/mechanics/oficina_trocado.rpy:699` | "Passou tudo e não terminou. Travou." | Alta | Partida nova: escolher candidato, executar os casos e ler o rodapé. |
| "Desfazer" e TR-09 ficam abaixo da dobra; cabem duas linhas de quatro. Os rastros "Antes" e "Revisão atual" também ficam escondidos. | `catalogo_startup_entrada.png`; `capturas/startup/01053.png`; tela em `oficina_trocado.rpy:620-685` | Acha que não há desfazer e compara só o total. | Alta | Pedir "desfaça" sem dizer que há rolagem. |
| Excluir na versão com defeito e confirmar termina com mensagem neutra. | `catalogo_startup_resultado.png`; `game/logic/oficina_trocado.rpy:60-61` | Toma o defeito por comportamento certo. | Média | Com a versão anterior, excluir AL-18 e confirmar. |
| A bancada fala como formulário de teste (ID, patch, revisão, candidato, "em cópias") e não se parece com o protótipo mostrado minutos antes. Operar à mão não conta como ensaio. | 01040 contra 01053; `st_16_codificacao.rpy:30-37` | Não entende o que valeu. | Média | Observar quais botões toca nos primeiros 60 segundos. |
| Vinícius não aparece na semana da bancada antes do "Caiu?", e dinheiro quase não pesa: há fundo, demo day e capacidade de duas vagas, mas nenhum custo visível de atrasar. | `folhas/startup/st_15_gestao.txt`; `st_16_codificacao.txt`; `st_13` (quadros 00754-00793) | Prazo pesa; dinheiro parece assunto de fala. | Média | Perguntar o que a GranaGo perde se atrasar uma semana. |
| Nos menus vistos, a resposta adequada é quase sempre a mais longa e detalhada. | quadros 00931, 01043, 01065, 01292, 01303 | Acerta pelo tamanho, sem ler. | Média | Jogar escolhendo sempre a mais longa e contar acertos. |
| No protótipo, o total R$ 100 não bate com os quatro gastos (R$ 33,80), sem sinal de rolagem. | `capturas/startup/01040.png` | Desconfia logo de um app cujo tema é o total certo. | Baixa | Somar na tela. |

## O que adorou e não quer perder

- O defeito que se sente: abrir a pergunta já derruba o total para R$ 80.
- "Caiu?": fundador empolgado, problema real descoberto, vazamento e a escolha de guardar a ideia sem guardar o código.
- Consequência do teste de carga: quem erra vê a lista travar no pico (`st_18_lancamento.rpy:157-171`).

## Três pedidos de evolução

1. **Ousado: a sua versão vai para a rua.** Mover o "Revisar entrega" para a segunda da semana 8, antes da liberação por etapas. Com 10% dos usuários, o painel mostra o que aquela versão causa: com o defeito, chega mensagem da Bia ("cancelei e o almoço sumiu") e Ivo decide entre desligar a flag, corrigir na hora ou segurar. Sem ensaio, Vinícius pergunta no corredor: "Testou ou acha?".
2. **Bancada com cara de celular.** A mesma tela do protótipo (lixeira, Almoço, Bandejão, total grande, "Desfazer" em barra na base), com o rastro numa gaveta ao lado. Depois de excluir à mão, um cartão "antes e depois" mostra o que saiu e quanto mudou.
3. **O preço de cada dia.** Uma faixa com "dias até o semestre" e o que o fundo espera, alimentada por escolhas que já existem. Na semana 6, Vinícius senta ao lado: "Se o ensaio levar a tarde, o slide fica para de noite. Vale?". As duas respostas são defensáveis e mudam o que vai ao palco.
