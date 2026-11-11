# Interiores, acabamento e dependências das CGs

Data: 11/11/2026. Plano conferido no checkout `Renpy Projects/Requirements-Whisper`. Nenhum fundo foi substituído por esta auditoria. O piloto do consultório está autorizado apenas como candidato fora de `game/`; sua integração depende da comparação visual.

## Preferências confirmadas e ordem

O usuário disse: **“Eu particularmente gostei dos mais recentes”**. Os cenários recentes são a referência de acabamento e riqueza; elevar antigos seletivamente, sem simplificar os recentes. Diferenciar materiais, textura e pequenos sinais de uso preservando linguagem ilustrada, proporção e áreas vazias. Mais detalhe não significa mais objetos.

Ordem: **selecionar fundos → aprovar acabamentos → produzir variantes da sala → conferir objetos/hotspots → rever somente CGs afetadas → QA visual final**. Novas CGs narrativas ficam na última onda. Não refazer as 17 em lote.

Preservar câmera, perspectiva, portas, janelas, móveis, quinas, dimensões nativas e apoios dos objetos. Papéis de trabalho, notebook, celular, garrafa, presentes, provas e escolhas mutáveis continuam em camadas. Não pintar outra cópia no fundo. Os espaços vazios para sprites, menus e lembranças são intencionais.

Fontes: [direção de materiais](interiores-materiais-identidade.md), [hotspots e apoios](../validacao/interiores-hotspots-impacto.md), [47 momentos](cgs-momentos-auditoria.md), [fichas](cgs-producao-onda1.md), [decisões](cgs-decisoes-producao.md); manifestos `docs/arte/cgs-gerados/{saude,startup-corporativo,joice}.json`. Os 17 PNGs atuais foram inspecionados junto dos fundos correspondentes. “Gerado”, “inserido no runtime” e “aprovado pelo coordenador” continuam estados diferentes.

## Seleção antes da produção

| Ordem | Fundo e variantes reais | Diagnóstico de acabamento/detalhe | Alteração limitada proposta | CGs e custo provável |
| --- | --- | --- | --- | --- |
| **1 · piloto autorizado** | `evolucao/interiores/saude_consultorio_dia.png` e `saude_consultorio_noite.png` | Sala reconhecível, mas madeira mel domina mesas, estantes, piso e caixilhos; parece sala doméstica de estudo. Precisa identidade de serviço de saúde, sem outra planta. | Mesmos móveis: tampo em laminado claro fosco, ferragens com leitura metálica, parede branco quebrado com verde-água discreto, piso lavável fosco com as mesmas linhas/perspectiva. Refinar bordas, junções, tecido e acabamento pintado. Manter livros, plantas, quadros e cortina onde estão. Nada novo nos tampos. | **S6**, até uma edição localizada posterior; luz neutra e expressões já resolvidas. Não regenerar S6 antes de aprovar o BG. |
| **2 · selecionar depois do piloto** | `evolucao/quarto/quarto_manha_base.png` / `quarto_noite_base.png` | Genérico por materiais uniformes e pouca leitura de uso, não por faltar inventário pintado. A base vazia serve a 11 zonas de composição. | Preservar madeira doméstica; melhorar textura de tecido, reboco, madeira e leves marcas de uso. Pessoalidade vem dos materiais já coletados, anotações e presentes exibidos pelo motor. Não acrescentar cartaz, quadro ou objeto nas paredes/mesa reservadas. | **T1** já oferece acabamento e luz mais ricos mantendo os materiais. Usá-la como referência; **não refazer T1 por padrão**. Só rever se mudar material visível da mesa/janela/cortina. |
| **3 · só após validar 1–2** | `bg/escritorio_interior_{manha,tarde,noite,festa,vazio}.png` | Módulos de mesa/monitor e materiais repetidos; falta detalhe de trabalho específico, sobretudo nas bases antigas. | Acabamento neutro compartilhável: laminado fosco menos laranja, metal/vidro, tecido das cadeiras, cabos e junções nos lugares existentes. Dados de projeto, diagramas e entregas em camadas, sem texto inventado. | **S1, S4, C1, C2, C3**. Risco alto: os arquivos são compartilhados entre Saúde e Corporativo. Não aplicar verde-água clínico à família inteira. |
| Adiar | `startup_coworking_{manha,tarde,noite}.png` | Já tem tijolo, esquadrias históricas, vidro, tecido e detalhes de uso; boa âncora recente. | Se necessário, apenas tampos menos alaranjados, mantendo desenho dos veios/apoios e diferenciação de madeira/metal. | **U1**; não editar por sistema. |
| Adiar | `sala_reunioes_{manha,tarde}.png` | Mesa de vidro já diferencia material, mas luz de tarde é muito dourada. | Conferir horário de cada cena antes de neutralizar luz. Não trocar mesa por laminado só para combinar com outra sala. | **U2** já tem vidro e luz diurna mais neutra: **não refazer pela cor**. |
| Preservar nesta rodada | `farol_central_{dia,noite}.png`, `trocado_entrevista_{dia,noite}.png` | Central já distingue carpete/divisórias/metal; sala de vidro tem arquitetura própria e acabamento recente. | Nenhuma produção agora. Melhorias pontuais dependem de uma falha visual concreta. | Nenhuma das 17 reproduz esses interiores. U2 usa outra sala. |
| Preservar como referência | Galeria, academia, Pontes, Mercado, casa de Joice, campus e café | Galeria/bancada e coworking são referências de riqueza. Pontes/casa podem conservar calor. Academia pede funcionalidade, não uma troca indiscriminada de piso. | Manter qualidade recente e locais reconhecíveis. Não “decorar” mural vazio, área de banco, manequim, tigela ou painel de exposição que recebem objetos. | Dependências abaixo; fora do piloto. |

