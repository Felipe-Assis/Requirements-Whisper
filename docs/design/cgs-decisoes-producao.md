# Decisões de produção da primeira onda

## Revisão de direção de arte solicitada pelo usuário

As CGs devem explorar expressões e enquadramentos próprios do momento, com mais detalhes de ambiente. A identidade dos personagens continua ancorada nos sprites aprovados. Não basta reproduzir a câmera do cenário com um personagem em pose neutra, nem aplicar o mesmo filtro quente a todas as cenas.

| Momento | Luz e cor propostas | Câmera e atuação |
| --- | --- | --- |
| T1, abertura | Manhã natural; calor localizado no sol, sombras neutras | Ponto de vista do quarto, objetos contando a preparação |
| S1/S4, equipe | Luz diurna neutra ou fria, azuis do escritório | Recepção expressiva; discussão em diagonal ao redor da mesa |
| S6, clínica | Branco natural e verde-azulado, sem banho dourado | Atenção e concentração, sem antecipar aprovação técnica |
| U1/U2/U5, startup | Céu e luz diurna neutros; cor da marca em detalhes | Chegada, entrevista e apresentação com composições distintas |
| C1/C2/C3, corporativo | Escritório neutro; calor festivo apenas em C2; noite azul e monitor em C3 | C1 preserva monitor frontal; C3 evidencia cansaço e foco |
| J1, jardim | Seco natural; chuva cinza-azulada | Mesma câmera entre variantes, gato proporcional e protegido |
| J2, orla/café | Orla azul-ciano; café neutro com luz quente localizada | Conversa e fotografia com gesto e expressão específicos |
| J3, criação | Luz de trabalho neutra, cores dos materiais preservadas | Diagonal da bancada e expressão curiosa ou concentrada |
| J5, casa/campus | Interior com contraste entre luz local e janela fria; campus noturno azul | Proximidade emocional sem impor romance ou resultado |

Estas escolhas de cor e câmera são propostas da direção de arte para executar o feedback, não novos fatos do roteiro. Ângulos elevados ou isométricos só entram quando favorecem a leitura da ação; não se aplicam mecanicamente a todas as imagens. Figurantes discretos podem povoar café, campus, orla e apresentações públicas, sem substituir NPCs nomeados ou inventar participantes de reuniões. Casa e jardim mantêm a intimidade quando o roteiro pede.

Revisar imagens recebidas e pendentes segundo esses critérios. Preservar versões anteriores e registrar as alterações nos manifestos; regenerações usam image_gen com referências. A aprovação anterior de composição não substitui esta revisão nem a conferência no motor com as duas fontes. Manter rostos, mãos e objetos essenciais acima da caixa de diálogo.

O usuário autorizou gerar e inserir CGs depois da revisão, com coordenação de áudio. Este documento fecha escolhas técnicas/editoriais das fichas sem alterar a história.

- **Resolução:** pedir 16:9 e zona livre inferior; preservar os bytes nativos do image_gen. O motor adapta à tela, sem redimensionamento destrutivo dos arquivos. Não transformar uma imagem 3:2 em um corte que perca rosto ou objeto.
- **T1:** sem mãos ou corpo do protagonista, para não fixar sua aparência. O quarto e os objetos bastam.
- **S4:** as cinco pessoas explicitamente mostradas na entrada de Mateus; não acrescentar Emily ou Heitor por inferência.
- **C1:** monitor frontal com área de conteúdo retangular documentada. O artefato SGC já existente é sobreposto pelo motor, com texto original; não pedir ao gerador que reescreva o sistema.
- **C2:** as opções são sobre qual tarefa o jogador ajuda, enquanto a equipe divide o trabalho. O roteiro fala da caneca e do bolo nos três ramos. A base mostra os preparativos coletivos, sem atribuir ao jogador um presente não escolhido. Não são necessárias três camadas exclusivas: seriam uma distinção inexistente na cena. Conservar a escolha de contribuição e seus efeitos de amizade.
- **J1:** foco no gato e no jardim, com Joice fora do enquadramento durante essas falas. Isso evita fixar uma roupa diferente da rotina e não exige quatro novas versões da mesma CG. Joice continua presente no diálogo e reaparece com seu figurino correto ao voltar à cena. Duas imagens: seco e chuva.
- **J2:** duas imagens, orla e café. Mostrar o momento de conversar/fotografar, sem confundir com a foto que ela autoriza guardar.
- **J3:** usar a roupa aprovada pela preparação visual, com a peça de Joice no manequim como referência. Não mostrar prêmio, acabamento ou resultado de outra modalidade.
- **J5:** casa e campus, com a roupa de celebração já aprovada.

**Contagem:** 14 bases narrativas, 17 PNGs opacos (as variantes de J1, J2 e J5), sem as três camadas desnecessárias de C2. Joice mantém quatro momentos e sete imagens; as demais cenas distribuem o foco entre as três rotas e a abertura.

**Som:** manter trilha/ambiente do contexto por padrão. A sessão de áudio avaliará mudanças pontuais por ID. A ausência de um som novo não impede uma CG visual; caminhos inexistentes não entram no código. Ver uma ilustração não concede conquista de projeto ou amizade.

**Inserção:** camada visual que preserve fundo e sprites do chamador, com entrada/saída curtas, sem pausa automática. Respeitar movimento reduzido e transições desligadas. Ocultar temporariamente telas de objetos que ficariam sobre a CG e restaurá-las na saída. Testar save/load e rollback enquanto a CG está aberta e limpeza na saída.
