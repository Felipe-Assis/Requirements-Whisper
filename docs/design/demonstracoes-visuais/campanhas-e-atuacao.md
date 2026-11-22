# Campanhas e atuação: Saúde, Compasso e o duplicado do GranaGo

Este arquivo detalha uma parte do mapa geral de [demonstrações visuais em cena](../2026-11-22-demonstracoes-visuais-em-cena.md). Cobre três pontos:

- o **espelho entrevista → bancada → entrega** da Saúde;
- a **fila e o ensaio** do Compasso;
- o **fluxo do duplicado** no GranaGo, que fica fora da gestão.

As outras semanas dessas campanhas aparecem como segunda leva, com referência e motivo. O Kanban do GranaGo (semana 5) e os cartões de capacidade da Saúde (semana 5) ficam com a frente de quadros, que é de outro worker.

A referência deste caderno é o checkout em `1fb00535`. Os links de linha e as propostas retratam aquele estado. As [entregas da primeira leva](execucao-primeira-leva.md) e das [levas seguintes](execucao-demais-levas.md) registram o que entrou no jogo e como foi validado.

## Resumo

| Piloto | Momento | Agência nova | O que a pessoa leva da cena |
| --- | --- | --- | --- |
| 1. O mesmo cadastro em três semanas (Saúde) | Semanas 2, 6 e 8 | Tocar na ficha do sistema atual para encontrar o que atrapalha. Prever o cadastro escolhendo entre duas imagens. Reconhecer a queixa da semana 2 na entrega. | “A queixa da doutora virou um passo da bancada e voltou na entrega.” |
| 2. A reversão ensaiada (Compasso) | Semana 5, com eco na semana 8 | Rodar duas reversões numa cópia, sem punição, e ver quais linhas sobrevivem. Notar a filial que não foi lida. | “Vi por que a marca da carga preserva a rotina das 72 h.” |
| 3. A fila de sábado (Compasso) | Semana 8, retrospectiva opcional | Ordenar quatro chamados à mão e ver quem passa do prazo. | “O desempate decide quem espera. A VPN do Wellington estourou o prazo por causa dele.” |
| 4. O fluxo do duplicado (GranaGo) | Semana 4 | Cortar a rede em um ponto do caminho e testar três correções contra três situações. | “O duplicado nasce quando a resposta se perde, e só o id do celular resolve sem criar outro erro.” |

