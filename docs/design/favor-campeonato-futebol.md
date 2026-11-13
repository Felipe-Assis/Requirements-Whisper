# Favor proposto — A tabela também joga

13/11/2026. **Brainstorming e design para revisão; nada implementado ou autorizado para produção de arte.** O número 15 organiza o roteiro documental. Não registra ID, label, contato, POI ou item no jogo. Escolha editorial desta proposta: abordagem B abaixo, ainda sujeita à revisão do usuário/coordenador.

Checklist documental (TodoWrite indisponível nesta sessão): pesquisa de catálogo/roteiros/agenda/mapa concluída; comparação de abordagens concluída; design e roteiro concluídos; conferência cruzada concluída. Não houve subagente, SDK, geração de imagens, alteração de runtime ou commit.

## Três abordagens

| Caminho | Experiência | Ganho / custo |
|---|---|---|
| A — Uma inscrição que não promete vaga | Um encontro para corrigir formulário, outro para ouvir o retorno | Pequeno e barato; repete parte da Academia e perde calendário e colaboração entre responsáveis. |
| **B — Copa de quatro times, três rodadas** | Inscrever, testar tabela e publicar uma remarcação; ouvir o que os participantes fizeram com a informação | Melhor equilíbrio: conflitos concretos, três pessoas com decisões próprias, documento persistente. Quatro encontros de 30/30/30/15 minutos. |
| C — Portal da liga | Temporadas, escala de árbitros, estatísticas e comunicação contínua | Dá escala ao website, mas vira outro produto e exige dezenas de estados sem ganho proporcional para um favor. Não recomendado nesta rodada. |

Recomendação: **B**, um website ficcional consultável e parcialmente operável dentro do jogo, sobre uma copa comunitária de futebol reduzido. Não é serviço hospedado, cobrança, inscrição pública real, aplicativo de apostas nem simulação de partidas. Não pressupõe regras de federação: o regulamento é um acordo ficcional dos participantes, apresentado antes da inscrição.

O protagonista ajuda a transformar combinações em informação confiável; não precisa ser atleta, torcedor, conhecer impedimento ou assumir manutenção eterna. O placar esportivo não recompensa a resposta técnica. O prazer está no humor dos encontros, nos três organizadores discordando com motivo e no retorno de quem encontrou o horário certo.

## O que o acervo já oferece

Fontes lidas: roteiros documentais 01–14 e catálogo `game/data/favores.rpy`; etapas em `game/data/favores_historias.rpy`; regras em `game/logic/favores_mundo.rpy:78–137` e `game/logic/favores.rpy`; agenda em `game/logic/agenda_semanal.rpy`; blocos das três `game/data/intermissoes_*.rpy`; mapa em `game/data/mapa_cidade.rpy`; `docs/design/favores-nucleo.md`, `regioes-favores.md` e `docs/restricoes-e-decisoes.md`. Os textos antigos de roteiro descrevem propostas, mas seus 14 IDs já existem no catálogo atual: não usar seus cabeçalhos antigos para concluir ausência de implementação.

Relação com os 14 favores: Mostra e Prova tratam interpretação/apresentação; Concurso, Campus e Foto tratam autoria, observação e destino; Feira e Jantar tratam posse e acordos; Cineclube e Varal tratam limites de material e exposição; Portfólio/Catálogo tratam apresentação e atualização; Academia trata disponibilidade; Voluntariado trata pessoas/horários; Animais trata apresentação e encontro responsável. A nova história precisa acrescentar **validação de registros e conflito de calendário, publicação versionada e confirmação de comunicação**, não apenas outra página mais bonita. Ninguém desses favores será renomeado ou transformado em organizador para economizar elenco.

O código aceita favores nos blocos `principal`/`legado`; isso não significa apenas luz do dia. Startup começa seu bloco principal da semana 6 às 18h e Corporativo começa o da semana 8 às 18h. Algumas notas antigas ainda dizem “só diurno”: o contrato novo deve seguir o código e testar horários naturais. As noites reservadas de terça/quinta para aula/grupo não recebem este favor. `game/story/favores/15_epilogo.rpy` já existe: o número deste documento não autoriza sobrescrevê-lo.

## Três homens novos, nomes provisórios

Todos adultos, brasileiros, ele/dele. As descrições abaixo são decisões propostas de design, não referências canônicas encontradas no acervo. Nomes ainda precisam de revisão global de homônimos antes do registro; busca inicial em nomes centrais e nomes dos favores não encontrou esses nomes completos. Não criar contatos de chat externo automaticamente.

