# Os aplicativos que evoluem, rodada 6

Protótipo: `prototipos/evolui6.js` (`PROTO.fases6`, doze telas: três produtos, quatro momentos). A base é a [linha do tempo dos produtos](linha-do-tempo-produtos.md). Os caminhos abaixo partem de `game/`; `st_`, `co_` e `scene_` ficam em `story/`.

## A ideia

A pessoa vê o mesmo teste repetido em duas versões. Um dedo toca nas duas ao mesmo tempo, e a diferença acende no próprio dado: o total, o campo, o status. Depois ela faz sozinha, em "Fazer você".

- O teste e a mão da pessoa usam as mesmas ações do aplicativo. O que o teste mostra é o que acontece quando ela toca.
- Não há mais painel "O que mudou". Quem mexeu e o que ainda falta cabem em poucas linhas, ao lado do retrato.
- Cada aparelho traz um selo escrito: Fora da tela, Beta na loja, Em uso, Protótipo, Desenho, Cópia de teste, Piloto ou Publicado.
- Com movimento desligado ou reduzido, o teste vira quadros parados, com "Próximo toque".

## GranaGo (celular)

| Momento | O que existe | O que muda, e o tipo de mudança | Quem mexeu | Regra que o protótipo encena | Fonte |
|---|---|---|---|---|---|
| Semanas 1 e 2, beta na loja | Marca, categorias com ícone, lista, total, lançar | Ponto de partida. O total não é confiável | Ninguém ainda | Cada toque em Salvar vira um gasto. R$ 5 + 7 + 7 = R$ 19; o que saiu do bolso foi R$ 12. O item abre, mas não tem Excluir | `st_01_chegada.rpy:94-125`, `st_03_casa_sem1.rpy:20-35` |
| Semana 3, desenho | O beta igual e, ao lado, um desenho com lixeira e pergunta | Função (excluir) e organização (qual módulo vem primeiro) | Davi desenhou; quem joga escreveu o critério | Cancelar mantém R$ 100. Confirmar leva a R$ 80. Lançar responde que não está no desenho | `st_05_entrevista.rpy:82-105`, `st_09_historias.rpy:83-125` |
| Semanas 6 e 7, cópias de teste | Versão A e versão B da bancada | Regra (quando o gasto sai) e confiança no total | Quem joga na bancada; Davi e Lorena no PR | A: abrir a pergunta já apaga. B: espera a resposta, tira só o AL-18 e permite desfazer. Salvar duas vezes no túnel gera um gasto | `logic/oficina_trocado.rpy:10-60`, `st_13_arquitetura.rpy:71-151`, `st_16_codificacao.rpy:94, 288-289` |
| Semana 8, publicado | A 1.0, com a exclusão ligada para uma parte das pessoas | Função que chega aos poucos; confiança no lançamento; excluir a conta | Davi controla a liberação | Café de R$ 5 no túnel entra uma vez (R$ 105). B: excluir o repetido dá R$ 85. A: cancelar também dá R$ 85, por engano | `st_17_testes_seguranca.rpy:137-177`, `st_18_lancamento.rpy:69-102, 168` |

O defeito que resta é o do plantão. Na versão A, cancelar apaga. Na B, a pergunta não diz qual dos almoços iguais vai sair.

## Saúde (notebook)

Toda ficha é a da Pessoa Gama, fictícia, da amostra em `logic/oficina_saude.rpy:38-41`.

| Momento | O que existe | O que muda, e o tipo de mudança | Quem mexeu | Regra que o protótipo encena | Fonte |
|---|---|---|---|---|---|
| Semanas 1 e 2, sistema em uso | Cadastro antigo, com os campos que a médica conhece | Ponto de partida. Funciona, mas perde dados | Ninguém ainda | Demora para abrir, só cobra o CPF ao salvar e volta em branco quando a conexão cai | `scene_6_entrevista_stakeholders.rpy:55-58`, `intermissoes/saude/s02.rpy:78-107` |
| Semana 3, desenho | O antigo e o desenho do cadastro novo | Regra e organização: obrigatórios marcados antes, cadastro provisório | Emily e quem joga | Com a pista da recepção, a ficha sem CPF fica provisória. Sem a pista, a pergunta fica em aberto | `scene_10_criacao_casos_uso.rpy:101-106`, `scene_12_especificacao_requisitos.rpy:43-46` |
| Semanas 6 e 7, cópia de teste | O novo, com fichas DEMO | Confiança: rascunho guardado e documento repetido recusado | A equipe; quem joga conferiu os casos | A conexão cai no mesmo ponto dos dois lados. O antigo zera; o novo abre onde parou | `scene_16_reuniao_gerenciamento.rpy:118-139`, `logic/oficina_saude.rpy`, `scene_19_testes_seguranca.rpy:32-43` |
| Semana 8, publicado | O teste final que travou e a versão corrigida | Desempenho e confiança | A equipe segurou a entrega e corrigiu a consulta | Com mais de 1.000 fichas, a busca trava. Depois do conserto, a ficha abre e recebe o CPF que faltava | `scene_20_deploy_final.rpy:168-198` |

## Corporativo (notebook e celular do Edson)