Esta ordem contém quatro BGs candidatos nos dois primeiros lotes, **não** autorização para produzir os quatro agora. Só o par do consultório foi liberado.

## Alias real de S6 e impacto do piloto

Cadeia atual conferida:

1. `story/act5_implementacao/scene_21_avaliacao_final.rpy:50`: `scene bg escritorio_medica`; a mesma sala entra na cena 6.
2. `data/backgrounds.rpy:23`: `image bg escritorio_medica = bg_cobrir("images/evolucao/interiores/saude_consultorio_dia.png", largura=1672, altura=941)`.
3. `data/backgrounds.rpy:24`: noite aponta para `saude_consultorio_noite.png`; `data/intermissoes_saude.rpy` usa esses aliases no ambulatório.
4. `images/bg/escritorio_medica.png` é arquivo antigo; **não** é a base ativa desse alias.

Portanto o piloto afeta a identidade material de **S6**. A CG atual já resolveu luz neutra, concentração, composição e safezone, mas ainda mostra tampo de madeira e acabamento doméstico. Se o piloto aprovar laminado/metal/verde-água, conferir essas superfícies no ângulo da CG e alterar só as que aparecem. Não é motivo para mudar rostos, gestos, roupa, câmera ou narrativa.

## Piloto: uma sala, duas luzes

**Saídas isoladas:** `docs/arte/interiores-piloto/saude_consultorio_{dia,noite}.png`, manifesto com prompts, referências, hashes e dimensões, e comparação antes/depois. Os originais em `game/` permanecem intactos até aprovação.

**Cadeia:** editar o dia a partir do PNG ativo → inspecionar geometria/apoios → aplicar os mesmos materiais à noite usando o dia candidato como referência de acabamento e a noite atual como referência de geometria/luz → comparar ambas → aprovar ou rejeitar → só então integrar BGs e avaliar S6. Não começar quarto/escritório antes dessa decisão.

Zonas nativas do consultório, com a margem do levantamento:

| Elemento composto | Área a preservar, 1672×941 | Restrição |
| --- | --- | --- |
| Prancheta `saude_ficha` | x403–677, y626–749 | Tampo/borda da mesa da frente no mesmo ponto; nenhuma prancheta fixa nova |
| Bloco | x655–856, y616–743 | Superfície limpa e contínua |
| Garrafa | x795–905, y564–725 | Apoio da mesa dos fundos preservado; não pintar outra garrafa |

