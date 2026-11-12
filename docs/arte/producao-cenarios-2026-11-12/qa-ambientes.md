# Produção e revisão dos cinco ambientes

Entrega de 12/11/2026, tarefa `task_174bc9445e31`. Base exclusiva: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.

Foram produzidos **11 PNGs novos**, com `image_gen` built-in, uma chamada por arquivo. As cinco âncoras foram inspecionadas antes de derivar horários. Todas as saídas foram vistas individualmente e comparadas visualmente com suas referências/âncoras. Não houve edição de runtime, HTML, áudio ou fundos antigos nesta frente. O coordenador integra e faz o commit; não foi iniciado SDK concorrente.

## Arquivos e proveniência

O [manifesto próprio](manifesto-ambientes.json) contém caminho final, original do gerador, prompt integral, referências, SHA-256 de saída/original/referências, dimensões e parecer por arquivo. As cópias no projeto têm bytes idênticos aos originais do gerador. Os fundos anteriores usados como referência permanecem nos seus caminhos; nenhuma substituição foi realizada por esta frente.

| Família | Arquivos em `game/images/evolucao/` | Âncora |
| --- | --- | --- |
| Biblioteca | `campus/biblioteca_dia.png`, `campus/biblioteca_noite.png` | Dia |
| Laboratório | `campus/laboratorio_dia.png`, `campus/laboratorio_noite.png` | Noite |
| Recepção | `interiores/saude_recepcao_dia.png`, `interiores/saude_recepcao_noite.png` | Dia |
| Atendimento | `interiores/saude_atendimento_dia.png`, `interiores/saude_atendimento_noite.png` | Dia |
| Praia | `cidade/praia_areia_manha.png`, `cidade/praia_areia_tarde.png`, `cidade/praia_areia_noite.png` | Tarde |

O gerador entregou **1672×941**, apesar do pedido de 1920×1080 no prompt. Foram preservados os bytes nativos, sem upscale, filtro ou crop. A proporção é aproximadamente 16:9; o consumidor deve usar o padrão de dimensionamento do projeto. Não se declara resolução nativa Full HD. PNGs decodificados e hashes conferidos em 12/11; total confirmado: 11.

Referências efetivamente usadas e vistas antes da geração: campus, academia manhã, calçada, orla tarde e sala clara atual de validação. Biblioteca diurna e recepção diurna também serviram como referências arquitetônicas de novas salas após aprovação visual. O acabamento buscou pintura 2D de realismo estilizado, materiais distintos e luz com origem visível; não se usou fotografia externa.

## Revisão das famílias

- **Biblioteca:** estantes profundas, livros permanentes, balcão lateral, mesa de consulta e piso central livre. Noite conserva portas/móveis e remove sol; luminárias aquecem localmente, com reflexos no vidro. A mesa fica na direita, sob a área potencial do painel de exploração: abrir consulta em UI e ocultar esse painel durante conversa, ou usar atalho rotulado.
- **Laboratório:** bancadas laterais, estação demonstrativa quase frontal e quadro sem conteúdo. Corredor central e porta esquerda livres. A noite foi a âncora; no dia o exterior clareia, luminárias apagam e sombras solares aparecem. Não há dashboard nem resultado pintado. O computador focal permanece desligado/sem conteúdo até a composição da cena.
- **Recepção:** cadeiras azuis laváveis, TV escura, bebedouro e balcão diferenciam espera/cadastro. Saída pública envidraçada à esquerda e porta clínica fechada no fundo à esquerda do balcão. O gate continua pertencendo ao roteiro; a imagem não concede acesso. Noite mantém geometria, retira sol e usa iluminação interna e externa localizada.
- **Atendimento:** sala privativa com janela alta fosca, mesa profissional/paciente, pia e armário fechados. Não contém maca ou equipamento inventado para simular hospital. Porta esquerda e piso de observação livres. Monitor vazio, tampo sem papel. Noite mantém neutralidade clínica e elimina manchas solares. S6/sala de validação não foi alterada.
- **Praia:** nova vista na areia, baía calma com marcos da orla, rampa de retorno à esquerda e espaço central sem pertences. Manhã muda sombras, céu e reflexos; noite usa postes e luz distante da cidade, sem sol sob filtro azul. Costa, rampa e marcos permanecem estáveis à inspeção. A iluminação não pretende uma simulação solar geográfica exata.

