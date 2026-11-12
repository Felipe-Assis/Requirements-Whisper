# Joice — uma CG por figurino real

Proposta e produção de 12/11/2026. Roteiro por **codex/gpt-6-astra**, conforme verificação externa do coordenador no `worker-list` do dispatch `ctx_2064dac786c1` (mensagem `msg_5d82862bbdd7`); não é identificação por introspecção. Imagens via image_gen built-in. Integração de código pertence ao worker `ctx_33c1729bbc0a`.

- [x] Ler rotina, figurinos, encontros, favores e CGs; inspecionar sprites e fundos.
- [x] Fechar matriz e ganchos com o integrador.
- [x] Gerar e revisar cinco CGs; registrar fontes, hashes e limites.
- [x] Entregar caminhos estáveis ao integrador.

## Inventário que determina a cobertura

Sete roupas reais, todas com sprites carregáveis no checkout. `chiclete`, `thinking`, `positive`, `caring` e `laugh` são gestos; portrait não é roupa. O look chamado praia está usado **na praça do campus**, não implica ida à praia. Peça no manequim de J3 e desenhos do caderno são estudos, não figurinos vestíveis adicionais.

| Look exato | Identidade visual | Uso real | CG e decisão |
|---|---|---|---|
| campus | Jaqueta jeans carvão, gola marrom, jeans azul, tênis; cachos pretos soltos | Semanas 1/4 e fallback campus | Nova `j6_campus.png`, estudo na semana 1 |
| casa | Cardigã verde de tranças, camiseta creme, calça terracota, chinelos creme | Semanas 3/6 em casa com convite | Nova `j9_casa.png`, revisão na semana 6 |
| passeio | Vestido mostarda de alças no pescoço, cinto circular, sandália | Favor foto e concurso; rotina antiga preservada pelos helpers de favor | Reusar `j2_cafe.png`, `j2_cafe_noite.png`, `j2_orla.png`; J3 adicional |
| chuva | Corta-vento azul-petróleo, camiseta creme, jeans escuro, botas e guarda-chuva | Semana 5 em casa | Nova `j8_chuva.png` |
| celebracao | Vestido longo magenta de um ombro com flor grande; coque preto | Semana 8, casa ou campus | Reusar `j5_casa.png` e `j5_campus.png` |
| casual_preto | Top preto assimétrico, faixa preta no pescoço, saia curta plissada, sandália preta | Semana 2, joice_cafe, se três gestos carregáveis | Nova `j7_casual_preto.png`; J2 mostarda não substitui |
| praia | Camisa listrada azul/branca aberta, regata preta, short creme, chinelos azuis, óculos no cabelo | Semana 7, joice_passeio, se três gestos carregáveis | Nova `j10_praia.png` |

J1 seco/chuva contém jardim e gato **sem Joice**, portanto não cobre nenhum figurino. A inspeção visual de J2/J3 confirma passeio; J5 confirma celebração. Não regenerar essas CGs válidas. Nenhuma arte original será sobrescrita por este lote.

Fontes: `game/data/joice.rpy` (JOICE_ROTINA, JOICE_ROUPA_ENCONTRO, JOICE_LOOKS_ATIVOS), `game/logic/joice.rpy` (joice_roupa e memória), `game/story/joice.rpy`, `game/logic/favores_mundo.rpy` (favor_joice_roupa), `game/story/favores/09_foto_joice.rpy`, `03_concurso_joice.rpy` e `game/data/cgs.rpy`.

## Contrato comum para as três rotas

Expandir os labels já chamados por `joice_encontro`, compartilhado por Saúde, Startup e Corporativo. Não duplicar cenas por rota. Primeiro encontro tardio continua se apresentando; uma lembrança só aparece quando existe em `joice_encontros`. Sem preferência romântica presumida, biografia nova, prêmio no concurso, coleção terminada ou garantia técnica. Joice pode ouvir uma situação **já vivida** via `joice_compartilhar_projeto`, que filtra `registros`; nunca antecipar lançamento ou resultado.