| Pessoa | Identidade visual e origem | Função, desejo e agência |
|---|---|---|
| **Tomás Azevedo, 28** | Homem branco ruivo natural, pele clara com sardas, cabelo cobre curto ondulado, corpo largo; camisa azul desbotada de manga dobrada, calça areia, tênis. Nascido em Niterói, mora em Laranjeiras. Ruivo é aparência, não etnia. | Técnico de manutenção e voluntário responsável pela reserva do campo. Quer voltar a jogar sem passar o sábado no telefone. Pode recusar um horário sem autorização do espaço, admite ter lançado o mesmo campo duas vezes. Não é o “brigão ruivo”; humor seco e trabalho de bastidor. |
| **Danilo Moura, 25** | Homem negro, pele castanha escura, cabelo crespo curto com laterais baixas, rosto alongado, corpo magro; polo terracota e calça azul-escura, bolsa transversal. Criado no Rio, mora em Botafogo. | Estudante de Geografia e representante de um dos times, coordena inscrições por acordo do grupo. Defende uma lista clara e a possibilidade de a pessoa confirmar sem celular; gosta de mapas e não quer ser árbitro das amizades. Questiona prioridade por velocidade de conexão e decide retirar seu voto se houver privilégio para o próprio time. Não tem função física/atlética atribuída pela cor. |
| **Renato Nakamura, 31** | Homem brasileiro de ascendência japonesa, nascido em São Paulo e morando no Rio desde a adolescência; pele clara de subtom quente, cabelo preto liso médio preso atrás, rosto arredondado, óculos ovais; camiseta verde-musgo sobre manga comprida creme, calça grafite. | Educador de museu e goleiro amador, cuida dos avisos e da súmula por vontade própria. Quer que o trabalho invisível de comunicação seja reconhecido. Fala bastante, gosta de narrar lances ruins com solenidade e exige confirmação de recebimento. Não vira programador, calculadora ou especialista silencioso por ascendência. |

Os três podem detectar um defeito, mudar de ideia e recusar trabalho extra. Danilo valida inscrições, Tomás confirma disponibilidade física, Renato registra resultados e comunicação; o protagonista não toma essas autoridades. Todos participam das decisões de regulamento, sem três monólogos didáticos. Nenhum novo vínculo romântico necessário.

Paleta editorial: papel creme, azul ardósia e terracota, verde do gramado como ambiente. Evitar copiar azul clínico de ByeByeFumo, violeta/lima de GranaGo ou vinho/cobre de Compasso como identidade do website. Estado sempre escrito, nunca só cor; nomes/rostos/roupas distinguem os homens sem depender de cor de pele.

## Lugar, mapa e acesso

**Escolha proposta: mesa da organização no Parque do Aterro existente**, acesso pelas três rotas, `lugar` associado ao Aterro. Usar inicialmente o abrigo atual como ponto de conversa, com uma camada de prancheta e notebook, sem substituir o Varal nem pintar um campeonato permanente no fundo. Exposição do Varal, se concluída e vigente, continua no outro lado do abrigo; não remover obras para esta história. Se a composição não comportar essa convivência, propor contracampo próprio da mesa, não apagar estado alheio.

| Alternativa de espaço | Decisão e custo |
|---|---|
| Campus/Praça das Palmeiras | Barato e perto da Saúde; competiria visualmente com a Feira e exigiria justificar acesso comunitário ao campo universitário. Não escolhido. |
| Aterro existente | Reaproveita destino (âncora atual **1420,860** na base 2560×1440), viagens e abrigo dia/noite. Não cria marcador sobre o mapa. Novo acesso interno “Mesa da copa” apenas durante presença dos organizadores, sem fingir que uma sala existente já contém a ação. |
| Campo/quadra como novo lugar | Maior legibilidade espacial, mas exige nova posição validada na imagem do mapa, viagem/retorno, fachada, campo dia/noite e cenário fechado. Adiar; não inventar coordenadas ao lado do Aterro. |

Não confundir praça, gramado livre e campo reservado. O torneio ocorre em campo de futebol reduzido já narrativamente reservado pela organização **dentro do parque**, a mostrar em uma CG se a proposta for aprovada. Não há controle de partida nem passeio independente pelo campo nesta versão. Não se chama de futsal nem se desenha quadra coberta sem outra decisão de design.

