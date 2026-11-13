"""Gera docs/arte/favores-producao.json e o bloco de dados embutido em docs/catalogo/sidequests.js.

Uso: python tools/build_favores_producao.py [raiz_do_repo]
Sem argumento, usa a raiz deste repositório. Lê os manifests de entrega em
docs/arte/favores-gerados/*.json (só a pasta raiz; historico/ e qa/ ficam de fora)
e reescreve apenas o JSON do inventário e o trecho entre os marcadores
PRODUCAO-FAVORES em sidequests.js. Não toca em arquivos dos produtores.
Descrição completa em docs/design/regioes-favores.md.
"""
import json, os, re, sys
from pathlib import Path

RAIZ = str(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
def existe(p): return os.path.exists(os.path.join(RAIZ, p))

C = "game/images/characters/"
ELENCO = {
    "Emily": C + "developer_requirements/neutral.png",
    "César": C + "developer_test/confident.png",
    "Lucas": C + "developer_ai/positive.png",
    "Daiana": C + "developer_quality/positive.png",
    "Tainá": C + "st_mentora/neutral.png",
    "Otávio": C + "st_techlead/neutral.png",
    "Bia": "game/images/evolucao/harmonizacao/bia_base_neutral.png",
    "Kauã": C + "co_dev/neutral.png",
    "Ingrid": C + "co_qualidade/neutral.png",
    "Joice": C + "joice/campus_neutral.png",
}
GUARDA_PROPORCAO = [C + "st_npc_rayane/neutral.png", C + "st_npc_italo/neutral.png"]
REF_EMILY = "docs/arte/referencias/estilo-c-emily.png"
REF_ROSTOS = "docs/arte/referencias/estilo-c-rostos.png"
REF_ESCRITORIO = "docs/arte/referencias/estilo-c-escritorio.png"
BG_CAMPUS = "game/images/evolucao/campus/campus_mesa.png"
BG_CASA_JOICE = "game/images/evolucao/joice/casa_tarde.png"
BG_COZINHA = "game/images/bg/cozinha_noite.png"
BG_AUDITORIO = "game/images/bg/demo_day_auditorio.png"
BG_QUARTO = "game/images/evolucao/quarto/quarto_manha_base.png"
MAPA = "game/images/mapa/cidade_base.png"
OBJ_REF = ["game/images/evolucao/objetos/bloco_de_notas.png", "game/images/evolucao/joice/caderno_colecao.png"]
SQ = "docs/arte/sidequests/"

ESTILOS = {
    "sprite": ("Estilo C, IGUAL ao da Emily: proporção de ADULTO com ~7,5 cabeças, cabeça proporcional, ombros e mãos naturais; "
               "roupas com costuras, dobras e sombras suaves de 1 tom; contorno escuro com leve textura de lápis; cores suaves e "
               "levemente dessaturadas. Nem realista nem cartunesco. ROSTO NO TRAÇO DA EMILY: pele chapada de um tom, sem sardas, "
               "textura; íris escura simples com um brilho; nariz em traço curto; boca simples sem batom; sobrancelhas "
               "grossas carregam a expressão; barba, se houver, como mancha lisa sem fios. Sprite de visual novel: corpo inteiro em "
               "pé, centralizado, fundo totalmente transparente (PNG com alfa), sem sombra no chão, sem texto, retrato 2:3 "
               "(1024x1536, figura com ~1490 px). As referências do elenco são só de traço e proporção: não copie as pessoas. "
               "A âncora aprovada de cada pessoa prevalece sobre este texto genérico: preserve idade, corpo, rosto e roupa dela. Mantenha a mesma escala de corpo de Emily, Kauã e Otávio; Rayane e Ítalo são guarda de proporção e não devem ser "
               "alterados."),
    "fundo": ("Fundo de visual novel no estilo C aprovado: paleta suave e levemente dessaturada, leve textura de papel, clima de "
              "ilustração feita à mão, traço limpo e escuro, perspectiva precisa, luz contida. Sem texto legível, sem letreiros, "
              "sem números, sem logotipos. Sem pessoas em primeiro plano; no máximo figurantes pequenos de costas e sem rosto. "
              "Chão livre nos terços esquerdo, central e direito para sprites. Objetos que mudam com escolhas NÃO são pintados: o "
              "lugar deles fica vazio. 3:2 paisagem, 1536x1024. Use as referências do jogo para paleta e traço; o conceito de "
              "sidequest anexado é só layout, com cores mais quentes que as do jogo."),
    "objeto": ("Objeto isolado de visual novel no estilo C: contorno escuro com leve textura de lápis, cores suaves e levemente "
               "dessaturadas, sombra de um tom, vista de três quartos, luz suave da esquerda. Fundo totalmente transparente (PNG "
               "com alfa), sem sombra no chão, sem moldura, sem texto legível (rótulos são riscos ou blocos de cor). Um objeto por "
               "imagem, centralizado com margem."),
    "artefato": ("Imagem plana de documento/foto para ser vista ampliada no jogo, estilo C (ilustração feita à mão, cores suaves). "
                 "Sem texto legível: títulos e campos são blocos e linhas; a interface escreve o texto. Fundo opaco do próprio papel."),
    "lugar_mapa": ("A PRIMEIRA imagem é a base do mapa da cidade, já pronta. Desenhe SÓ um lugar para ser encaixado nela, com a mesma "
                   "perspectiva (~30 graus, isométrica suave), mesma escala de prédios, mesma luz (sol da esquerda) e mesmo traço e "
                   "paleta. A SEGUNDA imagem é o recorte da posição exata. Peça de maquete recortada sobre um pequeno lote de chão "
                   "próprio de contorno irregular; fundo totalmente transparente fora da peça; sem céu, sem ruas em volta, sem outros "
                   "prédios; sem pessoas em primeiro plano. Sem texto, letreiros, números ou logotipos."),
}

R = []  # recursos
def add(id, tipo, nome, roteiros, estado, prioridade, acao, destino=None, existente=None, estilo=None, prompt=None,
        refs=None, obs=None, lugar=None):
    if existente:
        for p in (existente if isinstance(existente, list) else [existente]):
            assert existe(p), p
    for p in refs or []:
        assert existe(p), p
    R.append({k: v for k, v in dict(id=id, tipo=tipo, nome=nome, roteiros=roteiros, lugar=lugar, estado=estado,
              prioridade=prioridade, acao=acao, existente=existente, destino_sugerido=destino, estilo=estilo,
              prompt=prompt, refs=refs, observacao=obs).items() if v is not None})

ELENCO_REFS = list(ELENCO.values())
def npc_refs(conceito): return [conceito, REF_EMILY, REF_ROSTOS] + ELENCO_REFS + GUARDA_PROPORCAO

# ---------------- NPCs novos ----------------
NPCS = {
    "helena": ("Helena Duarte", ["mostra", "prova"], "professora da optativa Projeto e Sociedade, cabelo grisalho curto, óculos, vestido vinho, botas mostarda, livro e lápis",
               ("atenta, sobrancelhas retas, olhar para quem fala, boca fechada em meio sorriso", "relendo a folha, uma sobrancelha mais alta, olhar para baixo, lápis perto do queixo", "sorriso aberto de devolutiva, sobrancelhas relaxadas, olhos meio fechados"),
               "evento na Aceleradora: mesmo vestido com cardigã mostarda e crachá de organização sem texto",
               "Âncora aprovada; manter óculos, cabelo grisalho e idade."),
    "nara": ("Nara", ["portfolio"], "ilustradora e autora de zines, cabelo preto curto repicado, jaqueta lilás, saia envelope vinho, meia-calça escura, unha com tinta violeta, zine na mão",
             ("curiosa: sobrancelhas levantadas, olhar lateral para a obra, boca pequena entreaberta", "concentrada: sobrancelhas juntas, olhar para o caderno, boca reta", "riso contido: olhos fechados em arco, mão perto da boca"),
             "retorno: mesma jaqueta, cachecol fino violeta e o zine com clipe grande",
             "Âncora aprovada."),
    "sergio": ("Sérgio", ["catalogo"], "dono da loja de presentes e reparos, homem branco de meia-idade, ruivo com entradas, barba curta, camisa vermelha, avental verde-escuro com bolsos, calça cáqui",
               ("entretido: sobrancelhas levantadas, sorriso de canto, olhar para o objeto", "preocupado: sobrancelhas em telhado, olhar para o telefone, boca torcida", "satisfeito: sorriso largo, olhos semicerrados, mãos no avental"),
               "bancada de reparos: mesmo avental, mangas dobradas, óculos de proteção na testa",
               "Âncora aprovada; manter corpo, barba e idade como na neutral."),
    "malu": ("Antônio", ["academia"], "instrutor da Passo Livre, homem branco (ele/dele), cabelo castanho curto, colete verde sobre camiseta creme, bermuda cinza, tênis verde-petróleo",
             ("atento: sobrancelhas retas, olhar direto, cabeça levemente inclinada", "pensativo: mão no rosto soltando o ar, sobrancelhas franzidas, olhar para o mural", "rindo: boca aberta, olhos fechados em arco"),
             "retorno sentado no banco de apoio com um pote de comida e uma colher pequena (pose sentada, mesma roupa)",
             "Âncora aprovada; não alterar corpo nem cabeça."),
    "aline": ("Aline", ["voluntariado"], "coordenadora do Janela Aberta, mulher negra de cabelo cacheado castanho na altura do ombro, presilha amarela, blusa azul-cobalto, saia amarela rodada, sapatilhas, ecobag",
              ("atarefada: sobrancelhas levantadas, olhar para a faixa, boca entreaberta", "pensativa: sobrancelhas juntas, dedo no cartão, olhar para baixo", "relaxada: sentada ou de pé com ombros soltos, sorriso tranquilo"),
              "retorno: mesma blusa com avental de oficina sujo de papel e o caderno de capa amarela",
              "Âncora aprovada."),
    "bento": ("Bento", ["animais"], "voluntário do Pátio Animal, homem de pele morena, cabeça raspada, óculos redondos, camisa salmão aberta sobre camiseta ameixa, bermuda oliva, bolsa transversal, folheto",
              ("atento: olhar para baixo à direita (onde Pingo deita), sobrancelhas suaves", "concentrado: sobrancelhas juntas, olhar no folheto", "relaxado: sorriso leve, ombros soltos"),
              "passeio com Pingo: boné, guia de couro na mão, mesma camisa",
              "Âncora aprovada."),
}
for nid, (nome, rots, desc, (e1, e2, e3), alt, harm) in NPCS.items():
    conc = SQ + "npcs/" + nid + ".png"
    dest = C + nid + "/"
    add(f"npc_{nid}_neutral", "sprite_npc", f"{nome} · neutral (âncora aprovada)", rots, "conceito (aprovado como âncora, não integrado)", "P1", "reutilizar byte a byte",
        destino=dest + "neutral.png", existente=conc,
        obs="Aprovado pelo coordenador em 11/11: copiar sem regenerar nem retocar; idade, corpo e rosto ficam como estão.")
    add(f"npc_{nid}_expressoes", "sprite_npc", f"{nome} · thinking e positive", rots, "faltante", "P1", "gerar só expressões a partir da âncora",
        destino=[dest + "thinking.png", dest + "positive.png"], estilo="sprite",
        prompt=(f"Mesma pessoa da primeira imagem ({nome}: {desc}), mesma roupa, corpo, idade e enquadramento; não redesenhar. "
                f"Mude só a expressão (sobrancelhas, olhos, boca) e, no máximo, a posição de um braço. "
                f"thinking = {e2}; positive = {e3}. Referência de expressão neutral: {e1}. Um arquivo por chamada."),
        refs=npc_refs(conc), obs="Expressões tiradas da seção de arte do roteiro. " + harm)
    add(f"npc_{nid}_portrait", "retrato", f"{nome} · retrato do celular", rots, "faltante", "P2", "recortar da âncora",
        destino=dest + "portrait.png", obs="520x430 recortado da neutral, como o elenco (só se virar contato do celular).")
    add(f"npc_{nid}_retorno", "sprite_npc", f"{nome} · roupa alternativa mínima", rots, "faltante", "P2", "gerar a partir da âncora",
        destino=[dest + "retorno_neutral.png", dest + "retorno_thinking.png", dest + "retorno_positive.png"], estilo="sprite",
        prompt=f"Mesma pessoa da primeira imagem ({nome}), mesmo rosto, corpo e idade, nova roupa para o retorno: {alt}. Mesmas 3 expressões da âncora (neutral, thinking, positive).",
        refs=[conc, REF_EMILY, REF_ROSTOS], obs="Convenção retorno_* já usada por Rayane, Ítalo, Joana e pelos NPCs da Saúde. Gerar só se a cena de retorno for encenada com sprite.")

# ---------------- Animais ----------------
add("pingo_deitado", "sprite_animal", "Pingo deitado fora da passagem", ["animais"], "faltante", "P1", "gerar",
    destino="game/images/favores/animais/pingo_deitado.png", estilo="objeto",
    prompt="Pingo, o vira-lata caramelo de Bento (primeira imagem: identidade aprovada, coleira verde-petróleo), deitado de lado no chão, cabeça apoiada nas patas, uma orelha erguida. Mesmo traço da referência.",
    refs=[SQ + "animais/pingo.png", REF_EMILY], obs="Os roteiros 14.1–14.5 pedem Pingo deitado; o conceito atual é sentado. Escala no jogo ~1/3 da altura de um adulto.")
add("pingo_sentado", "sprite_animal", "Pingo sentado", ["animais"], "conceito", "P2", "reutilizar com ajuste de tela",
    existente=SQ + "animais/pingo.png", destino="game/images/favores/animais/pingo_sentado.png",
    obs="Canvas 1146x1373 fora do padrão; ajustar para tela transparente própria sem escalar o traço.")
add("pingo_guia", "sprite_animal", "Pingo caminhando com guia", ["animais"], "faltante", "P2", "gerar",
    destino="game/images/favores/animais/pingo_guia.png", estilo="objeto",
    prompt="Pingo (primeira imagem) caminhando devagar de perfil, guia de couro presa à coleira saindo do quadro para cima (Bento segura fora da imagem).",
    refs=[SQ + "animais/pingo.png"], obs="Só para o passeio acompanhado (recompensa 14).")
add("gato_deitado", "sprite_animal", "Gato preto deitado à sombra do vaso", ["foto_joice"], "faltante", "P2", "gerar",
    destino="game/images/favores/animais/gato_deitado.png", estilo="objeto",
    prompt="O gato preto do jardim de Joice (primeira imagem, olhos âmbar), deitado enrolado, uma orelha virada para o lado. Sem coleira.",
    refs=[SQ + "animais/gato-preto.png"], obs="Conceito atual é sentado e ocupa a tela inteira (1520 px); no jogo o gato deve ter ~1/5 da altura de um adulto.")
add("gato_sentado", "sprite_animal", "Gato preto sentado", ["foto_joice"], "conceito", "P3", "reutilizar com escala", existente=SQ + "animais/gato-preto.png")

# ---------------- Joice e elenco existente ----------------
add("joice_figurinos", "sprite_existente", "Joice · campus, casa, passeio, chuva, celebração (18 arquivos)",
    ["concurso_joice", "foto_joice", "campus_avesso", "prova", "mostra", "feira", "jantar", "varal_chuva"], "existente", "P1", "reutilizar",
    existente=[C + "joice/" + f for f in ("campus_neutral.png", "casa_neutral.png", "passeio_neutral.png", "chuva_neutral.png", "celebracao_neutral.png")],
    obs="Orla (09) usa passeio; café com chuva (09) usa chuva; mercado (03) usa campus ou passeio. Nenhuma roupa nova é obrigatória.")
add("joice_praia", "sprite_conceito", "Joice · praia (conceito)", ["foto_joice"], "conceito (1 pose)", "P3", "adotar só com aprovação + 2 expressões",
    existente=SQ + "joice/praia.png", destino=[C + "joice/praia_neutral.png", C + "joice/praia_thinking.png", C + "joice/praia_positive.png"],
    estilo="sprite", prompt="Mesma Joice da primeira imagem, mesma roupa de praia; gerar thinking e positive com a âncora atual de Joice como referência de rosto.",
    refs=[SQ + "joice/praia.png", C + "joice/passeio_thinking.png", C + "joice/passeio_positive.png"])
add("joice_casual_preto", "sprite_conceito", "Joice · casual preto e chiclete (conceito)", ["mostra", "cineclube"], "conceito", "P3", "não usar sem decisão do usuário",
    existente=[SQ + "joice/casual-preto.png", SQ + "joice/casual-preto-chiclete.png"])
add("companheiros_rota", "sprite_existente", "César, Bia e Kauã acompanhando (sprites atuais)", ["mostra", "prova", "cineclube"], "existente", "P1", "reutilizar",
    existente=[ELENCO["César"], ELENCO["Bia"], ELENCO["Kauã"]])
add("colega_republica", "sprite_existente", "Colega de República", ["jantar"], "existente", "P1", "reutilizar",
    existente=["game/images/characters/amigo/base.png", "game/images/evolucao/figurinos/npc_roommate_retorno.png"])
add("so_fala", "sem_sprite", "Nina, Dona Nair, Lia, Guto, Mari, Seu Ademar, Rita, Dora, Iara, Rosa, colega da optativa, visitantes",
    ["concurso_joice", "feira", "jantar", "cineclube", "varal_chuva", "voluntariado", "prova", "mostra"], "sem arte", "P3", "manter só por fala",
    obs="Decisão de Astra/coordenador. Se algum ganhar sprite, usar o estilo 'sprite' com uma pose neutral; Nair e Lia são candidatos com mais falas. Celina saiu desta lista em 12/11: seis gestos e retrato entregues conforme celina-transito-entrega.md, integração/QA final pendentes; ver seção atual do catálogo.")

# ---------------- Mapa ----------------
LUGARES = [
    ("biblioteca", "Biblioteca das Palmeiras", (2190, 405), 260, "P3", "edifício baixo com colunata branca e escadaria larga, já pintado na base; desenhar exatamente sobre essa volumetria, com rampa lateral e palmeiras"),
    ("mercado", "Mercado das Oficinas", (1055, 1195), 200, "P1", "mercado coberto pequeno de estrutura metálica verde e telhas, portão de enrolar aberto, bancas com toldos listrados sob a cobertura"),
    ("cineclube", "Cineclube do Centro", (950, 660), 210, "P1", "cinema de rua dos anos 1950, marquise curva sem letras, porta de vidro, duas árvores na calçada"),
    ("galeria", "Galeria Estação", (1125, 760), 220, "P1", "passagem coberta de dois andares do início do século XX, arco de entrada com grade verde e claraboia de vidro"),
    ("academia", "Academia Passo Livre", (700, 1000), 200, "P1", "térreo de prédio residencial de quatro andares com toldo verde-folha e porta de vidro no nível da calçada"),
    ("pontes", "Centro Comunitário Pontes", (350, 570), 200, "P1", "casa de esquina de dois andares na curva da rua que sobe o morro, reboco verde-água desbotado, telhado cerâmico, rampa curta com corrimão ao lado de três degraus, mural coberto por beiral, varal numa casa vizinha"),
]
for lid, nome, (x, y), larg, pri, desc in LUGARES:
    add(f"lugar_{lid}", "lugar_mapa", f"{nome} · sprite do mapa", [], "faltante", pri, "gerar",
        destino=f"game/images/mapa/lugares/{lid}.png", estilo="lugar_mapa", lugar=lid,
        prompt=f"Lugar: {nome}. {desc}. Âncora na base: ({x}, {y}); largura final {larg} px.",
        refs=[MAPA, REF_ESCRITORIO], obs=f"Anexar também o recorte de 500x350 da base centrado em ({x}, {y}). Detalhes de entorno em docs/design/regioes-favores.md.")
add("icones_mapa", "icone", "Ícones de atividade do balão", [], "existente", "P1", "reutilizar",
    existente=["game/images/mapa/icones/conversando.png", "game/images/mapa/icones/estudando.png", "game/images/mapa/icones/observando.png"],
    obs="Nenhum ícone novo é necessário; símbolos dos 14 favores já existem em game/gui/favores/*.svg.")
add("simbolos_favores", "icone", "14 símbolos do registro de favores", [], "existente", "P1", "reutilizar",
    existente=["game/gui/favores/" + s + ".svg" for s in ("mostra", "prova", "concurso_joice", "feira", "jantar", "cineclube", "varal_chuva", "campus_avesso", "foto_joice", "portfolio", "catalogo", "academia", "voluntariado", "animais")])

# ---------------- Fundos ----------------
def bg(id, nome, rots, lugar, pri, acao, prompt, refs, existente=None, obs=None, destino=None):
    add(id, "fundo", nome, rots, "conceito" if existente and "sidequests" in str(existente) else ("existente" if existente else "faltante"), pri, acao,
        destino=destino or f"game/images/favores/bg/{id[3:]}.png", existente=existente, estilo="fundo" if prompt else None,
        prompt=prompt, refs=refs, obs=obs, lugar=lugar)

G = SQ + "cenarios/galeria.png"; A = SQ + "cenarios/academia.png"; P = SQ + "cenarios/centro-comunitario.png"
bg("bg_galeria_corredor_tarde", "Galeria · corredor", ["portfolio", "catalogo"], "galeria", "P1", "refazer em estilo C mantendo o layout",
   "Interior de passagem coberta do início do século XX no Centro, tarde: claraboia de ferro verde, piso de ladrilho hidráulico, saída para a rua ao fundo. À esquerda, chão livre onde fica o expositor de Nara (não desenhar o expositor); ventilador de pé encostado na parede esquerda; banco de madeira e mural VAZIO ao fundo; à direita, a vitrine da loja de Sérgio vista de lado, sem o balcão em primeiro plano.",
   [G, REF_ESCRITORIO, BG_CAMPUS], existente=G, obs="Remover do fundo o expositor de gravuras e o cartaz do mural (viram objetos).")
bg("bg_galeria_balcao_tarde", "Galeria · balcão da loja de Sérgio", ["catalogo"], "galeria", "P1", "gerar",
   "Interior pequeno de loja de presentes e reparos dentro da galeria, tarde: balcão de madeira em primeiro plano com o tampo VAZIO, telefone fixo bege no canto do balcão, prateleira de estoque ao fundo com caixas e objetos usados sem etiquetas legíveis, porta para a bancada de reparos à direita entreaberta.",
   [G, REF_ESCRITORIO, BG_CAMPUS])
bg("bg_galeria_bancada", "Galeria · bancada de pequenos reparos", ["catalogo"], "galeria", "P2", "gerar",
   "Bancada de reparos atrás da loja: painel de ferramentas manuais, morsa pequena, luminária articulada, caixa de parafusos, tampo de madeira gasto com espaço livre no centro.",
   [G, REF_ESCRITORIO], obs="Só abre com reserva e Sérgio presente.")
bg("bg_academia_recepcao_tarde", "Academia · recepção (tarde)", ["academia"], "academia", "P1", "refazer em estilo C mantendo o layout",
   "Recepção de academia de bairro em Laranjeiras, tarde: balcão à esquerda, bebedouro à direita, vão duplo largo e sem degrau ao centro levando ao estúdio, mural de cortiça VAZIO na parede esquerda, gancho de mochilas vazio, espaço livre perto do balcão para o banco de apoio (não desenhar o banco). Manter a vista de janela do conceito (cidade e morros), que é compatível com o mapa: de (700,1000) os morros do bondinho ficam a sudeste.",
   [A, REF_ESCRITORIO, BG_CAMPUS], existente=A)
bg("bg_academia_recepcao_manha", "Academia · recepção (manhã)", ["academia"], "academia", "P2", "variante de luz", "Mesma recepção da primeira imagem, luz fria de manhã.", [A])
bg("bg_academia_estudio", "Academia · estúdio do grupo", ["academia"], "academia", "P2", "gerar",
   "Estúdio de atividade em grupo, piso de madeira nivelado, colchonetes empilhados, barra de apoio na parede, banco baixo, janelas largas; sem aparelhos de musculação.",
   [A, REF_ESCRITORIO])
bg("bg_pontes_exterior", "Pontes · exterior e entrada", ["voluntariado", "animais"], "pontes", "P1", "gerar",
   "Rua residencial que sobe o morro numa cidade inspirada no Rio, tarde: casa de esquina de dois andares em reboco verde-água desbotado com frisos brancos e telhado cerâmico, portão aberto, rampa curta com corrimão ao lado de três degraus, mural de avisos VAZIO sob um beiral. Vizinhança viva: sobrados coloridos, roupa no varal de uma casa, ipê rosa, fios de poste, uma pessoa pequena de costas subindo a ladeira com sacola. Sem pichação, sem lixo, sem animais soltos, sem área industrial.",
   [REF_ESCRITORIO, BG_CASA_JOICE, MAPA], obs="Substitui o estudo do Caju. Conferir com o recorte (350,570) do mapa.")
bg("bg_pontes_sala_manha", "Pontes · sala comunitária (manhã, Janela Aberta)", ["voluntariado"], "pontes", "P1", "editar o conceito (manter layout e acabamento)",
   "Sala comunitária com paredes verde-água, forro de madeira, mesa grande comprida com cadeiras desencontradas, prateleiras de caixas de materiais, mural de cortiça VAZIO à esquerda. Janela lateral mostrando o começo da ladeira e roupa no varal de uma casa vizinha. Porta larga sem degrau para a entrada e outra para a sala de fazer. NÃO desenhar pátio com tigelas, cobertores ou pata pintada. Manhã.",
   [P, REF_ESCRITORIO, BG_CAMPUS], existente=P, obs="Edição pedida pelo texto dos roteiros, não pelo bairro: 13.1 pede janela com ladeira e varal; 14 diz que a sala não é abrigo com animais expostos (o pátio com várias tigelas e a pata pintada sugerem isso). Preservar o resto do conceito.")
bg("bg_pontes_sala_tarde", "Pontes · sala comunitária (tarde, plantão)", ["animais"], "pontes", "P1", "variante de luz", "Mesma sala da primeira imagem, luz quente de tarde.", ["docs/arte/sidequests/cenarios/centro-comunitario.png"],
   obs="Gerar a partir do bg_pontes_sala_manha aprovado (depends).")
bg("bg_pontes_sala_fazer", "Pontes · sala de fazer", ["voluntariado"], "pontes", "P2", "gerar",
   "Sala de trabalho compartilhada: bancada de papel, guilhotina manual pequena, prateleira de caixas de materiais, varal de secagem com carimbos, cadeiras altas.",
   [P, REF_ESCRITORIO], obs="Abre só com a chave retirada e Aline presente.")
bg("bg_cine_foyer_tarde", "Cineclube · foyer", ["cineclube"], "cineclube", "P1", "gerar",
   "Foyer de cinema de rua dos anos 1950, tarde: paredes vinho escuro, piso de granilite, bilheteria fechada, porta dupla para a sala, parede com moldura de cartaz VAZIA, espaço livre para um banco de madeira à direita.",
   [REF_ESCRITORIO, BG_AUDITORIO])
bg("bg_cine_sala_acesa", "Cineclube · sala (tela acesa)", ["cineclube"], "cineclube", "P1", "gerar",
   "Sala de projeção pequena com ~40 poltronas, vista de trás e de lado, figurantes de costas, tela grande clara e VAZIA (o quadro do filme entra por cima).",
   [REF_ESCRITORIO, BG_AUDITORIO])
bg("bg_cine_sala_escura", "Cineclube · sala (tela escura)", ["cineclube"], "cineclube", "P1", "variante", "Mesma sala da primeira imagem com a tela escura e luzes de corredor acesas.", [BG_AUDITORIO],
   obs="Depends de bg_cine_sala_acesa.")
bg("bg_cine_cabine", "Cineclube · cabine", ["cineclube"], "cineclube", "P3", "gerar",
   "Cabine de projeção e edição: projetor, mesa de edição com monitor sem conteúdo legível, latas de filme, janela pequena para a sala.", [REF_ESCRITORIO])
bg("bg_mercado_atelie_tarde", "Mercado · banca / ateliê compartilhado", ["concurso_joice"], "mercado", "P1", "gerar",
   "Ateliê compartilhado dentro de um mercado coberto de estrutura metálica verde, tarde: mesa de corte, máquina de costura coberta com pano, araras com retalhos, cadeira simples livre no centro (a peça de Joice entra como objeto), espelho de corpo inteiro.",
   [REF_ESCRITORIO, BG_CASA_JOICE, "game/images/evolucao/joice/amostras_tecido.png"])
bg("bg_mercado_salao", "Mercado · salão da mostra", ["concurso_joice"], "mercado", "P1", "gerar",
   "Mesmo mercado coberto montado para uma mostra: praticável baixo, painéis de exposição vazios, três cadeiras de júri vazias de lado, área da mostra aberta com mesas, figurantes pequenos de costas.",
   [REF_ESCRITORIO, BG_AUDITORIO])
bg("bg_biblioteca_mesa", "Biblioteca · mesa coletiva", ["prova", "campus_avesso"], "biblioteca", "P3", "só se a integração pedir",
   "Biblioteca universitária modernista: mesa coletiva longa, estantes, mural de avisos vazio, janelas altas.", [REF_ESCRITORIO, BG_CAMPUS],
   obs="Roteiros 02 e 08 usam a sala de estudo existente.")
bg("bg_campus_sala", "Sala de estudo do campus", ["mostra", "prova", "concurso_joice", "campus_avesso"], "predio_projeto", "P1", "reutilizar", None, None,
   existente=[BG_CAMPUS, "game/images/evolucao/campus/campus_noite_mesa.png"], destino=None, obs="O quadro branco do fundo recebe 'COM CONSULTA' pela interface.")
bg("bg_praca_tarde", "Praça das Palmeiras · tarde", ["campus_avesso"], "praca_campus", "P1", "gerar",
   "Praça do campus universitário com palmeiras imperiais em fileira, banco de madeira, bebedouro, corredor coberto ao fundo ligando prédios baixos, gramado, tarde.",
   [REF_ESCRITORIO, BG_CAMPUS, "game/images/bg/fachada_instituto_tarde.png"], obs="Hoje o POI usa a fachada do Instituto (com ambulância).")
bg("bg_praca_manha", "Praça das Palmeiras · manhã", ["campus_avesso"], "praca_campus", "P2", "variante de luz", "Mesma praça da primeira imagem, manhã; uma folha caída sobre o banco.", [BG_CAMPUS],
   obs="Segundo passeio de 08: luz do horário agendado.")
bg("bg_praca_feira", "Praça das Palmeiras · feira de trocas", ["feira"], "praca_campus", "P1", "variante",
   "Mesma praça com mesas temporárias de feira de trocas e uma faixa sem texto entre duas palmeiras; a mesa de Dona Nair em primeiro plano à direita com pano liso e tampo VAZIO (os seis objetos entram por cima). Tarde.",
   [BG_CAMPUS], obs="Depends de bg_praca_tarde.")
bg("bg_republica_cozinha_tarde", "República · cozinha coletiva", ["jantar"], "republica", "P1", "gerar coerente com a cozinha existente",
   "Cozinha coletiva da mesma casa da primeira imagem (mesmos armários azul-acinzentados, mesma geladeira e fogão), vista mais aberta, fim de tarde: mesa encostada na parede com a extensão RECOLHIDA, prateleira aberta compartilhada vazia, passagem marcada até a pia. Panela, tábua, tigela e bilhete NÃO são desenhados.",
   [BG_COZINHA, REF_ESCRITORIO])
bg("bg_republica_cozinha_noite", "República · cozinha (noite, existente)", ["jantar"], "republica", "P1", "reutilizar", None, None, existente=BG_COZINHA, destino=None)
bg("bg_republica_porta", "República · porta", ["jantar"], "republica", "P2", "gerar",
   "Porta de madeira da República das Amendoeiras vista do hall interno, corredor estreito, mesa de entrada, fim de tarde.", [BG_COZINHA, "game/images/mapa/lugares/republica.png"])
bg("bg_aterro_abrigo", "Parque do Aterro · abrigo depois da chuva", ["varal_chuva"], "aterro", "P1", "gerar",
   "Abrigo aberto de concreto no Parque do Aterro logo depois de uma chuva forte: goteiras na borda, poças só fora da cobertura, dois painéis baixos de exposição presos e uma linha de varal livre entre eles, passagem central larga sem nada. Céu clareando, gramado molhado, palmeiras.",
   [REF_ESCRITORIO, "game/images/mapa/lugares/aterro.png", "game/images/bg/transito_tarde.png"], obs="Hoje o POI usa transito_tarde.")
bg("bg_orla_tarde", "Orla de Botafogo · tarde", ["foto_joice"], "orla", "P1", "gerar",
   "Calçadão da orla de Botafogo com piso de pedras portuguesas em ondas, banco de madeira, mureta baixa diante do mar e de um morro, vitrine de loja à direita refletindo a luz. Tarde.",
   [REF_ESCRITORIO, "game/images/mapa/lugares/orla.png", "game/images/bg/transito_tarde.png"])
bg("bg_orla_manha", "Orla de Botafogo · manhã", ["foto_joice"], "orla", "P2", "variante de luz", "Mesma orla da primeira imagem, manhã.", ["game/images/bg/transito_tarde.png"])
bg("bg_cafe_esquina", "Café da esquina (existente)", ["foto_joice"], "cafe_esquina", "P1", "reutilizar", None, None, existente="game/images/bg/empresa_cafe_tarde.png", destino=None,
   obs="Alternativa de chuva: camada de chuva na janela (P3).")
bg("bg_casa_joice", "Casa de Joice (existente)", ["concurso_joice", "foto_joice"], "casa_joice", "P1", "reutilizar", None, None,
   existente=["game/images/evolucao/joice/casa_dia.png", BG_CASA_JOICE, "game/images/evolucao/joice/casa_noite.png", "game/images/evolucao/joice/casa_chuva.png"], destino=None)
bg("bg_jardim_joice", "Jardim do prédio de Joice", ["foto_joice"], "casa_joice", "P2", "gerar",
   "Área de convivência no térreo de um prédio residencial baixo: banco à sombra, vaso grande de cerâmica com planta, canteiros, muro baixo, ponto de água no canto sem tigela. Tarde.",
   [BG_CASA_JOICE, "game/images/mapa/lugares/casa_joice.png", REF_ESCRITORIO])
bg("bg_aceleradora", "Aceleradora · auditório (existente)", ["mostra"], "aceleradora", "P1", "reutilizar", None, None, existente=BG_AUDITORIO, destino=None)
bg("bg_quarto", "Quarto (existente)", ["*"], "republica", "P1", "reutilizar", None, None,
   existente=[BG_QUARTO, "game/images/evolucao/quarto/quarto_noite_base.png"], destino=None, obs="Recebe os presentes como objetos na mesa e na parede.")

# ---------------- Objetos e artefatos ----------------
def ob(id, nome, rots, pri, prompt, lugar=None, tipo="objeto", obs=None, refs=None, existente=None, acao="gerar", arquivos=None):
    pasta = f"game/images/favores/{'objetos' if tipo == 'objeto' else 'artefatos'}/"
    add(id, tipo, nome, rots, "existente" if existente else "faltante", pri, acao,
        destino=None if existente else ([pasta + a for a in arquivos] if arquivos else pasta + f"{id}.png"),
        existente=existente, estilo=None if existente else tipo, prompt=None if existente else prompt,
        refs=None if existente else (refs or OBJ_REF), obs=obs, lugar=lugar)

# 01 mostra
ob("cartoes_mostra", "Três cartões da mostra (petróleo, amarelo, branco; cantos recortados diferentes)", ["mostra"], "P1",
   "Três cartões retangulares de papel grosso: azul-petróleo, amarelo e branco, cada um com um canto recortado diferente; linhas desenhadas no lugar de texto. Gerar os três lado a lado separados.", "predio_projeto",
   arquivos=["cartoes_mostra_petroleo.png", "cartoes_mostra_amarelo.png", "cartoes_mostra_branco.png"],
   obs="Um arquivo por cartão (decisão da produção em 11/11). Usar o símbolo game/gui/favores/mostra.svg como referência de cor e forma.")
ob("caixa_cartoes", "Caixa da Helena que não cabe sob a mesa", ["mostra"], "P2", "Caixa de papelão média com alças recortadas, cheia de cartões e rolos de papel.", "predio_projeto")
ob("passe_colaborador", "Passe de colaborador da mostra", ["mostra"], "P1", "Crachá de papel cartão com cordão, faixas petróleo e amarelo, campos em branco.")
ob("mural_mare", "Mural da Maré com foto da composição (3 versões)", ["mostra"], "P2",
   "Painel de cortiça com uma fotografia da montagem; gerar três fotos: cartões em semicírculo; um desenho grande; dois lugares de fala.", "aceleradora", tipo="artefato")
# 02 prova
ob("aviso_prova", "Aviso da prova", ["prova"], "P2", "Folha A4 de aviso com cabeçalho e três blocos de texto ilegível.", "predio_projeto", tipo="artefato")
ob("folha_prova", "Folha da prova: original, corrigida e revisada", ["prova"], "P1",
   "Folha de prova creme com dobra azul no canto e duas marcas a lápis grafite (um círculo aberto e um sublinhado); versões: em branco, com respostas, com correção a lápis e com revisão ao lado.", tipo="artefato",
   obs="Símbolo game/gui/favores/prova.svg. Nota da optativa é texto da interface; nada de verde/vermelho como nota.")
ob("marca_reserva_porta", "Marca de reserva na porta da sala de estudo", ["prova"], "P2", "Plaquinha de papel pendurada num barbante, sem texto legível.", "predio_projeto")
ob("caderno_molde_manga", "Caderno de Joice com molde de manga", ["prova"], "P2", "Caderno aberto com desenho de molde de manga a lápis.", refs=["game/images/evolucao/joice/caderno_colecao.png"])
# 03 concurso
ob("carretel_coral", "Carretel com linha coral e ponta solta", ["concurso_joice"], "P1", "Carretel de madeira mel com linha coral e uma ponta solta em curva.", "mercado",
   obs="Símbolo concurso_joice.svg.")
ob("peca_cadeira", "Peça de Joice sobre a cadeira (antes / simplificada)", ["concurso_joice"], "P1",
   "A peça autoral de Joice dobrada sobre o encosto de uma cadeira simples; duas versões: com recortes e acessórios / simplificada com menos recortes.", "mercado",
   refs=["game/images/evolucao/joice/caderno_colecao.png", "game/images/evolucao/joice/amostras_tecido.png"],
   obs="Tem de ser a mesma peça do caderno de coleção já integrado; não inventar outra.")
ob("manequim_peca", "Manequim com a peça simplificada", ["concurso_joice"], "P1", "Manequim de costura vestindo a peça simplificada da referência.", "mercado",
   refs=["game/images/evolucao/joice/caderno_colecao.png"])
ob("ficha_regulamento", "Regulamento, ficha do concurso e convite da mostra", ["concurso_joice"], "P2", "Três papéis: regulamento dobrado, ficha preenchida, convite pequeno; sem texto legível.", tipo="artefato")
ob("etiqueta_estudo", "Etiqueta discreta e placa sem classificação", ["concurso_joice"], "P2", "Etiqueta pequena de papel com barbante e uma placa de mesa em branco.", "mercado")
ob("amostra_tecido", "Amostra do tecido final presa ao recorte simplificado", ["concurso_joice"], "P1",
   "Pedaço de tecido preso por alfinete a uma cópia em papel do recorte simplificado.", refs=["game/images/evolucao/joice/amostras_tecido.png"],
   obs="Vem da versão final; não reutilizar o tecido rejeitado da semana 5.")
# 04 feira
for oid, nome, desc in [
    ("feira_caixa_costura", "Caixa de costura de Nair", "caixa de costura de madeira com tampa riscada e divisória solta"),
    ("feira_radio", "Rádio com botão remendado", "rádio portátil antigo com um botão remendado com fita"),
    ("feira_luminaria", "Luminária de haste curta (empréstimo)", "luminária de mesa de haste curta com etiqueta de papel pendurada"),
    ("feira_caderno_receitas", "Caderno de receitas com mancha", "caderno de receitas aberto com uma mancha numa página"),
    ("feira_bolsa", "Bolsa de alça reforçada", "bolsa de lona com alça reforçada por costura aparente"),
    ("feira_camera", "Câmera só de exposição", "câmera analógica antiga com etiqueta pendurada"),
    ("feira_porta_retrato", "Porta-retrato restaurado", "porta-retrato de madeira com apoio traseiro novo, vazio"),
]:
    ob(oid, nome, ["feira"], "P1", desc.capitalize() + ".", "praca_campus",
       obs="Seis objetos inspecionáveis da cena 4.2 + a moldura do adendo. Caixa, moldura e luminária também aparecem no quarto conforme a escolha.")
# 05 jantar
ob("jantar_bilhete_tigela", "Bilhete 'Salada — Mari' sobre tigela coberta", ["jantar"], "P1", "Tigela coberta com pano e um bilhete de papel dobrado em cima, sem texto legível.", "republica")
ob("jantar_mesa_extensivel", "Mesa extensível (recolhida / aberta)", ["jantar"], "P1", "Mesa de cozinha de madeira com extensão aberta, vista no ângulo da cozinha; versão recolhida.", "republica",
   refs=[BG_COZINHA], obs="Aberta ocupa a passagem: a composição bloqueada precisa ser legível.")
ob("jantar_panela_funda", "Panela funda do Colega (empréstimo)", ["jantar"], "P1", "Panela funda de alumínio com duas alças e tampa.", "republica",
   obs="Item de mochila durante a responsabilidade; símbolo jantar.svg para cor.")
ob("jantar_panela_tabua", "Panela pequena e tábua", ["jantar"], "P2", "Panela pequena com molho e tábua de corte com legumes.", "republica")
ob("jantar_geladeira_prateleira", "Prateleira compartilhada da geladeira", ["jantar"], "P2", "Prateleira de geladeira aberta: arroz em pote identificado, legumes e um pote com fita 'não mexer' (sem texto legível).", "republica")
ob("jantar_receita", "Receita de Lia", ["jantar"], "P1", "Folha de caderno com receita manuscrita ilegível e um desenho de panela.", tipo="artefato")
ob("jantar_prateleira_comunitaria", "Prateleira comunitária (sem / com acordo)", ["jantar"], "P2", "Prateleira de madeira com potes etiquetados por fita e um espaço vazio marcado.", "republica")
# 06 cineclube
ob("cine_cartaz", "Cartaz 'Quando a rua acorda' (12 min / corrigido / roda)", ["cineclube"], "P1", "Cartaz de cinema ilustrado de rua acordando, títulos como blocos; três versões.", "cineclube", tipo="artefato")
ob("cine_foto_ademar", "Fotografia de Ademar com placa de rua", ["cineclube"], "P1", "Foto antiga de um senhor segurando uma placa de rua em branco durante uma obra.", "cineclube", tipo="artefato")
ob("cine_envelope", "Envelope de montagem de Rita", ["cineclube"], "P1", "Envelope pardo aberto com folhas de anotação ilegíveis.", "cineclube")
ob("cine_banco", "Banco de madeira com fita na quina", ["cineclube"], "P2", "Banco de madeira de foyer com fita adesiva numa quina solta.", "cineclube")
ob("cine_quadros_filme", "Quadros do filme (4 + 1 da versão longa)", ["cineclube"], "P1",
   "Cinco quadros de filme 16:9 no estilo C: portão de loja levantando; duas mãos estendendo uma toalha; banca de frutas; ônibus vazio virando a esquina; conversa na antiga parada (só versão longa).", tipo="artefato")
ob("cine_cartao_programa", "Cartão de participante e programa da sessão", ["cineclube"], "P1", "Cartão pequeno índigo e lilás e um programa dobrado; sem texto legível.", obs="Símbolo cineclube.svg.")
# 07 varal
ob("varal_impressoes", "Três impressões da janela (manhã, tarde, noite)", ["varal_chuva"], "P1", "Três fotografias impressas da mesma janela em luz de manhã, tarde e noite.", "aterro", tipo="artefato")
ob("varal_linha", "Linha de varal com prendedores", ["varal_chuva"], "P1", "Linha de varal com prendedores de madeira âmbar de mola aparente.", "aterro", obs="Símbolo varal_chuva.svg.")
ob("varal_envelope", "Envelope de Iara", ["varal_chuva"], "P2", "Envelope de papel kraft protegido por plástico.", "aterro")
ob("varal_etiquetas_aquarelas", "Etiquetas borradas e duas aquarelas úmidas", ["varal_chuva"], "P2", "Etiquetas de papel com tinta escorrida e duas aquarelas onduladas pela água.", "aterro")
ob("varal_cartaz", "Cartaz atualizado do abrigo", ["varal_chuva"], "P2", "Cartaz de exposição preso a um painel, sem texto legível.", "aterro", tipo="artefato")
# 08 campus avesso
ob("campus_fotos_serie", "Série de três fotos (banco, corredor, bebedouro)", ["campus_avesso"], "P1", "Três fotografias com margem branca: banco do campus, corredor coberto, bebedouro; sem pessoas identificáveis.", tipo="artefato",
   refs=[BG_CAMPUS])
ob("campus_suporte_fotos", "Suporte de papel para três fotos (vazio / com fotos)", ["campus_avesso"], "P1", "Suporte de papel dobrado em pé para três fotos com clipe cobre.", obs="Símbolo campus_avesso.svg.")
ob("campus_camera", "Câmera do campus (empréstimo na oficina)", ["campus_avesso"], "P2", "Câmera digital compacta com alça e etiqueta de patrimônio sem texto.")
# 09 foto joice
ob("foto_joice_versoes", "Duas versões da foto de Joice", ["foto_joice"], "P1",
   "Duas fotos de Joice na orla (banco e mureta), luz do horário do encontro; versão de chuva no café: cadeira e reflexo no vidro.", tipo="artefato",
   refs=[C + "joice/passeio_positive.png", C + "joice/passeio_neutral.png", REF_EMILY], obs="Identidade de Joice obrigatória (cabelo preto frio). Foto descartada nunca é exibida depois.")
ob("foto_joice_moldura", "Moldura pequena (vazia / com cópia autorizada)", ["foto_joice"], "P1", "Moldura azul suave com uma tira de fita mostarda no canto superior esquerdo.", obs="Símbolo foto_joice.svg.")
ob("foto_joice_bilhete", "Bilhete escrito por Joice", ["foto_joice"], "P1", "Bilhete de papel dobrado com letra manuscrita ilegível e um pequeno desenho.")
ob("jardim_tigela", "Tigela vazia do gato (no ponto de água)", ["foto_joice"], "P2", "Tigela baixa de cerâmica vazia.", "casa_joice")
# 10 portfolio
ob("nara_obras", "Três obras autorizadas de Nara", ["portfolio"], "P1",
   "Três ilustrações de Nara: ave enorme ocupando a página; janela desenhada com sombra de varal; casa acordando (terceira obra). Estilo de zine com tinta violeta.", "galeria", tipo="artefato")
ob("nara_caderno", "Caderno dobrado de Nara", ["portfolio"], "P2", "Caderno pequeno dobrado com páginas de tinta violeta.", "galeria")
ob("nara_placas", "Duas placas de abertura (tema / processo)", ["portfolio"], "P1", "Placa de exposição de parede em branco; duas variações de cor.", "galeria")
ob("nara_zine", "Zine 'As casas acordadas' com clipe grande", ["portfolio"], "P1", "Zine pequeno grampeado, capa violeta sobre creme, preso por um clipe grande demais.", obs="Símbolo portfolio.svg.")
ob("nara_expositor", "Expositor de obras do corredor", ["portfolio"], "P1", "Expositor de madeira inclinado com divisões para gravuras, vazio.", "galeria",
   refs=[G], obs="Retirado do fundo conceitual para receber as obras escolhidas.")
# 11 catalogo
ob("sergio_luminaria", "Luminária de haste flexível", ["catalogo"], "P1", "Luminária de mesa de haste flexível que cede para o lado.", "galeria")
ob("sergio_caixa", "Caixa de costura com risco na tampa", ["catalogo"], "P1", "Caixa de costura de madeira clara com um risco visível na tampa.", "galeria",
   obs="Objeto da loja de Sérgio; distinto da caixa de Nair na feira.")
ob("sergio_vaso", "Vaso reparado", ["catalogo"], "P1", "Vaso de cerâmica com reparo aparente em dourado.", "galeria")
ob("sergio_cartoes", "Três cartões do catálogo", ["catalogo"], "P2", "Três cartões de produto com foto pequena e linhas ilegíveis.", "galeria", tipo="artefato")
ob("sergio_expositor", "Expositor de consulta (catálogo / vitrine)", ["catalogo"], "P1", "Expositor de balcão com duas divisões; duas versões de arranjo.", "galeria")
ob("sergio_poeira", "Espiral de poeira no lugar da luminária", ["catalogo"], "P3", "Marca circular de poeira sobre tampo de madeira.", "galeria")
ob("sergio_folha_catalogo", "Folha dobrada do catálogo final com anotações", ["catalogo"], "P1", "Folha dobrada com anotações a lápis ilegíveis.", tipo="artefato")
ob("bloco_reforcado", "Bloco de notas com capa reforçada", ["catalogo"], "P2", "O mesmo bloco de notas da referência com a capa reforçada por fita de tecido.",
   refs=["game/images/evolucao/objetos/bloco_de_notas.png", "game/images/items/bloco_de_notas.png"], obs="Mantém a identidade do item existente.")
# 12 academia
ob("academia_folha_mural", "Folha do mural (turma aberta / mediante confirmação)", ["academia"], "P1", "Folha presa por tachinha, levemente torta; duas versões de diagramação.", "academia", tipo="artefato")
ob("academia_banco", "Banco de apoio", ["academia"], "P1", "Banco de apoio largo, assento largo, duas pernas e pequeno encosto, verde-folha e areia.", "academia", obs="Símbolo academia.svg.")
ob("academia_mochilas", "Mochilas no banco e gancho (com / sem)", ["academia"], "P2", "Duas mochilas apoiadas; gancho de parede com uma mochila.", "academia")
ob("academia_cartao", "Cartão de pedido e cartão do grupo (sem / com carimbos)", ["academia"], "P1", "Cartão de papel com espaço para carimbos; versões sem carimbo e com carimbos.")
ob("academia_pote", "Pote de comida com colher pequena", ["academia"], "P3", "Pote plástico de comida com colher pequena demais.", "academia")
# 13 voluntariado
ob("pontes_faixa", "Faixa da oficina (dobrada / presa baixa)", ["voluntariado"], "P1", "Faixa de tecido sem texto legível, dobrada e estendida.", "pontes")
ob("pontes_cartoes_disponibilidade", "Quatro cartões de disponibilidade", ["voluntariado"], "P1", "Quatro cartões, três com linhas ilegíveis e um em branco preso por fita.", "pontes", tipo="artefato")
ob("pontes_arranjos_mesa", "Dois arranjos de mesa (oficina menor / dois turnos)", ["voluntariado"], "P1", "Objetos sobre mesa comunitária: materiais de oficina organizados em um ou dois grupos.", "pontes")
ob("pontes_chave_gancho", "Chave com etiqueta e gancho (com / sem)", ["voluntariado"], "P1", "Chave com etiqueta de papel num gancho de parede; versão só gancho.", "pontes")
ob("pontes_caderno_amarelo", "Caderno de capa amarela de Aline", ["voluntariado"], "P2", "Caderno artesanal de capa amarela com marcas de dedo.", "pontes")
ob("pontes_aparas", "Caixa de aparas de papel", ["voluntariado"], "P3", "Caixa de papelão com aparas de papel colorido.", "pontes")
# 14 animais
ob("bento_folhetos", "Três folhetos e cartaz do Pátio Animal (2 versões)", ["animais"], "P1", "Três folhetos dobrados e um cartaz com foto e blocos de texto ilegível; duas diagramações.", "pontes", tipo="artefato")
ob("bento_tigela", "Tigela de água de Pingo", ["animais"], "P1", "Tigela baixa de água com borda elíptica.", "pontes", obs="Símbolo animais.svg. Uma só tigela; nada de fileira de tigelas de abrigo.")
ob("jujuba_fotos", "Fotos de Jujuba (antes: focinho colado; duas autorizadas)", ["animais"], "P1",
   "Cadela de pelo claro: foto com focinho perto demais da câmera; duas fotos autorizadas de corpo inteiro em ambiente calmo.", tipo="artefato",
   refs=[SQ + "animais/pingo.png"], obs="Jujuba aparece só em fotos.")
ob("bento_cartao_contato", "Cartão de contato da equipe", ["animais"], "P2", "Cartão pequeno sem dados legíveis.", tipo="artefato")
ob("bento_caderno_campo", "Caderno de campo do Pátio Animal", ["animais"], "P1", "Caderno de bolso de capa ameixa com elástico e folhas em branco.")
# reutilizados
for oid, nome, cam, rots in [
    ("caneta", "Caneta (empréstimo)", ["game/images/evolucao/objetos/caneta.png", "game/images/items/caneta.png"], ["portfolio", "mostra"]),
    ("bloco", "Bloco de notas", ["game/images/evolucao/objetos/bloco_de_notas.png", "game/images/items/bloco_de_notas.png"], ["*"]),
    ("garrafa", "Garrafa", ["game/images/evolucao/objetos/garrafinha.png", "game/images/items/garrafinha.png"], ["*"]),
    ("celular", "Celular (mensagens)", ["game/images/evolucao/objetos/celular.png"], ["*"]),
    ("caderno_joice", "Caderno de coleção de Joice", ["game/images/evolucao/joice/caderno_colecao.png"], ["concurso_joice", "foto_joice"]),
]:
    ob("reuso_" + oid, nome, rots, "P1", None, existente=cam, acao="reutilizar")
add("prancha_objetos", "objeto_conceito", "Prancha conceitual de objetos", ["portfolio", "catalogo", "academia", "voluntariado", "animais", "foto_joice"],
    "conceito (fundo cinza, não recortado)", "P3", "só referência de forma", existente=SQ + "objetos.png",
    obs="Pasta violeta, catálogo terracota, garrafa verde, prancheta cobalto, kit pet e câmera instantânea. O kit pet com várias tigelas e a câmera instantânea não correspondem aos roteiros atuais.")

# ---------------- Roteiros ----------------
ROT = [
    ("mostra", "01-mostra.md", "Mostra dos três minutos", ["predio_projeto", "aceleradora"], ["helena"]),
    ("prova", "02-prova.md", "Prova de consulta", ["predio_projeto"], ["helena"]),
    ("concurso_joice", "03-concurso-joice.md", "Bonita também quando se move", ["predio_projeto", "mercado", "casa_joice"], []),
    ("feira", "04-feira.md", "Feira das coisas que ainda servem", ["praca_campus"], []),
    ("jantar", "05-jantar.md", "Jantar para sete, panelas para três", ["republica"], []),
    ("cineclube", "06-cineclube.md", "O filme que termina antes da hora", ["cineclube"], []),
    ("varal_chuva", "07-varal-chuva.md", "O varal depois da chuva", ["aterro"], []),
    ("campus_avesso", "08-campus-avesso.md", "Campus pelo avesso", ["predio_projeto", "praca_campus"], []),
    ("foto_joice", "09-foto-joice.md", "Uma foto só minha", ["orla", "cafe_esquina", "casa_joice"], []),
    ("portfolio", "10-portfolio.md", "Uma vitrine, duas histórias", ["galeria"], ["nara"]),
    ("catalogo", "11-catalogo.md", "O catálogo que ficou grande demais", ["galeria"], ["sergio"]),
    ("academia", "12-academia.md", "Tem lugar para mim nessa aula?", ["academia"], ["malu"]),
    ("voluntariado", "13-voluntariado.md", "Sábado não tem gente infinita", ["pontes"], ["aline"]),
    ("animais", "14-animais.md", "Conhecer antes de levar", ["pontes"], ["bento"]),
]
roteiros = []
for rid, arq, titulo, lugares, npcs in ROT:
    recs = [r for r in R if rid in r["roteiros"] or "*" in r["roteiros"]]
    # lugares do mapa ligados
    recs += [r for r in R if r["tipo"] == "lugar_mapa" and r.get("lugar") in lugares and r not in recs]
    falt = [r for r in recs if r["estado"] != "existente" and r["prioridade"] == "P1"]
    roteiros.append(dict(id=rid, arquivo="docs/roteiros/favores/" + arq, titulo=titulo, simbolo=f"game/gui/favores/{rid}.svg",
                         lugares=lugares, npcs_novos=npcs, recursos=[r["id"] for r in recs],
                         existentes=sum(1 for r in recs if r["estado"] == "existente"),
                         p1_pendentes=[r["id"] for r in falt]))

# Entregas: lidas SOMENTE dos manifests docs/arte/favores-gerados/*.json (lista ou {"assets"|...: [...]}).
# Cada entrada (id ou inventario_id, status, path/caminho/destino, integrado, review) vira uma VARIANTE com
# status próprio. O recurso fica completo só quando todos os destinos esperados aparecem; o status do grupo é
# o MENOS avançado entre as variantes (nunca o último item lido). "integrado" exige integrado:true.
import hashlib
ORDEM = {"gerado": 0, "aprovado": 1, "integrado": 2}
def _sha(p):
    with open(os.path.join(RAIZ, p), "rb") as fh: return hashlib.sha256(fh.read()).hexdigest()
ENTREGAS, EXTRAS, REJEITADOS = {}, [], []
_gdir = os.path.join(RAIZ, "docs/arte/favores-gerados")
_ids = {r["id"] for r in R}
if os.path.isdir(_gdir):
    for _fn in sorted(os.listdir(_gdir)):
        if not _fn.endswith(".json"): continue
        _m = json.load(open(os.path.join(_gdir, _fn), encoding="utf-8-sig"))
        _its = _m if isinstance(_m, list) else next((_m[k] for k in ("assets", "itens", "recursos", "items") if k in _m), [])
        for _it in _its:
            _id = _it.get("inventario_id") or _it.get("id")
            _v = _it.get("caminho") or _it.get("path") or _it.get("destino") or []
            _rv = _it.get("review") or {}
            _txt = (str(_it.get("status", "")) + " " + str(_rv.get("status", ""))).lower()
            if "rejeit" in _txt or "descart" in _txt:
                REJEITADOS.append({"id": _id, "caminho": _it.get("path") or _it.get("caminho"), "motivo": _it.get("retained_reason"), "manifest": "docs/arte/favores-gerados/" + _fn})
                continue
            _integ = _it.get("integrado") is True or _it.get("runtime_integrated") is True
            _st = "integrado" if _integ else "aprovado" if ("aprov" in _txt and "aguard" not in _txt) else "gerado"
            for _c in (_v if isinstance(_v, list) else [_v]):
                if not _c: continue
                var = {"caminho": _c, "status": _st, "existe": existe(_c), "variante": _it.get("variant"),
                       "manifest": "docs/arte/favores-gerados/" + _fn}
                if _rv.get("observacao"): var["revisao"] = _rv["observacao"]
                (ENTREGAS.setdefault(_id, []) if _id in _ids else EXTRAS).append(var if _id in _ids else dict(var, id=_id))
# Caminhos que o runtime realmente carrega (leitura de game/**/*.rpy, sem testes nem tl/).
# Cobre caminhos literais e as formas indiretas usadas pelos favores: favor_historia_asset,
# "asset"/"pasta" dos itens, FAVORES_OBJETOS, FAVORES_ITEM_ARTE, FAVORES_ASSET_COMPOSTOS,
# favor_historia_pessoa e os sprites de lugar do mapa (pasta_lugares + id do lugar).
def _consumidos():
    txt = ""
    for base, _d, arqs in os.walk(os.path.join(RAIZ, "game")):
        partes = os.path.relpath(base, os.path.join(RAIZ, "game")).replace("\\", "/").split("/")
        if partes[0] in ("tests", "tl", "cache", "saves"): continue
        for a in arqs:
            if a.endswith(".rpy"):
                with open(os.path.join(base, a), encoding="utf-8") as fh: txt += fh.read() + "\n"
    u = set("game/" + m for m in re.findall(r'["\'](images/[A-Za-z0-9_/\-]+\.png)["\']', txt))
    fav = "game/images/favores/%s/%s.png"
    u |= {fav % (p or "objetos", n) for n, p in re.findall(r'favor_historia_asset\("([a-z_]+)"(?:,\s*"([a-z]+)")?\)', txt)}
    u |= {fav % (p or "objetos", n) for n, p in re.findall(r'"asset":\s*"([a-z_]+)"(?:,\s*"pasta":\s*"([a-z]+)")?', txt)}
    u |= {fav % (p, n) for _i, n, p in re.findall(r'\("([a-z_]+)",\s*"([a-z_]+)",\s*"(objetos|artefatos|animais)"', txt)}
    u |= {fav % (p, n) for p, n in re.findall(r'\("(objetos|artefatos|animais)",\s*"([a-z_]+)"\)', txt)}
    for p, nomes in re.findall(r'"[a-z_]+":\s*\("(objetos|artefatos|animais)",\s*\[([^\]]*)\]', txt):
        u |= {fav % (p, n) for n in re.findall(r'"([a-z_]+)"', nomes)}
    u |= {"game/images/characters/%s/%s.png" % (n, e or "neutral") for n, e in re.findall(r'favor_historia_pessoa\("([a-z_]+)"(?:,\s*"([a-z_]+)")?', txt)}
    u |= {"game/images/characters/%s/%s.png" % (n, e) for n, e in re.findall(r'favor_historia_pessoa\("([a-z_]+)",\s*"([a-z_]+)" if ', txt)}
    # Nomes montados em código: cartões da mostra (3 cores), cartão da academia e folha da prova.
    u |= {fav % ("objetos", "cartoes_mostra_" + c) for c in ("petroleo", "amarelo", "branco")}
    u |= {fav % ("artefatos" if n.startswith("folha_prova") else "objetos", n) for n in re.findall(r'"((?:academia_cartao|folha_prova|peca_cadeira)_[a-z_]+)"', txt)}
    if "pasta_lugares" in txt:
        u |= {"game/images/mapa/lugares/%s.png" % lid for lid in re.findall(r'"([a-z_]+)":\s*\{"nome":', txt)}
    return u
CONSUMIDOS = _consumidos()

for r in R:
    vs = ENTREGAS.get(r["id"])
    if not vs: continue
    esperados = [d for d in (r.get("destino_sugerido") if isinstance(r.get("destino_sugerido"), list) else [r.get("destino_sugerido")]) if d]
    if not esperados: esperados = [v["caminho"] for v in vs]
    # O inventário inicial propôs um arquivo único <id>.png; o produtor entregou variantes nomeadas
    # (ex.: nara_obra_ave/janela/casa). Sem isso, o grupo ficava "parcial" para sempre. O destino
    # original fica registrado; só vale quando o arquivo único não existe e há variantes entregues.
    _unico = len(esperados) == 1 and os.path.basename(esperados[0]) == r["id"] + ".png" and not existe(esperados[0])
    _var = [v["caminho"] for v in vs if v["existe"] and v["caminho"] not in esperados]
    if _unico and _var:
        r["destino_original"] = esperados
        esperados = _var
    presentes = {v["caminho"] for v in vs if v["existe"]}
    faltam = [d for d in esperados if d not in presentes]
    validos = [v for v in vs if v["existe"] and v["caminho"] in esperados]
    grupo = min((v["status"] for v in validos), key=ORDEM.get) if validos else None
    e = {"variantes": vs, "esperados": esperados, "recebidos": len(esperados) - len(faltam),
         "faltam": faltam, "status": "parcial" if faltam else grupo,
         "fora_do_destino": [v["caminho"] for v in vs if v["caminho"] not in esperados]}
    conc = r.get("existente")
    if r["acao"].startswith("reutilizar") and isinstance(conc, str) and validos:
        e["copia_identica"] = all(_sha(v["caminho"]) == _sha(conc) for v in validos)
    # Uso no runtime: o código pede o arquivo? Não substitui QA nem aprovação; "integrado" continua
    # exigindo integrado:true no manifest do produtor/núcleo.
    _ex = [v["caminho"] for v in vs if v["existe"]]
    _us = [c for c in _ex if c in CONSUMIDOS]
    e["uso_runtime"] = {"consumidos": _us, "nao_consumidos": [c for c in _ex if c not in CONSUMIDOS],
                        "estado": "consumido" if _ex and len(_us) == len(_ex) else "parcial" if _us else "nao_consumido"}
    if e["uso_runtime"]["estado"] != "nao_consumido" and e["status"] in ("gerado", "aprovado"):
        e["situacao"] = "carregado pelo runtime, aguardando QA/aprovação para contar como integrado"
    r["entrega"] = e
OUT = dict(
    titulo="Inventário de produção de arte dos 14 favores",
    data="2026-11-11",
    status="PLANO DE PRODUÇÃO. Nenhum recurso marcado 'faltante' ou 'conceito' está integrado ao jogo. 'existente' = arquivo atual no caminho indicado.",
    fonte_descricoes="docs/design/regioes-favores.md",
    como_usar=("Prompt final = estilos[estilo] + ' ' + prompt. Anexar refs na ordem. Variantes com 'Depends' usam a saída aprovada da âncora como primeira referência. "
               "Regenerar este arquivo com: python tools/build_favores_producao.py. Gerar imagens fora do repositório (X:/dev-tmp/requirements-whisper/<tarefa>/staging), revisar em folha de contato contra referencias.elenco e só então copiar para destino_sugerido. "
               "destino_sugerido é proposta: confirmar com Sol antes de gravar em game/. "
               "Quando um arquivo for gerado, aprovado ou integrado, o recurso ganha o campo entrega {status, caminho}; o estado original continua registrado."),
    prioridades={"P1": "necessário para jogar a história ou ver sua consequência principal", "P2": "retorno, reserva ou variante de horário",
                 "P3": "opcional, só com decisão do coordenador"},
    referencias=dict(elenco=ELENCO, guarda_proporcao=GUARDA_PROPORCAO, estilo=[REF_EMILY, REF_ROSTOS, REF_ESCRITORIO],
                     fundos_do_jogo=[BG_CAMPUS, BG_CASA_JOICE, BG_COZINHA, BG_AUDITORIO, BG_QUARTO], mapa=MAPA),
    estilos=ESTILOS,
    entregas_sem_correspondencia=EXTRAS,
    recursos=R,
    roteiros=roteiros,
)
def _grupo(r):
    return r["entrega"]["status"] if r.get("entrega") else r["estado"].split(" ")[0]
_cats = ("existente", "conceito", "faltante", "sem", "parcial", "gerado", "aprovado", "integrado")
# Fase de produção: o que falta fazer com o recurso AGORA (não o inventário inicial).
FASE = {"faltante": "a_gerar", "conceito": "a_gerar", "parcial": "a_gerar", "gerado": "em_revisao",
        "aprovado": "aguardando_integracao", "integrado": "pronto", "existente": "pronto", "sem": "sem_arte"}
FASES = ("a_gerar", "em_revisao", "aguardando_integracao", "pronto", "sem_arte")
for r in R:
    r["fase"] = FASE[_grupo(r)]
def _arquivos(rs):
    esp = rec = 0
    for r in rs:
        if r["fase"] in ("pronto", "sem_arte") and not r.get("entrega"): continue
        d = r.get("destino_sugerido")
        d = d if isinstance(d, list) else [d] if d else []
        if r.get("entrega"):
            esp += len(r["entrega"]["esperados"]); rec += r["entrega"]["recebidos"]
        else:
            esp += len(d)
    return {"esperados": esp, "recebidos": rec}
_porid = {r["id"]: r for r in R}
for ro in roteiros:
    rs = [_porid[i] for i in ro["recursos"]]
    ro["inventario_inicial"] = {"existentes": ro.pop("existentes"), "p1_faltantes": len(ro.pop("p1_pendentes"))}
    ro["atual"] = {f: sum(1 for r in rs if r["fase"] == f) for f in FASES}
    ro["atual_p1"] = {f: sum(1 for r in rs if r["fase"] == f and r["prioridade"] == "P1") for f in FASES}
    ro["arquivos"] = _arquivos(rs)
_por = {c: sum(1 for r in R if _grupo(r) == c) for c in _cats}
assert sum(_por.values()) == len(R), (_por, len(R))
OUT["resumo"] = {
    "recursos": len(R),
    "por_estado_inicial": {e: sum(1 for r in R if r["estado"].split(" ")[0] == e) for e in ("existente", "conceito", "faltante", "sem")},
    "por_estado_atual": _por,
    "soma_confere": sum(_por.values()) == len(R),
    "arquivos_esperados_nos_recursos_com_entrega": sum(len(r["entrega"]["esperados"]) for r in R if r.get("entrega")),
    "arquivos_recebidos": sum(r["entrega"]["recebidos"] for r in R if r.get("entrega")),
    "por_fase": {f: sum(1 for r in R if r["fase"] == f) for f in FASES},
    "por_fase_P1": {f: sum(1 for r in R if r["fase"] == f and r["prioridade"] == "P1") for f in FASES},
    "P1_sem_integracao": sum(1 for r in R if r["prioridade"] == "P1" and r["fase"] not in ("pronto", "sem_arte")),
    "arquivos_pendentes_a_gerar": _arquivos([r for r in R if r["fase"] == "a_gerar"]),
    "rejeitados_historico": len(REJEITADOS),
    "destino_por_variantes": sum(1 for r in R if r.get("destino_original")),
    "uso_runtime": {k: sum(1 for r in R if r.get("entrega") and r["entrega"]["uso_runtime"]["estado"] == k)
                    for k in ("consumido", "parcial", "nao_consumido")},
    "arquivos_entregues": sum(len(r["entrega"]["uso_runtime"]["consumidos"]) + len(r["entrega"]["uso_runtime"]["nao_consumidos"]) for r in R if r.get("entrega")),
    "arquivos_carregados_pelo_runtime": sum(len(r["entrega"]["uso_runtime"]["consumidos"]) for r in R if r.get("entrega")),
}
# Integrado só por declaração do produtor/núcleo (integrado:true no manifest), nunca por o arquivo
# existir ou ser carregado: uso_runtime não altera status nem fase.
assert OUT["resumo"]["por_estado_atual"]["integrado"] == sum(1 for r in R if r.get("entrega") and r["entrega"]["status"] == "integrado")
assert sum(OUT["resumo"]["por_fase"].values()) == len(R)
OUT["rejeitados_historico"] = REJEITADOS
with open(os.path.join(RAIZ, "docs/arte/favores-producao.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(OUT, f, ensure_ascii=False, indent=1)
    f.write("\n")
print(json.dumps(OUT["resumo"], ensure_ascii=False))
for r in roteiros: print(r["id"], r["atual"], r["arquivos"])

# ---------------- Bloco embutido no catálogo ----------------
JS = os.path.join(RAIZ, "docs/catalogo/sidequests.js")
with open(JS, encoding="utf-8") as f:
    src = f.read()
INI, FIM = "/* PRODUCAO-FAVORES:INICIO (gerado de docs/arte/favores-producao.json) */", "/* PRODUCAO-FAVORES:FIM */"
bloco = INI + "\nwindow.RW_FAVORES_PRODUCAO=" + json.dumps(OUT, ensure_ascii=False, separators=(",", ":")) + ";\n" + FIM
if INI in src:
    src = re.sub(re.escape(INI) + r".*?" + re.escape(FIM), lambda m: bloco, src, flags=re.S)
else:
    src = src.rstrip("\n") + "\n" + bloco + "\n"
with open(JS, "w", encoding="utf-8", newline="\n") as f:
    f.write(src)
print("js ok", len(bloco))