Custo atual confirmado em `game/logic/intermissao.rpy`: conversar = 30 minutos, energia 0, amizade +0,5 sujeita aos tetos já existentes; deslocamento permanece calculado pelo mapa. Usar o pagamento/recompensa do encontro existente, uma vez; estas expansões não criam ação nem custo adicional e não chamam `advance_minutes` ou recompensa por conta própria. Guardar a escolha existente em `joice_escolha`; conclusão continua em `joice_encontro_concluir`. Nenhuma flag nova obrigatória: a memória semanal já registra rota, escolha e local. Visualização de CG segue a galeria/mecanismo existente. Recusar conversa ou preferir só companhia não deve perder recompensa de amizade.

As cinco artes iniciais são diurnas; a variante J9 noturna entregue no adendo abaixo cobre o encontro após18h. Mostrar somente com look exato e local correto, entre 6h e antes de 18h; nunca trocar roupa para forçar CG. À noite, usar j9_casa_noite no gancho doméstico da semana6; nos demais ganchos diurnos ou em fallback campus, executar as falas compatíveis com sprite/fundo atual e omitir a CG. Isso mantém acesso ao encontro e não exibe sol à noite. Cobertura significa ao menos uma CG acessível por roupa em condições reais, não garantia de ver todas em qualquer partida. Casa/chuva exigem convite voluntário; não punir quem prefere encontros fora.

Entrada: `cg_mostrar(id)` depois do gesto introdutório, com `window hide` e avanço dispensável por clique para ver a composição; restaurar `window auto` antes das falas. Isto é necessário sobretudo em J6/J7/J9, cujas mãos/folhas ocupam parte da faixa inferior. Não usar espera obrigatória. Não sobrepor outro sprite de Joice à CG. Saída: `cg_retirar()` antes de menus/artefato em tela ou ao encerrar o bloco, restaurando roupa/pose e BG atuais. Jamais deixar CG na volta ao mapa, no chat ou sobre o caderno. O integrador deve usar o mecanismo existente de ocultação/restauração de screens e verificar crop 16:9 e save/load.

## Semana 1 — O ombro que pediu a palavra

**Gancho:** em `joice_semana_1`, depois de fechar `joice_olhar_caderno`, antes da pergunta sobre o olhar. CG `j6_campus`, roupa campus, mesa do campus. Não usar a caneta do jogador no desenho: ela ainda pode ser emprestada depois. Na imagem, Joice usa seu lápis comum.

Ela gira uma folha e a segura com a palma para que não deslize. O ombro desenhado parece ainda maior de cabeça para baixo. **Entrar CG.**

Joice: “Pronto. Virei a folha e o ombro continuou mandando na conversa.”
Narrador: “Ela encosta o lápis na cintura do desenho, mas olha para você antes de marcar.”
Joice: “Era aqui que eu queria que o olho chegasse. Onde o seu parou?”
**Retirar CG e oferecer as escolhas existentes**, agora com respostas mais concretas:
- Ouvir: “No ombro.” Ela ri sem se desculpar e aproxima o segundo desenho. “Então preciso mudar o desenho, não explicar melhor a surpresa.”
- Comparar com tela: o jogador descreve uma tela cheia de botões sem mostrar dados reais. “Se eu preciso narrar a ordem inteira, talvez a ordem não esteja visível.” Ela faz **uma** marca, sem redesenhar tudo.
- Pausa: ela fecha a pasta sem insistir. “O ombro pode esperar. Qual foi a coisa mais boba que te fez rir hoje?”

**Consequência:** guardar ouvir/estudar/pausa como já previsto; semana 4 pode recuperar a decisão apenas se semana 1 ocorreu (“Dessa vez trouxe só o que quero comparar”). Manter empréstimo de caneta e devolução existentes depois deste bloco. Não afirmar que o estudo já foi testado em pessoa.

## Semana 2 — A cadeira passa no teste

**Gancho:** `joice_semana_2`, ramo “Ficar um pouco sem discutir trabalho”, depois de `joice_escolha = pausa`; apenas café e casual_preto para a CG. Antecipar nesse ramo a chegada do café e ajustar a frase final para não fazê-lo chegar duas vezes. Nos outros ramos, chegada continua no final.