Não foram vistas mudanças estruturais relevantes entre variantes. Isso é inspeção visual, não prova de alinhamento pixel a pixel: pequenas diferenças de textura/contorno geradas são possíveis. Não aplicar uma máscara de oclusão de outro horário sem conferir bordas.

## Apoios para a integração

Coordenadas abaixo são **estimativas de composição no canvas lógico 1920×1080**, obtidas da imagem, não hotspots implementados. Meça os retângulos finais no consumidor, levando em conta sua escala/crop. Topo deve continuar reservado à HUD; caixa ampliada começa em y648.

| Ambiente | Área livre para pessoa em pé | Retorno | Apoio e dependência |
| --- | --- | --- | --- |
| Biblioteca | Centro x760–1200; pés no piso abaixo de y800 | Porta x20–210 | Mesa lateral direita, tampo em torno de y500–560; consulta legível em UI. Sentado requer pose e recorte da mesa. |
| Laboratório | Corredor x890–1190 | Porta x20–220 | Monitor focal aproximadamente x660–780/y435–525; tampo em y550. Não usar sprite em pé sobre bancada. |
| Recepção | Piso dianteiro x450–900 | Saída x30–310; porta clínica x440–650 | Balcão em torno de y520; recepcionista exige máscara local do balcão. Alternativa em pé na área livre preserva leitura. |
| Atendimento | Piso esquerdo x500–900 | Porta x200–490 | Tampo aproximadamente y580–635 e monitor x1340–1530/y430–550. Painel direito deve sair durante a conversa. Paciente/profissional sentados exigem poses e oclusão. |
| Praia | Areia central x650–1200 | Rampa x170–620/y400–620 | Sem apoio artificial; pose sentada e eventual canga são camadas separadas, não sprite em pé rebaixado. |

As bases não incluem NPCs nomeados, documentos de caso, itens recolhíveis ou resultados mutáveis. Monitor e TV vazios são superfícies para estados posteriores; não representam uma aplicação funcionando. Há detalhes minúsculos incidentais nas carcaças geradas, sem papel narrativo e sem legibilidade contratada.

**Limite de QA:** esta frente não testou sprites reais, fonte ampliada, mouse/teclado, save/load, máscaras, HUD nem navegação no motor. O aceite aqui é de base arquitetônica e continuidade visual. Conteúdo de tela, poses sentadas e oclusão continuam dependências explícitas da integração, fora dos 11 BGs. Não declarar esses arquivos integrados ou testados apenas por existirem.

## Triagem visual do acervo problemático ativo

Os PNGs abaixo foram abertos nesta sessão. O estado ativo/legado vem do catálogo fornecido; não foi refeito o rastreio completo de consumidores. Arquivos compartilhados podem estar sendo trabalhados por outras frentes: as recomendações são triagem, não autorização para sobrescrever seus resultados.