Encontros podem ocorrer de dia ou à noite sob iluminação do abrigo. As rodadas ficam nos sábados das semanas 5, 6 e 7; a visita posterior relata somente o que já aconteceu. O sistema não abre sábado jogável nem força o jogador a viajar em dia ausente da campanha. Sem contribuição, os organizadores seguem com seu quadro manual, sem crédito atribuído ao protagonista.

Viagens atuais ao Aterro: campus 35 min/ônibus; Botafogo 15 min/calçada; Centro 15 min/calçada; Laranjeiras 15 min/ônibus; outro lugar no mesmo bairro 10 min; mesma localização 0. Viagem entre destinos durante exploração usa origem/destino atuais. O encerramento atual “Ir para casa” usa `cobra=False`, sem descontar minutos: a estimativa de ida e volta abaixo vale apenas para continuar explorando e retornar ao ponto de origem. Nenhum atalho gratuito entre bairros. Uma etapa de 30 min pede, como estimativa ida+atividade+volta ao mesmo ponto, 100 min desde campus e 60 desde Botafogo/Centro. Mostrar o custo real da ação, preservando o contrato atual de cobrança de viagem; não cobrar uma volta hipotética antecipadamente.

## Agenda proposta e estado persistente

| Etapa editorial | Janela / pré-condição | Custo da atividade | Mudança persistente |
|---|---|---|---|
| Conhecer e combinar | Principal semanas 3–4; convite não recusado | 30 min, energia 0 | Regulamento v1 e modo de receber pedidos; aceite explícito. |
| Conferir antes de abrir | Principal semanas 4–5; anterior em semana anterior | 30 min, energia −1 | Casos testados, calendário v1 validado, publicação pela organização ou entrega para revisão manual. |
| Remarcar sem apagar | Principal semana 6; anterior concluído até semana 5 | 30 min, energia 0 | Proposta v2, confirmação de campo, recebimentos dos quatro times, aviso substituído. |
| Ouvir o retorno | Principal semanas 7–8; anterior na semana 6 | 15 min, energia 0 | Relato, conclusão assistida ou revista, documento final e decisão de presente. |

Total obrigatório do percurso escolhido: 105 min de atividade em quatro semanas, além de viagens. Exemplo sem colisão de janelas: semanas 3/4/6/7; entrada tardia 4/5/6/7 também cabe. Não promete conciliar todos os 15 favores na mesma partida. Blocos principais observados têm 180 ou 210 min nessas semanas; isso demonstra margem inicial, não percurso testado com saldo real. Saúde usa Polo/campus, Startup usa Casarão, Corporativo usa Torre como origens possíveis, nunca fixas após exploração. Não ocupar terça/quinta reservadas, alterar aula, estender energia ou reescrever relógio para encaixar.

Adiar/recusar antes do início não cobra etapa; viagem realizada permanece. Interromper depois do aceite conserva rascunho e custo único da etapa, retomada só cobra novo trajeto. Sem saldo suficiente, não entra. Fechar janela deixa “não concluído / organização assumiu”, sem culpa, recompensa retroativa ou falsa etapa feita. Visita pública sem tarefa continua possível quando o POI geral estiver aberto. Retomadas não criam novas reservas esportivas. `continuar depois` não equivale a `recusado`.

Campos conceituais, **não defaults/IDs registrados**: convite; etapas pagas/concluídas; modo de inscrição; rascunho e versão pública; relatório de casos testados; confirmação do campo; recebimentos por time/versão; correção assistida ou própria; relato ouvido; crédito aceito; presente recebido/destino. Reutilizar cópia de registros e helpers de favor para rollback/save-load; não criar serviço, banco ou segunda economia. Uma ação de publicar grava versão e histórico juntos; reabrir documento não republica nem dá pontos.

## Website: conteúdo e casos concretos

Uma simulação local em Ren’Py com três abas: **Inscrições**, **Jogos**, **Avisos**. Texto, tabelas, foco e botões são UI operável; moldura, emblema e retratos são arte estática. O notebook guarda versão publicada e revisão pendente, sem arquivos web externos ou backend. Reaproveitar `favor_folha` para escolhas e o padrão de documentos consultáveis; a necessidade de uma screen de três abas deve ser validada pelo integrador, sem criar framework. Publicar significa atualizar a página ficcional pela organização, não acessar internet real.