Narrador: “O café chega. Joice vira o celular para baixo e testa o encosto com um movimento cauteloso.”
**Entrar `j7_casual_preto`.**
Joice: “Essa cadeira é confortável ou a gente está com medo de levantar?”
Narrador: “Ela se inclina um pouco, escuta o rangido e ri antes que você responda.”
Joice: “Retiro a pergunta. Ela já deu opinião.”
O jogador pode responder, em menu **depois de retirar a CG**:
- “Ela pediu mais cinco minutos.” — “Vou respeitar. Raramente um móvel me entende.”
- “Eu também precisava sentar.” — o riso diminui, sem desaparecer. “Então fica. Não precisa inventar assunto.”

Ambas conservam `pausa`, sem custo ou afinidade extra. Não guardar nova flag só para a piada. Se for campus, trocar encosto/café servido por cadeira/garrafa existente, sem CG nem atendente inventado. O gesto de chiclete continua disponível, mas não é obrigatório na imagem. Os ramos ouvir e compartilhar preservam sua função; a confirmação da mensagem enviada na semana 4 continua condicionada à escolha ouvir.

## Semana 5 — Previsão: bolsa esquisita

**Gancho:** `joice_semana_5`, ramo pausa, em casa após o convite; chuva é fato desta semana. Look chuva. Guarda-chuva fechado à porta, longe dos tecidos, não reaparece na mão.

Narrador: “Joice acompanha uma borda escura da nuvem com o dedo no ar.”
**Entrar `j8_chuva`.**
Joice: “Aquela parece uma bolsa que eu teria vergonha de vender.”
Narrador: “Ela desenha uma alça invisível, inclina a cabeça e desiste com uma risada curta.”
Joice: “Ficou pior. Agora parece que eu tentei.”
**Retirar CG**, então escolher:
- “Serve para guardar preocupação.” — “Só se tiver fundo. Hoje eu trouxe bastante.”
- “Eu levaria um lanche.” — “Prioridade correta. A minha ia sair com fome e uma ideia ruim.”

Conservar `pausa`, sem resolver a frustração da personagem à força. Fechar com a chuva continuando e a cadeira aproximada, como hoje. Ramo ouvir mantém o tecido inadequado guardado para outro trabalho; não trocar isso por sucesso. No campus, mesma brincadeira diante da janela com roupa campus e sem CG de casa. Chuva só externa, nada de tecido ou sofá encharcado.

## Semana 6 — Guardar também a primeira versão

**Gancho:** `joice_semana_6`, em casa, depois de fechar caderno e dentro do ramo ouvir. Imagem `j9_casa`, roupa casa. Os dois desenhos pertencem ao estudo existente; não inventar coleção, diploma ou trabalho profissional.

Narrador: “Joice alisa a folha mais antiga. Uma ponta insiste em levantar.”
**Entrar CG.**
Joice: “Essa linha estava em tudo. Tirei e fiquei procurando onde ela tinha ido.”
Narrador: “Ela aproxima a versão nova sem cobrir a primeira.”
Joice: “Aqui ficou melhor para mover o braço. Mas eu precisei daquela bagunça para perceber.”
**Retirar CG**, pequena escolha:
- “Guardar as duas lado a lado.” — “Sim. Não quero que pareça que comecei sabendo.”
- “Pedir que conte o que mudou no teste.” — “A costura puxava. No papel eu só via a forma; com movimento, vi o problema.”

Ambas conservam ouvir. Se o favor de observação não foi realizado, **não afirmar teste acompanhado pelo jogador**: Joice relata sua própria revisão já estabelecida no roteiro. Não atribuir prêmio ou resultado do concurso que ainda virá. Fechar com ela guardando ambos e propondo escolher música; não tocar/selecionar áudio novo neste lote. Fora de casa, pasta na mesa do campus e roupa campus, sem CG doméstica. Luz da arte é fim da tarde: preferir janela 16h–18h; em outro horário, manter diálogo sem CG se o integrador julgar incompatível.

## Semana 7 — A sombra não ficou para a foto

**Gancho:** `joice_semana_7`, praça, logo após a frase “Parece uma estampa que muda...”, antes do menu atual. Roupa praia, sem deslocamento para praia real. Não transformar em sessão de fotografia do favor J2.

