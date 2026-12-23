# Joice: mais presença, planos novos e um favor de TI

Plano de 23/12/2026, escrito antes de produzir. Branch `evolucao25d-joice`, sobre `evolucao25d-integracao`
(`e8a18bf5`) com o trabalho do grupo g1 já junto.

## O que ela já tem

| Material | Onde aparece | Situação |
|---|---|---|
| Campus (5 expressões em pé, 5 à mesa) | semanas 1 e 4, favores 03, 08 e 09 | muito usada; a semana 4 repete o plano da semana 1 |
| Casa (3) e tapete (2) | semanas 3 e 6 | a semana 6 repete o tapete da 3, embora o texto e a ilustração sejam na escrivaninha |
| Chuva (3) e sofá (2) | semana 5 | bem resolvida |
| Passeio (3) e banco (2) | favor 09 | bem resolvida |
| Casual preto (3) e café (2) | só no café da semana 2 | **pouco usada** |
| Praia (3) | só no passeio da semana 7 | pouco usada, mas pede praça ou orla |
| Celebração (3) | semana 8 | certa para o momento |
| Mensagem de voz na abertura | toda partida, antes das vagas | cartão parado com um retrato de 70 px: é a primeira vez que se vê Joice |

O grupo g1 encenou os oito encontros e os favores 03, 08 e 09. Falta a Joice uma história em que o problema
dela seja de computador: hoje ela só comenta as telas de quem joga.

## Conceitos

1. **"Final, agora vai"**: ela reduziu o desenho da coleção para mandar por mensagem e salvou por cima do
   original. Tema: versões, cópia de segurança e teste de restauração.
2. **A etiqueta que conversa**: uma página aberta por QR code na etiqueta da peça. Tema: texto alternativo,
   contraste e link que não quebra. Repete a prévia de interface e o catálogo de Sérgio.
3. **A planilha das medidas**: pedidos com "1,70", "170" e "70" na mesma coluna. Tema: unidade e validação de
   entrada. Bom, mas perto demais dos exercícios de requisitos das três rotas.

**Escolhido: 1.** Nenhuma rota trata de backup, o problema acontece com qualquer estudante, e conversa com o arco
dela: na semana 6 ela guarda o desenho antigo ao lado do novo porque não quer "que pareça que comecei sabendo".
Guardar versão é a mesma ideia, no computador.

## O favor `versoes_joice`

| Etapa | Semanas | Lugar | Roupa | Assunto |
|---|---|---|---|---|
| `preparar` · O arquivo que encolheu | 4 a 7 | sala do campus e laboratório didático | campus | recuperar sem piorar |
| `retorno` · A cópia passou no teste? | 5 a 8 | café da esquina | casual preto | testar a restauração |
| `continuidade` · Um recado para cada versão | 6 a 8 | casa dela, só com visita combinada | casa | escrever o que mudou e por quê |

Convite explícito, sem prazo que bloqueie a história. Conclui no `retorno`; a visita é opcional.

**Decisão 1, recuperar.** Adequada: parar de salvar e baixar, com outro nome, a versão de ontem do histórico da
pasta sincronizada. Ampliar a imagem pequena: ela fica do tamanho certo e sem o detalhe (1080 px na largura de um A2
dão 46 pontos por polegada; a gráfica pediu 300, ou 7016 px). Copiar o pen drive por cima: traz o vestido antigo e substitui
arquivos mais novos.

**Decisão 2, conferir a cópia.** Adequada: restaurar numa pasta separada, em outro computador, e abrir em tamanho
real. Confiar no "concluído": o aviso diz que a cópia terminou, não que tudo estava incluído. Contar arquivos: o
número bate e um deles tem 0 KB. Nos três caminhos aparece que a pasta de moldes tinha ficado de fora.

**Decisão 3, o recado da versão.** "Ombro solto: o braço levanta sem puxar a costura" diz o que mudou e por quê. "Ajustes"
e "Versão 9, final" obrigam a abrir tudo outra vez.

Cada distratora mostra a consequência num ensaio, sem perda real, e leva à revisão feita junto com ela. Como nos
outros favores, nada entra na avaliação do estágio (`aprendizagem`) nem certifica domínio.

## Encenação

O cenário original continua como plano aberto e o novo é mais um plano. Cena longa alterna os dois; cena curta
pode ficar num só. O laboratório didático já existia e quase não era visto: ele abre a primeira etapa do favor.

| Momento | Planos | Movimento |
|---|---|---|
| `preparar` | parede do mural (plano do g1), laboratório didático aberto (original), monitor de perto (novo) | ela vem da porta com o notebook no antebraço; corte para o laboratório; foco vai do rosto ao desenho no monitor, que muda com a escolha |
| `retorno` | café aberto (original), mesa da janela | aproximação no HD entre os dedos; o fundo sai de foco quando o teste falha; abre no fim |
| `continuidade` | sala da casa (original), escrivaninha de lado (novo) | começa de pé, no plano aberto; corte para a escrivaninha; a câmera sobe até o mural |
| Abertura | quarto, com a mensagem de Joice viva: pisca e fala | sem câmera |
| Semana 4 | mesa a cena toda (original); a sala do quadro só no abraço aceito | sentada como base; de pé para o abraço, e de volta à mesa |
| Semanas 3 e 6 | sala (original), tapete com a mesinha ao lado (novo); na 6, escrivaninha de lado a partir da escolha | foco do desenho ao rosto; os dois planos seguem a mesma hora |
| Semana 5 | sala na chuva (original), sofá de perto (novo) | dela para a janela |
| Semana 8 | igual, com uma lembrança do favor se ele aconteceu | |

