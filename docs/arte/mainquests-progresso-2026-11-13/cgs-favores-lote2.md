# Cinco CGs restantes — contrato e identidades

## Atualização após capturas com texto ampliado

Os designs abaixo foram aprovados pelo coordenador em `msg_c08c3e8eb3dc`. A referência de produção `referencia-identidades-lote2.png` fixa as cinco identidades; não é um sprite implementado. Inspeção visual confirmou diferenças de idade, cabelo, roupa e traços, com Guto masculino. César e Tainá foram abertos como referências de acabamento do elenco.

Antes deste lote, foram corrigidas somente as CGs `favor_cineclube`, `favor_animais` e `favor_catalogo`: as capturas reais mostraram que a fonte ampliada cobre a imagem a partir de aproximadamente y560 em 1672×941. As novas composições concentram gestos essenciais acima de y530. Originais preservados em `_deprecated/cgs-antes-texto-ampliado`; prompts de revisão e hashes estão em `cgs-favores-manifesto.json`. Handoff `msg_d9b76a4f6241` solicita nova captura ao integrador. Inspeção da imagem não equivale a teste de execução.

13/11/2026. Arte/docs somente; sem runtime, SDK, HTML ou áudio. Contrato recebido do integrador em `msg_b38e6bf9d7e7`. IDs: `favor_prova`, `favor_feira`, `favor_jantar`, `favor_varal_chuva`, `favor_campus_avesso`, sob `game/images/cgs/`.

Checklist (TodoWrite indisponível): [x] pesquisar acervo e roteiros; [x] receber contrato; [x] abrir referências e produzir cinco âncoras; [x] revisar duas variantes noturnas e novo fundo noturno autorizado; [x] conferir hashes e entregar manifesto.

O integrador confirmou noite real nos ganchos Feira e Varal (`msg_e690b2c9ab04`): `FAVORES_BLOCOS` restringe o bloco, mas trajetos e ações podem avançar o relógio. Caminhos acordados: `favor_feira_noite.png` e `favor_varal_chuva_noite.png`. O coordenador acrescentou `aterro_abrigo_noite.png` ao escopo (`msg_2cb5f7d949ea`) para substituir visualmente o tint diurno atual; a troca de alias pertence ao integrador.

O nome exibido do personagem da Academia passou a **Antônio** por pedido do usuário (`msg_78c5a03d5294`). Identidade masculina, arte e IDs/pasta `malu` permanecem; prompts históricos são registros do pedido original, não nova nomenclatura de jogo. Nenhum nome está pintado na CG.

## Fontes de identidade antes de gerar

Busca em todo `game/images` e `docs/arte`, incluindo arquivos de proveniência/elenco; busca textual em roteiros, direção de elenco e casting. Não foram encontrados arquivos individuais canônicos de Nair, Lia do jantar, Guto, Dora ou Iara. `docs/design/audio-casting-direcao-final.md:58–64` também registra ausência de arte individual; sua informação vocal é somente contexto documental, não audição nesta sessão. Não associar Lia do jantar à Lia estudante ou arte de outro checkout por homonímia. `docs/arte/evolucao-figurinos.md:88` alerta que a Lia antiga não equivale automaticamente a uma identidade atual.

Roteiros 04/05/07 ancoram funções e relações: Nair responsável pela mesa e objetos; Lia moradora que cozinha e quer sentar junto; Guto morador que ampliou convite; Dora organizadora prática; Iara artista iniciante expondo pela primeira vez. Idades numéricas, traços físicos e roupas abaixo são **decisões visuais novas**, não fatos encontrados no roteiro. Nenhuma personagem narrativa nova será criada.

| Pessoa existente | Design a fixar na primeira CG | Distinção de elenco |
|---|---|---|
| Dona Nair | Mulher madura, aparência de cerca de 60–70 anos, pele escura, cabelo crespo grisalho curto, rosto largo com marcas de expressão, vestido terracota simples, brincos pequenos de madeira | Não repetir Helena (bob/óculos/vestido vinho) nem Célia; gestual de quem conhece objetos e negocia sem pressão. |
| Lia do jantar | Mulher adulta jovem, cerca de 25–30, pele oliva, rosto alongado, cabelo castanho em trança única, camiseta tijolo e avental cru | Não é Lia estudante nem Joice; aparência prática de moradora, não chef uniformizada. |
| Guto | Homem adulto jovem, cerca de 25–30, negro, cabelo curto torcido, rosto arredondado, camisa mostarda com listras finas escuras, calça jeans | Não substituir Colega de República nem copiar Bento/Malu; humor levemente constrangido pelo convite ampliado. |
| Dora | Mulher adulta madura, cerca de 45–55, pele clara com sardas, rosto anguloso, cabelo castanho preso baixo com fios grisalhos, jaqueta oliva sobre camiseta bege | Organizadora frontal/prática; não copiar Aline/Helena. |
| Iara | Mulher adulta jovem, cerca de 20–25, pele morena, rosto oval, cabelo preto longo ondulado, blusa azul-petróleo e calça escura | Artista protegendo envelope; não copiar Joice/Nara. Juventude não significa menor de idade. |

Proposta informada ao coordenador antes da geração (`msg_bf95b680bb21`). Estilo deve vir do elenco atual visto, sem reutilizar rosto. Primeiro arquivo aprovado passa a âncora de identidade para eventuais variantes, com referência e hash no manifesto.

## Momentos contratados