Usar o overlay de `X:/dev-tmp/requirements-whisper/interiores-hotspots/overlay_*.png` e `zonas.json` como registro. Quinas/linhas de apoio: tolerância sugerida pelo levantador de ±8 px nativos; laterais ±15 px. **Não são permissão para deslocar**: rejeitar mudança perceptível. Correlação de gradientes e mistura 50/50 são triagem e comparação, não prova automática de encaixe.

Aceitar só se: mesmas dimensões 1672×941; mesas, cadeiras, quadros, caixilhos e vaso no mesmo lugar; zonas continuam vazias; materiais idênticos dia/noite; textura ilustrada com riqueza recente, sem hiper-realismo. Depois, o coordenador confere sprites, prancheta/bloco/garrafa e caixas de diálogo no motor. Não mover hotspots para acomodar o gerador. As passagens dos favores são outra frente; seus atalhos não autorizam remodelar portas.

## Dependência completa das 17 CGs

| Fundo/família → CG | O que precisa permanecer | Decisão de revisão |
| --- | --- | --- |
| Quarto manhã → **T1** | Mesa, cadeira, azul da cortina/colcha, madeira doméstica; kit separado no jogo | Acabamento atual da CG já é referência. Sem refazer se o BG apenas ganha a mesma textura. |
| Escritório tarde → **S1** | Mesa/monitor/cadeira e esquadrias; giro e tablet de Emily | Já está em luz clara coerente com ~13h48. Eventual ajuste de superfície, não nova correção global de cor. |
| Escritório festa → **S4** | Mesma família de mesa/armários, balões e entrada, cinco identidades | Luz neutra e câmera já resolvidas. Só acabamento comum aprovado do BG. |
| Consultório dia/noite → **S6** | Mesas, estantes, janela e cortina; três pessoas/expressões neutras | Única CG na cadeia do piloto; revisar laminado/piso/metal após aprovar BG, sem presumir aprovação do projeto. |
| Coworking 3 períodos → **U1** | Arquitetura histórica, mesa longa, vidro, escada e turquesa | Riqueza já boa; se tampo mudar de acabamento, edição local, mantendo Tainá. |
| Sala de reuniões manhã/tarde → **U2** | **Mesa de vidro**, cadeira, janela e cortina; mochila/boto de Bia | Vidro e luz já diferenciam a CG. Não confundir com `trocado_entrevista_*`; não refazer sem mudança dessa sala. |
| Auditório → **U5** | Painéis de madeira/acústica, palco, tela e metal do teto | Fora da seleção; a madeira tem função própria. Preservar. |
| Escritório manhã → **C1** | Monitor, mesa, Valéria e área de conteúdo do SGC | Já tem tampo cinza/madeira fria e escritório neutro. Não refazer por cor. Se qualquer revisão tocar monitor, proteger retângulo do artefato de `data/cgs.rpy`; nunca gerar o texto. |
| Escritório festa → **C2** | Divisórias, mesas, Jorge e grupo; bolo/objetos coletivos | Já distingue corporativo, com materiais frios. Festa admite luz interna; não aplicar tratamento clínico. |
| Escritório noite → **C3** | Mesa fosca, dois monitores, pizza e ambiente noturno | Já tem tampo acinzentado e contraste de noite. Nenhuma revisão por “menos laranja” isoladamente. |
| Jardim de Joice → **J1 seco** e **J1 chuva** | Reboco pêssego, verde, banco, torneira, gato canônico | Exteriores, fora da seleção de interiores; preservar as duas. |
| Orla → **J2 orla** | Calçadão, banco, mar, mureta, roupa e rosto | Exterior, preservar. |
| Café manhã/tarde → **J2 café** | Armários cinza, cafeteira/micro-ondas e madeira localizada | Já lê cinza/metal e chuva. Preservar; se futuramente bancada mudar, revisar apenas material visível. Bloco/caneta existentes têm risco de apoio indicado no levantamento. |
| Mercado salão/ateliê → **J3** | Estrutura metálica verde, piso, painéis, peça e Joice | Já diferencia metal/tecido/madeira; fundo recente, preservar. Não trocar peça ou acabamento narrativo. |
| Casa de Joice dia/tarde/noite/chuva → **J5 casa** | Casa doméstica, texturas de tecido/estudos e celebração | Calor é intencional e acabamento já rico; preservar. Objetos mutáveis continuam separados no BG. |
| Campus dia/noite → **J5 campus** | Esquadrias, quadro, mesa e objetos do estudo | Já tem leitura de escola/materiais variados; preservar. Variante noturna depende da composição do motor, não exige PNG novo por rotina. |