| Momento | O que existe | O que muda, e o tipo de mudança | Quem mexeu | Regra que o protótipo encena | Fonte |
|---|---|---|---|---|---|
| Semanas 1 e 2 | SGC de 2008 e o protótipo que o Kauã já tinha | Ponto de partida: consulta mais simples, mesmo dado vazio | Kauã, antes da chegada | O 48213 está Resolvido com Solução em branco nas duas telas | `co_01_chegada.rpy:85-103, 153-168` |
| Semana 3, protótipo revisto | SGC e a tela com solução, atendente e hora da leitura | Organização e origem do dado | Kauã, no fim de semana | Dados de exemplo rotulados. "Ver no SGC" mostra que o campo real segue vazio. Reabrir ainda não funciona | `co_09_historias.rpy:53-57, 103-129, 159-165` |
| Semanas 6 e 7, homologação | SGC com a regra antiga e Compasso com a regra no servidor | Regra: descrição obrigatória e prazo com motivo | Quem joga e Kauã; Ingrid cobrou a trilha | Três espaços não fecham. As 72 h só fecham o reset de senha, com autor "sistema" e o motivo escrito | `co_04_preparacao.rpy:125-152`, `co_16_codificacao.rpy:173-191, 208, 247`, `co_17_testes_seguranca.rpy:249-268`, `logic/oficina_farol.rpy:21-50` |
| Semana 8, publicado ou piloto | SGC no notebook e Compasso no celular do Edson | Função (reabrir) e acesso | Edson, com a equipe | Reabrir pede motivo, guarda a solução anterior e muda os dois sistemas | `co_18_implantacao_avaliacao.rpy:188-205, 234-243`, `logic/co_ensaio_monitor.rpy:47-61` |

O SGC aparece nos quatro momentos. "Ver no SGC" está em todo chamado do Compasso a partir da semana 3.

## Condições que o protótipo respeita

- **Versão A ou B:** escolhida nas semanas 6 e 7; muda a semana 8. Quem não fez a bancada deve ficar com a A. O protótipo abre na B só para mostrar o percurso completo.
- **CPF:** o provisório depende da pista `saude_p_cpf` usada em `scene_10`.
- **Liberação do Compasso:** piloto ou todos, conforme `co_negociacao_opcao`. O Edson tem acesso nos dois casos.
- **Primeiro módulo da tela do GranaGo:** a ordem escolhida na semana 3 segue até a semana 8.

## O que muda nas outras ideias

| Ideia | Ajuste |
|---|---|
| J01, plantão | Usar a mesma tela da semana 8. Manter 1 em cada 10 até o plantão. Na versão B, a conversa tem que tratar de dois almoços iguais, porque a pergunta não diz qual sai |
| J02, balcão | O sistema antigo não leva a marca do ByeByeFumo. Usar a janela cinza daqui, igual em C07. A perda da ficha na semana 2 não pode gastar a cena da semana 3 |
| J09, comece fazendo | Mostrar o beta com marca, lista e total funcionando, e deixar a falta do Excluir aparecer no uso. O texto precisa separar o rascunho interno do beta da loja |
| C06, com o Rafa | A lista precisa partir do que ficou no celular da pessoa: café de R$ 5 e dois lanches de R$ 7, total de R$ 19. Se for a cópia de teste, dizer isso na tela |
| C08, outra rota | Dizer se é beta, publicado ou demonstração. O Compasso é interno; fora da empresa, só notícia ou página pública |

## Contradições do roteiro que precisam de decisão

1. **Quem fez o desenho da exclusão.** Na semana 1 é um rascunho da Tainá (`st_01:100`). Na semana 3, o Davi diz que fez o protótipo no domingo (`st_09:120`), com a mesma imagem. Proposta: ela rascunhou, ele tornou tocável.
2. **Quando o conserto do duplicado chegou ao beta.** O discurso diz que já tinha chegado e que a retenção subiu de 41% para 57% (`st_18:271`, `intermissoes/startup/s07.rpy:231`). Nenhuma cena mostra essa entrega. Falta uma linha entre as semanas 6 e 7.
3. **Ritmo da liberação.** O roteiro vai a 10%, 50% e todos até quarta às 8h (`st_18:69-102`). J01 precisa de 10% até o plantão. Um dos dois muda.
4. **Total da imagem do GranaGo.** A lista desenhada no PNG soma R$ 33,80 e mostra R$ 100,00.
5. **"Só leitura" no Compasso.** Ingrid diz que ninguém escreve no chamado por fora (`co_13:100`), mas o Compasso resolve e reabre. Proposta: o chamado continua no SGC, e o Compasso envia o pedido pela camada anticorrupção.
6. **O 48213 mudou de dono.** O PNG do SGC mostra "Problema na rede do escritório", de Ricardo. A história diz Edson e VPN. O protótipo segue a história.
7. **Wiki no celular.** Valéria abre o wiki no celular (`co_04:159`), mas C11 diz que ele só existe no notebook.
8. **O rascunho automático da Saúde nunca aparece funcionando.** Ele é prometido, planejado e citado no fim. Falta uma cena curta em que a ficha volta.
9. **Ficha provisória na semana 8.** Sem confirmação da clínica, o caso segue pendente na semana 7 (`scene_19:39-41`). Falta dizer quem confirmou, ou se foi publicado sem isso.

## O que é sugestão, não está no roteiro

- A aparência do sistema antigo da Saúde e da primeira tela do Kauã, inclusive a falta de data nela.
- A retomada do rascunho no mesmo ponto e o aviso "O que foi digitado ficou guardado".
- O celular de quem joga estar entre os primeiros a receber a exclusão.
- O valor vir junto da categoria no lançamento, só para poupar toques no protótipo.
- A forma de "Ver no SGC" e as horas de leitura mostradas.
- O texto do modelo de reset de senha ("Senha redefinida. A pessoa já entrou no sistema.").
- O motivo da reabertura aparecer também no SGC.
- A ficha tem sete campos na tela. A real tem mais de vinte (`intermissoes/saude/s03.rpy:85`).
