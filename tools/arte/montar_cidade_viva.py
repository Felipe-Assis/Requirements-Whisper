"""Monta as tarefas de arte da cidade viva: trajetos, fachadas com movimento e passagens internas.

Uso: python tools/arte/montar_cidade_viva.py docs/evolucao25d/prompts/cidade-viva.json
Depois: python tools/arte/gerar_codex.py <tarefas.json> <staging> 2
        python tools/cenarios/cidade_viva.py <staging>
Os caminhos das referências ficam relativos à raiz do repositório: rode a partir dela.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo_padrao import ROSTO  # noqa: E402

BG = "game/images/bg/"
TRACO = ["docs/arte/referencias/estilo-c-escritorio.png", "docs/arte/referencias/estilo-c-rostos.png"]

ESTILO = (
    "Cenário de visual novel no traço do jogo (estilo C): contorno escuro com leve textura de lápis, cores suaves e "
    "levemente dessaturadas, sombra de um tom, textura de papel discreta, perspectiva correta. Rio de Janeiro atual, "
    "gente comum de idades, corpos e tons de pele variados, roupa de cidade quente. "
    "As PESSOAS têm o mesmo traço do elenco (referência de rostos: copie só o traço, NÃO as pessoas): contorno "
    "contínuo, cor chapada com uma sombra, proporção de adulto. " + ROSTO + " "
    "Cada pessoa faz alguma coisa e está numa distância diferente; ninguém posa, ninguém olha para a câmera, ninguém "
    "está em destaque como protagonista. Pés no chão, mãos corretas, escala coerente com portas e veículos. "
    "Celular na mão tem a TELA virada para quem segura: de fora só se vê a parte de trás. "
    "A câmera é o olhar de quem está indo a algum lugar, a 1,60 m do chão: não desenhe mãos nem corpo de quem olha. "
    "Os 30% de baixo da imagem ficam simples (chão, asfalto, bancos), sem rostos. "
    "Sem texto legível, sem letreiro, sem logotipo, sem marca-d'água. Paisagem 16:9, 1672x941."
)

VEICULO = "Ônibus urbano branco com faixa azul embaixo, igual ao da referência, letreiro apagado ou sem letras. "

tarefas = []


def nova(tid, pedido, refs, depends=None):
    # A saída de "depends" entra como imagem 1; as demais referências vêm depois.
    t = {"id": tid, "prompt": pedido + " " + ESTILO, "refs": [r if "/" in r else BG + r for r in refs] + TRACO}
    if depends:
        t["depends"] = depends
        t["refs"] = TRACO[1:]
    tarefas.append(t)


def luz(tid, base, pedido):
    nova(tid, "A imagem 1 é um cenário do jogo. Desenhe O MESMO LUGAR, do MESMO ÂNGULO, com a mesma arquitetura e o "
              "mesmo enquadramento, em outra hora: " + pedido + " As pessoas são OUTRAS, em outros pontos e fazendo "
              "outras coisas; não repita nenhuma da imagem 1. A imagem 2 é só o traço dos rostos.", [], base)


CHUVA = ("dia de chuva: céu cinza-azulado e baixo, chuva fina visível, chão molhado com reflexos, poças, luzes de dentro "
         "acesas. ")

# ---- metrô
nova("metro_entrada_manha",
     "Boca de uma estação de metrô numa praça arborizada do Rio, de manhã cedo, luz dourada entre as árvores. Vista em "
     "três quartos, de quem chega pela calçada: a escada desce à direita do centro, com corrimão de metal e cobertura de "
     "vidro curva. Umas dez pessoas em distâncias diferentes: três descendo a escada de costas (uma de mochila, uma "
     "senhora de bolsa, um homem de camisa social), uma subindo, um vendedor de café com carrinho e garrafas térmicas à "
     "esquerda servindo uma cliente, um rapaz amarrando a bicicleta, pombos no chão. Prédios baixos e um ônibus branco "
     "e azul passando ao fundo. A imagem 1 é só a calçada e a luz da mesma cidade.", ["transicao_calcada.png"])
luz("metro_entrada_chuva", "metro_entrada_manha", CHUVA + "Gente de guarda-chuva apertando o passo, duas pessoas se "
    "abrigando sob a cobertura de vidro, um vendedor de guarda-chuvas no lugar do carrinho de café.")
nova("metro_plataforma_cheia",
     "Plataforma subterrânea de metrô na hora do rush, com o trem chegando. A imagem 1 mostra como é o TREM desta cidade "
     "(branco e azul); aqui a estação é subterrânea, de paredes de azulejo claro e luz fria. Câmera na plataforma, olhando "
     "ao longo dos trilhos em diagonal forte: o trem entra pela esquerda com os faróis acesos; à direita, a fila de "
     "passageiros afina até o fundo. Perto, de costas e de perfil: uma mulher de coque com crachá, um estudante de fone, um "
     "homem com uma caixa de ferramentas; mais longe, uma mãe de mãos dadas com uma criança, um casal, um funcionário de "
     "colete. Faixa amarela no chão.", ["game/images/evolucao/jogabilidade/transicoes/metro_dia_plataforma.png"])
nova("metro_vagao_cheio",
     "Dentro de um vagão de metrô cheio, de manhã, visto por quem está em pé segurando a barra. A imagem 1 mostra o vagão "
     "(bancos azuis, barras de metal, alças): mantenha os materiais, mas mude o ângulo, em diagonal a partir da porta. "
     "Pessoas em pé seguram as alças a distâncias diferentes, algumas cortadas pela borda; sentados, uma senhora com sacola "
     "de feira, um homem cochilando, uma moça lendo um livro de papel, um menino com mochila no colo. Janela escura de "
     "túnel com riscos de luz.", ["transicao_metro.png"])
nova("metro_vagao_noite",
     "Dentro de um vagão de metrô quase vazio, tarde da noite. A imagem 1 mostra o vagão: mesmos materiais e luz quente, "
     "mas outro ângulo, olhando o corredor em perspectiva a partir de um canto. Só cinco pessoas espalhadas: um cozinheiro "
     "de calça xadrez cochilando com a cabeça no vidro, duas amigas conversando baixo, um músico com o estojo do violão "
     "entre os joelhos, uma enfermeira de tênis olhando a janela. Pela janela, luzes da cidade borradas.",
     ["game/images/evolucao/jogabilidade/transicoes/metro_noite_vagao.png"])

# ---- ônibus e trânsito
nova("onibus_ponto_manha",
     "Ponto de ônibus numa avenida do Rio, de manhã. " + VEICULO + "Câmera na calçada, um pouco atrás da fila: seis pessoas "
     "esperam de costas e de perfil (uma senhora com sacolas, um estudante de uniforme, um homem de camisa social dobrando a "
     "manga, uma mulher com bebê no colo, um rapaz de fone, um pedreiro com marmita), e o ônibus chega pela esquerda, ainda "
     "a uns quinze metros. Do outro lado da pista, uma padaria com gente no balcão e um entregador de bicicleta.",
     ["transito_manha.png", "transicao_calcada.png"])
luz("onibus_ponto_chuva", "onibus_ponto_manha", CHUVA + "A fila se aperta sob a cobertura do ponto, dois guarda-chuvas "
    "abertos, o ônibus chega de faróis acesos levantando água junto ao meio-fio.")
luz("onibus_ponto_noite", "onibus_ponto_manha", "noite de tempo firme, chão seco: céu azul-escuro, postes acesos e luz "
    "quente das janelas, padaria fechando. O ônibus chega de faróis acesos, com passageiros nas janelas; na fila, "
    "gente voltando do trabalho e da aula, alguém faz sinal com o braço.")
nova("onibus_em_pe_manha",
     "Dentro de um ônibus urbano cheio, de manhã, visto por quem está em pé no corredor perto da porta do meio. A imagem 1 "
     "mostra o ônibus por dentro (bancos azuis estampados, barras amarelas): mesmos materiais, ângulo novo, olhando em "
     "diagonal para a porta e as janelas. Pessoas em pé seguram as barras; uma moça cede o lugar a um idoso; um rapaz segura "
     "a mochila de outra pessoa no colo; sol da manhã entrando de lado e a rua borrada pelas janelas.",
     ["transicao_onibus_dia.png"])
nova("onibus_janela_tarde",
     "Vista de quem está sentado junto à janela de um ônibus em movimento, no fim da tarde. A janela grande ocupa quase toda "
     "a largura, com a moldura preta e o encosto azul do banco da frente embaixo; no banco da frente, uma passageira de "
     "cabelo cacheado, de costas em três quartos, olha para fora. Lá fora, a enseada de Botafogo com barcos, o Pão de Açúcar, "
     "gente correndo e pedalando no calçadão, luz dourada e palmeiras levemente borradas pelo movimento.",
     ["transicao_onibus.png"])
nova("onibus_janela_chuva",
     "Vista de quem está sentado junto à janela de um ônibus à noite, com chuva forte. O vidro, com gotas e filetes de água, "
     "ocupa quase toda a largura; embaixo, o encosto azul do banco da frente. Lá fora, desfocadas pela água: luzes de lojas, "
     "faróis e lanternas em fila, a silhueta de duas pessoas dividindo um guarda-chuva na calçada, um toldo aceso. No reflexo "
     "do vidro, só as luzes internas do ônibus, sem rosto. Do lado direito, um passageiro de boné dorme encostado no vidro do "
     "banco da frente.", ["transicao_onibus_noite.png"])
nova("transito_ponte_manha",
     "Engarrafamento de manhã numa via expressa elevada do Rio, a caminho de uma ilha universitária, com a Baía de Guanabara "
     "e montanhas ao fundo. " + VEICULO + "Câmera alta, como da janela da frente de um ônibus, olhando ao longo das faixas até "
     "o ponto de fuga. Carros, dois ônibus brancos e azuis, um táxi amarelo, um caminhão pequeno, motos passando pelo corredor. "
     "Entre os carros parados, um vendedor ambulante de camisa laranja com sacos de biscoito e garrafas de água no isopor "
     "atende um motorista. Luz clara de manhã.", ["transito_manha.png"])
luz("transito_ponte_noite", "transito_ponte_manha", "noite, céu azul-escuro limpo: filas de lanternas vermelhas de um lado "
    "e faróis do outro, luzes da cidade refletidas na baía, janelas dos ônibus acesas com passageiros dentro. O vendedor "
    "ambulante não está mais lá.")

# ---- a pé
nova("calcada_manha",
     "Rua residencial de Laranjeiras, no Rio, de manhã cedo: sobrados coloridos, amendoeiras, calçada de pedra portuguesa. "
     "A imagem 1 é a mesma rua: ângulo novo, da outra calçada, em diagonal para uma padaria de toldo listrado na esquina. "
     "Um senhor de chinelo com o pão debaixo do braço, uma moça passeando com dois cachorros, uma vizinha regando plantas na "
     "janela, um gari varrendo folhas, duas crianças de uniforme com o pai, uma banca de frutas sendo montada.",
     ["transicao_calcada.png"])
nova("calcada_centro_tarde",
     "Centro do Rio no fim da tarde, hora da saída do trabalho: largo de pedra entre prédios altos de vidro e um casarão "
     "antigo, com um bonde moderno sobre trilhos (VLT) branco e azul cruzando ao fundo. Câmera na calçada, olhando ao longo "
     "do largo. Gente de roupa de escritório andando em direções diferentes, um engraxate atendendo um cliente numa "
     "cadeira, uma vendedora de pipoca, um músico de rua com saxofone, um ciclista entregador. Luz dourada baixa, sombras "
     "compridas. A imagem 1 mostra os prédios desta região.", ["torre_vertice_exterior_tarde.png"])
nova("calcada_noite",
     "Rua de Botafogo à noite, na sexta-feira: mesas de plástico de um bar ocupam a calçada de pedra portuguesa, sob um cordão "
     "de lâmpadas. Câmera no meio-fio, olhando em diagonal. Dois grupos de amigos conversam e riem nas mesas, um garçom "
     "equilibra uma bandeja, um casal passa de mãos dadas, uma mulher tranca a porta da papelaria ao lado, um gato dorme "
     "no degrau. Céu azul-escuro, luz quente, árvores. A imagem 1 mostra a mesma região à noite.",
     ["transicao_calcada_noite.png"])
nova("calcada_chuva",
     "A imagem 1 mostra uma rua do Rio em dia seco: desenhe outra esquina da mesma região em " + CHUVA + "Câmera sob um toldo, "
     "olhando a rua em diagonal: a borda do toldo, com água pingando, aparece em cima. Guarda-chuvas de cores diferentes em "
     "várias distâncias, um rapaz cobrindo a cabeça com a mochila, duas senhoras esperando a chuva passar na porta de uma "
     "farmácia, um entregador de capa amarela, um táxi amarelo de faróis acesos.", ["transicao_calcada.png"])
nova("campus_manha",
     "Alameda de um campus universitário numa ilha do Rio, de manhã, com palmeiras-imperiais, prédios modernistas de concreto "
     "e a baía ao fundo. A imagem 1 é a entrada do mesmo campus: ângulo novo, já dentro da alameda, em diagonal. Estudantes "
     "chegando: um grupo desce de um ônibus branco e azul no ponto, uma moça pedala com o jaleco na cesta, dois rapazes "
     "discutem com um caderno aberto, uma professora atravessa com uma pilha de livros, alguém dorme num banco, um cachorro "
     "caramelo deitado na grama.", ["transicao_campus.png"])
luz("campus_noite", "campus_manha", "noite, postes acesos e janelas de salas de aula iluminadas. Fim das aulas: um grupo "
    "de cinco estudantes caminha para o ponto, onde o ônibus espera com a luz interna acesa; uma segurança conversa com um "
    "professor; um rapaz desprende a bicicleta. O cachorro caramelo agora acompanha o grupo.")
luz("campus_chuva", "campus_manha", CHUVA + "Estudantes correm para a marquise do prédio, três dividem um guarda-chuva, o "
    "cachorro caramelo está abrigado sob o ponto de ônibus.")

# ---- fachadas com movimento
FACHADA = ("A imagem 1 é a fachada de um prédio do jogo. Desenhe O MESMO PRÉDIO, com a mesma arquitetura, cores, porta, "
           "janelas e plantas, visto de OUTRO ÂNGULO: da calçada, mais perto, em três quartos, como quem está chegando a pé. ")
nova("torre_manha_gente",
     FACHADA + "Oito e meia da manhã. Gente entrando para trabalhar: pessoas de crachá convergem para a porta giratória, uma "
     "equipe conversa com copos de café perto da marquise vermelha do café, um segurança de terno cumprimenta uma faxineira, um motoboy entrega um pacote, um "
     "táxi amarelo deixa uma passageira no meio-fio. O topo da torre sai do quadro, para dar a altura.",
     ["torre_vertice_exterior_manha.png"])
luz("torre_tarde_gente", "torre_manha_gente", "fim de tarde de sol, luz dourada refletida nos vidros. Gente saindo do "
    "trabalho, um grupo se despede na porta, um vendedor de mate com galões, uma fila curta de táxis.")
luz("torre_noite_gente", "torre_manha_gente", "noite. Poucas janelas acesas nos andares altos, saguão iluminado. Só "
    "algumas pessoas: um vigia na porta, uma mulher de blazer saindo com a mochila, dois faxineiros com carrinho no saguão, "
    "um táxi de luz acesa esperando.")
luz("torre_chuva", "torre_manha_gente", CHUVA + "Gente fechando o guarda-chuva sob a marquise, alguém corre do táxi até a "
    "porta, o café está cheio.")
nova("casarao_manha_gente",
     FACHADA + "Nove da manhã, em Botafogo. O portão verde está aberto e mostra a escada. Uma moça de bicicleta chega e tira o "
     "capacete; no café do térreo, a janela aberta tem dois clientes no parapeito; um entregador traz um galão de água; uma "
     "vizinha idosa puxa um carrinho de feira; na janela do segundo andar alguém abre a veneziana.",
     ["casarao_exterior_manha.png"])
luz("casarao_tarde_gente", "casarao_manha_gente", "fim de tarde de sol, luz laranja nas paredes. Três pessoas conversam "
    "na calçada com copos de café, crianças voltam da escola, um cachorro cheira a árvore florida, alguém fecha o notebook "
    "na janela de cima.")
luz("casarao_noite_gente", "casarao_manha_gente", "noite. Janelas acesas em amarelo, luminária sobre o portão, cordão de "
    "luzes no terraço. Um casal passa, dois jovens saem do portão rindo, o café recolhe as cadeiras.")
luz("casarao_chuva", "casarao_manha_gente", CHUVA + "Alguém entra correndo pelo portão com a mochila na cabeça, duas pessoas "
    "esperam na porta do café, uma poça reflete a parede amarela.")
nova("instituto_manha_gente",
     FACHADA + "Manhã de atendimento num instituto de saúde pública. Pacientes chegam: um senhor de bengala sobe a rampa com a "
     "filha, uma mulher grávida senta no banco, um homem confere um envelope de exames, uma enfermeira de uniforme azul "
     "conversa com o porteiro, um carro de aplicativo deixa uma cadeirante. A placa da fachada fica em branco.",
     ["fachada_instituto_manha.png"])
luz("instituto_tarde_gente", "instituto_manha_gente", "tarde de sol, sombras compridas. Menos movimento: uma família sai "
    "com uma sacola de remédios, dois residentes de jaleco dividem um lanche no banco, um jardineiro rega os canteiros, um "
    "vendedor de churros na calçada.")
luz("instituto_chuva", "instituto_manha_gente", CHUVA + "Pacientes esperam sob a marquise verde, um funcionário segura o "
    "guarda-chuva para uma senhora na rampa, os bancos do jardim estão vazios e molhados.")
nova("predio_manha_gente",
     FACHADA + "Manhã num polo de tecnologia dentro do campus. Pessoas de mochila e crachá entram pela porta de vidro, duas "
     "colegas chegam conversando com copos de café, um rapaz prende a bicicleta no bicicletário, um técnico descarrega "
     "monitores de uma van branca, um professor sobe a rampa.", ["empresa_exterior_manha.png"])
luz("predio_tarde_gente", "predio_manha_gente", "tarde de sol, luz quente. Um grupo conversa em pé na sombra das palmeiras, "
    "alguém almoça tarde num banco, uma moça sai falando ao telefone encostado no ouvido, estudantes passam.")
luz("predio_noite_gente", "predio_manha_gente", "noite. O segundo e o terceiro pisos têm algumas janelas acesas com "
    "silhuetas trabalhando; a entrada está iluminada; duas pessoas se despedem na porta, um vigia faz a ronda com lanterna, "
    "um carro de aplicativo espera de faróis acesos.")
luz("predio_chuva", "predio_manha_gente", CHUVA + "Pessoas sacodem guarda-chuvas na entrada, alguém corre da van até a porta "
    "protegendo uma caixa, reflexos das janelas no asfalto.")
nova("republica_manha_gente",
     FACHADA + "Sete e meia da manhã em Laranjeiras. Um sobrado de república estudantil: roupas no varal da sacada, um morador "
     "sai apressado com a mochila aberta, a vizinha da frente varre a calçada, o carteiro procura o número, um gato no "
     "parapeito, um vendedor de pão de bicicleta com o cesto.", ["republica_exterior_manha.png"])
luz("republica_tarde_gente", "republica_manha_gente", "tarde de sol. Duas crianças jogam bola na calçada, a vizinha "
    "conversa sentada numa cadeira de praia, um morador recolhe a roupa do varal.")
luz("republica_noite_gente", "republica_manha_gente", "noite. Luz quente nas janelas, em uma delas alguém cozinha; um "
    "entregador de moto espera no portão, um casal passeia com o cachorro, o gato continua no parapeito.")
luz("republica_chuva", "republica_manha_gente", "noite de chuva: chuva visível na luz do poste, calçada molhada com "
    "reflexos dourados, água correndo no meio-fio. Uma pessoa procura a chave na porta debaixo do guarda-chuva, outra "
    "recolhe a roupa do varal às pressas.")
nova("aceleradora_gente",
     FACHADA + "Tarde de evento num galpão restaurado do porto. O portão verde-azulado está aberto; gente de crachá em fila na "
     "mesa de credenciamento; dois rapazes carregam um painel enrolado; uma fotógrafa ajusta a câmera; um carrinho de "
     "comida com três clientes; o guindaste do cais ao fundo.", ["aceleradora_exterior_dia.png"])
nova("bandejao_gente",
     FACHADA + "Hora do almoço. A fila de estudantes sai da porta e dobra pela calçada, um grupo come sentado na grama, uma "
     "funcionária de touca abre a segunda porta, bicicletas no bicicletário, alguém corre para guardar lugar.",
     ["bandejao_exterior_dia.png"])

# ---- por dentro dos prédios
nova("torre_elevador",
     "Dentro do elevador de um prédio de escritórios, de manhã, visto do fundo da cabine, com as portas abertas para um andar "
     "corporativo iluminado. A imagem 1 mostra o saguão e o elevador por fora: mesmos metais e madeira clara. Cinco pessoas "
     "de crachá na cabine, de costas ou de perfil: uma segura a porta para um colega que vem correndo pelo corredor com uma "
     "pilha de pastas. O painel de botões está à direita, sem números legíveis.", ["transicao_elevador.png"])
nova("instituto_corredor",
     "Corredor de um ambulatório público bem cuidado, de dia. A imagem 1 mostra a recepção do mesmo lugar: mesmas cores e "
     "materiais. Câmera no corredor, em perspectiva: portas de consultório à esquerda, bancos com pacientes à direita (uma "
     "avó com o neto, um homem de braço na tipoia, uma moça lendo), uma técnica de enfermagem empurra um carrinho, um "
     "médico entrega um papel a uma paciente ao fundo.", ["game/images/evolucao/interiores/saude_recepcao_dia.png"])
nova("predio_corredor",
     "Corredor e escada do terceiro piso de um prédio de tecnologia universitário, de dia. A imagem 1 é uma sala do mesmo "
     "prédio: mesmos materiais e luz. Câmera saindo da escada, olhando o corredor de paredes de vidro em perspectiva: numa "
     "sala, um grupo em reunião; duas pessoas conversam no bebedouro; alguém sai de uma porta equilibrando notebook fechado e "
     "caneca; quadro de avisos com papéis sem texto legível.", ["escritorio_interior_manha_ocupado.png"])
nova("casarao_escada_gente",
     "Escada de madeira de um casarão restaurado, de manhã. A imagem 1 é a mesma escada, vazia: mesma madeira, azulejos, janela "
     "e planta, mas vista de OUTRO ÂNGULO, do primeiro lance olhando para cima e para a porta do café. Uma moça desce com o "
     "notebook fechado debaixo do braço, um rapaz sobe dois degraus de cada vez, no café do térreo há clientes nas mesas e um "
     "barista ao balcão.", ["transicao_escada_dia.png"])

# ---- quem cruza a tela perto da câmera (camada própria, desfocada)
PASSANTES = (
    "Folha de figuras para visual novel, paisagem 1536x1024, dividida em QUATRO colunas iguais de 384 px, uma pessoa por "
    "coluna, sem encostar uma na outra nem nas bordas laterais. Fundo MAGENTA PURO chapado (#FF00FF) em toda a área vazia, "
    "sem sombra e sem reflexo magenta. Pessoas ANDANDO vistas de perto por quem também caminha: da cabeça até o quadril, "
    "cortadas RETAS pela borda de baixo, topo das cabeças a uns 90 px da borda de cima, tronco levemente inclinado para "
    "a frente e braços no balanço do passo. {quem} Traço das referências (só o traço, NÃO as pessoas): contorno escuro com "
    "textura de lápis, cor chapada com uma sombra, proporção de adulto. " + ROSTO + " Sem texto, sem logotipo.")
tarefas.append({"id": "passantes", "refs": TRACO, "prompt": PASSANTES.format(
    quem="Da esquerda para a direita, duas viradas para a ESQUERDA e duas para a DIREITA: mulher negra de tranças, regata "
         "mostarda e mochila (perfil, para a esquerda); homem grisalho de camisa social azul com pasta a tiracolo (três "
         "quartos de costas, para a esquerda); rapaz de camiseta verde e fone de ouvido (perfil, para a direita); mulher de "
         "coque, blazer claro e bolsa (três quartos de costas, para a direita).")})
tarefas.append({"id": "passantes_chuva", "refs": TRACO, "prompt": PASSANTES.format(
    quem="Todos em dia de chuva, com o GUARDA-CHUVA aberto inteiro dentro da coluna, cobrindo parte da cabeça. Da esquerda "
         "para a direita: mulher de casaco vinho e guarda-chuva preto (perfil, para a esquerda); homem de jaqueta cinza e "
         "guarda-chuva azul (três quartos de costas, para a esquerda); moça de capa amarela e guarda-chuva transparente "
         "(perfil, para a direita); senhor de camisa clara e guarda-chuva verde-escuro (três quartos de costas, para a "
         "direita).")})

if __name__ == "__main__":
    json.dump(tarefas, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(tarefas), "tarefas")
