"""Looks de Joice no encontro: monta as tarefas de imagem para o gerar_codex.py.

Uso: python tools/arte/looks_encontro.py <pasta_staging> <fase> [filtro ...] > tarefas.json
Fases: base (pose neutra das roupas novas, que serve de folha de referência), poses, cgs, beijo.
O beijo só gera o quadro de olhos fechados; o de olhos abertos sai de tools/arte/beijo_abertos.py.
O filtro é um pedaço do id: "azul", "cinema", "cinema_azul".

Cada roupa é descrita só em LOOKS. Para trocar uma cor, mude ali e gere de novo as fases daquele look.
Só o vermelho é roupa nova: as outras cinco são figurinos que o jogo já tinha.
Quem escolhe a roupa e a ilustração no jogo é ENCONTRO_LOOKS, em game/data/namoro.rpy.
"""
import json, os, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")).replace("\\", "/")
JOICE = RAIZ + "/game/images/characters/joice/"
CGS = RAIZ + "/game/images/cgs/"
# Quadro aprovado do beijo no ponto, com a frente única amarela.
BEIJO = os.environ.get("RW_BEIJO", CGS + "beijo_passeio.png")

COLAR = "colar fino de contas verdes pequenas, rente ao pescoço"
CABELO = "cabelo cacheado longo e solto"
# look: (roupa, cabelo, pose neutra que o jogo já tem; None quando a roupa é nova).
LOOKS = {
    "preto": ("blusa PRETA justa de um ombro só, gargantilha preta de tecido e saia PRETA curta, rodada e de pregas largas, com sandália "
              "preta de tira; quando ela está sentada, a saia cobre as coxas até perto do joelho", CABELO,
              RAIZ + "/game/images/evolucao/figurinos/joice_casual_preto_neutral.png"),
    "amarelo": ("vestido midi frente única AMARELO-OCRE, com a gola que se junta num pingente prateado de coração, cinto claro de fivela "
                "redonda e sandália baixa caramelo", CABELO, JOICE + "passeio_neutral.png"),
    "rosa": ("vestido longo ROSA-MAGENTA de um ombro só, com a grande flor de tecido no ombro, drapeado, e colar prateado fino com "
             "pingente de coração", "cabelo preso num coque alto e volumoso, com cachos finos soltos dos dois lados do rosto",
             JOICE + "celebracao_neutral.png"),
    "vermelho": ("vestido midi VERMELHO fechado de cereja, vivo, com sombra vinho (nunca magenta, rosa ou marrom), de alças largas e decote "
                 "reto e alto, acinturado, com godê leve abaixo do joelho, e sandália preta de salto baixo; " + COLAR, CABELO, None),
    "azul": ("camisa de botão larga listrada de AZUL-CLARO e branco, usada aberta e com as mangas dobradas até o cotovelo, sobre uma regata "
             "preta por dentro de um short cru de cintura alta e perna solta, com colares prateados finos e pingente azul-claro; barriga "
             "coberta; óculos de sol de lente redonda apoiados no alto do cabelo", CABELO, RAIZ + "/game/images/evolucao/figurinos/joice_praia_neutral.png"),
    # A roupa do dia a dia no campus. O caderno que ela segura nos sprites não faz parte da roupa.
    "marrom": ("blusa MARROM-CAFÉ de malha com gola alta, por dentro de uma calça jeans azul de cintura alta e perna reta, jaqueta jeans "
               "CINZA-ESCURA de botões claros, aberta, com as mangas compridas, tênis creme com listras azul-marinho e colar prateado fino "
               "com pingente de coração por cima da gola; as mãos ficam como na primeira imagem, sem nenhum caderno verde", CABELO,
               JOICE + "campus_neutral.png"),
}

IDENTIDADE = (
    "Joice, mulher adulta de 29 anos: mesmo rosto, tom de pele, sobrancelhas, olhos, cabelo cacheado preto, argolas prateadas e unhas "
    "compridas escuras. Mesmo traço: contorno escuro com leve textura de lápis, cor chapada com uma sombra suave. Roupa composta, "
    "sem ênfase no corpo."
)
SPRITE = (
    "Mesmo enquadramento da primeira imagem: corpo inteiro em pé, do topo do cabelo aos pés, na mesma posição e no mesmo tamanho do "
    "quadro 1024x1536, com fundo totalmente transparente (PNG com alfa real), sem sombra no chão, sem texto."
)