## Arte gerada

Onze imagens, pela assinatura do Codex com `tools/arte/gerar_codex.py`, uma ou duas por vez, sem excedente pago:

- dois planos: bancada do laboratório de perto e a escrivaninha da casa dela (a noite é tratamento da mesma imagem);
- seis poses: notebook no antebraço, sentada na cadeira do laboratório, HD na mão, apoiada na cadeira da
  escrivaninha, braços abertos e a selfie com o caderno;
- a etiqueta bordada;
- duas folhas de rosto: piscar e falar das seis poses, e as expressões de laboratório, HD e escrivaninha.

Os desenhos que aparecem nas telas saem do caderno que já existia (`caderno_colecao.png`), sem imagem nova.
Prompts em `prompts/joice.json` e caixas dos rostos em `prompts/joice-rostos.json`.

### Segunda leva, depois da revisão do dono

O dono achou a pose de braços abertos menor, mais magra e menos detalhada que Joice. Lado a lado com as originais,
o mesmo valia para o HD, o café, o mural, o celular e o notebook; no tapete e nas poses com cadeira o cabelo tinha outra cor.
Todas foram refeitas como edição do desenho original dela (campus, casa ou casual preto), mudando só braços, pernas e objetos.
Passaram sem mudança as poses da mesa, do sofá, do banco e a selfie.

Vinte e cinco imagens: 17 poses e expressões, um estudo do tapete que só serviu de referência, quatro planos próximos
(tapete de dia, de tarde e de noite; sofá na chuva) e três folhas de piscar e falar. A tarde da escrivaninha é
tratamento da imagem que já existia.

| Lugar | Antes | Agora |
|---|---|---|
| Tapete | Joice com cerca do dobro do tamanho da mesinha, que cobria as pernas | plano próximo com a mesinha ao lado, na escala dela |
| Sofá | a mesma diferença, com o braço do sofá recortado na frente | plano próximo na escala dela |
| Escrivaninha | Joice pequena perto da mesa (zoom 0,60) | zoom 0,86, com a cadeira na altura da mesa |

### Ajuste fino, depois do aceite

- Abraço: a câmera fica entre as duas versões anteriores e a blusa voltou à malha lisa do desenho original. Só a
  blusa mudou na pose, então os recortes de olhos e boca continuam valendo.
- Tapete: o plano `joice_chao_*` afasta e sobe a câmera. O tapete e as pernas cruzadas ficam acima da caixa de fala,
  também com texto maior. O pedaço que já existia ficou na mesma escala, e Joice encolheu junto com ele. Os planos
  `joice_tapete_*` ficam para os saves que pararam neles.

## Joice perto dos projetos principais

O dono pediu e confirmou em 23/12/2026: um encontro opcional por rota, na semana 6, com Joice e um colega homem da
equipe, porque as três rotas já têm bastante presença feminina. A Startup é a maior e tem escolhas; Saúde e Corporativo
são curtas. Roteiro em `game/story/joice_projetos.rpy`.

Joice é a pessoa de fora. Não entra na equipe, não vê código, tela da empresa nem dado de gente real, e não decide nada.
O encontro não muda amizade, registros, avaliação nem final; as escolhas ficam só em `joice_projetos`, para uma fala na
semana 8.

| Rota | Com quem | O que acontece | Tema |
|---|---|---|---|
| Startup | Davi, que faz o app no celular e tem pressa de ajudar | Sessão de teste de sexta, já anunciada por Lorena em `st_16`. Joice tenta registrar aviamento e para na categoria | Conta de ensaio, observar em vez de explicar, uma pessoa é pista e não prova |
| Saúde | César, dos testes, sem ideia para os pacientes de ensaio | Na calçada do café, ela inventa pacientes como inventa quem veste suas roupas. Dona Amparo Sant'Anna d'Ávila vale três casos de teste | Dado fictício do zero, por que trocar o nome não anonimiza, casos de borda |
| Corporativo | Edson, que abre os chamados e recebe só "Resolvido" | No café do térreo, ele quase mostra a lista com nomes e guarda o celular. Ela compara com a etiqueta "pronto" do ateliê | Confidencialidade, solução escrita, quem confirma que ficou bom é quem pediu |

Escolhas da Startup, sem punição e com a revisão dentro da conversa:

| Decisão | Adequada | Distratoras e o que acontece |
|---|---|---|
| Com que conta ela entra | A de ensaio, de uma estudante inventada | A de Davi: o pastel das 2h10 aparece antes do teste. A de uma usuária sem o nome: os outros gastos ainda a identificam; Davi não abre |
| Ela para no meio da tarefa | Segurar a ajuda e perguntar o que esperava encontrar | Apontar: ela salva em quatro segundos, e para de novo quando ninguém aponta. Perguntar se gostou: "É bonito" não diz o que mudar |

Lucas, Otávio e Kauã ficaram de fora desta vez. Lucas e Kauã têm menos relação com a tarefa de cada cena, e Kauã
repetiria o tom brincalhão de Davi. Só poses e cenários que já existiam; a calçada do café estava em arquivo e nunca
tinha aparecido no jogo.