**Risco comum do escritório:** os cinco aliases são usados por duas rotas. Uma edição do arquivo altera ambas. Melhorar um acabamento neutro pode atender as cinco CGs; impor identidade clínica exige outra decisão de consumo dos fundos, fora desta produção. Não duplicar arquivos/configuração para uma necessidade hipotética.

## Seis momentos adicionais: última onda, depois dos fundos

Os IDs abaixo vêm da auditoria dos 47. Foram relidos nos roteiros atuais; não são cenas inventadas. Uma seleção não autoriza gerar as seis. Prioridade sugerida: **S3 → J8 → U8 → J4**; **C6/F1** ficam com sprites/arte atual até o playtest mostrar necessidade. Onda nova não deve inserir uma CG em cada diálogo.

### S3 · Pedido de integração no telão

- **Label/local:** `scene_14_discussao_arquitetura`, escritório, meio da tarde; trecho da chamada em `act4_arquitetura/scene_14_discussao_arquitetura.rpy:142–155`.
- **Gate:** rota Saúde, antes de `while not s14_acordo_escopo`; não mostrar acordo, entrega ou consentimento já decidido.
- **Visual persistente:** telão com Michelle em videochamada e Joseph ponderando; pedido de integração compete com autosave/escalas. A imagem não escreve diagrama nem dados clínicos.
- **Referências:** fundo escritório tarde; `characters/doutora_1/neutral.png`, `characters/developer_coding/serious.png`; usar somente atores explicitamente presentes no trecho.
- **Por que CG:** muda a relação espacial entre pessoa remota, equipe e observador; sprites comuns não representam bem a chamada. Alto impacto de ensino aplicado e decisão real. Esperar o acabamento do escritório.

### J8 · A cadeira entra no desenho

- **Label/local:** `favor_historia_concurso_joice_cena(etapa="preparar")`, ateliê do Mercado, semanas **4–5** (a peça é estudo da semana 3; não confundir com semana do evento).
- **Gate:** aceitar o convite e chegar ao trecho de observação, **antes** da escolha `observacao`. Não representar repetição consentida no ramo que decide parar.
- **Visual persistente:** anotações de uso levam à revisão que aparece na confirmação e em J3. Mostrar relação entre cadeira, costura e desenho original; nenhum prêmio.
- **Referências:** `favores/bg/mercado_atelie_tarde.png`, `objetos/peca_cadeira_original.png`, `evolucao/joice/caderno_colecao.png`, roupa de Joice devolvida por `favor_joice_imagem`. Nina não tem sprite canônico: evitar inventar rosto; enquadrar gesto, cadeira/peça e prancheta, sem toque de terceiros nem enquadramento invasivo do corpo.
- **Por que CG:** transfere observação/validação do estágio para moda, com autonomia da pessoa observada. Separada de J3 por várias semanas. Antes de produzir, verificar se um detalhe de peça/cadeira mais a fala de Nina já comunica o movimento; se comunicar, essa solução menor basta.

### U8 · Bug reproduzido em modo avião

- **Label/local:** `st_17_testes_seguranca`, coworking tarde, 15h20, trecho `rota_startup/st_17_testes_seguranca.rpy:192–204`.
- **Gate:** rota Startup, **antes** do menu de correção. O comentário do C4 depende de `rast_lacuna_achada("st_rast_exclusao")`; não pintar texto ou um teste verde antes de rodar.
- **Visual persistente:** Lorena compara a lista do celular ao total que não atualizou; o mesmo critério explica a regressão depois. Tela por blocos, sem cifra/nome legível.
- **Referências:** coworking tarde, `characters/st_qualidade/serious.png`; os celulares de teste/tablet já são citados. Otávio só se a continuidade do trecho mantiver sua presença explícita.
- **Por que CG:** mostra investigação concreta e custo de um elo sem teste, com expressão de descoberta. Não ilustrar o ramo solitário como colaboração e não mostrar sucesso antecipado. Como U5 vem na cena seguinte, validar cadência antes de adicionar; os sprites bastam se o teste já tiver boa apresentação visual.