# Programa (e o quadro do “sim”): (ilustração de base, o que não pode mudar, looks que já tinham ilustração própria).
PROGRAMAS = {
    "praca": ("encontro_praca", "ela sentada no banco da praça, o caderno aberto com o retrato torto de três olhos, o lápis, os dois copos de café", ("amarelo",)),
    "orla": ("encontro_orla", "ela na areia virando o rosto para trás, a sandália numa mão, o pôr do sol, o mar e o morro", ("amarelo",)),
    "orla_noite": ("encontro_orla_noite", "ela sentada junto do muro, as mãos fazendo sombra, a sombra de gato no muro, a vela acesa no copo", ("amarelo",)),
    "cinema": ("encontro_cinema", "ela no saguão do cinema com o balde de pipoca listrado numa mão e a outra mão aberta, a bilheteria e os cartazes", ("rosa",)),
    "casa": ("encontro_casa", "ela sentada no tapete com o caderno aberto no colo, a caneca, o sofá verde, a janela com a vista e a mesa de costura", ()),
    "mostra": ("encontro_mostra", "ela com as mãos juntas na frente da boca, sorrindo, a galeria de arcos e os dois desenhos de vestido na parede", ("amarelo",)),
    "sim": ("encontro_sim", "ela na rua à noite, embaixo do poste, segurando com as duas mãos a folha de caderno dobrada na altura do peito, o "
            "jardim florido, a janela acesa e a luz do poste", ("amarelo", "rosa")),
}
# As poses de campus sem o caderno (campus_livre_*). No jogo, o rosto delas é o do sprite original, colado por cima com
# borda suave; por isso usam os mesmos recortes de olhos e boca em rostos.json.
SEM_CADERNO = {
    "neutral": "o braço do lado direito do quadro, que segurava o caderno, agora cai relaxado ao lado do corpo, com o polegar enganchado no bolso da calça jeans",
    "positive": "o braço do lado direito do quadro, que segurava o caderno, agora cai relaxado ao lado do corpo, com a mão aberta junto da coxa; a outra mão continua com o polegar para cima",
    "thinking": "o braço do lado direito do quadro, que segurava o caderno, agora cruza a cintura, com a mão apoiando o cotovelo do braço que vai ao queixo",
}
# (programa, look): o que essa roupa muda no quadro.
AJUSTES = {
    ("orla", "marrom"): "No lugar da sandália, ela segura pela mão os DOIS TÊNIS creme com listras azul-marinho; os pés estão descalços. A jaqueta "
                        "cobre a cintura e o jeans é solto, sem marcar o corpo.",
    ("casa", "marrom"): "Ela está SEM tênis, só de meias creme, porque está em cima do tapete.",
}
# A base da tarde em casa mostra a roupa de ficar em casa, que o encontro não usa mais: fica só como referência.
ENCONTRO_CASA = os.environ.get("RW_ENCONTRO_CASA", RAIZ + "/docs/arte/referencias/encontro-casa-base.png")