Há também três correções de coerência, que custam pouco e entram na primeira leva. O chamado 48213 aparece com outra pessoa e outro estado na tela fixa do Compasso. As capturas antigas da Saúde mostram nomes, um e-mail e uma instituição real. E a “listagem do módulo” da semana 6 não corresponde ao que a bancada contém. Veja [Correções de coerência](#correções-de-coerência).

## O que existe hoje no checkout

| Lugar | O que acontece | Dado ou símbolo real |
| --- | --- | --- |
| Entrevista da Saúde | As doutoras contam a perda do histórico. Depois, “prático” vira lista de coisas conferíveis, mas só em falas. | [scene_6 L53](../../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy#L53), [L121–L124](../../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy#L121). A sala já tem a projeção `saude_entrevista`, em [materiais_cenas.rpy L9](../../../game/scripts/mechanics/materiais_cenas.rpy#L9). |
| Bancada de cadastro | A pessoa reordena três passos e roda cinco casos fictícios. A ficha F-DEMO-03 entra ou não na cópia. | `SA_CADASTRO_PASSOS`, `SA_CADASTRO_CASOS` e `sa_cadastro_amostra()` em [logic/oficina_saude.rpy L10](../../../game/logic/oficina_saude.rpy#L10), [L33](../../../game/logic/oficina_saude.rpy#L33). Tela em [oficina_saude.rpy L71](../../../game/scripts/mechanics/oficina_saude.rpy#L71). |
| Comparação de duas fichas | César pergunta o que sobra no cadastro. São três alternativas e uma é a adequada. | [evolucao_saude.rpy L13](../../../game/story/act5_implementacao/evolucao_saude.rpy#L13) grava `sa_evo_comparacao` por [sa_evo_registrar_comparacao](../../../game/logic/evolucao_saude.rpy#L47). |
| Entrega da Saúde | Painel com a cópia demonstrada, reação das doutoras e o fechamento falado. | [scene_21 L65](../../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy#L65), [L124](../../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy#L124), [sa_evo_fechamento](../../../game/logic/evolucao_saude.rpy#L103), [projeto_avaliar](../../../game/logic/avaliacao_projeto.rpy#L15). |
| Registro do ensaio no Compasso | Menu “O que você abre no registro?” com três textos longos, depois a escolha da reversão. | [co_ensaio.rpy L232](../../../game/story/rota_corporativo/co_ensaio.rpy#L232), dados em [co_ensaio_registro_dados L65](../../../game/story/rota_corporativo/co_ensaio.rpy#L65). O papel da pessoa vem de [co_15 L133](../../../game/story/rota_corporativo/co_15_gestao.rpy#L133). |
| Reversão na janela | Narração conforme `co_ensaio_reversao`: 9 linhas da rotina, ou 12 senhas paradas. | [co_janela_reversao L298](../../../game/story/rota_corporativo/co_ensaio.rpy#L298), [co_janela_efeito L74](../../../game/story/rota_corporativo/co_ensaio.rpy#L74). |
| Fila de sábado | Quatro chamados em texto corrido. A pessoa escolhe uma de três regras e ouve o resultado. | [co_retrospectiva_fila L334](../../../game/story/rota_corporativo/co_ensaio.rpy#L334), [CO_FILA_CHAMADOS L44](../../../game/story/rota_corporativo/co_ensaio.rpy#L44), [co_fila_simular L91](../../../game/story/rota_corporativo/co_ensaio.rpy#L91). |
| Ônibus do GranaGo | A pessoa toca duas vezes em Salvar e aponta o lançamento repetido. Já funciona bem. | [st_onibus_salvar L159](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L159). Flags `st_viu_duplicado` e `st_incidente_sabado`. |
| Arquitetura do GranaGo | PNG do diagrama, reprodução narrada por Davi e menu de três correções. | [st_13 L34](../../../game/story/rota_startup/st_13_arquitetura.rpy#L34), [L59](../../../game/story/rota_startup/st_13_arquitetura.rpy#L59), [L68](../../../game/story/rota_startup/st_13_arquitetura.rpy#L68). |
| Reações de leitura | Folha curta e sinal de releitura nas três rotas. | [reacoes_visuais.rpy L16](../../../game/scripts/mechanics/reacoes_visuais.rpy#L16), [L31](../../../game/scripts/mechanics/reacoes_visuais.rpy#L31). |

O que funciona e deve ser preservado:

- a bancada da Saúde e a regra de evidência atual (`sa_cadastro_evidencia_atual`);
- a separação entre candidato e entrega (`projeto_candidato` e `projeto_publicar`, em [entrega_projeto.rpy L10](../../../game/logic/entrega_projeto.rpy#L10));
- o padrão “selecionar e depois posicionar” da bancada;
- a tela do ônibus;
- o registro único da primeira tentativa em [decisao()](../../../game/logic/learning.rpy#L147);
- o fato de a retrospectiva do Compasso não mexer em nota.

## Por que sair do “três alternativas, uma adequada”

O padrão de ensino do jogo tem uma opção adequada, dois distratores com consequência e uma revisão guiada. Ele continua útil quando a decisão é uma postura, como abrir a entrevista por um episódio. Ele perde força quando a resposta é um comportamento que a pessoa poderia ver acontecer. Nesses casos, o menu pede que ela adivinhe o que o roteiro vai contar.

Nos pilotos, a troca segue um mesmo princípio: o jogo deixa a pessoa fazer, mostra o estado resultante e só então um personagem reage. Quando já existe registro de aprendizagem, ele continua lendo a primeira tentativa da mesma forma. Muda o formato da tentativa, não o que ela significa.

| Forma | Onde entra aqui | Por que não é um quiz disfarçado |
| --- | --- | --- |
| Observar e detectar | Ficha do sistema atual (semana 2). Filial sem leitura no registro do ensaio. | Nenhum toque está errado. Cada toque traz uma reação, e a pessoa decide quando parou de procurar. |
| Escolher entre duas representações | Cadastro com duas ou com três fichas (semana 6). | As duas imagens são estados possíveis da mesma cópia. O que se compara é a previsão com o resultado, não uma resposta com o gabarito. |
| Ensaio sem punição | Reversões A e B. Correções do duplicado. | Pode repetir à vontade. A consequência aparece na própria tela. No Compasso, nada é pontuado. |
| Mexer diretamente e ordenar | Fila de sábado. Corte de rede no fluxo do GranaGo. | A pessoa monta a ordem ou escolhe o ponto do corte. O jogo calcula a consequência com a lógica que já existe. |
| Mostrar e continuar | Espelho da entrega. Eco da reversão na janela. | Não pede escolha. Só tira da fala uma descrição que a pessoa pode ver. |

## Propostas e classificação

Custo: **P** cabe em uma tarefa curta, só com tela e roteiro. **M** pede tela nova, ajuste de lógica e teste. **G** pede arte ou uma mudança estrutural.

| # | Proposta | Agência | Objetivo narrativo | Retorno observável | Custo | Classe e motivo |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Ficha do sistema atual na entrevista: tocar no que atrapalha (Saúde, semana 2) | Observar e detectar | As queixas saem da experiência das doutoras, não de uma lista ditada | Marcador com texto no campo. A doutora conta o caso daquele campo. | M | **Piloto.** Dá origem ao espelho e corta a lista narrada da linha 124. |
| A2 | Cadastro com duas ou com três fichas antes de rodar (Saúde, semana 6) | Escolher entre duas representações | A recusa só vale se o cadastro ficou intacto | Previsão e resultado lado a lado, com “igual” ou “diferente” escrito | P | **Piloto.** Preserva os três valores de `sa_evo_comparacao`. |
| A3 | Espelho na entrega: o que ouvimos, o que a cópia mostrou, o que entregamos (Saúde, semana 8) | Mostrar e continuar, com toque para comentar | Fechar o ciclo da queixa até a evidência | Três colunas calculadas da partida | M | **Piloto.** Substitui a fala que lê `_sa_evid`. |
| A4 | Na entrega, escolher por onde abrir a apresentação (queixa ou tela pronta) | Duas representações com reação | Mostrar que a apresentação também é uma conversa | As doutoras reagem de forma diferente | P | **Expansão.** Avaliar depois do espelho, para não somar duas novidades na mesma cena. |
| A5 | Etiqueta de origem nos passos da bancada (“pedido da Dra. Nathalia, semana 2”) | Mostrar | Ligar o passo à pessoa | Texto pequeno no botão do passo | P | **Expansão.** Barata, mas a tela da bancada já é densa. Testar com texto maior. |
| B1 | Registro do ensaio como tabela ensaiável: A e B rodam numa cópia | Ensaio sem punição | A escolha da reversão vem do que a pessoa viu | Contador de linhas da rotina (14 → 0 ou 14 → 14) e tempo | M | **Piloto.** Os dados já existem e a escolha não tem nota. |
| B2 | Filial de Belém como célula “não lida” | Detectar | Plantar o problema da semana 8 | Célula vazia com rótulo e fala de Jorge ou Ingrid | P | **Piloto**, dentro de B1. |
| B3 | Eco da reversão às 2h30 no monitor da janela | Mostrar e continuar | Ver a escolha da semana 5 agir | Linhas preservadas ou apagadas, ou fila parada | P | **Piloto**, dentro de B1. |
| B4 | Fila de sábado ordenável, com atalhos para as três regras | Ordenar | Desempate é decisão sobre quem espera | Hora de término e atraso por cartão | M | **Piloto.** Retrospectiva sem nota, ideal para testar a interação. |
| B5 | Triagem A e B sobre os oito chamados, lado a lado | Duas representações | Dois tipos de erro com o mesmo número de acertos | Marcas de A e de B por chamado | P | **Expansão.** A conversa já funciona. Entra se a fila agradar. |
| B6 | Monitores da C3 com o roteiro de seis passos | Mostrar | Dar materialidade à sala de guerra | Passo atual marcado | M | **Expansão.** Exige medir os dois monitores e estender `cg_composta`. |
| C1 | Registro do minuto do ônibus no notebook de Otávio | Mostrar | Recuperar o incidente sem repetir a ação | Dois pedidos iguais, 19 s de diferença | P | **Piloto**, dentro de C2. |
| C2 | Cortar a rede na ida ou na volta | Mexer diretamente | Descobrir a causa antes de ouvir a explicação | Banco com um café ou com dois | M | **Piloto.** |
| C3 | Três correções contra três situações | Tentativa livre | Cada distrator falha numa situação concreta | Grade de situações que passam ou falham | M | **Piloto.** Reusa as falas atuais de consequência. |
| C4 | Repetir o túnel do ônibus em st_13 | Repetir ação | — | — | — | **Descarte.** O mapa geral pede recuperar o incidente sem repeti-lo. O registro em C1 basta. |
| D1 | Corrigir o UPDATE na mão como minijogo na janela | Mexer diretamente | — | — | — | **Descarte.** Premiaria o herói das 2h da manhã que a cena critica ([co_18 L84](../../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy#L84)). |
| D2 | Cronômetro real da janela | Pressão de tempo | — | — | — | **Descarte.** Pune quem lê devagar e conflita com texto maior e movimento reduzido. O horário do jogo já marca a tensão. |
| D3 | Arrastar como único gesto | Arrastar | — | — | — | **Descarte.** Arrastar pode existir, mas sempre com “selecionar e posicionar” por toque e teclado. |
| D4 | Regerar sprites com gesto de apontar | Arte | — | — | G | **Descarte por ora.** Enquadramento, emote e o objeto já seguro pelo sprite resolvem. Regerar quebra continuidade de figurino. |

## Regras comuns aos quatro pilotos

Valem para todos e não se repetem em cada piloto.

- **Entrada e saída.** A cena faz `window hide` e depois `call screen`. Ao voltar, `window auto`, como já faz a [bancada](../../../game/scripts/mechanics/oficina_saude.rpy#L37). O personagem que motivou a abertura continua em cena e fala logo depois.
- **Tamanhos.** O texto segue o padrão da bancada: `tam = 34 if texto_maior_ativo() else 28`. Na variante `small`, usar a base maior já adotada pelo editor de toque ([teclado_toque.rpy L123](../../../game/scripts/mechanics/teclado_toque.rpy#L123)). Títulos usam `tam + 4`.
- **Área útil.** Telas de conferência ocupam até 1840×1000, como a bancada. Telas de “mostrar e continuar” ficam acima da caixa de fala: até 1500×620 a partir de y=20, a mesma área de `artefato_tela` em [artefato_transforms.rpy L11](../../../game/ui/styles/artefato_transforms.rpy#L11). Com texto maior, a caixa tem 390 px no computador e 440 no celular, como mostra [screens.rpy L28](../../../game/screens.rpy#L28).
- **Resultado legível.** Estado e resultado aparecem em texto, com forma além da cor: contorno, marcador, rótulo “sua previsão” ou “na cópia”. Nada depende só de som.
- **Toque e teclado.** Todo elemento clicável é `button` ou `textbutton` com `id` estável, que os testes usam em `click id`. O foco segue a ordem de leitura. `default_focus` fica no primeiro controle útil. Rolagem com `arrowkeys` e `pagekeys` só no painel principal, como a bancada faz.
- **Voltar e pular.** Toda tela tem **Continuar** ou **Seguir a conversa** visível e responde a `game_menu`. Com `renpy.is_skipping()`, a cena narra o resultado em uma linha e não abre a tela. É o mesmo padrão do [ônibus](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L143).
- **Movimento reduzido.** Animações de bloco ou de “pedido viajando” só rodam se `im_animacoes_ligadas()` for verdadeiro ([mapa_screen.rpy L34](../../../game/scripts/mechanics/mapa_screen.rpy#L34)). Sem animação, o estado final aparece direto, com o mesmo texto.
- **Estado e rollback.** Cliques que mudam o store passam por `ui_manter_tela` ([acoes_integracao.rpy L2](../../../game/ui/acoes_integracao.rpy#L2)). Estados novos são `default` com valor vazio, para que saves antigos carreguem sem migração. Listas e dicionários são substituídos, não mutados, como em `sa_cadastro_resultados`. O que só serve à apresentação fica em variável de tela (`default` dentro do `screen`) e não entra no save.
- **Autopiloto.** Cada tela nova precisa de um ramo em [autopiloto.rpy](../../../game/tests/autopiloto.rpy#L741), como os que já existem para `sa_oficina_cadastro_tela` e `co_oficina_farol`.
- **Texto editado.** Emotes e reações de voz casam por arquivo e texto exato ([emotes_cenas.json](../../../game/data/emotes_cenas.json)). Antes de editar uma fala, procurar o texto em `emotes_cenas.json` e `audio_voice_cues.json`. A fala da linha 53 da entrevista, por exemplo, tem emote de frustração.

## Piloto 1: o mesmo cadastro em três semanas (Saúde)

A ficha da entrevista, a ficha da bancada e a ficha da entrega são a mesma amostra fictícia. A Pessoa Alfa usa o documento `DEMO-001`, o mesmo identificador que a bancada usa no caso “Documento já cadastrado” ([sa_cadastro_amostra L38](../../../game/logic/oficina_saude.rpy#L38)). Assim, a pessoa reconhece na semana 6 o paciente duplicado de que a Dra. Michelle se queixou na semana 2.

### Batida 1 · semana 2: a ficha do sistema atual

Entra depois da pergunta sobre “prático”, em [scene_6 L115](../../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy#L115). Substitui as linhas 121 a 124. O menu de ambiguidade continua: ele ensina uma postura de entrevista, não um comportamento do sistema.

| Etapa | O que acontece |
| --- | --- |
| Entrada | `show doutora_2 thinking`: na pose atual, ela segura a prancheta. A Dra. Nathalia abre no notebook de Emily o ambiente de treino do sistema atual, com uma paciente fictícia. |
| Ação | A pessoa toca nos campos ou em **Salvar**. Cada toque põe um marcador com texto. **Seguir a conversa** fica sempre disponível. |
| Resposta | **Salvar**: o aviso “3 campos obrigatórios” aparece só agora, e os campos ganham asterisco depois do fato. **CPF**: o cartão “DEMO-001 já existe em outra ficha · o sistema não avisou” e a fala da Dra. Michelle. **Endereço ou CEP** e **Última visita**: a queixa de redigitar. **Nome** e **Telefone**: “Esse é rápido.” Esses dois não ganham marcador. |
| Saída | Emily resume o que foi marcado. Se nada foi marcado, as doutoras falam as linhas 121 e 122 como hoje, e nenhum conteúdo se perde. |

Texto de exemplo:

> **Dra. Nathalia:** Tem um ambiente de treino com paciente de mentira. Olha como é.
> *(a pessoa toca em Salvar; o aviso aparece só agora)*
> **Dra. Nathalia:** Assim. Só depois de salvar. No plantão, isso é a entrevista inteira de novo.
> *(toca no CPF)*
> **Dra. Michelle:** E nasce o paciente duplicado. O histórico fica dividido em duas fichas, e ninguém percebe.
> *(toca em Telefone)*
> **Dra. Nathalia:** Esse é rápido, não atrapalha.
> **Emily:** Então “prático” virou duas coisas para conferir: obrigatórios à vista antes de salvar e aviso de CPF repetido.

### Batida 2 · semana 6: duas imagens do cadastro

Entra em [evolucao_saude.rpy L13](../../../game/story/act5_implementacao/evolucao_saude.rpy#L13) e substitui o menu de três itens.

| Etapa | O que acontece |
| --- | --- |
| Entrada | `show developer_test thinking`, com a mão no queixo. César diz que vira o notebook. A ficha B (nome em branco) aparece no topo da tela. |
| Ação | Escolher um de dois cartões: **Duas fichas: Alfa e Beta** ou **Três fichas: Alfa, Beta e uma sem nome**. Abaixo, um botão de texto: **Prefiro confiar no aviso da tela**. |
| Resposta | **Rodar na cópia** mostra o aviso “Recusado: falta nome” e a lista real, calculada por `sa_evo_comparar()["recusada"]["depois"]`. O cartão escolhido ganha o rótulo “sua previsão” e o cartão real, “na cópia”. Uma frase diz “igual à sua previsão” ou “diferente da sua previsão”. |
| Saída | `show developer_test confident`, com o celular na mão. César fala só a reação (linhas 33 a 42). As linhas 27 a 31, que só contam as fichas, saem, porque a tela já mostra. O menu “O que fazemos com a ficha que ficou?” continua igual. |

O valor gravado é o mesmo de hoje:

| Escolha | Valor |
| --- | --- |
| Duas fichas | `"intacto"` |
| Três fichas | `"gravada"` |
| Confiar no aviso | `"mensagem"` |

`decisao("saude_d18_recusa", ...)` continua recebendo `acertou`, e o teste `mensagem_na_tela_nunca_e_previsao_certa` continua válido.

> **César:** A ficha B veio sem nome. Antes de rodar: como fica o cadastro?
> *(a pessoa escolhe “Duas fichas”; a cópia mostra três)*
> **César:** O aviso apareceu. Mas a ficha já tinha entrado. Quem olha só a mensagem acha que deu certo.

### Batida 3 · semana 8: o espelho na entrega

Entra em [scene_21](../../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy#L69), depois do painel e antes da reação das doutoras na linha 82. A posição importa: o espelho precisa ler a entrega que a pessoa acabou de confirmar no painel.

| Etapa | O que acontece |
| --- | --- |
| Entrada | `show developer_requirements enthusiastic`. Emily vira o notebook para as doutoras: “Antes dos slides, a ficha da Pessoa Alfa.” |
| Ação | Leitura. Tocar numa linha faz uma doutora comentar uma vez. Depois, **Continuar**. |
| Resposta | **Coluna 1, semana 2 · o que ouvimos.** As duas queixas, com “você marcou na ficha” quando consta em `sa_espelho_marcas`. **Coluna 2, semana 6 · o que a cópia mostrou.** A ordem demonstrada, em `entrega["configuracao"]["ordem"]`, e `sa_evo_comparacao_texto()`. Se essa função vier vazia, “A comparação das duas fichas não aconteceu nesta partida.” **Coluna 3, hoje · o que entregamos.** `projeto_status_texto(status)`, “n de 5 casos”, e a pendência de `sa_evo_fechamento()`, se houver. |
| Saída | As falas das doutoras (linhas 82 a 93) seguem como hoje. Mais adiante, Emily não lê mais `[_sa_evid]` (linha 135), porque o espelho já conduziu a evidência. Joseph e César continuam falando a pendência e a próxima verificação: são compromissos de pessoas, não dados. |

> *(toca em “CPF repetido”)*
> **Dra. Michelle:** Esse eu vivi. E na cópia o DEMO-001 foi recusado sem tirar ninguém do lugar?
> *(toca na pendência)*
> **Dra. Nathalia:** Uma pergunta ainda aberta continua como pergunta. Melhor assim.

### Telas do piloto 1

Esboço da batida 1 em 1920×1080, acima da caixa de fala:

```
┌──────────────────────── 1500 × 620, y=20 ────────────────────────┐
│ [ByeByeFumo] Sistema atual · ambiente de treino · paciente fictícia │
│  Nome  Pessoa Alfa (fictícia)       Data nasc.  01/01/1980        │
│  Nome da mãe  Pessoa Matriz A       CPF  DEMO-001  ◆ marcado      │
│  Endereço  ________   CEP ____      Telefone  (00) 0000-0000      │
│  Última visita  (vazio)                                           │
│  [ Salvar ]          ◆ obrigatórios só depois de salvar           │
│                                        [ Seguir a conversa ]      │
└───────────────────────────────────────────────────────────────────┘
```

Na variante small, os campos viram uma coluna dentro de um `viewport` com rolagem. **Salvar** e **Seguir a conversa** ficam fixos embaixo, fora da rolagem. A batida 2 usa dois cartões de 700×420 lado a lado. No small, os cartões ficam empilhados e **Rodar na cópia** fica fixo. A batida 3 usa três colunas de 560 de largura, como o [projeto_painel](../../../game/scripts/mechanics/entrega_projeto.rpy#L28). No small, as colunas viram abas: Semana 2, Semana 6, Hoje.

### Estado, persistência e saves do piloto 1

| Item | Hoje | Mudança |
| --- | --- | --- |
| `sa_evo_comparacao` | Gravado só na primeira previsão. Um save antigo traz `{}`. | Nenhuma. Os mesmos três valores. |
| `sa_espelho_marcas` | Não existe | `default sa_espelho_marcas = []`, uma lista de ids (`"obrigatorios"`, `"cpf"`, `"cep"`, `"visitas"`). Substituir a lista a cada toque, sem `append`. Save antigo: lista vazia, e a coluna 1 aparece sem “você marcou”. |
| Entrega, avaliação e bancada | Leitura por `projeto_avaliar` e `projeto_entrega` | Só leitura. O espelho não chama `projeto_publicar`. |
| Comentário das doutoras na batida 3 | Não existe | Variável de tela. Não entra no save. |

Rollback: voltar para antes da batida 1 desfaz as marcas, porque são `default`. Voltar para dentro da batida 2 depois de rodar a cópia não grava uma segunda previsão, porque `sa_evo_registrar_comparacao` já recusa repetição.

### Atuação no piloto 1

Usa só arte que já existe:

- **Dra. Nathalia.** `doutora_2 thinking` segura a prancheta na batida 1. `serious` serve para “Assim. Só depois de salvar.”, com o emote `frustracao` que a linha 53 já usa.
- **Dra. Michelle.** `doutora_1 serious`, de braços cruzados com a prancheta, para o CPF. Na entrega, `positive`.
- **César.** `developer_test thinking` antes de rodar e `confident`, com o celular, depois.
- **Emily.** `developer_requirements thinking` (mão no queixo) quando vira o notebook. `enthusiastic` na entrega.

Alternativa editorial sem regerar personagem: na batida 3, deixar as doutoras em `right_zoom` e `right_zoom2`, como hoje, e escurecer levemente o sprite de quem não comenta. O destaque de quem fala já existe e é ligado por `persistent.fala_destaque`.

### O que muda e como validar o piloto 1

Arquivos tocados:

- `scene_6_entrevista_stakeholders.rpy`, `evolucao_saude.rpy` e `scene_21_avaliacao_final.rpy`, no roteiro;
- uma tela nova `sa_espelho_ficha` e uma tela `sa_espelho_entrega`, perto de `oficina_saude.rpy`;
- `logic/evolucao_saude.rpy`, para o `default` e um helper `sa_espelho_colunas()`, só de leitura;
- `autopiloto.rpy`.

Para reproduzir:

1. Jogar Saúde até a entrevista e tocar em Salvar e no CPF.
2. Na semana 6, deixar a ordem insegura (“Gravar” primeiro), escolher “Duas fichas” e ver “diferente da sua previsão”.
3. Na semana 8, incorporar e conferir as três colunas.
4. Repetir com a ordem segura e com **Seguir a conversa** sem marcar nada.

Para validar:

- `evolucao_saude.rpy` e `oficina_saude.rpy` nos testes continuam verdes;
- novos testcases cobrem `sa_espelho_marcas` em save sem a chave, cada valor de previsão pelos ids dos dois cartões, coluna 2 vazia quando `sa_evo_comparacao == {}` e skip sem abrir tela;
- o lint fica limpo;
- uma pessoa estreante consegue dizer qual queixa virou qual passo.

## Piloto 2: a reversão ensaiada (Compasso)

O registro do ensaio já tem os números certos em [co_ensaio_registro_dados](../../../game/story/rota_corporativo/co_ensaio.rpy#L65):

- 200 mil descrições, das quais 5.400 foram rejeitadas: 4.200 de 2008 a 2012 e 1.200 de 2013 a 2019;
- filiais: 0 rejeitadas em 2.000 lidas, com Belém sem cobertura;
- restauração: 6 minutos e 14 linhas apagadas;
- marca: 4 minutos e 0 linhas apagadas.

Hoje a pessoa lê esses números em três narrações longas. No piloto, ela roda as reversões.

### Batida 1 · semana 5: rodar A e B na cópia

Substitui o laço `.abrir` ([co_ensaio.rpy L232](../../../game/story/rota_corporativo/co_ensaio.rpy#L232)) por uma tela. O suporte depende do papel escolhido na [co_15](../../../game/story/rota_corporativo/co_15_gestao.rpy#L133):

| Papel | Suporte | Quem acompanha |
| --- | --- | --- |
| `"ensaio"` | Projeção na parede (enquadramento largo) | `co_qualidade serious`, com o tablet nos braços, e depois `thinking` |
| `"rollback"` | Notebook de Jorge, quase frontal | `co_legado thinking`, com os óculos na mão |
| `"descanso"` | Mensagem no celular, só leitura e sem escolha | Nenhum sprite. A equipe escolhe a marca, como hoje. |

| Etapa | O que acontece |
| --- | --- |
| Entrada | A tabela de histórico da cópia, das 22h às 1h. Faixa cinza “antes da carga”, blocos cobre “carga E-0618” e 14 traços “rotina 72 h · sistema” entre eles. |
| Ação | Três abas: **Carga**, **Reversão A · restaurar 23h30** e **Reversão B · apagar marca E-0618**. Nas abas A e B há o botão **Rodar nesta cópia**, que pode ser repetido. A aba Carga mostra a tabela de rejeições e a linha de filiais, onde Belém aparece como célula “não lida”. |
| Resposta | **A:** os blocos cobre somem, os 14 traços também. Painel: “6 min · linhas da rotina 14 → 0”. **B:** só os blocos cobre somem. Painel: “4 min · linhas da rotina 14 → 14”. **Belém:** tocar na célula dispara a fala que já existe (Jorge na linha 241 ou Ingrid na linha 243). |
| Saída | Quando A e B foram rodadas, aparece **Levar para a RFC** em cada coluna e em uma terceira, **Pausar a rotina e restaurar**, com a etiqueta “não ensaiada nesta cópia”. O retorno alimenta o mesmo `co_ensaio_reversao`, e as falas das linhas 267 a 287 seguem iguais. |

> **Jorge:** Escrevi os dois e só confio em um. Não vou dizer qual. Roda e me diz.
> *(a pessoa roda A; os traços da rotina somem)*
> **Jorge:** Seis minutos. E a rotina das 72 h, que ninguém chamou, foi junto.
> *(toca em Belém)*
> **Jorge:** Belém tinha servidor próprio em 2009. Eu devia ter lembrado de pedir a cópia.

A opção de pausar existe na escolha atual, mas o registro não traz dados dela. A tela diz isso abertamente em vez de inventar um resultado.

### Batida 2 · semana 8: o eco às 2h30

Em [co_janela_reversao](../../../game/story/rota_corporativo/co_ensaio.rpy#L298), antes da narração, abrir o monitor quase frontal com a faixa da janela das 0h às 2h30. Usar os nove traços da rotina à 1h e às 2h (`CO_JANELA_LINHAS_ROTINA`). A reversão escolhida é aplicada sem pedir nada:

- **marca:** os nove traços continuam;
- **restauração:** os nove somem e deixam uma lacuna com o rótulo “sem autor”;
- **pausa:** não há traços, e o contador “senhas esperando: 12” sobe (`CO_JANELA_CHAMADOS_PAUSA`).

Depois vem **Continuar**. A primeira linha narrada de cada ramo fica mais curta, porque a imagem já mostra a contagem. As falas de Ingrid e Jorge ficam.

### Telas do piloto 2

```
┌───────────── 1840 × 1000 · Compasso · cópia de produção · qua 22h30 ─────────────┐
│ [Carga] [Reversão A · restaurar 23h30] [Reversão B · apagar marca E-0618]         │
│                                                                                  │
│ 22h ┃▒▒ antes da carga ▒▒┃■ E-0618 ■│rotina│■ E-0618 ■│rotina│■ E-0618 ■┃ 1h        │
│                                                                                  │
│ Resultado:  6 min · linhas da rotina 14 → 0 · carga removida                      │
│                                      [ Rodar nesta cópia ]  [ Levar para a RFC ] │
└──────────────────────────────────────────────────────────────────────────────────┘
```

Os traços da rotina têm o rótulo “sistema” e uma forma própria (losango), além da cor cobre da marca. Na variante small, a faixa vira vertical (horas de cima para baixo) dentro de um `viewport`, e o painel de resultado fica fixo embaixo. O eco da semana 8 cabe em 1500×620, acima da fala.

### Estado, persistência e saves do piloto 2

| Item | Hoje | Mudança |
| --- | --- | --- |
| `co_ensaio_dados_vistos` | Lista com `"carga"`, `"restauracao"` e `"marca"` | Rodar A ou B grava o mesmo valor que abrir grava hoje. Tocar em Belém pode acrescentar `"belem"`. Saves antigos não têm esse valor e nada depende dele. |
| `co_ensaio_reversao`, `co_ensaio_decidido_por` | Já existem | Nenhuma |
| Animação e aba ativa | Não existem | Variáveis de tela, fora do save |
| Nota, `co_ok_*`, conquistas | Não são tocadas, como diz o cabeçalho de [co_ensaio.rpy](../../../game/story/rota_corporativo/co_ensaio.rpy#L18) | Nenhuma. O ensaio continua sem pontuação. |

Rollback: depois de **Levar para a RFC**, voltar reabre a tela com A e B já vistos, porque a lista faz parte do save. Isso é desejável. A guarda `if co_ensaio_reversao: return` continua impedindo uma segunda escolha numa reentrada.

### Atuação no piloto 2

- **Ingrid** (`co_qualidade`). `serious` segura o tablet contra o peito: ela projeta o registro. A arte base não tem `positive` próprio (é um alias de `neutral`). Se quiser alívio ao fim, usar `retorno_positive`, que existe com a roupa de retorno, mas só se a cena já estiver nessa roupa. Não misturar figurinos.
- **Jorge** (`co_legado`). `thinking` tira os óculos e coça a nuca, o gesto ideal para “Roda e me diz”. Na sala de servidores existe também `arquivo_thinking`, mas a co_15 usa a roupa base.
- **Kauã** (`co_dev`). `serious`, com as mãos no bolso, no eco das 2h30, antes da linha de desculpa (linha 130).
- **Emote opcional.** `lembranca_caneta` existe em [emotes.json](../../../game/data/emotes.json) e cabe quando Jorge lembra de Belém.

### O que muda e como validar o piloto 2

Arquivos tocados:

- `co_ensaio.rpy`: o laço `.abrir` e a chamada ao eco;
- uma tela nova `co_ensaio_registro_tela(papel)` e uma tela `co_janela_faixa`;
- um helper só de leitura `co_ensaio_faixa(reversao, contexto)`, que devolve os blocos a desenhar a partir de `co_ensaio_registro_dados()` e `co_janela_efeito()`;
- `autopiloto.rpy`.

Para reproduzir: na co_15, escolher “Reviso o roteiro de rollback com o Jorge”. Rodar A e B, tocar em Belém e levar B. Na co_18, confirmar o eco com nove traços. Repetir com “restauração” e com “pausa”, e com o papel “descanso”, que mostra o celular sem escolha.

Para validar:

- os testcases `registro_mostra_o_custo_de_cada_reversao` e `efeito_na_janela_depende_da_reversao` em [evolucao_corporativo.rpy](../../../game/tests/evolucao_corporativo.rpy#L23) continuam verdes;
- um testcase novo clica nos ids de A e B e confere que **Levar para a RFC** só aparece depois dos dois.

## Piloto 3: a fila de sábado (Compasso)

A retrospectiva da co_18 é opcional e não mexe em nota, o que a torna um bom lugar para testar a interação de ordenar. A lógica já calcula tudo com a [fila de quatro chamados](../../../game/story/rota_corporativo/co_ensaio.rpy#L44), um atendente e 30 minutos por chamado a partir das 8h15.

Resultados que a pessoa pode encontrar com os dados atuais:

| Ordem | Quem atrasa |
| --- | --- |
| Por chegada: 48301, 48302, 48303, 48304 | 48303 (VPN na subestação) termina 9h45, 51 min depois do prazo de 8h54 |
| Por prioridade, desempate por chegada: 48302, 48303, 48304, 48301 | 48303 termina 9h15, 21 min depois |
| Por prioridade, desempate por prazo: 48303, 48302, 48304, 48301 | Todos no prazo |

| Etapa | O que acontece |
| --- | --- |
| Entrada | `show co_supervisora thinking`: na pose atual, Rosângela olha o relógio de pulso com papéis na mão. É o gesto da cena. Ela traz a fila na TV da central. |
| Ação | Quatro cartões (id, título, prioridade escrita, chegou, prazo) e quatro vagas de 30 min. Tocar num cartão e depois numa vaga troca os dois. Esse é o padrão “selecione e posicione” da bancada. Atalhos: **Por chegada**, **Por prioridade**, **Prioridade e prazo**. **Ficar com esta ordem** fecha. |
| Resposta | Cada cartão mostra “termina 9h45 · prazo 8h54 · 51 min atrasado” ou “dentro do prazo”, com um marcador de forma diferente. Quando o 48303 atrasa pela primeira vez, entra Edson (`co_solicitante thinking`, com o celular) com a fala atual da linha 371. |
| Saída | Rosângela fala a moral (linha 379). A parte da triagem continua como está. |

> **Rosângela:** Quatro chamados, um atendente. Monta a manhã.
> *(a pessoa põe a impressora primeiro)*
> **Edson:** A VPN da subestação ficou esperando a impressora. O Wellington ficava sem notebook até as 9h45.
> *(a pessoa troca a VPN para a primeira vaga)*
> **Rosângela:** Agora todo mundo cabe. Repara que a regra não mudou. Mudou o desempate.

### Telas do piloto 3

```
┌──────────────── TV da central · Sábado 8h15 · amostra ────────────────┐
│ 8h15–8h45     8h45–9h15     9h15–9h45     9h45–10h15                 │
│ [48301 Baixa] [48302 Alta]  [48303 Alta]  [48304 Média]              │
│  no prazo      no prazo      ▲ 51 min       no prazo                  │
│ [Por chegada] [Por prioridade] [Prioridade e prazo]  [Ficar com esta] │
└───────────────────────────────────────────────────────────────────────┘
```

Em 1920×1080, a tela ocupa 1500×620 e deixa a fala visível. Assim, Edson pode interromper sem fechar a tela: a tela fica mostrada e as falas rodam entre dois `call screen`, no padrão do laço da bancada. Na variante small, as vagas ficam empilhadas na vertical, com a hora à esquerda, e os atalhos ficam numa linha fixa embaixo.

### Estado, persistência e saves do piloto 3

| Item | Hoje | Mudança |
| --- | --- | --- |
| `co_retro_fila_regras`, `co_retro_fila_primeira`, `co_retro_fila` | Gravados por regra escolhida | Mantidos. Quando a ordem montada coincide com a ordem de uma regra, ela é acrescentada, como hoje. `co_fila_observacao()` não muda. |
| Ordem livre | Não existe | `co_fila_simular_ordem(ids)`, uma generalização de `co_fila_simular`. Opcionalmente, `default co_retro_fila_ordem = []` guarda a última ordem. Saves antigos ficam com a lista vazia. |
| Aula aplicada | `co_retro_aplicar` | Nenhuma |

### O que muda e como validar o piloto 3

Arquivos tocados:

- `co_ensaio.rpy`: o laço `.regra` e o helper de ordem livre;
- uma tela nova `co_fila_tela`;
- `autopiloto.rpy`.

Para validar:

- `fila_muda_quem_passa_do_prazo` ([evolucao_corporativo.rpy L39](../../../game/tests/evolucao_corporativo.rpy#L39)) continua verde;
- um testcase novo monta a ordem por cliques e confere o atraso de 51 e de 21 minutos;
- `aula_aplicada_funciona_sem_curso` cobre a aula.

## Piloto 4: o fluxo do duplicado (GranaGo)

O ônibus da semana 1 já deixa a pessoa causar o duplicado. Isso se mantém. Na semana 4, Otávio explica a causa e Davi a reproduz em falas ([st_13 L59](../../../game/story/rota_startup/st_13_arquitetura.rpy#L59)). O piloto põe a reprodução nas mãos da pessoa e transforma o menu de correções numa bancada curta.

### Batida 1: o registro daquele minuto

Depois do diagrama, no notebook de Otávio, aparecem dois pedidos iguais:

```
19:40:12  POST /gastos  Lanche  R$ 7,00
19:40:31  POST /gastos  Lanche  R$ 7,00
```

Os horários são sintéticos e o valor vem do ônibus. Se `st_viu_duplicado` for falso, o registro mostra o café de teste de Davi, sem citar o sábado. Não há ação aqui: “mostrar e continuar”. Isso corta a linha 57, que descreve o registro em palavras.

### Batida 2: onde cortar a rede

| Etapa | O que acontece |
| --- | --- |
| Entrada | `show st_mobile thinking`: na pose atual, Davi segura o celular com as duas mãos. “Deixa eu reproduzir. Ou melhor: escolhe você onde o sinal cai.” |
| Ação | Quatro estações (Celular → Fila → Funções → Banco), com uma seta de ida e uma de volta. A pessoa toca em **Salvar café R$ 5** e depois em **Cortar aqui**, na ida ou na volta. Pode repetir. |
| Resposta | **Corte na ida:** o pedido não chega, o app reenvia e o banco fica com um café, R$ 5. “Sem duplicado: o servidor nunca recebeu o primeiro.” **Corte na volta:** o banco recebe, a resposta se perde, o app reenvia e o banco fica com dois cafés, R$ 10. É o mesmo salto narrado hoje na linha 62. |
| Saída | Quando a pessoa já viu o corte na volta, Otávio diz as linhas 63 e 64 (a pizza), sem a narração da linha 62. |

### Batida 3: três correções contra três situações

| Etapa | O que acontece |
| --- | --- |
| Entrada | `show st_techlead thinking`: com a caneca, Otávio ajeita os óculos. “Como você evitaria o gasto duplicado? Testa antes de me responder.” |
| Ação | Escolher uma correção e tocar em **Rodar as três situações**. Correções: **Bloquear sem internet**, **Apagar gastos de mesmo valor e data** e **Id criado no celular**. Situações: **Túnel** (resposta perdida), **Dois cafés de R$ 5 no mesmo dia** e **Bandejão sem sinal**. |
| Resposta | Uma grade mostra “passou” ou “falhou” com o motivo em uma linha. Bloquear falha no bandejão, porque o gasto não é lançado. Apagar falha nos dois cafés, que viram um. Id passa nas três. Depois de cada correção que falha, entram as falas que já existem: Davi e Otávio nas linhas 72 e 73 para o bloqueio, Otávio e Davi nas linhas 85 e 86 para o apagar. |
| Saída | Com uma correção que passa em tudo, **Levar para o Davi** fecha. Seguem a linha 95 em diante (o nome idempotência e a pizza). Os menus aninhados de revisão (linhas 76 e 90) deixam de ser necessários, porque a falha visível já é a revisão. **Ver uma orientação** chama `aprendizagem_orientar("st_d13_idempotencia")` e mostra o texto de `orientacao` que o menu usa hoje. |

Registro: `st_decidir("st_d13_idempotencia", correcao == "id")` é chamado na **primeira** vez que a pessoa roda uma correção. É o mesmo momento do primeiro clique no menu atual. As rodadas seguintes não mudam a autonomia gravada, porque `decisao()` só grava a primeira tentativa. Isso mantém o significado do registro. Explorar depois continua livre.

> **Davi:** Escolhe você onde o sinal cai.
> *(corte na volta; o banco mostra dois cafés)*
> **Otávio:** Aí está. O app não sabe se o servidor recebeu. Na dúvida, reenvia.
> *(a pessoa testa “Apagar mesmo valor e data”; dois cafés viram um)*
> **Otávio:** E os dois cafés que a Bia toma no mesmo dia? Viram um só. Trocamos um erro por outro.

### Telas do piloto 4

```
┌──────────────── Notebook do Otávio · GranaGo · ambiente de teste ────────────────┐
│ Celular ──ida──▶ Fila ──▶ Funções ──▶ Banco          Banco: café R$5 · café R$5   │
│   ◀──────────────── volta ──────────── ✂ cortado     Total: R$ 10,00              │
│ [Salvar café R$ 5]  [Cortar na ida]  [Cortar na volta]                             │
│ ─────────────────────────────────────────────────────────────────────────────    │
│ Correção: (•) Id criado no celular   ( ) Bloquear   ( ) Apagar mesmo valor/data    │
│ Túnel: passou · Dois cafés: passou · Bandejão: passou     [Rodar] [Levar ao Davi]  │
└───────────────────────────────────────────────────────────────────────────────────┘
```

A tela usa a moldura `nb_painel` com os estilos `miudo_*` e `st_app_*` que o ônibus já usa. O app aparece como um celular dentro do notebook, ligando visualmente à semana 1. Na variante small, as estações ficam na vertical, e a grade de situações vira uma lista de três linhas.

### Estado, persistência e saves do piloto 4

| Item | Hoje | Mudança |
| --- | --- | --- |
| `st_d13_idempotencia`, `st_decisoes`, `st_acertos` | Gravados pelo menu | Gravados pela primeira rodada, pela mesma função |
| `st_fluxo` | Não existe | `default st_fluxo = {}`, com `"corte_visto"` e `"testes"` (correção para resultado por situação). Serve à reentrada e ao teste. Substituir o dicionário inteiro a cada mudança. Saves antigos: dicionário vazio. Quem já passou da cena não volta a ela. |
| `pista_lembrar("st_p_tunel")` | Linha 66 | Mantido antes da batida 3 |

### O que muda e como validar o piloto 4

Arquivos tocados:

- `st_13_arquitetura.rpy`, das linhas 46 a 100;
- uma tela nova `st_fluxo_notebook`;
- um helper só de leitura `st_fluxo_simular(correcao, situacao)`, com dados sintéticos em centavos (500, 500, 1300), coerentes com a decisão sobre valores logo adiante;
- um `default`;
- `autopiloto.rpy`.

Para validar:

- `st_d13_idempotencia` fica `True` só quando a primeira rodada é “id”;
- o autopiloto em modo “primeira”, “última” e aleatório chega ao fim;
- skip narra “Davi corta a rede na volta e o banco recebe o café duas vezes”, sem abrir a tela;
- a tela do ônibus continua coberta por [direcao_cena.rpy](../../../game/tests/direcao_cena.rpy).

## Correções de coerência

Entram na primeira leva porque hoje a imagem contradiz a fala.

| Onde | Divergência | Correção proposta |
| --- | --- | --- |
| [co_18 L199](../../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy#L199) | A narração diz que o chamado do Wellington volta “Em atendimento”. A imagem `co_farol_consulta.png` mostra o 48213 como **Resolvido**, com “Marina Costa” de solicitante. Nos dados ([co_farol_dados_iniciais](../../../game/logic/oficina_farol.rpy#L26)), o 48213 é “VPN do Wellington”, de Edson, e Marina é do 48214. A imagem ainda aparece antes de `co_oficina_reabertura` (linha 206). | Trocar a imagem por um cartão nativo de consulta, nos estilos `compasso_*`: 48213 · VPN do Wellington · solicitante Edson · **Em atendimento** · “Solução anterior no histórico”. Esse é o relato do sábado em produção, com texto fixo e sem depender da bancada. Rotular como “consulta do solicitante”. A bancada segue logo depois. |
| [co_09 L139](../../../game/story/rota_corporativo/co_09_historias.rpy#L139), [co_16 L134](../../../game/story/rota_corporativo/co_16_codificacao.rpy#L134) e [L217](../../../game/story/rota_corporativo/co_16_codificacao.rpy#L217) | A mesma imagem, com Marina no 48213 | Na co_09 é uma ilustração e pode ficar, desde que o nome mude. Na co_16, onde a bancada já existe, usar o cartão nativo lido de `co_farol_amostra`. |
| [scene_18 L113](../../../game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy#L113) e [scene_18_2 L108](../../../game/story/act5_implementacao/scene_18_2_codificacao_final.rpy#L108) | A fala fala da “listagem do módulo”. `main_screen.png` é um painel com quatro pacientes e atividades, e `main_screen_old.png` é uma página institucional. Nenhuma corresponde às duas fichas DEMO da bancada. | Mostrar a lista nativa da cópia: F-DEMO-01, F-DEMO-02 e, se houver, F-DEMO-03, com `sa_cadastro_resultados`. Ou cortar a imagem e manter a fala curta. |
| Capturas da Saúde em `game/images/artifacts/` | `main_screen.png` traz nomes de pessoas em “Pacientes recentes” e nas atividades, e um e-mail de administrador no cabeçalho. `cadastro_screen.png` traz o mesmo e-mail e campos com siglas de instituição (“Reg. HU”, “NETT”). `main_screen_old.png` cita nominalmente um instituto real de universidade, enquanto o jogo usa o fictício `NOME_INSTITUTO_SAUDE` ([routes.rpy L7](../../../game/data/routes.rpy#L7)). | Não ampliar essas capturas. Antes de qualquer uso maior, a direção do projeto confirma o que pode ficar. A proposta é trocar por telas nativas com os dados DEMO. Veja a tarefa C-2 abaixo. Este documento não repete os nomes de propósito. |

## Segunda leva

Momentos com encaixe claro que ficam para depois dos pilotos.

### Saúde

| Semana | Onde | Proposta | Motivo |
| --- | --- | --- | --- |
| 1 | [scene_3](../../../game/story/act1_descoberta/scene_3_reuniao_inicial.rpy) | O rascunho da pauta (`polo_pauta`) ganha o campo que ninguém sabe preencher, circulado à caneta | Dar escala ao problema antes da explicação |
| 3 | [scene_10 L24](../../../game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy#L24) | Duas versões do fluxo: ficha pela metade e ficha em rascunho. Escolher qual vai para o documento. | Mesma forma da batida 2, aplicada à especificação |
| 4 | [scene_14 L96](../../../game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy#L96) | Percurso da ficha DEMO-003 desenhado sobre a arquitetura escolhida | Continuar a mesma amostra do piloto 1 |
| 5 | [scene_16 L103](../../../game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy#L103) | Cartões de capacidade | **Frente de quadros.** Só registrar que a pendência do plano (`sa_evo_plano_fora`) já alimenta a coluna 3 do espelho. |
| 7 | [scene_19 L23](../../../game/story/act5_implementacao/scene_19_testes_seguranca.rpy#L23) | Tentativa negada feita pela própria pessoa: perfil fictício, ação e resposta visível | O marco da semana 7 está como “parcial” em [SA_EVO_MARCOS](../../../game/logic/evolucao_saude.rpy#L25) justamente por faltar isso |

### Compasso

| Semana | Onde | Proposta | Motivo |
| --- | --- | --- | --- |
| 1 | [co_02 L40](../../../game/story/rota_corporativo/co_02_ciclo_legado.rpy#L40) | Trilha curta pedido → aprovação → execução, sob o “Resolvido” da C1 | Separar papéis antes de nomeá-los |
| 2 | [co_05](../../../game/story/rota_corporativo/co_05_entrevista.rpy) | Dois recortes da mesma fila: o que o atendimento vê e o que entrega ao trocar de turno | A lacuna aparece em vez de ser descrita |
| 3 | [co_11 L129](../../../game/story/rota_corporativo/co_11_inspecao.rpy#L129) | Seguir a origem da RN-07 até a resposta de Rosângela, com um elo em branco se faltar | A reação de leitura já existe e pode crescer para detecção |
| 4 | [co_13](../../../game/story/rota_corporativo/co_13_arquitetura.rpy) | Close na TV com o caminho da triagem | Reaproveita o diagrama atual |
| 5 | [co_15 L41](../../../game/story/rota_corporativo/co_15_gestao.rpy#L41) | Planejamento de capacidade | **Frente de quadros** |
| 7 | [co_17 L28](../../../game/story/rota_corporativo/co_17_testes_seguranca.rpy#L28) | Trocar `co_farol_auditoria.png` pela trilha nativa de `co_farol_auditoria` quando perfis e datas divergirem | Mesma família de correção do 48213 |
| 8 | Início de [co_18](../../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy#L16) | B6: monitores da C3 com o roteiro de seis passos | Pede medição da arte e uma extensão de `cg_composta` |

### GranaGo, fora da gestão

| Semana | Onde | Proposta | Motivo |
| --- | --- | --- | --- |
| 1 | [st_03 L140](../../../game/story/rota_startup/st_03_casa_sem1.rpy#L140) | **Manter.** Referência visual para o piloto 4. | Já dá agência e retorno |
| 2 | [st_05](../../../game/story/rota_startup/st_05_entrevista.rpy) | No celular de Bia, tocar onde ela procurou desfazer | Mesma forma da batida 1 da Saúde |
| 7 | [st_17 L29](../../../game/story/rota_startup/st_17_testes_seguranca.rpy#L29) | Ligar o caso do modo avião a um teste que rodou, usando a situação “Túnel” do piloto 4 | Fecha o arco do duplicado com evidência |
| 8 | [st_18 L236](../../../game/story/rota_startup/st_18_lancamento.rpy#L236) | O café único no Demo Day, só se `st_d13_idempotencia` ou o teste da semana 7 confirmar | Lembrar o incidente pela imagem |

## Arte: inventário e pedidos

### O que se reusa

| Recurso | Uso | Ajuste |
| --- | --- | --- |
| Estilos `byebyefumo_*`, `compasso_*`, `miudo_*`, `nb_*` ([produtos.rpy](../../../game/ui/styles/produtos.rpy)) | Fichas, consultas, app e moldura de notebook | Nenhum |
| `produto_assinatura` e símbolos em `images/brands/` | Cabeçalho de cada tela | Nenhum |
| `localidade_material_projetado` ([coworking_tela.rpy L85](../../../game/scripts/mechanics/coworking_tela.rpy#L85)) | Versão projetada na parede (ensaio) e na TV da central (fila), no plano aberto | Medir os quadriláteros nos fundos `compasso_escritorio_noite` e `central_atendimento_tarde`. A TV da central já tem um quadrilátero em [informacoes_cenarios.rpy L58](../../../game/scripts/mechanics/informacoes_cenarios.rpy#L58). |
| Sprites e expressões citados em cada piloto | Atuação | Nenhum. Todos os atributos existem em [characters.rpy](../../../game/data/characters.rpy) ou em [figurinos_expressoes.rpy](../../../game/data/figurinos_expressoes.rpy). |
| Emotes `frustracao`, `lembranca_caneta`, `alivio`, `ideia` | Reações curtas | Registrar em `emotes_cenas.json` com o texto final da fala |

Nenhum piloto **precisa** de arte nova. Molduras, fichas, faixas e cartões são desenhados no Ren’Py, como a bancada e o ônibus já fazem. Isso segue a regra do [guia de produtos](../../guia/produtos-e-artefatos.md#tokens-e-tipografia): dados, estado e foco ficam no motor.

### Tarefas para o Codex (sem gerar imagem)

**C-1 · Moldura nativa de dispositivo.** Criar em `game/ui/styles/` um `screen dispositivo_moldura(tipo, titulo)` com `use` de conteúdo, nos tipos `notebook`, `monitor`, `celular` e `projecao`.

- Regras: borda fina de 10 a 14 px na cor de tinta do produto; cantos de raio 18 (notebook e monitor) ou 36 (celular); uma faixa de base de 24 px só no notebook; sem sombra pesada.
- Área interna mínima: notebook 1400×820, monitor 1440×800, celular 560×900, projeção 1500×620.
- Restrições: não desenhar texto dentro da moldura; respeitar `texto_maior_ativo()`; não usar imagem.
- Inspeção: captura em 1920×1080 e em small, com texto maior ligado e desligado, comparada com [a captura do cadastro](../../validacao/capturas/artefatos-vivos/av_cadastro_ordem_corrigida.png).

**C-2 · Substituir as capturas da Saúde por telas nativas.** Nas linhas [scene_18 L22](../../../game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy#L22), L113 e [scene_18_2 L108](../../../game/story/act5_implementacao/scene_18_2_codificacao_final.rpy#L108), trocar o `show expression` por telas que leiam `sa_cadastro_amostra()` e `sa_cadastro_resultados`.

- Restrições: só identificadores DEMO; nenhum e-mail ou nome de pessoa; instituição por `NOME_INSTITUTO_SAUDE`.
- Não apagar os PNGs sem decisão da direção. Primeiro listar todas as referências com `rg "cadastro_screen|main_screen|listagem_screen" game docs`.
- Inspeção: o lint fica limpo; `rg` não acha mais referências em `game/story`; captura das duas cenas.

**C-3 · Cartão nativo do 48213.** Implementar a correção da co_18 com os estilos `compasso_*`, com estado escrito, solicitante Edson e histórico com a solução anterior. Testcase: o texto “Em atendimento” está presente e não existe `show expression` de `co_farol_consulta.png` na co_18.

### Prompts opcionais para ImageGen

Só valem se o teste com jogadores mostrar que a moldura nativa parece “janela de sistema” demais. Nenhum deles pode conter interface, texto, números, logotipos ou dados.

**I-1 · Notebook quase frontal, tela vazia.**

> Ilustração de um notebook aberto visto quase de frente, levemente de cima, sobre uma mesa clara de escritório. Estilo C do jogo: contorno escuro com leve textura de lápis, cores suaves e levemente dessaturadas, sombras de um tom. A tela é um retângulo totalmente liso, de cor uniforme `#00ff00`, sem reflexo, sem interface, sem texto, sem ícones. Ela ocupa o centro e no mínimo 73% da largura da imagem, com proporção 16:10 e borda fina escura. Sem mãos, sem pessoas, sem marcas, sem logotipo no teclado. Luz de manhã de escritório, vinda da esquerda. Formato 1920×1080, PNG.

- Referências locais: `docs/arte/referencias/estilo-c-escritorio.png` (traço e luz), `game/images/cgs/c1.png` (espessura de borda do monitor), `game/images/bg/startup_coworking_manha.png` (paleta da mesa).
- Inspeção: medir o retângulo verde em pixels nativos e registrar em JSON, como em `docs/arte/cgs-gerados/startup-corporativo.json`. Conferir que não há texto ou glifo e que o verde é uniforme. Trocar o verde por transparência ou pela área do Ren’Py. Comparar ao lado de um sprite em `center_zoom`.

**I-2 · Monitor de mesa noturno, tela vazia (Compasso).** Igual a I-1, mas com um monitor de mesa sobre o tampo cinza da sala do Compasso à noite. Luz fria do teto, janela escura ao fundo e área verde uniforme 16:9 ocupando no mínimo 75% da largura.

- Referências: `game/images/cgs/c3.png` (os dois monitores da direita e a luz), `game/images/bg/compasso_escritorio_noite_ocupado.png`.
- Inspeção: a mesma de I-1. Também conferir que o tom de pele e a cor de roupa não aparecem, porque não pode haver pessoa.

Não há prompt de personagem. Sprites e expressões atuais bastam, e regerar mexeria na continuidade descrita em [arte.md](../../guia/arte.md#figurino-e-atuação).

## Ordem sugerida e como avaliar

1. Correções C-3 e C-2, que são baratas e tiram contradições.
2. Piloto 3 (fila), por ser opcional e sem nota: serve para calibrar “selecionar e posicionar” fora da bancada.
3. Pilotos 2 e 4, que trocam texto longo por ensaio.
4. Piloto 1, o mais longo, em três cenas. Pode começar pela batida 2, que não precisa de estado novo.

Para cada um, jogar a versão atual e a nova até o retorno do efeito. Perguntar a uma pessoa estreante o que mudou, o que causou a mudança e o que ficou pendente. Conferir toque, teclado, texto maior, movimento reduzido, avanço rápido, save antigo e rollback. Esse é o roteiro de avaliação do [mapa geral](../2026-11-22-demonstracoes-visuais-em-cena.md#ordem-de-trabalho-e-como-avaliar).

## Processo

Este documento foi escrito por um worker Claude Code sob o Orca. O prompt do sistema identifica o modelo como Claude Opus 5.5 (`claude-opus-5-5`), e a variável de ambiente `CLAUDE_EFFORT=high` indica o esforço. Não houve acesso a um registro do provedor para confirmar os dois de forma independente. As afirmações sobre código foram conferidas no checkout em `1fb00535`, e as imagens citadas foram abertas e inspecionadas.