Regras ficcionais propostas: quatro times, futebol de cinco, elenco de 5 a 8 adultos por time, uma pessoa não pode estar em dois elencos ativos; participar não exige matrícula universitária. Sem idade/data de nascimento, CPF, telefone ou condição médica reais: casos usam identificadores de teste e declaração adulta. Pedido recebido não é vaga confirmada. Duas políticas válidas para preencher vagas: ordem dos pedidos completos OU janela de recebimento com sorteio documentado se exceder quatro. Ambas aceitam que Danilo registre pedido presencial com comprovante; cor/etnia/gênero não entram na prioridade. Não escolher critérios depois de ver quem ganhou.

Quatro times fictícios: Amendoeiras (A), Maré Alta (B), Trilhos (C), Palmeiras (D). Lista de espera separada, no máximo um time de demonstração, sem jogador nominal novo. A página mostra o motivo da pendência e “quem pode confirmar”. Estados: rascunho → recebido → pendente ou validado → confirmado/espera; desistência registrada, nunca apagada para esconder erro. “Pendente” não consome vaga; somente quatro confirmações, e repetir confirmação mantém quatro.

Tabela inicial de três rodadas: R1 A×B e C×D; R2 A×C e B×D; R3 A×D e B×C. Mesmo campo, dois horários 14h e 14h30, jogos de 20 min e intervalo de uso de 10 min. Tratar como regra desta copa, não futebol profissional. Cada rodada é um sábado diferente. A agenda do torneio é interna ao documento e usa “sábado da rodada 1/2/3”, com referência à semana ficcional; nunca data do computador.

Classificação: vitória 3, empate 1, derrota 0; desempate por saldo de gols, depois gols marcados; persistindo igualdade, sorteio registrado pela organização. Exemplo de teste: A e B empatados em pontos, saldo +2/+1 coloca A acima; igualdade completa mostra “desempate pendente”, sem desempatar por nome. Nenhum placar real depende da escolha técnica do jogador; amostra é claramente rotulada “dados de teste”.

Conflito sem quiz: arrastar/selecionar C×D para 14h no mesmo campo faz a página apontar a sobreposição com A×B. Dois caminhos oferecidos: manter 14h30 com confirmação OU propor nova janela ainda pendente. A primeira publicação só ocorre após validação; pedir que Tomás revise é solução legítima, com memória de ajuda. A mudança de rodada 2 para 16h/16h30 só fica pública após campo confirmado e ciência dos quatro times. Aviso antigo fica “substituído pela v2”, não some. Falha de recebimento mantém “aguardando resposta”; a UI não promete presença.

Esboço textual da aba Avisos:

```text
Copa do Aterro · Jogos · Avisos
Público: versão 1, sábado R2, 14h / 14h30
Revisão 2: 16h / 16h30 — aguardando Palmeiras
Campo: confirmado por Tomás
Amendoeiras ✓ ciente | Maré Alta ✓ ciente | Trilhos ✓ ciente
Palmeiras: sem confirmação (Renato vai conversar)
[Ver diferenças] [Guardar rascunho] [Pedir revisão]
Publicar revisão: indisponível — falta uma confirmação
```

O jogador escolhe abordagem de inscrição e forma de explicar aviso; muda o documento, os responsáveis retomam a decisão e a consequência aparece no relato. Errar em simulação produz motivo e reparo, sem humilhar ou reduzir nota do estágio. Nunca marcar teste aprovado por olhar uma CG. Os seis artefatos prioritários das mainquests continuam independentes: possível fala de ponte com critérios na Saúde, experimento na Startup ou histórico no Corporativo só quando registro real já existe; sem registro, usar a fala geral do roteiro.

## Matriz de produção proposta — nada a gerar agora