| Fundo visto | Parecer e próximo refinamento |
| --- | --- |
| `bg/escritorio_interior_tarde.png` | **Prioridade alta:** sala funcional, mas sequência de monitores com pizzas/barras e pessoas voltadas às telas repete um estado genérico. Separar identidade Saúde/Compasso antes de refinar. Tarde tem sol baixo explícito: não serve automaticamente a toda hora após meio-dia. |
| `bg/escritorio_interior_festa.png` | **Prioridade alta após separar escritórios:** acabamento definido; bolo e bandeirolas convivem com os mesmos trabalhadores concentrados em dashboards. Definir preparação versus celebração e derivar da sala de cada rota. Não confundir com `escritorio_festa.png` legado. |
| `favores/bg/republica_cozinha_tarde.png` | **Refinar:** geladeira, armário e paredes se aproximam em azul/cinza; estante vazia comunica instalação recente. Diferenciar esmalte, fórmica e metal, acrescentar apenas sinais permanentes de uso, mantendo alimentos/bilhetes e corredor variáveis. |
| `favores/bg/cine_sala_acesa.png` e `cine_sala_escura.png` | **Refinar estados de luz:** poltronas, arandelas e plafons quase não mudam; muda sobretudo branco/preto da tela. Criar luz de projeção/acolhimento/conversa coerente com Portão, mantendo fileiras e balizamento. Tela preta é válida em espera/fim, não demonstra filme em curso. |
| `bg/startup_coworking_tarde.png` | **Preservar arquitetura e refinar telas:** profundidade, vidro, tijolo e luz motivada continuam bons. Gráficos repetidos em aparelhos pedem conteúdo por etapa, em camada/inspeção. Não reconstruir o casarão por esse problema localizado. |
| `bg/sala_reunioes_tarde.png` | **Revisar composição e uso antes de gerar:** vidro e cadeiras legíveis; grande mesa exige oclusão/poses. Sala tem caráter doméstico e pode perder identidade quando compartilhada. Neste PNG não há tela: não inventar monitor para resolver pauta narrativa. Conferir U2 se mudar a arquitetura. |
| `bg/empresa_cafe_tarde.png` | **Separar função:** imagem é claramente copa, com dois micro-ondas, pia e bancos. Funciona como copa de equipe; um café público merece vista própria se o roteiro exigir. Relógio pintado pode conflitar com tempo da HUD. Preservar apoios dos usos atuais. |
| `evolucao/campus/campus_mesa.png` | **Prioridade de composição:** mesa ocupa primeiro plano e tem mochila, garrafa, livros e canecas fixos. Boa luz/materialidade; não corrigir pessoa sobre mesa apenas gerando BG mais bonito. Conferir pose/oclusão e separar objetos que realmente mudam por posse/ação. |
| `evolucao/interiores/saude_consultorio_dia.png` | **Preservar como validação:** base clara de duas mesas, livros e plantas; comunica reunião/estudo. Novas recepção/consulta resolvem funções diferentes. Não reabrir crítica à antiga madeira nem substituir S6 automaticamente. |
| `favores/bg/cine_foyer_tarde.png` | **Refino localizado/estado:** entrada e bilheteria têm materialidade suficiente. Moldura vazia deve receber cartaz pertinente por camada, sem título inventado. Portas fechadas e ausência de atendente precisam combinar com acolhimento/horário. |
| `favores/bg/mercado_atelie_tarde.png` | **Refino localizado:** estrutura, pano, metal e espelho são distintos. Máquina coberta/peça em trabalho precisam obedecer à sessão; cadeira central exige composição com NPC, sem pousar sprite no assento. Não redesenhar tudo. |
| `favores/bg/pontes_sala_fazer.png` | **Manter base, conferir sessão:** boa circulação, bancada e fonte de luz. Trabalhos pendurados e guilhotina não devem representar resultado atual se forem apenas decoração. Porta à direita pode ficar sob painel: oferecer atalho claro. |
| `bg/transito_manha.png` | **Refino moderado:** veículo e rua legíveis; lataria/vidro poderiam ganhar resposta mais específica e destino não pode depender de letreiro gerado. Mais importante: viagem de ônibus não representa permanência no Aterro. Não confundir com `transito_dia.png` legado. |
| `bg/empresa_exterior_manha.png` | **Manter para Polo, separar Torre:** fachada baixa, entrada e brises têm acabamento consistente; nunca representa 12º andar corporativo. A frente de fachadas decide variantes e identidade. |
| `bg/fachada_instituto_tarde.png` | **Manter âncora:** entrada, rampa, vidro e cadeiras de espera já sustentam identidade clínica. Completar horários pela frente responsável; placa vazia recebe nomenclatura controlada se necessário. |
| `bg/transicao_onibus.png` | **Candidato a revisar desenho:** detalhe de tecido/metal está forte, porém acabamento mais próximo de render e parte inferior com faixa escura pouco explicada divergem do desenho pintado das referências. Conferir ergonomia/circulação e passageiros antes de aprovar âncora. Decisão final pertence à frente de transições; não foi editado aqui. |

Legados `escritorio_festa.png`, `transito_dia.png` e `central_atendimento_tarde.png` não entraram na fila de produção: corrigir caminhos sem uso estático não resolve os ativos. Calçada e campus foram confirmados como referências úteis; não há razão nesta triagem para reconstruí-los em bloco.

## Verificação e limpeza

- 11 arquivos decodificados; dimensões iguais dentro de todas as famílias e hashes idênticos aos originais.
- Prompts, referências e inspeção registrados; sem transformações locais sobre os pixels.
- Nenhum Docker, SDK ou helper foi iniciado. Nenhum commit foi feito nesta frente compartilhada.
- Pasta temporária própria `X:/dev-tmp/requirements-whisper/ambientes-20261112` criada vazia; a política do terminal bloqueou a tentativa de remoção. A coordenação deve remover essa pasta vazia. As saídas nativas do gerador ficam preservadas como proveniência; as cópias finais estão no projeto.
- TodoWrite não estava exposto neste terminal; a descoberta de ferramentas não retornou essa ferramenta. Não foi simulado um registro de execução nela.

Entrega de arte concluída; integração e QA de composição no motor permanecem com a coordenação.