### J4 · Pausa combinada sob chuva

- **Label/local:** `joice_semana_5`, casa chuvosa ou campus; `story/joice.rpy:217` em diante.
- **Gate:** encontro semanal disponível. Casa só com `joice_convite_casa` e rotina/presença; caso contrário campus. Momento comum antes do menu ou após a conversa sem afirmar qual frustração foi compartilhada.
- **Visual persistente:** chuva, guarda-chuva fechado longe dos tecidos na casa; cadeiras afastadas da janela no campus. Nenhum presente ou solução obrigatórios.
- **Referências:** `casa_chuva.png` ou `campus_noite_mesa.png` conforme hora real; `characters/joice/chuva_*`/`joice_sprite`. Não presumir noite a partir da chuva.
- **Por que CG:** descanso e escuta têm valor próprio, sem romance obrigatório. **Não produzir duas variantes automaticamente:** primeiro testar se Joice com o sprite e a chuva existente já dá a pausa; CG só se o silêncio/ambiente precisar de composição específica.

### C6 · Restauração verificada com Jorge

- **Label/local:** `co_18_implantacao_avaliacao`, 0h05, sala de servidores, `rota_corporativo/co_18_implantacao_avaliacao.rpy:33–43`; antecedente escrito em `co_02_ciclo_legado`.
- **Gate:** rota Corporativo; trecho comum da janela, sem conquista extra. A restauração foi conferida por Jorge no dia anterior, não acaba de ser realizada pelo jogador.
- **Visual persistente:** rack bege da Tia Neide, Jorge e conferência do primeiro passo. Não mostrar final da carga nem resultado zero.
- **Referências:** `bg/sala_servidores.png`, `characters/co_legado/thinking.png` e `neutral.png`.
- **Decisão:** alto valor de ensino, mas **sprites bastam agora**. C3 já abre a mesma cena às23h30; outra CG poucos minutos de leitura depois enfraquece a cadência. Um detalhe do rack/artefato pode servir melhor numa onda futura.

### F1 · Passeio acompanhado, consequência de um favor

- **Label/local:** `favor_historia_animais_cena(etapa="continuidade")`, rua de acesso do Pontes, semanas6–8.
- **Gate:** retorno/acesso e ocasião combinados; enquadramento caminhando só depois de `passeio` ser `caminhar` ou `curto`, nunca no ramo `banco`. Bento segura a guia; Pingo precisa querer sair.
- **Visual persistente:** cartaz conserva pergunta aberta sobre Jujuba, enquanto Pingo continua vivendo com Bento. Caminhada não é adoção nem prêmio; caderno/anotação só se recebido e escolhido.
- **Referências:** `pontes_exterior.png`, `animais/pingo_guia.png` / `pingo_deitado.png`, `characters/bento/retorno_*`.
- **Decisão:** **sprites bastam nesta rodada**. A auditoria antiga dizia “arte sem uso”, mas o runtime atual já troca `pingo_guia` e `pingo_deitado` pelo ramo. Reavaliar no playtest, sem gerar CG para corrigir problema que já foi resolvido.

Outros candidatos permanecem documentados nos47; não expandir a lista por completismo. Os favores e Joice são transversais às três rotas e seus presentes continuam condicionais. Nenhuma dessas propostas acrescenta encontro Joice–Emily ou Joice dentro de projeto privado.

## Fecho operacional

Primeira entrega de arte desta cadeia: somente dois candidatos de consultório + manifesto + comparação de zonas. Aprovação do piloto decide se há ganho suficiente e se a geometria ficou intacta. Só então: integrar BGs, rever superfícies visíveis de S6, conferir diálogo/objetos; depois considerar quarto. As outras16 CGs ficam preservadas por padrão.