| Elemento | Necessidade / estados | Dependência e limite |
|---|---|---|
| Três sprites masculinos | **2 roupas × 3 poses por roupa × 3 homens = 18 sprites planejados** | Aprovar identidades primeiro; roupa A nos encontros 1–2, B nos 3–4, três gestos próprios por roupa. Âncoras incluídas nos 18. Nada produzido: não declarar a diretriz cumprida por assets. Retratos/avatar recortados das âncoras, sem novas caras. |
| Ícone do favor | Calendário com pequeno círculo de bola e duas linhas deslocadas; SVG no padrão atual | Rótulo “A tabela também joga”, sem troféu/coração. Não usar imagemgen para copiar um SVG simples. |
| Website/UI | Três abas, recebido/pendente/confirmado/espera, v1/v2, conflito, teste e aviso substituído | Renderizar texto/dados no motor; nenhum screenshot “correto” pintado no PNG. Teclado, texto ampliado e contraste testados. |
| Objetos | Prancheta, cartão de consulta opcional e página com casos testados | Reusar molduras compatíveis; texto e versão em camada. Notebook já existente, não oferecer outro computador como prêmio. |
| Fundo mesa | Abrigo dia/noite existentes; camada removível de organização | Avaliar convivência com exposição/objetos do Varal antes de desenhar contracampo. Sem novo prédio ou marcador de mapa. |
| CG principal | Os três à mesa: Tomás segura folha antiga, Danilo aponta diferença e Renato confirma um aviso no celular; rostos/gestos acima da faixa de diálogo | Após confirmação v2, antes do relato; texto fica ilegível ou em camada. Sem placar/vencedor ou jogador atleta. Se gancho cobre noite, variante real necessária; aprovar contrato antes. |
| Campo | Uma vista de apoio opcional do campo, sem gameplay, na devolutiva | Não é requisito para página funcionar; decidir só após revisão do roteiro. Sem fachada/interior novo nesta proposta. |
| Áudio | Reusar ambiente do Aterro/abrigo, clique e confirmação existentes | Revisar contexto de áudio: o resolver atual associa abrigo a Varal/chuva; não herdar chuva para conversa seca. Som de bola/apito apenas se cena de campo aprovada e arquivo adequado existir; nenhuma trilha por PNG, sem alegar audição. |

Recompensa principal é documento consultável “Casos que a tabela aprendeu”, com somente decisões/testes realizados, sem aprovação profissional. Presente opcional: cartão dobrável do calendário, entregue após retorno; aceitar/recusar e guardar mochila/quarto se slot suportado. Não é ingresso VIP nem vaga no time. Desbloqueio pequeno: consulta pública das versões e convite para ouvir a próxima atualização, sem nova etapa obrigatória, acesso a vestiário ou posse de bola/apito. Não introduzir empréstimo sem propósito e devolução reais.

## Revisão de produção e cronologia — ainda proposta

**Figurinos e gestos:** cada combinação pessoa/roupa tem três poses distintas, não apenas troca de boca. Roupa A é a descrita na tabela de identidades. Roupa B aparece nas visitas posteriores como roupa cotidiana diferente, sem mudança obrigatória por clima, identidade ou função.

| Homem | Roupa B proposta | Três poses em A (encontros 1–2) | Três poses em B (encontros 3–4) |
|---|---|---|---|
| Tomás | Camiseta ferrugem, camisa bege aberta, jeans escuro | Segura prancheta contra o vento; compara reserva com dedo; mãos abertas ao admitir conflito | Mostra reserva revista; braço apoiado no banco na pausa; oferece cartão sem entregá-lo antes do aceite |
| Danilo | Camisa azul-clara de manga curta, calça marrom, mesma bolsa | Apoia papel com garrafa; indica pendência; recua a mão para ouvir contraproposta | Aponta diferenças entre versões; braços relaxados ao ouvir resposta; segura cópia durante relato sem presumir presente |
| Renato | Camisa ameixa sem estampas, camiseta cinza, calça azul-escura, mesmos óculos | Inclina notebook para consulta; anota caso; gesticula como narrador na brincadeira | Confere celular; abaixa aparelho para conversar; aponta a seta na cópia |

Total planejado: **18 sprites**, mais nenhum avatar independente. Props móveis podem ser camadas, mantendo as três silhuetas gestuais por roupa. Produção ainda zero; aprovação de design não prova cumprimento visual. CG do encontro 3 deve usar as roupas B, não as âncoras A por conveniência. Não acrescentar roupa de jogador sem uma cena que a use.

**Calendário ficcional revisado:** R1 sábado da semana 5, R2 sábado da semana 6 (14h/14h30 → 16h/16h30), R3 sábado da semana 7. Visitas 1 e 2 acontecem em 3/4 ou 4/5, remarcação somente na semana 6, relato na 7 ou 8. Isso evita dizer que a R1 já aconteceu na segunda-feira da semana 5 da Startup e impede relatar a R2 antes do sábado da semana 6. R1 não se move conforme a visita do jogador; a organização fecha as inscrições antes dela. Na semana 7 o campeonato ainda aguarda R3; na 8 o diálogo reconhece as três rodadas, sem inventar campeão.