| CG | Gancho e saída | Ambiente/condição |
|---|---|---|
| Prova | Retorno semanas 5–8, fala “Faltou contexto no enunciado”; sair antes de Folha devolvida | `campus_sala_dia/noite`, Helena retorno; original e revisão ainda não preenchida, sem nota pintada. |
| Feira | Preparar semana 7, após Mesa de trocas, “Gostou de alguma coisa”; sair antes menu | `praca_feira_ocupada`/noite; Nair e luminária ainda pertencente a ela, sem entregar item ao jogador. |
| Jantar | Preparar semanas 3–4, após O que já chegou à cozinha, “Quero comer com vocês”; sair antes Uma refeição possível | Cozinha tarde/noite; também almoço real. Mesa recolhida, passagem livre, pote privado fechado, salada já presente, sem cardápio decidido. |
| Varal | Preparar semanas 5–6, após aceite, três fotos/envelope; sair antes O que cabe no abrigo | `aterro_abrigo`, **não exposição futura**. Chuva forte passou, envelope seco; composição ainda não escolhida. |
| Campus | **Selecionar semana 6**, após verificar três quadros existentes, fala da legenda “O campus que ninguém vê”; sair antes Três lugares na série | Sala campus dia/noite, Joice roupa campus. Não fixar fotos/ordem/destino. Este momento específico cobre o favor; CG genérica de Joice não substitui. |

A alternativa Campus selecionar foi autorizada expressamente pelo integrador, preserva momento real e evita roupa chuva da semana 5. Não altera semana, custo, agenda ou resultado. Períodos reais continuam obrigatórios; contracampo interno só cobre mais de um horário se a imagem final não apresentar contradição e o integrador validar. Fachadas e outros assets continuam fora deste ownership.

## Entrega e QA visual

Manifesto: `cgs-favores-lote2-manifesto.json`. Contém caminhos finais, SHA-256, dimensões reais, fontes originais do image_gen, prompts completos, referências e snapshots dos consumidores. Todos os arquivos finais foram inspecionados visualmente e copiados sem edição programática; seus hashes conferem com as fontes. Quatro primeiras tentativas rejeitadas permanecem nos caminhos de origem registrados: enquadramentos baixos de Prova/Feira/Campus e ausência de pernas de Lia em Jantar. Nenhuma dessas tentativas é caminho de jogo.

| Caminho em `game/images/` | QA visual e uso contratado |
|---|---|
| `cgs/favor_prova.png` | Helena retorno, gesto sobre enunciado e folha em branco; sem nota pintada. Dedo em y470, folhas até aproximadamente y540. Sala em contracampo com luz interior. |
| `cgs/favor_feira.png` e `cgs/favor_feira_noite.png` | Nair idêntica nas duas versões, luminária com base sobre a mesa e sem entrega ao jogador; mãos/base acima de y500. Noite iluminada pelas fachadas, luminária de troca não usada como fonte de luz. Dimensão real de **ambas**: 1671×941, não 1672×941. |
| `cgs/favor_jantar.png` | Lia e Guto com anatomia completa, toalha/mãos/cadeira acima de y480. Passagem livre, pote fechado e salada já existente; sem refeição decidida. Luz de teto e coifa; janela fora do enquadramento. |
| `cgs/favor_varal_chuva.png` e `cgs/favor_varal_chuva_noite.png` | Dora retira etiqueta úmida, Iara protege envelope seco; mãos/envelope acima de y440. Painéis e corda vazios, sem chuva caindo ou fotos escolhidas. Mesmo momento e composição; noite com spots e postes. |
| `cgs/favor_campus_avesso.png` | Joice com roupa campus, três versos de fotos e gesto de lápis; conteúdo/ordem/destino não fixados. Gesto em y460; borda inferior do caderno em y555 precisa da captura de texto ampliado. |
| `favores/bg/aterro_abrigo_noite.png` | 1536×1024 como a base; câmera frontal, colunas, quatro spots, dois painéis e corda central preservados visualmente. Parque escuro, iluminação localizada, sem exposição ou chuva atual. Substituição do alias com tint cabe ao integrador. |

As demais CGs têm 1672×941. Valores de posição acima são aproximados na imagem fonte e servem ao QA, não como coordenadas de interface aprovadas. Não foram criados hotspots nem quads de texto: conteúdo variável continua nas folhas/screens existentes. A referência de identidades mede 1774×887 e pertence à documentação de produção.

## Limites e verificação pendente no motor

Não executei SDK, não alterei scripts, HTML, áudio nem fiz commit. O integrador recebeu os caminhos por CG estável. Recebimento visual do Varal noturno foi confirmado em `msg_e464660648f9`; isso não é teste no motor. O manifesto registra `runtime_qa: false` deliberadamente.

A integração deve conferir os ganchos da tabela, ocultação de sprites/props duplicados, saída antes de menus/screens, texto ampliado, retorno ao fundo correto e períodos naturais alcançáveis sem alterar custos ou agenda. Prova/Jantar/Campus foram desenhadas sem exterior visível e sem feixe solar; essa compatibilidade visual não prova execução universal. Feira e Varal exigem seleção explícita de noite no gancho. No abrigo, o novo PNG noturno deve substituir a origem diurna do alias, sem acumular o tint anterior.

Cobertura artística planejada de 14 favores: sete CGs do manifesto anterior, cinco momentos dedicados deste lote e reutilização específica de Concurso/Foto. Isso não declara 14 consumidores testados. Campus tem momento próprio; nenhuma CG genérica de Joice foi usada como cobertura substituta. Identidades e arquivos diurnos originais permanecem preservados.
