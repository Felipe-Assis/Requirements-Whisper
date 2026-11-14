# Cidade, mapa e navegação

A cidade é ficcional, inspirada no Rio de Janeiro. Sete bairros conectam moradia, locais de trabalho, campus e espaços de convivência. O mapa funciona como uma agenda espacial: mostra lugares, pessoas e ações nas condições da semana, do horário e do estado das histórias.

## Lugar não é sala

Um **lugar** é um destino no mapa. Um **POI** é uma sala ou ponto de encontro dentro dele, em uma rota. A mesma sala compartilhada pode ter uma entrada por rota no inventário; por isso a quantidade de POIs não equivale à quantidade de prédios ou interiores únicos. A [matriz de salas](salas.csv) traz rota, prédio, abertura, fundo e ações básicas.

| Bairro | Lugares da base |
|---|---|
| Laranjeiras | República das Amendoeiras e casa de Joice |
| Botafogo | Casarão amarelo da GranaGo, café da esquina e orla |
| Aterro | Parque do Aterro |
| Centro | Torre do Grupo Vértice |
| Cais da Maré | Aceleradora Maré |
| Cidade Universitária | Prédio da equipe, Praça das Palmeiras, Instituto e bandejão |
| Caju | Subestação Caju |

Os favores acrescentam galeria, academia, Centro Pontes, cineclube e mercado; sua localização e salas vêm de [favores_mundo.rpy](../../game/data/favores_mundo.rpy). [mapa_cidade.rpy](../../game/data/mapa_cidade.rpy) define os bairros e a base; [joice.rpy](../../game/data/joice.rpy), a casa; os dados de intermissão definem quais lugares aparecem em cada rota.

## Uma saída pelo mapa

1. Ao chegar ao intervalo da campanha, confira semana, relógio e minutos restantes.
2. Selecione um prédio ou pessoa. O painel distingue salas disponíveis, futuras e fechadas com motivo.
3. Escolha a sala. A viagem tem custo próprio; ao chegar, a ação ainda precisa caber no tempo disponível.
4. Use **Outras salas** para mudar entre salas abertas do mesmo lugar. Não há nova viagem entre bairros para essa troca.
5. Volte ao mapa para outro destino ou escolha ir para casa, encerrando o bloco.

Há apresentação gráfica e apresentação em lista. Ícones e balões comunicam a atividade dos NPCs; um balão acinzentado não é uma promessa de interação imediata. Porta fechada, ausência da pessoa, convite necessário e etapa futura são estados diferentes. A arte de fachada não cria automaticamente um interior acessível.

## Deslocamentos

Dentro do mesmo prédio, a viagem custa zero minuto; uma animação de escada ou elevador ainda pode aparecer. Entre lugares do mesmo bairro, o padrão é 10 minutos a pé. Café e casarão têm exceção de zero minuto com escada. Entre bairros, a tabela define viagens de 15 a 40 minutos por ônibus, metrô ou caminhada. República–Cidade Universitária, por exemplo, custa 40 minutos; Botafogo–Centro custa 20.

Desligar transições troca a apresentação por um cartão breve; não torna a viagem gratuita. O tempo do marcador e a duração da animação não são os minutos ficcionais cobrados. [MAPA_TRAJETOS](../../game/data/mapa_cidade.rpy), [intermissao.rpy](../../game/logic/intermissao.rpy) e [intermissao_fluxo.rpy](../../game/scripts/mechanics/intermissao_fluxo.rpy) separam cálculo e apresentação.

## Camadas de interação

| Camada | Acesso e função | Fonte |
|---|---|---|
| Campanha | Cenas obrigatórias do estágio; as escolhas variam ações e resultados | [script.rpy](../../game/script.rpy) |
| Intermissão | Ações de amizade, pistas, mentoria, descanso e estudo | [dados por rota](../../game/data/intermissoes_saude.rpy), [motor](../../game/logic/intermissao.rpy) |
| Cidade aberta | Visitas, fachadas e ligações entre espaços nas condições do mundo | [cidade_aberta.rpy](../../game/logic/cidade_aberta.rpy) |
| Exploração de objetos | Hotspots escritos em sete contextos, não em todo móvel visível | [interiores_exploracao.rpy](../../game/data/interiores_exploracao.rpy) |
| Favores | Convites, etapas, objetos e retornos de histórias opcionais | [favores_mundo.rpy](../../game/logic/favores_mundo.rpy) |
| Convivência | Reencontros públicos opcionais, com presença e assunto próprios | [convivencia.rpy](../../game/logic/convivencia.rpy) |
| Conteúdo local | Apresentações próprias de lugares e superfícies informativas | [conteudos_localidades.rpy](../../game/scripts/mechanics/conteudos_localidades.rpy) |

Os sete contextos de exploração são ambulatório, sala de vidro da Startup, central corporativa, quarto, sala de estudo do campus, café/copa e mesa de criação na casa de Joice. Bloco, garrafa, caneta, mural e materiais de criação têm ações específicas. Examinar uma ficha pode gerar uma pergunta para a equipe; não testa a solução nem conclui a oficina.

## Continuidade espacial

Fundos variam conforme luz, atividade e ocupação. O laboratório distingue aberto/fechado e dia/noite; escritórios e refeitórios podem mostrar ocupação. Trocar a imagem não muda sozinho a agenda. O estado do local vem de `im_local`, semana e condições dos helpers; não deve ser inferido pelo nome do PNG.

Cada favor deve devolver ao contexto que o chamou. CGs e inspeções ocultam interfaces temporariamente e restauram a cena. Para conferir composição, observe juntos fundo, pés do sprite, objeto de apoio, HUD de localização e caixa de diálogo: uma imagem isolada não prova continuidade.