def tarefas(staging, fase):
    for look, (roupa, cabelo, pronta) in LOOKS.items():
        neutra = pronta or "%s/base_%s/out.png" % (staging, look)
        if fase == "base" and not pronta:
            yield {"id": "base_" + look, "refs": [JOICE + "passeio_neutral.png", JOICE + "portrait.png"], "tamanho": "1024x1536",
                   "prompt": "Edite a primeira imagem, um sprite de visual novel. Mantenha a pose, as mãos, a expressão e a pessoa. "
                             + IDENTIDADE + " Mude SOMENTE a roupa e o colar para: " + roupa + ". " + SPRITE}
        elif fase == "poses" and look == "marrom":
            for pose, braco in SEM_CADERNO.items():
                yield {"id": "pose_marrom_" + pose, "refs": [JOICE + "campus_%s.png" % pose], "tamanho": "1024x1536",
                       "prompt": ("Edite a imagem, um sprite de visual novel. TIRE o caderno verde: %s. A jaqueta cinza-escura aberta e"
                                 " a blusa marrom de gola alta aparecem inteiras onde o caderno cobria. Mantenha idênticos o rosto, a "
                                 "expressão, o cabelo cacheado, as argolas, o colar prateado com coração, a jaqueta, a blusa, a calça "
                                 "jeans, os tênis, a outra mão, o traço e as cores. Joice, mulher adulta de 29 anos, roupa composta, "
                                 "sem ênfase no corpo. Anatomia correta: dois braços, duas mãos, cinco dedos. Mesmo enquadramento: "
                                 "corpo inteiro em pé, do topo do cabelo aos pés, na mesma posição e no mesmo tamanho do quadro "
                                 "1024x1536, com fundo totalmente transparente (PNG com alfa real), sem sombra no chão, sem texto.") % braco}
        elif fase == "poses":
            # O casual preto já tem a pose alegre; as outras roupas prontas têm as três.
            for pose in () if pronta and look != "preto" else ("thinking",) if pronta else ("positive", "thinking"):
                yield {"id": "pose_%s_%s" % (look, pose), "refs": [JOICE + "passeio_%s.png" % pose, neutra], "tamanho": "1024x1536",
                       "prompt": "Edite a primeira imagem, um sprite de visual novel. Mantenha exatamente a pose, as mãos, a expressão, o "
                                 "rosto e o cabelo da primeira. " + IDENTIDADE + " Mude SOMENTE a roupa e o colar, copiando a segunda "
                                 "imagem: " + roupa + ". " + SPRITE}
        elif fase == "cgs":
            for programa, (arquivo, fica, mostra) in PROGRAMAS.items():
                if look in mostra:
                    continue
                yield {"id": "cg_%s_%s" % (programa, look), "refs": [ENCONTRO_CASA if programa == "casa" else CGS + arquivo + ".png", neutra],
                       "tamanho": "1672x941",
                       "prompt": "Edite a primeira imagem, uma ilustração de visual novel. Mantenha idênticos o enquadramento, a luz, o "
                                 "fundo e: " + fica + ". Mantenha a pose, as mãos, a expressão, a posição e o tamanho dela no quadro. "
                                 + IDENTIDADE + " Mude SOMENTE a roupa, os acessórios do pescoço e o penteado, copiando a segunda imagem. "
                                 "Roupa: " + roupa + ". Penteado: " + cabelo + ". Aceite na roupa a luz da cena, mas a cor continua "
                                 "reconhecível. " + AJUSTES.get((programa, look), "") + " Nenhuma outra pessoa, sem texto, sem moldura."}
        elif fase == "beijo" and look not in ("amarelo", "rosa"):
            yield {"id": "beijo_" + look, "refs": [BEIJO, neutra], "tamanho": "1672x941",
                   "prompt": "Edite a primeira imagem anexa, uma ilustração de momento de visual novel. Mantenha idênticos: o rosto de Joice, "
                             "mulher adulta de 29 anos, com a mesma inclinação, as pálpebras fechadas, os cílios, as sobrancelhas, o rubor nas "
                             "bochechas e no nariz, a boca, os cachos soltos, as argolas prateadas, a posição e o tamanho dela no quadro, o "
                             "traço, as luzes e o fundo do ponto de ônibus (rua única só do lado esquerdo, com o sobrado do outro lado e o "
                             "ônibus pequeno indo embora; do lado direito só calçada de pedra portuguesa, abrigo com banco, grade e árvores). "
                             "Mude SOMENTE a roupa e o colar, copiando da segunda imagem: " + roupa + ". Só a parte de cima da roupa aparece. "
                             "Roupa composta, sem ênfase no corpo. Nenhuma mão, nenhuma folha de papel, nenhuma outra pessoa. Sem texto, sem "
                             "caixa de diálogo, sem moldura."}


if __name__ == "__main__":
    staging, fase, filtros = os.path.abspath(sys.argv[1]).replace("\\", "/"), sys.argv[2], sys.argv[3:]
    lista = [dict(t, qualidade="alta") for t in tarefas(staging, fase) if not filtros or any(f in t["id"] for f in filtros)]
    sys.stdout.reconfigure(encoding="utf-8")
    json.dump(lista, sys.stdout, ensure_ascii=False, indent=1)
