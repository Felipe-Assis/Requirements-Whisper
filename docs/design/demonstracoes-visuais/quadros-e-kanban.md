# Quadros e Kanban

Esta frente detalha o Kanban da semana 5 do GranaGo e os quadros que o preparam ou o ecoam: post-its na triagem, quadro branco da arquitetura na Saúde, folha de capacidade da faculdade e a luz de projeção no coworking. Parte da proposta geral em [Demonstrações visuais nas campanhas e nos favores](../2026-11-22-demonstracoes-visuais-em-cena.md#kanban-jogável-no-granago) e da seção [Quadros que mudam enquanto a pessoa joga](../2026-11-22-demonstracoes-visuais-em-cena.md#quadros-que-mudam-enquanto-a-pessoa-joga).

O objetivo é trocar a montagem por menus e cartões descritos em fala por um quadro em que o jogador **mexe nos cartões, vê a lotação mudar e ensaia a consequência no celular da Bia**, sem punição e sem mudar a regra pedagógica que já funciona.

- Referência do código: `1fb00535` (HEAD do checkout em 2026-11-22). Todos os links com `#L` foram conferidos nesse commit.
- Arquivo desta frente: só este documento. Nada no jogo foi alterado.
- Modelo e esforço: sessão Claude Code com modelo `claude-opus-5-5` (identificador declarado nos metadados da sessão) e esforço `high` (variável de ambiente `CLAUDE_EFFORT=high` lida no processo). A configuração local também lista `"model": "opus"`. Não há registro do provedor acessível daqui para confirmar o modelo além desses metadados.

## Resumo para quem decide

| Proposta | Classe | Por quê |
| --- | --- | --- |
| P1. Quadro de vagas do GranaGo, com botão **Mover** no cartão | Piloto | Mesma atividade e mesmo estado; troca a leitura de lista por manipulação direta e lotação visível. |
| P2. Ensaio no celular da Bia depois da conferência | Piloto | O jogador executa o gesto da Bia e vê o almoço sumir ou o total parado. Reaproveita a amostra da bancada sem gravar nada. |
| Post-it da Bia fixado no quadro (ajuda sem resposta) | Parte de P1 | Lembra a fala da entrevista sem nomear cartões e não conta como apoio. |
| Quadro da tarde coerente com a partida | Parte de P1 | Já existe; só alinhar rótulos e trocar o PNG da manhã. |
| Post-its na triagem (semana 2) | Suporte | Mostra os post-its chegando às colunas que os menus já decidem. |
| Quadro branco da arquitetura (Saúde, semana 4) | Suporte | O fundo tem o quadro em branco enquanto a narração fala de caixas desenhadas. |
| Folha de capacidade da faculdade | Suporte e precedente | Já é um quadro jogável de capacidade; empresta a régua com linha vermelha. |
| Luz de projeção no aquário e no coworking | Suporte | Faz o quadro pertencer à sala. Estática, sem arte nova obrigatória. |
| Troca direta quando o ciclo está cheio | Expansão | Melhora o toque, mas adiciona um passo de seleção. Testar depois do piloto. |
| Arrastar cartões | Expansão | Gesto opcional sobre P1; nunca obrigatório. |
| Ordenar o ciclo (qual cartão entra primeiro em Fazendo) | Expansão | Escolha sem certo e errado, com eco na semana 6. Exige ajuste de cena. |
| Observar o quadro da tarde (tocar num cartão adiado) | Expansão | Fala curta de quem pediu o item. Opcional e pulável. |
| Retomada combinada no próprio cartão adiado | Expansão | Leva a ideia da aula de capacidade para dentro do quadro. |
| Mesma pele no planejamento da Saúde | Expansão | Mesma tela com identidade ByeByeFumo. |
| Comparar o primeiro plano com o revisado | Descarte por ora | O jogo guarda só a primeira cobertura, não a primeira seleção. Exigiria estado novo. |
| Cronômetro, pontos por cartão, cartões de meia vaga, quadro de cinco colunas todo móvel, PNG repintado | Descarte | Pressão sem aprendizagem, nova regra de capacidade ou estado pintado. |

## O que existe hoje

### A cena da semana 5

| Momento | O que acontece | Fonte |
| --- | --- | --- |
| Abertura, 9h30, aquário do casarão | Tainá, Otávio e Davi entram; Tainá pergunta quanto cabe em três semanas. | [st_15_gestao.rpy#L6](../../../game/story/rota_startup/st_15_gestao.rpy#L6) |
| PNG do quadro | `show expression "images/artifacts/st_quadro_kanban.png" as st_kanban at artefato_tela` | [st_15_gestao.rpy#L29](../../../game/story/rota_startup/st_15_gestao.rpy#L29) |
| Capacidade narrada | Quatro falas de Tainá: duplicado em Fazendo, Davi sozinho, Otávio dividido, investigação conforme `st_acordo_opcao`, "cabem dois itens". | [st_15_gestao.rpy#L32](../../../game/story/rota_startup/st_15_gestao.rpy#L32) a [#L38](../../../game/story/rota_startup/st_15_gestao.rpy#L38) |
| Origem dos pedidos | Lorena: "de onde veio cada um". | [st_15_gestao.rpy#L46](../../../game/story/rota_startup/st_15_gestao.rpy#L46) |
| Atividade | `call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2)` | [st_15_gestao.rpy#L52](../../../game/story/rota_startup/st_15_gestao.rpy#L52) |
| Registro | `st_registrar_plano` com a primeira cobertura e depois com `_return`. | [st_15_gestao.rpy#L55](../../../game/story/rota_startup/st_15_gestao.rpy#L55) |
| Retorno da Bia | `.feedback_plano`: plano completo, nenhum necessário, sem confirmação, sem recálculo. | [st_15_gestao.rpy#L58](../../../game/story/rota_startup/st_15_gestao.rpy#L58) a [#L81](../../../game/story/rota_startup/st_15_gestao.rpy#L81) |
| Revisão | Menu de uma opção com `ajuda=True` e nova chamada da atividade, em laço até cobrir os dois. | [st_15_gestao.rpy#L85](../../../game/story/rota_startup/st_15_gestao.rpy#L85) a [#L90](../../../game/story/rota_startup/st_15_gestao.rpy#L90) |
| Tarde | Narração fixa do quadro, consulta `artefatos_vivos_tela`, notebook do coworking com o resumo e Tainá lendo os itens do ciclo. | [st_15_gestao.rpy#L216](../../../game/story/rota_startup/st_15_gestao.rpy#L216) a [#L230](../../../game/story/rota_startup/st_15_gestao.rpy#L230) |
| Semana 6 | "Excluir gasto com confirmação" sai de "Pronto para desenvolver" e entra em "Fazendo". | [st_16_codificacao.rpy#L15](../../../game/story/rota_startup/st_16_codificacao.rpy#L15) |

### Dados e estado

| Símbolo | Papel | Fonte |
| --- | --- | --- |
| `ST_PLANO_ITENS` | Quatro cartões: confirmar exclusão, atualizar lista e total, medalhas, compartilhar nas redes. | [estado_startup.rpy#L180](../../../game/story/rota_startup/estado_startup.rpy#L180) |
| `ST_PLANO_NECESSARIOS = [0, 1]` | Índices da necessidade confirmada. | [estado_startup.rpy#L186](../../../game/story/rota_startup/estado_startup.rpy#L186) |
| `st_plano_selecionados`, `st_plano_cobertura`, `st_plano_primeira_cobertura`, `st_plano_completo` | Espelho da rota para cena e conquistas. | [estado_startup.rpy#L66](../../../game/story/rota_startup/estado_startup.rpy#L66) |
| `st_registrar_plano(cobertura)` | Guarda a cobertura, preserva a primeira e chama `decisao("st_d15_plano", ...)`. | [estado_startup.rpy#L226](../../../game/story/rota_startup/estado_startup.rpy#L226) |
| `st_conq_foco` | Exige primeira cobertura 2, métrica adequada, nenhuma orientação antes da primeira conferência. | [estado_startup.rpy#L265](../../../game/story/rota_startup/estado_startup.rpy#L265) |
| `planejamento_sel` | Seleção em edição (índices). Variável de `store`, participa de save e rollback. | [learning_activities.rpy#L18](../../../game/scripts/mechanics/learning_activities.rpy#L18) |
| `planejamentos[pid]` | `selecionados`, `cobertura`, `total`, `primeira_cobertura`, `primeira_com_apoio`. | [learning.rpy#L59](../../../game/logic/learning.rpy#L59) · [planejamento_conferir](../../../game/scripts/mechanics/learning_activities.rpy#L135) |
| `aprendizagem_apoios` | Questões em que a orientação foi aberta. Não participa de rollback. | [learning.rpy#L50](../../../game/logic/learning.rpy#L50) · [aprendizagem_orientar](../../../game/logic/learning.rpy#L64) |
| `decisao(did, adequada)` | Primeira tentativa vale para autonomia; notifica "Adequado" ou "Precisa revisar". | [learning.rpy#L147](../../../game/logic/learning.rpy#L147) |
| `st_gastos_fixture()` | Amostra AL-17, AL-18 (almoço duplicado, R$ 20 cada), LI-04, TR-09. Total R$ 100,00. | [oficina_trocado.rpy#L10](../../../game/logic/oficina_trocado.rpy#L10) |
| `_st_gastos_operar(estado, ...)` | Operações do app sobre um dicionário qualquer, já usadas "em cópia". | [oficina_trocado.rpy#L36](../../../game/logic/oficina_trocado.rpy#L36) |
| `artefato_vivo("startup")` | Deriva `no_ciclo`, `adiados` e casos da bancada de `planejamentos["st_plano"]`. | [artefatos_vivos.rpy#L76](../../../game/logic/artefatos_vivos.rpy#L76) |

### Telas e fluxo

| Peça | Comportamento atual | Fonte |
| --- | --- | --- |
| `label atividade_planejamento` | Zera `planejamento_sel`, chama a tela em laço, confere, permite revisar, termina em `universidade_conversar_plano`. | [learning_activities.rpy#L214](../../../game/scripts/mechanics/learning_activities.rpy#L214) · [zera a seleção](../../../game/scripts/mechanics/learning_activities.rpy#L220) · [conversa da aula](../../../game/scripts/mechanics/learning_activities.rpy#L237) |
| `screen planejamento_quadro` | Duas colunas (candidato e selecionado), contador de vagas numeradas, botão por cartão, "Ver uma orientação", "Conferir este plano"; texto 28 ou 34. | [learning_activities.rpy#L552](../../../game/scripts/mechanics/learning_activities.rpy#L552) · [tamanho](../../../game/scripts/mechanics/learning_activities.rpy#L560) |
| Ids estáveis | `planejamento_item_%d`, `planejamento_resolver`, `planejamento_conferir`, `planejamento_revisar`, `planejamento_concluir`. | [#L622](../../../game/scripts/mechanics/learning_activities.rpy#L622) · [#L667](../../../game/scripts/mechanics/learning_activities.rpy#L667) · [#L673](../../../game/scripts/mechanics/learning_activities.rpy#L673) · [#L655](../../../game/scripts/mechanics/learning_activities.rpy#L655) · [#L660](../../../game/scripts/mechanics/learning_activities.rpy#L660) |
| `screen av_kanban` | Consulta: "Pronto para desenvolver", "Fora deste ciclo", "Evidência da bancada", capacidade e definição de pronto. | [artefatos_vivos.rpy#L63](../../../game/scripts/mechanics/artefatos_vivos.rpy#L63) |
| Notebook do coworking | `coworking_tela_resumo("kanban")` projeta texto no notebook da mesa por homografia. | [coworking_tela.rpy#L48](../../../game/scripts/mechanics/coworking_tela.rpy#L48) · [quadrilátero](../../../game/scripts/mechanics/coworking_tela.rpy#L4) · [projeção](../../../game/scripts/mechanics/coworking_tela.rpy#L85) |
| Consulta no mapa | Nas semanas 6 e 7 o mesmo notebook mostra o quadro. | [conteudos_localidades.rpy#L14](../../../game/scripts/mechanics/conteudos_localidades.rpy#L14) |
| Celular do ônibus | Tela nativa do GranaGo com cabeçalho `miudo_*`, cartão, botão grande e "sem sinal"; pulada em avanço rápido com narração. | [st_03_casa_sem1.rpy#L140](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L140) · [tela](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L159) |
| Pistas | `pista_lembrar` oferece um lembrete opcional antes do menu, sem mexer em autonomia. | [intermissao_fluxo.rpy#L286](../../../game/scripts/mechanics/intermissao_fluxo.rpy#L286) |

### Testes que tocam esta cena

| Teste | O que fixa | Fonte |
| --- | --- | --- |
| `planejamento_calcula_cobertura` | Vagas, bloqueio do terceiro, revisão e cobertura com ids estáveis (pid `rw_plano`). | [atividades.rpy#L120](../../../game/tests/atividades.rpy#L120) |
| `plano_retomada` | Fluxo real com `st_plano`, cliques por id e `K_PAGEDOWN`. | [plano_retomada.rpy#L33](../../../game/tests/plano_retomada.rpy#L33) |
| `conquista_foco_respeita_primeira_tentativa` | Primeira cobertura e apoio antes ou depois. | [revisao_aprendizagem.rpy#L240](../../../game/tests/revisao_aprendizagem.rpy#L240) |
| `kanban_escolhas_ensaios_e_save` | Consulta do quadro com texto maior, ensaio da bancada, save e load. | [artefatos_vivos.rpy#L29](../../../game/tests/artefatos_vivos.rpy#L29) |
| `tela_fisica_segue_escolhas_do_quadro` | Notebook do coworking acompanha a seleção. | [conteudos_localidades.rpy#L74](../../../game/tests/conteudos_localidades.rpy#L74) |
| Autopiloto | Reconhece a tela pelo nome `planejamento_quadro` e pelo `scope` (`pid`, `itens`, `conferido`). | [autopiloto.rpy#L832](../../../game/tests/autopiloto.rpy#L832) · [escolha do plano](../../../game/tests/autopiloto.rpy#L449) |

### Incoerências encontradas

1. **O PNG da manhã contradiz a cena.** Em `st_quadro_kanban.png`, "Gasto duplicado no offline" está em "Pronto para desenvolver", "Importação bancária (investigar)" ocupa "Fazendo", "Medalhas" está em "Revisão" e "Excluir gasto com confirmação" em "Descoberta". Tainá diz que o duplicado está em "Fazendo" e que a importação não ocupa vaga, quando o acordo foi `base_primeiro`. Logo depois o jogador decide adiar medalhas. O mesmo PNG funciona na semana 1, como retrato inicial do quadro. [Semana 1](../../../game/story/rota_startup/st_02_reuniao_ciclo.rpy#L42) · [Semana 5](../../../game/story/rota_startup/st_15_gestao.rpy#L29) · [Uso registrado como ilustrativo](../../guia/produtos-e-artefatos.md#granago)
2. **Nome da coluna.** A narração da tarde fala em "Depois da 1.0" ([#L222](../../../game/story/rota_startup/st_15_gestao.rpy#L222)); a consulta mostra "Fora deste ciclo" ([av_kanban](../../../game/scripts/mechanics/artefatos_vivos.rpy#L63)).
3. **Título do cartão na semana 6.** "Excluir gasto com confirmação" ([st_16#L15](../../../game/story/rota_startup/st_16_codificacao.rpy#L15)) não é o texto do cartão escolhido, "Confirmar a exclusão e manter o gasto se a pessoa cancelar" ([estado_startup.rpy#L181](../../../game/story/rota_startup/estado_startup.rpy#L181)).
4. **Parede "limpa" já cheia.** A semana 2 começa com "A parede de vidro está limpa, esperando" ([st_06#L13](../../../game/story/rota_startup/st_06_classificacao.rpy#L13)), mas `startup_coworking_manha.png` já tem cerca de vinte post-its pintados no vidro à esquerda.
5. **Quadro branco vazio na Saúde.** A semana 4 diz "No quadro branco já aparecem as primeiras caixas" ([scene_14#L14](../../../game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy#L14)), e o quadro de `escritorio_interior_manha_ocupado.png`, na parede da esquerda, está em branco.

Os itens 1 a 3 entram no piloto. Os itens 4 e 5 ficam nos suportes.

## O que preservar

- **A regra pedagógica.** Quatro cartões, duas vagas, dois necessários, conferência explícita, revisão orientada e laço até cobrir a necessidade. A primeira conferência vale para `decisao` e para `st_conq_foco`.
- **O estado único.** Tudo continua passando por `planejamento_sel`, `planejamento_aplicar`, `planejamento_conferir` e `planejamentos["st_plano"]`. O quadro novo é outra apresentação do mesmo estado; não cria colunas guardadas.
- **O contrato da tela.** Nome `planejamento_quadro`, retornos `("add", i)`, `("del", i)`, `("conferir", None)`, `("resolver", ...)`, `"revisar"`, `"concluir"`, e os ids listados acima. Isso mantém o autopiloto e os testes atuais.
- **As falas da Bia.** As três variantes de [#L77](../../../game/story/rota_startup/st_15_gestao.rpy#L77) a [#L81](../../../game/story/rota_startup/st_15_gestao.rpy#L81) têm voz própria ("Égua", "Medalha não paga almoço", "Aí eu volto pro caderno"). O ensaio vem antes delas e encurta só o que passa a ser visto.
- **A consulta posterior.** `artefatos_vivos_tela` com a evidência da bancada separada do plano é o melhor desenho de "o plano reserva trabalho, o ensaio mostra o que foi observado".
- **O PNG na semana 1.** Ele apresenta o quadro e o limite de Fazendo, sem depender da partida.

## Propostas e brainstorm

Cada linha responde a quatro perguntas: para que serve na história, o que o jogador vê mudar, quanto custa e em que classe fica.

| # | Interação | Tipo de agência | Objetivo narrativo | Retorno observável | Custo | Classe |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | Quadro de vagas: tocar no cartão move entre "A decidir" e as duas vagas de "Neste ciclo" | Mexer diretamente | Tainá entrega o plano ao jogador; capacidade deixa de ser uma fala | Vaga preenchida, contador "1 de 2", cartões sem vaga indicados em texto | Médio: uma tela nova chamada de dentro de `planejamento_quadro`, dados de origem dos cartões | Piloto |
| P1a | Post-it da Bia preso no canto do quadro, com a frase da entrevista | Observar ou pular | O pedido da semana 2 volta como lembrete físico | A frase abre e fecha; não seleciona nada | Baixo | Parte de P1 |
| P1b | Pré-quadro durante as falas de Tainá | Observar | Ver o duplicado em Fazendo e as duas vagas acendendo enquanto ela conta | Destaque por fala | Baixo: tela não modal derivada | Parte de P1 |
| P2 | Ensaio no celular da Bia: o jogador toca em Excluir e, conforme o plano, em Cancelar | Ensaio sem punição | Bia mostra o que ainda daria errado | Almoço some sem pergunta, ou total fica em R$ 100,00, ou medalha aparece sem botão de excluir | Médio: tela de celular com estado só da tela, sobre a amostra da bancada | Piloto |
| P3 | Troca direta: com as vagas cheias, tocar num candidato pergunta "Trocar por qual?" | Mexer diretamente | Escolher é dizer não com motivo | Dois cartões trocam de lugar em um gesto | Baixo a médio | Expansão |
| P4 | Arrastar o cartão para a vaga | Mexer diretamente | Mesmo de P1 | Mesmo de P1 | Médio: `Drag`/`DragGroup` com alvo de soltura e acessibilidade paralela | Expansão |
| P5 | Ordenar o ciclo: qual cartão o Davi puxa primeiro | Ordenar | Ligar o plano à semana 6 | Na semana 6, o cartão que sai primeiro é o escolhido | Médio: ajuste em st_16 e um campo novo | Expansão |
| P6 | Tocar num cartão adiado no quadro da tarde | Observar ou pular | Quem pediu o extra reage ao adiamento | Fala curta de Vinícius ou Lorena | Baixo | Expansão |
| P7 | Cartão adiado com "Combinar retomada" | Escolher | Levar a ideia da aula de capacidade para o quadro | Etiqueta "Retomar na próxima revisão" no cartão | Baixo: reaproveita `universidade_registrar_operacao` | Expansão |
| P8 | Mesma pele no planejamento da Saúde | Mexer diretamente | Consistência entre rotas | Cartões ByeByeFumo | Baixo depois de P1 | Expansão |
| P9 | Comparar dois quadros, antes e depois da revisão | Comparar | Ver o que mudou no plano | Duas miniaturas lado a lado | Exige guardar a primeira seleção | Descarte por ora |
| P10 | Cronômetro no planejamento | Pressão | Nenhum que a cena precise | Tempo correndo | Baixo | Descarte |
| P11 | Cartões de meia vaga ou esforço variável | Calcular | Realismo de estimativa | Soma de pontos | Alto: muda `capacidade` e a conquista | Descarte |
| P12 | Quadro completo de cinco colunas todo móvel | Mexer | Simular ferramenta real | Muitos movimentos sem consequência | Alto | Descarte |
| P13 | Repintar o PNG com o estado da semana 5 | Ver | Corrigir a imagem | Imagem certa só para um caminho | Baixo, mas congela estado na arte | Descarte |

**Por que esses descartes.** P9 depende de um dado que não existe: `planejamentos[pid]` guarda `primeira_cobertura`, não a primeira seleção. Criar esse campo afeta também a Saúde e não acrescenta decisão. P10 e P11 trocam o assunto da cena (prioridade por necessidade confirmada) por pressa ou aritmética. P12 dilui a única escolha que importa. P13 contraria a regra do guia de produtos de que dados da partida pertencem à UI nativa.

**Por que P1 e P2 juntos.** P1 dá agência na montagem; P2 dá agência na consequência. Hoje a consequência chega por mensagem. Com P2, o jogador repete o gesto da Bia e vê o efeito antes de ler a reação dela. Isso tira a sensação de "três alternativas e uma certa": não há opção certa a escolher, há um plano que se testa.

## Piloto P1 · Quadro de vagas do GranaGo

### Batida a batida

| Batida | Entrada | Ação do jogador | Resposta | Saída |
| --- | --- | --- | --- | --- |
| 1. Pré-quadro | Depois de "Bora começar pelo que dói" ([#L22](../../../game/story/rota_startup/st_15_gestao.rpy#L22)), personagens saem como hoje | Avança as falas | O quadro nativo aparece sem botões. Cada fala de Tainá destaca uma parte: o cartão em Fazendo, o cartão da investigação ou do protótipo, as duas vagas | Lorena fala da origem; a linha de origem aparece em cada cartão |
| 2. Montagem | Tainá: "Monta o plano. Duas vagas." | Toca num cartão de "A decidir" ou foca e aperta Enter | O cartão ocupa a primeira vaga livre e o contador passa a "1 de 2 vagas". Com duas vagas ocupadas, os candidatos mostram "Sem vaga · retire um cartão do ciclo" | "Conferir este plano" fica disponível |
| 3. Ajuda opcional | Post-it amarelo da Bia no canto | Abre o post-it | A frase da entrevista aparece; nada é marcado | O jogador fecha e continua |
| 4. Orientação | Botão "Ver uma orientação", igual ao atual | Abre a orientação | Texto atual de solução possível; marca apoio como hoje | Igual ao atual |
| 5. Conferência | Duas vagas cheias | "Conferir este plano" | A coluna "A decidir" vira "Depois da 1.0" com os cartões que ficaram fora; painel de cobertura como hoje | "Revisar" volta à batida 2; "Continuar" segue para P2 ou para a resposta positiva |
| 6. Revisão | Depois do ensaio e da fala da Bia | Menu atual de uma opção | O quadro reabre **com o plano anterior no lugar** | O jogador move um cartão em vez de remontar tudo |
| 7. Tarde | 15h40, coworking | Avança | O PNG não volta; a consulta e o notebook já mostram o par confirmado | Tainá lê os itens, como hoje |

O que muda no texto da manhã é pouco: Tainá deixa de recitar onde cada cartão foi parar e passa a apontar.

### Texto de exemplo

Manhã, com o pré-quadro (substitui [#L29](../../../game/story/rota_startup/st_15_gestao.rpy#L29) a [#L38](../../../game/story/rota_startup/st_15_gestao.rpy#L38)):

```text
st_mentora neutral  "Esse é o quadro de hoje."
    [destaque: Fazendo · "Gasto duplicado no modo avião" · Davi]
st_mentora          "O duplicado já está em Fazendo, com o id único que o Davi montou na fila."
  se st_acordo_opcao == "investigar_agora":
    [cartão cinza em Fazendo: "Investigação Open Finance · Otávio · uma semana"]
    st_mentora      "E, pelo acordo da semana passada, uma semana do Otávio vai inteira para a investigação."
  senão:
    [nota pequena fora das colunas: "Protótipo do consentimento · uma tarde · sem dados reais"]
    st_mentora      "A importação ficou como investigação. O protótipo do consentimento é coisa de uma tarde."
    [as duas vagas acendem: "Vaga 1 · livre", "Vaga 2 · livre"]
st_mentora          "Fazendo a conta com honestidade: cabem dois. E tem quatro pedidos na mesa."
st_qualidade neutral "Primeiro, os quatro pedidos. Segundo, de onde veio cada um."
    [a linha "Origem" aparece nos quatro cartões]
st_mentora thinking "[player_name], monta o plano. Duas vagas. Depois a gente confere junto."
```

Origem dos cartões, em dados novos ao lado de `ST_PLANO_ITENS` (só leitura, traduzível):

| Índice | Cartão | Linha de origem |
| --- | --- | --- |
| 0 | Confirmar a exclusão e manter o gasto se a pessoa cancelar | Entrevista com a Bia · avaliações da loja |
| 1 | Atualizar a lista e recalcular o total após excluir ou sincronizar | Incidente do ônibus · avaliações da loja |
| 2 | Medalhas por frequência de uso | Proposta do Vinícius na entrevista |
| 3 | Compartilhar resumo de gastos nas redes sociais | Ideia de reunião · sem relato de estudante |

As origens vêm da própria rota: o almoço duplicado e "apagar sem medo" ([st_05#L68](../../../game/story/rota_startup/st_05_entrevista.rpy#L68), [#L89](../../../game/story/rota_startup/st_05_entrevista.rpy#L89)), o lanche do ônibus ([st_03#L140](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L140)) e as medalhas de Vinícius ([st_05#L123](../../../game/story/rota_startup/st_05_entrevista.rpy#L123)). Lorena já diz isso em voz alta; o cartão só mantém a informação à vista. Ela não indica a resposta: o jogador ainda precisa ligar "o que a Bia confirmou" ao cartão.

Post-it da Bia (ajuda sem resposta):

```text
Post-it amarelo · "Bia, na entrevista"
"Naquela hora? Apagar o almoço repetido, sem medo de apagar o certo.
 E ver o total voltar ao normal."
[Fechar]
```

A frase é de [st_05#L89](../../../game/story/rota_startup/st_05_entrevista.rpy#L89). Ela descreve a necessidade, não os cartões. Fica no mesmo nível de uma pista de intervalo: não chama `aprendizagem_orientar` e não muda `primeira_com_apoio`. Essa é uma decisão de design desta frente; se a coordenação preferir contar como apoio, basta chamar `aprendizagem_orientar("st_d15_plano")` ao abrir, e o teste da conquista cobre a mudança.

### Tela em 1920×1080

```text
┌──────────────────────────────────────────────────────────────────────────────────────────┐ y 40
│ [ícone] GranaGo · Quadro do ciclo · semana 5          Vagas do ciclo  [■ 1][□ 2]  1 de 2  │
├───────────────┬──────────────────────────────────────┬───────────────────────────────────┤ y 150
│ FAZENDO       │ A DECIDIR                            │ NESTE CICLO · 2 vagas             │
│ ┌───────────┐ │ ┌──────────────────────────────────┐ │ ┌───────────────────────────────┐ │
│ │Gasto dupl.│ │ │ ITEM 01                          │ │ │ VAGA 1                        │ │
│ │no modo    │ │ │ Confirmar a exclusão e manter o  │ │ │ Atualizar a lista e recalcular│ │
│ │avião      │ │ │ gasto se a pessoa cancelar       │ │ │ o total após excluir...       │ │
│ │Davi · já  │ │ │ Origem: entrevista com a Bia ·   │ │ │ Origem: incidente do ônibus   │ │
│ │fora das   │ │ │ avaliações da loja               │ │ │           [Tirar do ciclo]    │ │
│ │vagas      │ │ │                     [Mover →]    │ │ └───────────────────────────────┘ │
│ └───────────┘ │ └──────────────────────────────────┘ │ ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐ │
│               │  ITEM 03 · Medalhas ...   [Mover →]  │   VAGA 2 · livre                  │
│               │  ITEM 04 · Compartilhar ...[Mover →] │ └ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘ │
│  ┌─────────┐  │                                      │                                   │
│  │post-it  │  │                                      │                                   │
│  │da Bia   │  │                                      │                                   │
│  └─────────┘  │                                      │                                   │
├───────────────┴──────────────────────────────────────┴───────────────────────────────────┤ y 860
│ Preencha as duas vagas para conferir.     [Ver uma orientação]   [Conferir este plano]    │
└──────────────────────────────────────────────────────────────────────────────────────────┘ y 1040
```

- Painel 1800×1000 centrado, como o atual, com fundo `#101f24d9` por trás para manter o aquário visível nas bordas.
- Cabeçalho com `use produto_assinatura("startup", _("Quadro do ciclo · semana 5"), tam)` e o medidor de vagas. O medidor repete a gramática da folha de capacidade da faculdade: vagas como blocos e texto ao lado ([universidade.rpy#L216](../../../game/scripts/mechanics/universidade.rpy#L216)).
- Colunas: Fazendo 300 px, A decidir 700 px, Neste ciclo 700 px, com 26 px entre elas.
- Cartões com estilo `miudo_cartao` sobre `miudo_documento`; papel `#f7f5ff`, tinta `#241b3d`, seleção `#c9f27a` ([tokens do GranaGo](../../guia/produtos-e-artefatos.md#tokens-e-tipografia)). Estado sempre em texto: "Vaga 1", "livre", "Sem vaga", "Depois da 1.0". A cor só reforça.
- Vaga livre: contorno tracejado e "livre". Vaga ocupada: cartão inteiro e botão "Tirar do ciclo".
- Barra inferior com instrução e os dois botões atuais, nos mesmos ids.
- Depois da conferência, a barra inferior vira o painel de cobertura atual (164 px de altura) e o cabeçalho de "A decidir" passa a "Depois da 1.0".

### Variante small (celular)

O layout virtual segue 1920×1080, mas o texto base do celular é maior e o dedo precisa de alvos maiores.

```text
┌─────────────────────────────────────────────────────────────┐
│ GranaGo · Quadro do ciclo        Vagas [■][□] 1 de 2         │
│ Fazendo: Gasto duplicado no modo avião · Davi   [post-it]    │
├──────────────────────────────┬──────────────────────────────┤
│ A DECIDIR  (rola)            │ NESTE CICLO                  │
│ ┌──────────────────────────┐ │ ┌──────────────────────────┐ │
│ │ Confirmar a exclusão...  │ │ │ VAGA 1 · Atualizar a     │ │
│ │ Origem: entrevista...    │ │ │ lista...                 │ │
│ │          [ Mover → ]     │ │ │        [ Tirar ]         │ │
│ └──────────────────────────┘ │ └──────────────────────────┘ │
│ ...                          │ VAGA 2 · livre               │
├──────────────────────────────┴──────────────────────────────┤
│ [Ver uma orientação]                  [Conferir este plano] │
└─────────────────────────────────────────────────────────────┘
```

- Fazendo vira uma faixa de uma linha no topo; o post-it vira botão nessa faixa.
- Duas colunas em vez de três. Só "A decidir" rola; "Neste ciclo" fica fixa, para o resultado de cada toque estar sempre à vista.
- Botões com pelo menos 96 px virtuais de altura e o cartão inteiro como área de toque.
- A tela usa `renpy.variant("small")` em Python, como já faz o editor de toque ([teclado_toque.rpy#L123](../../../game/scripts/mechanics/teclado_toque.rpy#L123)). O texto cresce com `tamanho_texto_maior`, a mesma regra do resto do jogo ([screens.rpy#L22](../../../game/screens.rpy#L22)).

### Toque, teclado e foco

- O cartão inteiro é um `button` com `alt` descritivo: "Confirmar a exclusão e manter o gasto se a pessoa cancelar. Origem: entrevista com a Bia. A decidir. Mover para o ciclo". Ao ocupar uma vaga: "Vaga 1 de 2. Tirar do ciclo".
- A ação é o mesmo `Return(("add", i))` ou `Return(("del", i))` de hoje, com o mesmo `id ("planejamento_item_%d" % i)`.
- Ordem de foco: post-it, candidatos de cima para baixo, vagas, "Ver uma orientação", "Conferir". `default_focus` no primeiro candidato. Setas movem o foco entre botões; Enter ou espaço ativam.
- Alt+setas continuam rolando os candidatos; Page Up e Page Down continuam valendo, como no teste de retomada.
- Esc abre o menu do jogo, como hoje. O post-it fecha com Esc antes de chegar ao menu.
- Sem vaga: o candidato fica `sensitive False` e mostra "Sem vaga · retire um cartão do ciclo". O medidor também diz "2 de 2 · cheio". Ninguém precisa adivinhar por que o toque não respondeu.

### Texto maior

- `tam = 34 if texto_maior_ativo() else 28`, como na tela atual. Título do cartão em `tam`, origem em `tam - 6`, rótulos de coluna em `tam - 2`.
- Com texto maior, o título do cartão pode ocupar quatro linhas na coluna de 700 px. A coluna "A decidir" rola; "Neste ciclo" tem duas vagas e cabe sem rolagem. Conferir com o cartão mais longo, o item 1.
- No celular, o texto maior segue `tamanho_texto_maior(base, maior)`.

### Movimento reduzido

- Ligado quando `persistent.vida_movimento` é falso ou `_preferences.transitions == 0`, a mesma regra de `hud_movimento()` ([hud_faixa.rpy#L75](../../../game/scripts/mechanics/hud_faixa.rpy#L75)) e de `cg_transicao()` ([cgs.rpy#L30](../../../game/scripts/mechanics/cgs.rpy#L30)).
- Com movimento: o cartão desliza 0,18 s até a vaga e o destaque do pré-quadro aparece com `easein` curto.
- Sem movimento: o cartão troca de lugar na hora, e o destaque é contorno fixo com o rótulo "◆ agora". A informação é a mesma.

### Voltar e pular

- O quadro é `call screen`; o avanço rápido para nele, como hoje.
- O pré-quadro é `show screen` não modal. Some com `hide screen` antes da chamada da atividade e acompanha o rollback como qualquer `show screen`.
- Ao usar rollback, o quadro deve mostrar a seleção restaurada pelo `store`. O desenho do quadro não registra decisão. Se o jogador passar novamente pelo ponto de conferência, vale a regra de primeira tentativa do estado restaurado.
- "Revisar os itens escolhidos" continua disponível depois de conferir.

### Revisão com o plano anterior

Hoje a segunda chamada da atividade começa vazia ([#L220](../../../game/scripts/mechanics/learning_activities.rpy#L220)). Num quadro, isso parece apagar o trabalho do jogador. A proposta é um parâmetro opcional:

```text
label atividade_planejamento(pid, itens, necessarios, capacidade=2, retomar=False):
    $ planejamento_sel = list(planejamentos[pid]["selecionados"]) if retomar and pid in planejamentos else []
```

Só a chamada de revisão da st_15 ([#L88](../../../game/story/rota_startup/st_15_gestao.rpy#L88)) passa `retomar=True`. Na implementação, conferir se a seleção restaurada usa índices válidos, sem duplicatas e dentro da capacidade. Quando o save não trouxer uma seleção reaproveitável, abrir vazio. A Saúde e o Compasso continuam com o comportamento padrão. O ensaio da Bia mostra o sintoma, e o jogador decide qual cartão trocar.

## Piloto P2 · Ensaio no celular da Bia

### Batida a batida

| Batida | Entrada | Ação do jogador | Resposta | Saída |
| --- | --- | --- | --- | --- |
| 1. Aviso | Cobertura menor que 2. Tainá: "Antes de fechar, deixa eu mostrar pra quem vai usar." ([#L72](../../../game/story/rota_startup/st_15_gestao.rpy#L72)) | Avança | `mensagem_recebida_entrada("st_estudante")` como hoje; o celular abre no centro | Lista com AL-17, AL-18, LI-04, TR-09 e total R$ 100,00 |
| 2. Gesto da Bia | Linha de instrução: "Faça o que a Bia faria com o almoço repetido." | Toca no almoço AL-18 | Conforme o plano (tabela abaixo) | Botão do próximo gesto, quando houver |
| 3. Desistir | Quando o plano tem confirmação | Toca em "Cancelar" | O almoço fica e o total continua igual | — |
| 4. Fecho | Resultado visível no celular, com uma tarja de texto | "Fechar o celular" | O celular fecha | A fala atual da Bia, já sem repetir o que foi visto |

### Ramificações

| Plano conferido | O que o celular mostra | Tarja | Fala da Bia depois (hoje, encurtada) |
| --- | --- | --- | --- |
| Cobertura 0 (medalhas e redes) | Faixa "Medalha: 3 dias seguidos!" sobre a lista. Tocar ou segurar AL-18 não abre nada. Total R$ 100,00 | "Sem opção de excluir. O almoço continua duas vezes." | "Medalha e post nas redes? Égua. Medalha não paga almoço." ([#L77](../../../game/story/rota_startup/st_15_gestao.rpy#L77)) |
| Sem o cartão 0 (sem confirmação) | Tocar em Excluir remove AL-18 na hora. Total R$ 80,00. Não há Cancelar | "Saiu sem perguntar. Se fosse o almoço certo, não teria volta." | "E se eu tocar em Excluir sem querer? ... Aí eu volto pro caderno." ([#L79](../../../game/story/rota_startup/st_15_gestao.rpy#L79)) |
| Sem o cartão 1 (sem recálculo) | Tocar em Excluir abre "Excluir almoço de R$ 20?"; Cancelar mantém; Confirmar tira a linha. O total segue R$ 100,00 com a etiqueta "não atualizado" | "A linha saiu. O total não mudou." | "Consigo apagar, mas o total não muda? ... Aí não adianta nada." ([#L81](../../../game/story/rota_startup/st_15_gestao.rpy#L81)) |
| Cobertura 2 | Opcional, no ramo positivo: pergunta, Cancelar mantém, Confirmar leva a R$ 80,00 | "Cancelou: ficou. Confirmou: R$ 80,00." | "Isso! Se eu desistir de excluir, o gasto fica..." ([#L68](../../../game/story/rota_startup/st_15_gestao.rpy#L68)) |

O ramo positivo pode ficar sem ensaio no piloto. Ele já tem fala boa e o objetivo de P2 é mostrar o que faltou. Se o teste com jogadores pedir simetria, o ramo usa a mesma tela.

O ensaio mostra o **sintoma**, não a correção da semana 6. Não usa os nomes de patch da bancada ("abrir", "confirmar") nem o botão Desfazer. Assim a oficina da st_16 continua sendo o lugar de descobrir como corrigir.

### Texto de exemplo

```text
st_mentora serious  "Antes de fechar, deixa eu mostrar pra quem vai usar."
(mensagem de Bia chega; o celular abre)
[instrução]  "Faça o que a Bia faria com o almoço repetido."
[jogador toca em "Almoço · mesmo recibo C-071 · R$ 20,00"]
[celular, plano sem confirmação]  linha some; total R$ 80,00
[tarja]  "Saiu sem perguntar. Se fosse o almoço certo, não teria volta."
[Fechar o celular]
st_estudante (mensagem) "E se eu tocar em Excluir sem querer? Aí eu volto pro caderno."
st_mentora serious  "Viu? Cada vaga que foi para um extra tirou uma parte do que a Bia confirmou."
```

### Tela em 1920×1080

```text
                     ┌──────────────────────────────┐
                     │ GranaGo                  4G  │  cabeçalho miudo_cabecalho
                     ├──────────────────────────────┤
                     │ Total do mês                 │
                     │ R$ 100,00                    │  muda para R$ 80,00 ou "não atualizado"
                     │ Almoço · recibo C-071  20,00 │
                     │ Almoço · mesmo recibo  20,00 │ ← alvo do toque
                     │ Livros                 40,00 │
                     │ Transporte             20,00 │
                     │ [ Excluir ] [ Cancelar ]     │  só os botões que o plano permite
                     └──────────────────────────────┘
  ┌──────────────────────────────────────────────────────────────────────────┐
  │ Saiu sem perguntar. Se fosse o almoço certo, não teria volta.            │  tarja
  └──────────────────────────────────────────────────────────────────────────┘
                     [ Fechar o celular ]   [ Pular ensaio ]
```

- Celular de 600 px de largura, igual ao do ônibus, centrado acima da caixa de diálogo. Mesmos estilos `miudo_cabecalho`, `miudo_documento`, `miudo_cartao`, `st_app_titulo` e `st_app_texto` ([st_03#L159](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L159)).
- Retrato remoto da Bia continua no canto da fala, como em `retrato_remoto`.
- Tarja abaixo do celular, em texto, com `id` próprio para teste.
- Variante small: o celular ocupa 70% da altura, tarja e botões abaixo, sem rolagem.

### Interação e acessibilidade

- Toque, clique ou Enter na linha AL-18. `default_focus` na linha. Os botões que aparecem depois recebem o foco.
- `key "dismiss"` não avança o ensaio sozinho; o jogador precisa tocar na linha. "Pular ensaio" está sempre visível e fecha mostrando a tarja do resultado.
- Avanço rápido: se `renpy.is_skipping()`, o ensaio não abre e uma narração de uma linha descreve o resultado, como no ônibus ([st_03#L143](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L143)).
- Texto maior: `tam = 32 if texto_maior_ativo() else 26`, como no celular do ônibus. A tarja usa `tam + 2`.
- Movimento reduzido: a linha some sem animação e o total troca sem contagem. Com movimento, a linha esmaece em 0,2 s e o total pisca uma vez.

## Estado, saves e rollback

| Item | Leitura | Escrita | Persistência |
| --- | --- | --- | --- |
| `ST_PLANO_ITENS`, `ST_PLANO_NECESSARIOS` | P1, P2 | Nenhuma | Constantes |
| `ST_PLANO_ORIGENS` (novo) | P1 | Nenhuma | Constante em `init python`, ao lado de `ST_PLANO_ITENS`; traduzível; fora do save |
| `planejamento_sel` | P1 | Só por `planejamento_aplicar`, como hoje | `store`, salva e participa de rollback |
| `planejamento_resultado`, `planejamentos["st_plano"]` | P1 conferido, P2 | Só por `planejamento_conferir` | Como hoje |
| `aprendizagem_apoios` | P1 | Só por "Ver uma orientação" | Como hoje |
| `st_acordo_opcao` | Pré-quadro | Nenhuma | Como hoje |
| Amostra do celular | P2 | Cópia local de `st_gastos_fixture()` em `default` da tela | Nada no `store`; some ao fechar, no load e no rollback |
| Post-it aberto, destaque do pré-quadro | P1 | `default` da tela | Nada no `store` |

**Saves antigos.** Nenhum `default` novo. Um save feito com o quadro aberto carrega na tela nova, com a mesma seleção, porque o nome da tela e o `scope` continuam iguais e a tela já chama `renpy.retain_after_load`. Um save com o celular aberto volta ao celular inicial, sem resultado gravado.

**Rollback.** Voltar para antes da conferência mostra o quadro com a seleção daquele momento. Verificar o estado da tentativa e da conquista no ponto restaurado, conforme a semântica atual do jogo. O ensaio não grava decisões.

**Primeira cobertura e conquista.** Nada muda no cálculo. A tela nova só emite os mesmos retornos; `planejamento_conferir` grava `primeira_cobertura` e `primeira_com_apoio`; a st_15 chama `st_registrar_plano` duas vezes, como hoje; `st_checar_conquistas` decide `st_conq_foco`.

## O que precisa mudar

| Arquivo | Mudança | Dono |
| --- | --- | --- |
| `game/scripts/mechanics/kanban_granago.rpy` (novo) | `screen planejamento_kanban_granago`, `screen st_kanban_previa` (não modal), `screen st_kanban_ensaio_bia` e funções puras do ensaio sobre cópia | Exclusivo desta frente |
| `game/scripts/mechanics/learning_activities.rpy` | Dentro de `planejamento_quadro`, `if pid == "st_plano": use planejamento_kanban_granago(...)`; parâmetro `retomar` no label | Compartilhado com a Saúde e com quem mexer em atividades |
| `game/story/rota_startup/estado_startup.rpy` | `ST_PLANO_ORIGENS` ao lado de `ST_PLANO_ITENS` | Compartilhado com outras frentes da Startup |
| `game/story/rota_startup/st_15_gestao.rpy` | Linhas 24 a 92 e 216 a 230: pré-quadro no lugar do PNG, falas encurtadas, chamada do ensaio, `retomar=True` | Compartilhado; o painel de métricas ([#L150](../../../game/story/rota_startup/st_15_gestao.rpy#L150)) fica com a frente de telas e celular |
| `game/scripts/mechanics/artefatos_vivos.rpy` | Rótulo "Fora deste ciclo" alinhado a "Depois da 1.0" em `av_kanban` | Compartilhado com quem cuida da consulta |
| `game/story/rota_startup/st_16_codificacao.rpy` | Título do cartão em [#L15](../../../game/story/rota_startup/st_16_codificacao.rpy#L15) igual a `ST_PLANO_ITENS[0]` | Compartilhado |
| `game/tests/kanban_granago.rpy` (novo) | Casos abaixo | Exclusivo desta frente |
| `game/images/artifacts/st_quadro_kanban.png` | Sem mudança; segue na semana 1 | Compartilhado |

Arquivos que esta frente **não** deve editar, porque outras frentes provavelmente vão mexer: telas de celular genéricas, `reacoes_visuais.rpy`, `cinema_projecao.rpy`, cenas de favores, `co_*` e cenas da Saúde fora de `scene_14`.

## Como reproduzir e validar

Reproduzir o estado atual:

1. Partida nova, rota Startup, até a semana 5 (ou o autopiloto com `RW_AUTOPILOTO_FORCAR` apontando a st_15).
2. Na manhã, conferir o PNG e as falas de capacidade. Montar o plano com medalhas e redes, conferir, ler a Bia, revisar.
3. À tarde, abrir a consulta e comparar com a narração de [#L222](../../../game/story/rota_startup/st_15_gestao.rpy#L222).

Validar o piloto:

- Lint sem avisos e todos os testes, pelo comando do `CLAUDE.md`, com `--savedir` apontando para `.test-saves`.
- Testes atuais que precisam continuar passando sem edição: `planejamento_calcula_cobertura`, `plano_retomada`, `conquista_foco_respeita_primeira_tentativa`, `kanban_escolhas_ensaios_e_save`, `tela_fisica_segue_escolhas_do_quadro`.
- `powershell -File game/tests/autopiloto.ps1` nos modos primeira, última e aleatório; o relatório JSON deve registrar as mesmas coberturas da versão atual.
- Casos novos em `kanban_granago.rpy`:
  - mover por teclado (foco no cartão e Enter) e por clique, com `texto_maior` falso e verdadeiro e captura em cada estado;
  - terceiro cartão bloqueado com o texto "Sem vaga";
  - post-it aberto não altera `aprendizagem_apoios` nem `primeira_com_apoio`, e `st_conq_foco` continua possível;
  - para cada ramo do ensaio, `planejamentos`, `st_oficina_gastos` e `aprendizagem` iguais antes e depois, e a tarja com o texto esperado;
  - `retomar=True` reabre com a seleção anterior; sem o parâmetro, começa vazio;
  - save com o quadro aberto e load: mesma seleção; save com o celular aberto e load: celular no estado inicial;
  - avanço rápido não abre o ensaio e mostra a narração.
- Toque no navegador: estender `tools/verificar-toque-web.cjs` com os ids do quadro e do celular ([script existente](../../../tools/verificar-toque-web.cjs)).
- Teste com uma pessoa estreante, como pede o documento geral: perguntar o que ficou de fora, por quê, e o que a Bia viu. Observar se procura onde arrastar e se o post-it é lido como resposta pronta.

## Reuso e arte

| Necessidade | Reuso | Atributo real | Arte nova? |
| --- | --- | --- | --- |
| Tainá na manhã | `st_mentora neutral`, `thinking`, `serious` | Arquivos próprios em `images/characters/st_mentora/` | Não. Evitar `positive`, que é alias de `neutral` |
| Lorena | `st_qualidade neutral`, `thinking`, `serious`, `positive` | `lorena_original_*.png` | Não |
| Davi e Otávio | `st_mobile` e `st_techlead` em `neutral`, `thinking`, `serious` | Arquivos próprios | Não |
| Bia remota | `st_estudante portrait at retrato_remoto` | `bia_portrait.png` | Não |
| Fundo da manhã | `bg casarao_reuniao_dia` | `bg_cobrir(..., largura=1672, altura=941)` em [cenarios_novos.rpy#L5](../../../game/data/cenarios_novos.rpy#L5) | Não |
| Fundo da tarde | `bg startup_coworking_tarde` | [backgrounds.rpy#L57](../../../game/data/backgrounds.rpy#L57) | Não |
| Marca | `images/brands/granago_icon.png` via `produto_assinatura` | [produtos.rpy#L119](../../../game/ui/styles/produtos.rpy#L119) | Não |
| Celular | Estilos do celular do ônibus | `miudo_*`, `st_app_*` | Não |
| Quadro | UI nativa | — | Não. O PNG fica só na semana 1 |

Os dois pilotos não precisam de imagem nova. Toda informação que muda com a partida fica no Ren'Py.

## Suportes

Os suportes não pedem decisão do jogador. Servem para que os quadros pareçam do lugar e para que a semana 5 tenha antecedentes.

### Post-its na triagem (Startup, semana 2)

- **Onde.** [st_06_classificacao.rpy#L13](../../../game/story/rota_startup/st_06_classificacao.rpy#L13) a [#L124](../../../game/story/rota_startup/st_06_classificacao.rpy#L124), e a foto da parede em [#L191](../../../game/story/rota_startup/st_06_classificacao.rpy#L191).
- **O que se vê.** Uma faixa não modal no alto mostra as quatro colunas de Tainá: Funcional, Não funcional, Restrição, Ideia a validar. Depois de cada menu, o post-it discutido aparece na coluna correta, já com a medida quando houver ("até 2 segundos em 95% das vezes"). Na foto do fim da cena, o post-it "Excluir um gasto lançado por engano, com confirmação" ganha um alfinete: é ele que volta como post-it da Bia na semana 5.
- **Estado.** Só leitura das decisões já registradas (`st_decisoes`), sem novo campo. O post-it aparece depois da revisão, nunca mostra a primeira resposta errada como certa.
- **Incoerência do fundo.** O fundo da manhã já tem post-its pintados. Primeiro passo, sem arte: trocar a fala para "A parede de vidro ainda tem post-its de outro projeto. Tainá abre espaço numa faixa." Só gerar a variante sem post-its se a faixa nativa for projetada no vidro (prompt opcional abaixo).
- **Custo.** Baixo para a faixa; médio se projetar no vidro.
- **Expansão possível.** Tocar no post-it para escolher a coluna, em vez do menu, mantendo a revisão orientada. Fica para depois do piloto do Kanban, porque repete o mesmo padrão de "uma coluna certa".

### Quadro branco da arquitetura (Saúde, semana 4)

- **Onde.** [scene_14_discussao_arquitetura.rpy#L14](../../../game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy#L14), [#L33](../../../game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy#L33) e a projeção do notebook em [#L96](../../../game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy#L96).
- **O que se vê.** O quadro branco da parede esquerda de `escritorio_interior_manha_ocupado` recebe, por projeção em perspectiva, três caixas e setas desenhadas no Ren'Py: cadastro, prontuário, escalas, relatórios. Na linha 96, o esboço do jogador passa a ocupar o quadro, com a ficha de teste fictícia percorrendo o caminho.
- **Reuso.** `localidade_material_projetado(material, quad, tamanho)` já faz a homografia ([coworking_tela.rpy#L85](../../../game/scripts/mechanics/coworking_tela.rpy#L85)). Só falta medir o quadrilátero do quadro.
- **Custo.** Baixo. Sem arte nova.

### Folha de capacidade da faculdade

- **Onde.** [universidade.rpy#L216](../../../game/scripts/mechanics/universidade.rpy#L216), com cartões em [data/universidade.rpy#L76](../../../game/data/universidade.rpy#L76).
- **O que já faz bem.** Cartões clicáveis, régua de 90 minutos, linha vermelha do prazo, minutos livres ou excedentes em texto, `alt` completo por cartão. É o precedente de manipulação direta de capacidade no jogo.
- **Ligação com a semana 5.** A conversa de retomada `universidade_conversar_plano` já roda ao fechar o quadro ([logic/universidade.rpy#L430](../../../game/logic/universidade.rpy#L430)) e lista os cartões não escolhidos ([#L369](../../../game/logic/universidade.rpy#L369)).
- **Uso aqui.** P1 empresta a gramática da régua no medidor de vagas. A expansão P7 coloca "Combinar retomada" no cartão adiado e chama a mesma operação.
- **Preservar.** A folha continua como está.

### Luz de projeção no aquário e no coworking

- **Onde.** Manhã em `casarao_reuniao_dia`, que tem um quadro branco vazio na parede do fundo. Tarde em `startup_coworking_tarde`, com o notebook já usado pela projeção ([coworking_tela.rpy#L4](../../../game/scripts/mechanics/coworking_tela.rpy#L4)).
- **O que se vê.** Enquanto Tainá fala no pré-quadro, o quadro branco do fundo recebe um retângulo de luz fria e uma versão em miniatura do quadro nativo projetada em perspectiva. Ao abrir a atividade, a tela cheia assume. À tarde, o notebook da mesa ganha um brilho suave na tela e na madeira à frente.
- **Como.** Material nativo pela mesma homografia, com `tamanho=(1672, 941)` para o fundo do aquário. Brilho com textura pequena gerada por código, aplicada uma vez, sem recálculo por quadro.
- **Movimento reduzido.** Luz estática nos dois modos. Nada pisca.
- **Custo.** Baixo a médio. Pode ser cortada sem afetar P1 e P2.

## Expansões, em mais detalhe

| Expansão | Como funcionaria | O que precisa | Quando |
| --- | --- | --- | --- |
| P3. Troca direta | Com as vagas cheias, tocar num candidato abre duas opções: "Trocar por Vaga 1" e "Trocar por Vaga 2". Devolve `("del", j)` e depois `("add", i)` | Variável de tela para o candidato pendente | Se o teste mostrar hesitação em "retire primeiro" |
| P4. Arrastar | `Drag` por cartão e `DragGroup` com as vagas como alvo. Soltar fora devolve o cartão. O botão Mover continua presente | Tela mais complexa; testes de toque no navegador | Depois de P3, se jogadores procurarem arrastar |
| P5. Ordenar o ciclo | Depois de conferir com cobertura 2, uma pergunta opcional: "Qual o Davi puxa primeiro?" Não há certo e errado. Na semana 6, a narração cita o cartão escolhido | Campo novo `st_plano_ordem` com `default`, ajuste em st_16 | Só se a semana 6 ganhar uso real para a ordem |
| P6. Observar o quadro da tarde | No quadro da tarde, tocar em "Medalhas" mostra Vinícius: "Fica pra depois da 1.0. Se os dados pedirem, volta." (eco de [st_02#L112](../../../game/story/rota_startup/st_02_reuniao_ciclo.rpy#L112)) | Botões nos cartões de `av_kanban` em modo `em_cena` | Barato; testar junto com a consulta |
| P7. Retomada no cartão | Se a ideia "renegociar" da aula estiver preparada, o cartão adiado tem "Combinar retomada"; o efeito é o mesmo do menu atual | Botão chamando `universidade_registrar_operacao` | Junto com P6 |
| P8. Saúde | `scene_16` usa a mesma tela com `produto_assinatura("saude", ...)` e origens próprias | Dados de origem da Saúde | Depois do piloto |

## Prompts

Nenhum piloto depende de imagem gerada. Os pedidos abaixo são tarefas de Codex para medir e preparar material por código, mais um prompt opcional de ImageGen.

### Tarefa de Codex 1 · medir quadriláteros (sem gerar imagens)

```text
Contexto: Requirements-Whisper (Ren'Py 8.5.3). A projeção em perspectiva usa
localidade_material_projetado(material, quad, tamanho) em
game/scripts/mechanics/coworking_tela.rpy. O quad são 4 pontos da imagem
original (sentido horário a partir do canto superior esquerdo) e tamanho é o
tamanho original do fundo; bg_cobrir recorta para 16:9 pelo centro.

Tarefa: medir os quadriláteros das superfícies abaixo, na resolução original
de cada arquivo, e registrar num relatório em X:\dev-tmp\requirements-whisper\quadros-medidas\.
1. game/images/bg/casarao_reuniao_dia.png (1672x941): área branca do quadro
   da parede do fundo, por dentro da moldura de alumínio.
2. game/images/bg/escritorio_interior_manha_ocupado.png (1536x1024): área
   branca do quadro na parede esquerda, por dentro da moldura.
3. game/images/bg/startup_coworking_manha.png e startup_coworking_tarde.png
   (1536x1024): faixa do vidro à esquerda onde estão os post-its.

Procedimento: abrir com Pillow, localizar as bordas por contraste e conferir
à mão; gerar uma prévia PNG com o quad desenhado em vermelho e uma com um
material de teste (grade 960x540 com números) projetado pela mesma
homografia de coworking_projecao. Conferir se a grade fica dentro da moldura
em 1920x1080 depois do recorte de bg_cobrir.

Restrições: não editar arquivos do jogo nem imagens originais; não gerar
imagens com IA; não fazer commit. Entregar os quatro quads, as prévias e uma
linha por superfície dizendo se a perspectiva permite leitura de texto (altura
mínima de letra legível em 1920x1080).
```

### Tarefa de Codex 2 · luz de projeção por código (sem gerar imagens)

```text
Contexto: mesmo projeto. Queremos um brilho estático de projetor sobre o
quadro branco de casarao_reuniao_dia e sobre a tela do notebook do coworking.

Tarefa: produzir uma textura pequena (até 256x256, RGBA) com gradiente radial
suave, gerada por Pillow em script versionável em tools/arte/, e um protótipo
Ren'Py que a aplique com Transform(alpha, matrixcolor) sobre o quad medido na
Tarefa 1, atrás dos personagens (mesma regra de coworking_tela_mostrar).

Restrições: sem animação; mesma aparência com "Movimento dos personagens: não"
e com "Transições: desligadas"; nenhuma alteração no fundo original; o brilho
não pode cobrir rostos nem a caixa de diálogo; nada de texto pintado. Entregar
capturas em 1920x1080 com texto normal e texto maior, de manhã e à tarde, em
X:\dev-tmp\requirements-whisper\quadros-luz\.
```

### ImageGen opcional · coworking pela manhã com o vidro limpo

Só vale se o suporte de post-its projetados no vidro for aprovado. A alternativa sem arte é ajustar a fala de [st_06#L13](../../../game/story/rota_startup/st_06_classificacao.rpy#L13).

```text
Referências locais:
- game/images/bg/startup_coworking_manha.png (base exata a reproduzir)
- game/images/bg/startup_coworking_tarde.png (mesma sala, outra luz)
- docs/arte/README.md e tools/arte/estilo_padrao.py (estilo C do jogo)

Pedido: a mesma sala de coworking pela manhã, mesmo enquadramento,
perspectiva, móveis, plantas, janelas em arco, luminárias e luz de sol
diagonal da referência. Única diferença: a parede de vidro à esquerda está
limpa, sem post-its, com reflexos suaves e marcas leves de caneta apagada.

Enquadramento: 1536x1024, horizonte e pontos de fuga idênticos à base, para
que os quads medidos continuem válidos.
Área reservada: a faixa do vidro entre a planta da esquerda e a estante deve
ficar livre de objetos e de brilhos fortes, para receber post-its nativos.
Proibido: texto, números, letras, logotipos, post-its, telas legíveis,
pessoas novas, mudança de horário.
Inspeção: sobrepor à base com 50% de opacidade; móveis e janelas devem
coincidir; o vidro não pode ter manchas que pareçam post-its; conferir em
1920x1080 depois do recorte de bg_cobrir.
```

## Arquivos desta frente e de outras

| Arquivo | Situação |
| --- | --- |
| `docs/design/demonstracoes-visuais/quadros-e-kanban.md` | Exclusivo desta frente (único arquivo editado) |
| `game/scripts/mechanics/kanban_granago.rpy`, `game/tests/kanban_granago.rpy` | Seriam exclusivos desta frente |
| `game/story/rota_startup/st_15_gestao.rpy` | Compartilhado: esta frente fica com o planejamento e a tarde; o painel de métricas é de quem cuidar de telas e celular |
| `game/scripts/mechanics/learning_activities.rpy`, `game/story/rota_startup/estado_startup.rpy` | Compartilhados: mudança pequena e localizada |
| `game/scripts/mechanics/artefatos_vivos.rpy`, `coworking_tela.rpy`, `conteudos_localidades.rpy` | Compartilhados com consulta e projeção |
| `game/story/rota_startup/st_06_classificacao.rpy`, `st_16_codificacao.rpy`, `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy` | Compartilhados; aqui só como suporte |
| Índice de `docs/design/` e o documento geral | Não editados por esta frente |