Conferência de orçamento, **cenário calculado de início do bloco, sem outras ações anteriores**, com origem habitual da rota e etapa de 30 min nas visitas 1–3 / 15 min na 4:

| Rota / percurso 3,4,6,7 | Início do bloco em cada semana | Chegada → fim da atividade | Saldo após ida+atividade |
|---|---|---|---|
| Saúde, Polo → Aterro, 35 min | 15h; 11h30; 16h; 15h30 (210 min cada) | 15h35–16h05; 12h05–12h35; 16h35–17h05; 16h05–16h20 | 145;145;145;160 min |
| Startup, Casarão → Aterro, 15 min | 15h; 14h30; 18h; 11h30 (210/210/180/180 min) | 15h15–15h45; 14h45–15h15; **18h15–18h45**; 11h45–12h | 165;165;135;150 min |
| Corporativo, Torre → Aterro, 15 min | 15h; 13h; 15h; 14h (180 min cada) | 15h15–15h45; 13h15–13h45; 15h15–15h45; 14h15–14h30 | 135;135;135;150 min |

No percurso tardio 4/5/6/7, a visita 2 termina na semana 5 às 17h05 na Saúde, 16h45 na Startup e 15h45 no Corporativo; saldos 145/165/135 min. Se continuar explorando e voltar à origem, descontar mais 35/15/15 min respectivamente; “Ir para casa” ao encerrar segue a regra sem cobrança do motor. Não somar ida novamente para quem já está no Aterro. A visita 2 exige energia disponível para −1; não há evidência nesta revisão de saldo real após escolhas anteriores.

Fontes: blocos em `intermissoes_saude.rpy:57–109`, `intermissoes_startup.rpy:61–122`, `intermissoes_corporativo.rpy:68–98`; `MAPA_TRAJETOS` e `im_deslocamento_casa_info` em `logic/intermissao.rpy:511`. Início de cena com `mesmo_dia=True` pode ajustar o relógio: a tabela é limite de planejamento, não captura de gameplay. Saúde chama suas semanas 6/7 de “Dia da codificação”/“Dia dos testes”, sem dia da semana explícito; **propor** esses encontros antes do sábado da respectiva semana, mas confirmar essa ordem no contrato narrativo antes de implementação. Não inventar data absoluta nem afirmar que a agenda diária já prova isso.

Portanto: há margem numérica inicial nas três rotas e uma noite natural obrigatória na Startup; falta comprovar saldo após ações, energia, presença dos três, acesso/camadas do POI e cronologia diária da Saúde. Se a semana 6 for perdida, a organização assume a remarcação; não abrir visita atrasada na 7 para alterar rodada já passada. Quatro visitas continuam suficientes, sem quinta etapa obrigatória. Regras de jogo são o acordo ficcional desta copa, não regulamento de federação.

**Ritmo:** cada encontro alterna problema prático, interação pessoal e decisão curta. Os casos de validação ficam agrupados numa bancada consultável, com ajuda disponível, não seis perguntas obrigatórias em fila. A pausa de Tomás, a narração de Renato e a defesa de Danilo da confirmação por qualquer canal são cenas com função própria. A diversão não depende de preencher todos os campos: inclui perceber a contradição, negociar responsabilidade e voltar para ouvir pessoas reconhecíveis.

## Critérios para aprovar a proposta e futura integração

Revisar nomes/identidades, escolha B, duração, ponto no Aterro e regras da copa antes de arte. O integrador deve validar ID único, catálogo/ordem, presença e portas, compatibilidade dos estados com saves, acesso nas três rotas e orçamento do percurso. Os nomes conceituais deste documento não são autorização para registrar `favor_15`.

QA futuro: 5/8 atletas válidos e 4/9 inválidos; repetição entre elencos; comunidade sem matrícula válida; quinto time em espera; confirmação dupla idempotente; mesmo campo/horário bloqueado; troca de data não troca adversários; empate total não decidido por alfabeto; aviso sem um recebimento não publicado; manual e digital têm comprovante; cancelar preserva rascunho; nenhuma cobrança antes do aceite; interrupção/rollback/save-load sem custo ou presente duplicado; recusa/falta sem punição; versão consultada corresponde ao histórico; três rotas com saldo real e noite principal; retorno sem participação não atribui autoria; coexistência com Varal. São critérios propostos, **nenhum teste executado**.

Roteiro completo: [15-campeonato-proposta.md](../roteiros/favores/15-campeonato-proposta.md). A próxima decisão é revisar esta proposta, não iniciar produção.