Narrador: “Joice abre a mão sob uma faixa de sombra. Quando tenta alinhar os dedos, o vento desmonta a forma.”
**Entrar `j10_praia`.**
Joice: “Ficou boa. Durou meio segundo.”
Narrador: “Ela procura a sombra outra vez, sem buscar o celular.”
Joice: “Hoje essa pode existir sem virar arquivo.”
**Retirar CG**, continuar menu existente:
- Perguntar sem falar de trabalho: ela cita a feira de objetos antigos como desejo, sem inventar visita passada.
- Valorizar companhia: “Também gosto. Posso sair sem uma novidade para apresentar.”
- Compartilhar estágio: chamar helper de fatos; depois “Gostei de ouvir. Agora escolhe: pela sombra ou pelo caminho mais curto?”

Escolha final de caminho é descritiva, não acrescenta trajeto cobrado nem abre lugar novo. Conservar passear/pausa/compartilhar. Em fallback campus, observar as palmeiras da janela sem gesto de caminhar e sem CG. Celular continua na bolsa; óculos ficam no cabelo; não há roupa de banho ou evento romântico.

## Reuso que fecha o arco

Semana 8 conserva J5 e a sequência de estudos concluída, **não uma coleção pronta**. O favor foto conserva J2 e o vestido passeio em qualquer semana de sua preparação; não substituir J2 pelo novo look preto só porque ambos aparecem no café. O concurso conserva J3, a peça no manequim e o resultado já escrito. Reutilização confirmada visualmente e por consumidores; não criar CG extra de celebração.

## Direção e referências

Os sprites exatos são autoridade de rosto/roupa, com cachos pretos e proporções adultas naturais. Cada imagem nova terá seu próprio ângulo e gesto: campus oblíquo alto e riso; café baixo junto à mesa e riso espontâneo; chuva perfil próximo e sobrancelha levantada; casa enquadramento lateral mais aberto e atenção aos desenhos; praça ângulo baixo em movimento. Usar materiais/reflexos dos BG finais vistos, sem colar sprites. Chuva fria, praça com luz neutra e sombra de folhas, café em sombra com recorte lateral; evitar banho âmbar comum às cinco.

Referências locais vistas: `images/evolucao/campus/campus_mesa.png`, `images/bg/cafe_esquina_tarde.png`, `images/evolucao/joice/casa_chuva.png`, `casa_tarde.png`, `casa_dia.png`, `images/favores/bg/praca_tarde.png` e `images/evolucao/joice/caderno_colecao.png`. Não usar Aterro ou foyer em revisão. Não importar rosto/roupa de pessoa externa. Cinco saídas aprovadas visualmente e instaladas; todas 1672×941. Prompts e hashes estão no manifesto `docs/arte/producao-cenarios-2026-11-12/joice-cgs-figurinos.json`.

Verificação final do integrador: três rotas, look novo ativo/inativo, convite aceito/recusado, noite, primeiro contato tardio, retorno de CG, custo único, galeria e restauração do fundo. Nenhum SDK ou runtime foi alterado por esta frente.


## Adendo — J9 noturna e acesso da Startup

A semana6 da Startup começa às18h; a janela16–18 da J9 inicial não cobria esse acesso. Entregue **game/images/cgs/j9_casa_noite.png**,1672×941, mesma câmera/Joice/gesto/figurino/objetos com noite real. No mesmo ramo ouvir de joice_semana_6, quando local=casa e roupa=casa, selecionar a variante se o período atual for noite; conservar J9 original entre16h e18h. Não adiantar relógio nem criar outra ação/custo. O encontro segue30min pelo fluxo existente e mantém as mesmas escolhas e consequências nas três rotas.

A conversa sobre guardar a primeira versão é idêntica; não precisa acrescentar evento ou fala para justificar a hora. Não aplicar escurecimento cg_noite sobre arte já noturna. Manter apresentação sem caixa avançável por clique, restaurar janela e retirar CG antes de menu/retorno. Campus/sem convite continuam no fallback compatível. Manifesto j9-casa-noite.json/md registra referências, backup, prompt, hashes e QA; validação em execução fica com integrador.
