# cidade_viva.rpy
# -------------------------------
# CIDADE VIVA: planos de rua, transporte, fachadas e corredores com gente
# -------------------------------
# Uso nas cenas em scripts/mechanics/cidade_viva.rpy. Prompts em
# docs/evolucao25d/prompts/cidade-viva.json; montagem em tools/cenarios/cidade_viva.py.
#
# Campos de um plano (o id é o nome do arquivo em images/cidade/):
#   "tipo": "metro", "onibus", "calcada", "campus", "fachada" ou "interno";
#   "luz": períodos em que serve (time_period);
#   "chuva": True só nos planos de chuva;
#   "lugar": lugar de MAPA_LUGARES (fachada e interno);
#   "bairros": onde o trecho faz sentido (vazio = qualquer trajeto do tipo);
#   "vai": bairro que precisa estar numa das pontas do trajeto;
#   "olhar": (x0, y0, zoom0, x1, y1, zoom1) do movimento de câmera;
#   "passa": quem cruza perto da câmera (chaves de CIDADE_PASSANTES);
#   "dentro": True balança com o veículo;
#   "som": fundo do manifesto de áudio cujo som o plano usa;
#   "falas": narrações que combinam com a figura. A cena pode escrever a própria.

# Ordem em que os planos foram vistos (o mais recente no fim) e quantas vezes
# cada trajeto foi mostrado. Ficam no save e no rollback.
default cidade_vistos = []
default cidade_viagens = {}

init 1 python:
    CIDADE_DIA = ("manha", "tarde")
    CIDADE_SEMPRE = ("manha", "tarde", "noite")

    CIDADE_PLANOS = {
        # ---- metrô
        "metro_entrada_manha": {"tipo": "metro", "luz": ("manha",), "olhar": (0.0, 0.5, 1.10, 0.75, 0.6, 1.18), "passa": "direita",
            "som": "bg transito_manha", "falas": [
                _("O café do carrinho custa três reais e a fila anda. Você desce a escada do metrô com o copo na mão."),
                _("Na boca do metrô, quem desce não olha para quem sobe. Você entra no fluxo."),
            ]},
        "metro_entrada_chuva": {"tipo": "metro", "luz": CIDADE_DIA, "chuva": True, "olhar": (0.8, 0.5, 1.16, 0.3, 0.5, 1.08), "passa": "chuva",
            "som": "chuva", "falas": [
                _("A chuva apertou bem na esquina. Você desce a escada do metrô sacudindo a água da mochila."),
            ]},
        "metro_plataforma_cheia": {"tipo": "metro", "luz": CIDADE_DIA, "olhar": (0.9, 0.4, 1.16, 0.2, 0.4, 1.08),
            "som": "metro", "falas": [
                _("A plataforma está cheia. O trem chega, e todo mundo dá o mesmo passo para a frente."),
                _("Você acha um lugar perto da faixa amarela. O vento do túnel chega antes do trem."),
            ]},
        "metro_vagao_cheio": {"tipo": "metro", "luz": CIDADE_DIA, "dentro": True, "olhar": (0.2, 0.4, 1.06, 0.7, 0.45, 1.14),
            "som": "metro", "falas": [
                _("Não sobra banco. Você segura a barra e conta as estações."),
                _("O vagão vai cheio. Entre uma estação e outra, ninguém fala muito."),
            ]},
        "metro_vagao_noite": {"tipo": "metro", "luz": ("noite",), "dentro": True, "olhar": (0.5, 0.4, 1.04, 0.5, 0.45, 1.15),
            "som": "metro", "falas": [
                _("A essa hora dá para escolher o banco. Você senta e deixa o caminho passar."),
                _("O vagão da noite vai quase vazio. Alguém cochila com a cabeça no vidro."),
            ]},
        # ---- ônibus e trânsito
        "onibus_ponto_manha": {"tipo": "onibus", "luz": ("manha",), "olhar": (0.9, 0.5, 1.12, 0.2, 0.5, 1.12), "passa": "esquerda",
            "som": "bg transito_manha", "falas": [
                _("O ônibus aponta no fim da rua, e a fila do ponto se arruma sozinha."),
                _("Você chega ao ponto junto com o ônibus. Hoje deu sorte."),
            ]},
        "onibus_ponto_chuva": {"tipo": "onibus", "luz": CIDADE_DIA, "chuva": True, "olhar": (0.2, 0.5, 1.10, 0.7, 0.5, 1.16),
            "som": "chuva", "falas": [
                _("Todo mundo se aperta debaixo da cobertura do ponto. O ônibus chega levantando água."),
            ]},
        "onibus_em_pe_manha": {"tipo": "onibus", "luz": ("manha",), "dentro": True, "olhar": (0.3, 0.4, 1.06, 0.6, 0.45, 1.14),
            "som": "onibus", "falas": [
                _("Você vai em pé, com a mochila na frente do corpo e uma mão na barra."),
                _("O ônibus freia, e o corredor inteiro balança junto."),
            ]},
        "onibus_janela_tarde": {"tipo": "onibus", "luz": ("tarde",), "dentro": True, "vai": ("botafogo", "laranjeiras", "aterro"),
            "olhar": (0.1, 0.4, 1.10, 0.8, 0.4, 1.10), "som": "onibus", "falas": [
                _("Sobrou um lugar na janela. A enseada passa devagar, com o Pão de Açúcar no fundo."),
                _("O sol baixo entra pelo vidro. No calçadão, tem gente correndo desde que o ônibus saiu do ponto."),
            ]},
        "onibus_janela_chuva": {"tipo": "onibus", "luz": ("noite",), "chuva": True, "dentro": True, "olhar": (0.7, 0.4, 1.12, 0.3, 0.45, 1.06),
            "som": "onibus", "falas": [
                _("A chuva escorre pelo vidro e mistura as luzes da rua. O ônibus quase não sai do lugar."),
            ]},
        "onibus_ponto_noite": {"tipo": "onibus", "luz": ("noite",), "olhar": (0.9, 0.5, 1.12, 0.2, 0.5, 1.10), "passa": "esquerda",
            "som": "bg transito_noite", "falas": [
                _("O ponto fica cheio também de noite. Quando o ônibus aparece, uma moça de uniforme já está com o braço levantado."),
                _("O ônibus da noite chega com os faróis acesos e metade dos bancos livre."),
            ]},
        "transito_ponte_manha": {"tipo": "onibus", "luz": ("manha",), "vai": ("cidade_universitaria",), "olhar": (0.2, 0.3, 1.06, 0.5, 0.5, 1.18),
            "som": "bg transito_manha", "falas": [
                _("O trânsito para antes da ponte. Um vendedor passa entre os carros com biscoito e água gelada."),
                _("Da via expressa dá para ver a baía inteira. Tempo para olhar é o que não falta."),
            ]},
        "transito_ponte_noite": {"tipo": "onibus", "luz": ("noite",), "vai": ("cidade_universitaria",), "olhar": (0.6, 0.3, 1.14, 0.3, 0.4, 1.06),
            "som": "bg transito_noite", "falas": [
                _("Na volta, a ponte vira uma fila de luzes vermelhas."),
                _("Do outro lado da baía, a cidade já acendeu. O ônibus anda um pouco e para outra vez."),
            ]},
        # ---- a pé
        "calcada_manha": {"tipo": "calcada", "luz": ("manha",), "bairros": ("laranjeiras",), "olhar": (0.1, 0.5, 1.08, 0.8, 0.5, 1.14), "passa": "direita",
            "som": "bg transito_manha", "falas": [
                _("A rua acorda junto com a padaria. Você desvia de dois cachorros e segue até a esquina."),
            ]},
        "calcada_centro_tarde": {"tipo": "calcada", "luz": ("tarde",), "bairros": ("centro", "cais_mare", "aterro"), "olhar": (0.9, 0.4, 1.12, 0.2, 0.5, 1.08), "passa": "esquerda",
            "som": "bg transito_tarde", "falas": [
                _("O Centro esvazia todo de uma vez. Você atravessa o largo no meio de quem sai do trabalho."),
                _("O bonde passa, um saxofone toca, e a fila da pipoca cresce."),
            ]},
        "calcada_noite": {"tipo": "calcada", "luz": ("noite",), "bairros": ("botafogo", "laranjeiras"), "olhar": (0.1, 0.5, 1.08, 0.7, 0.5, 1.14), "passa": "direita",
            "som": "bg transito_noite", "falas": [
                _("As mesas do bar tomaram a calçada. Você passa entre as conversas dos outros."),
                _("Um gato dorme no degrau, indiferente ao barulho da rua."),
            ]},
        "calcada_chuva": {"tipo": "calcada", "luz": CIDADE_DIA, "chuva": True, "bairros": ("botafogo", "laranjeiras", "centro"), "olhar": (0.5, 0.4, 1.08, 0.5, 0.6, 1.16), "passa": "chuva",
            "som": "chuva", "falas": [
                _("Você espera um minuto debaixo do toldo. A chuva não diminui, e o jeito é ir assim mesmo."),
            ]},
        "campus_manha": {"tipo": "campus", "luz": CIDADE_DIA, "bairros": ("cidade_universitaria",), "olhar": (0.1, 0.5, 1.08, 0.7, 0.45, 1.14), "passa": "direita",
            "som": "campus", "falas": [
                _("O ônibus despeja uma turma inteira na alameda. O cachorro do campus nem levanta a cabeça."),
                _("Você corta caminho pela sombra das palmeiras."),
            ]},
        "campus_noite": {"tipo": "campus", "luz": ("noite",), "bairros": ("cidade_universitaria",), "olhar": (0.8, 0.5, 1.12, 0.3, 0.45, 1.08),
            "som": "campus_noite", "falas": [
                _("As últimas aulas acabaram. Você acompanha o grupo que vai para o ponto."),
            ]},
        "campus_chuva": {"tipo": "campus", "luz": CIDADE_DIA, "chuva": True, "bairros": ("cidade_universitaria",), "olhar": (0.2, 0.5, 1.10, 0.6, 0.5, 1.14), "passa": "chuva",
            "som": "chuva", "falas": [
                _("Metade do campus corre para a mesma marquise. Você corre também."),
            ]},
        # ---- fachadas com movimento
        "torre_manha_gente": {"tipo": "fachada", "lugar": "torre_vertice", "luz": ("manha",), "olhar": (0.3, 1.0, 1.12, 0.5, 0.4, 1.06), "passa": "esquerda",
            "som": "bg transito_manha", "falas": [_("Na porta da torre, os crachás já estão na mão de todo mundo.")]},
        "torre_tarde_gente": {"tipo": "fachada", "lugar": "torre_vertice", "luz": ("tarde",), "olhar": (0.6, 0.5, 1.06, 0.4, 0.8, 1.14), "passa": "esquerda",
            "som": "bg transito_tarde", "falas": [_("A torre devolve o sol da tarde nos vidros, e o mate passa gelado na calçada.")]},
        "torre_noite_gente": {"tipo": "fachada", "lugar": "torre_vertice", "luz": ("noite",), "olhar": (0.5, 0.0, 1.16, 0.5, 0.8, 1.10),
            "som": "bg transito_noite", "falas": [_("Sobraram poucas janelas acesas na torre. No saguão, a limpeza já começou.")]},
        "torre_chuva": {"tipo": "fachada", "lugar": "torre_vertice", "luz": CIDADE_DIA, "chuva": True, "olhar": (0.2, 0.7, 1.12, 0.5, 0.6, 1.08), "passa": "chuva",
            "som": "chuva", "falas": [_("Debaixo da marquise, uma fila de guarda-chuvas se fecha ao mesmo tempo.")]},
        "casarao_manha_gente": {"tipo": "fachada", "lugar": "casarao", "luz": ("manha",), "olhar": (0.0, 0.5, 1.10, 0.6, 0.5, 1.14), "passa": "direita",
            "som": "bg transito_manha", "falas": [_("O portão verde já está aberto, e o cheiro de café chega à calçada.")]},
        "casarao_tarde_gente": {"tipo": "fachada", "lugar": "casarao", "luz": ("tarde",), "olhar": (0.8, 0.5, 1.14, 0.3, 0.5, 1.06), "passa": "esquerda",
            "som": "bg transito_tarde", "falas": [_("A sombra da árvore já cobre metade da fachada amarela do casarão.")]},
        "casarao_noite_gente": {"tipo": "fachada", "lugar": "casarao", "luz": ("noite",), "olhar": (0.5, 0.8, 1.06, 0.5, 0.2, 1.14),
            "som": "bg transito_noite", "falas": [_("As janelas do casarão ainda estão acesas. Lá embaixo, o café recolhe as cadeiras.")]},
        "casarao_chuva": {"tipo": "fachada", "lugar": "casarao", "luz": CIDADE_DIA, "chuva": True, "olhar": (0.3, 0.6, 1.08, 0.6, 0.5, 1.14), "passa": "chuva",
            "som": "chuva", "falas": [_("Alguém entra no casarão com a mochila na cabeça. Você vai logo atrás, pulando a poça.")]},
        "instituto_manha_gente": {"tipo": "fachada", "lugar": "instituto", "luz": ("manha",), "olhar": (0.1, 0.5, 1.08, 0.7, 0.6, 1.14), "passa": "esquerda",
            "som": "campus", "falas": [_("A manhã do Instituto começa na rampa, com envelopes de exame e gente que chegou cedo demais.")]},
        "instituto_tarde_gente": {"tipo": "fachada", "lugar": "instituto", "luz": ("tarde",), "olhar": (0.8, 0.5, 1.12, 0.3, 0.6, 1.08),
            "som": "campus", "falas": [_("À tarde, o movimento do Instituto diminui. Dois residentes dividem um lanche no banco.")]},
        "instituto_chuva": {"tipo": "fachada", "lugar": "instituto", "luz": CIDADE_DIA, "chuva": True, "olhar": (0.3, 0.5, 1.08, 0.7, 0.6, 1.14), "passa": "chuva",
            "som": "chuva", "falas": [_("Quem espera consulta se junta debaixo da marquise.")]},
        "predio_manha_gente": {"tipo": "fachada", "lugar": "predio_projeto", "luz": ("manha",), "olhar": (0.9, 0.5, 1.12, 0.4, 0.6, 1.08), "passa": "direita",
            "som": "campus", "falas": [_("Na entrada do prédio, alguém descarrega monitores e pede para segurarem a porta. Você segura.")]},
        "predio_tarde_gente": {"tipo": "fachada", "lugar": "predio_projeto", "luz": ("tarde",), "olhar": (0.1, 0.5, 1.08, 0.6, 0.5, 1.14), "passa": "direita",
            "som": "campus", "falas": [_("A sombra das palmeiras vira sala de reunião no começo da tarde.")]},
        "predio_noite_gente": {"tipo": "fachada", "lugar": "predio_projeto", "luz": ("noite",), "olhar": (0.5, 0.2, 1.14, 0.5, 0.7, 1.08),
            "som": "campus_noite", "falas": [_("Lá em cima ainda tem luz acesa. O vigia faz a ronda e dá boa-noite.")]},
        "predio_chuva": {"tipo": "fachada", "lugar": "predio_projeto", "luz": CIDADE_DIA, "chuva": True, "olhar": (0.7, 0.6, 1.14, 0.3, 0.6, 1.08), "passa": "chuva",
            "som": "chuva", "falas": [_("Na entrada do prédio, cada um sacode o guarda-chuva antes de passar.")]},
        "republica_manha_gente": {"tipo": "fachada", "lugar": "republica", "luz": ("manha",), "olhar": (0.4, 0.2, 1.14, 0.6, 0.8, 1.08), "passa": "esquerda",
            "som": "bg transito_manha", "falas": [_("Uma colega da república sai correndo, atrasada para a aula. A vizinha varre a calçada e dá bom-dia a você.")]},
        "republica_tarde_gente": {"tipo": "fachada", "lugar": "republica", "luz": ("tarde",), "olhar": (0.2, 0.7, 1.08, 0.6, 0.5, 1.14),
            "som": "bg transito_tarde", "falas": [_("Na frente da república, a bola das crianças para no seu pé. Você devolve.")]},
        "republica_noite_gente": {"tipo": "fachada", "lugar": "republica", "luz": ("noite",), "olhar": (0.5, 0.7, 1.06, 0.5, 0.3, 1.15),
            "som": "bg transito_noite", "falas": [_("Tem luz na cozinha da república. Alguém está fazendo o jantar.")]},
        "republica_chuva": {"tipo": "fachada", "lugar": "republica", "luz": ("noite",), "chuva": True, "olhar": (0.4, 0.4, 1.14, 0.5, 0.7, 1.07),
            "som": "chuva", "falas": [_("Na porta da república, um vizinho procura a chave na bolsa. Você segura o guarda-chuva para ele.")]},
        "aceleradora_gente": {"tipo": "fachada", "lugar": "aceleradora", "luz": ("tarde",), "olhar": (0.1, 0.5, 1.08, 0.7, 0.6, 1.14), "passa": "direita",
            "som": "bg transito_tarde", "falas": [_("Na porta da Aceleradora Maré, a fila do credenciamento já começou. Dois rapazes entram com um banner enrolado no ombro.")]},
        "bandejao_gente": {"tipo": "fachada", "lugar": "bandejao", "luz": CIDADE_DIA, "olhar": (0.8, 0.6, 1.12, 0.2, 0.5, 1.08), "passa": "esquerda",
            "som": "campus", "falas": [_("A fila do bandejão dobra a calçada. Pelo cheiro, hoje tem feijoada.")]},
        # ---- por dentro
        "torre_elevador": {"tipo": "interno", "lugar": "torre_vertice", "luz": CIDADE_DIA, "olhar": (0.5, 0.4, 1.14, 0.5, 0.4, 1.05),
            "som": "bg compasso_escritorio_manha", "falas": [
                _("A porta do elevador ia fechando. Alguém põe a mão, e cabe mais um."),
                _("No elevador, todo mundo olha para a porta."),
            ]},
        "instituto_corredor": {"tipo": "interno", "lugar": "instituto", "luz": CIDADE_DIA, "olhar": (0.3, 0.4, 1.05, 0.5, 0.4, 1.16),
            "som": "bg escritorio_medica", "falas": [
                _("O corredor do ambulatório é comprido. Você passa por três portas e por uma avó que conta uma história ao neto."),
            ]},
        "predio_corredor": {"tipo": "interno", "lugar": "predio_projeto", "luz": CIDADE_DIA, "olhar": (0.6, 0.4, 1.05, 0.45, 0.4, 1.16),
            "som": "bg escritorio_interior_manha", "falas": [
                _("Terceiro piso. Pelas paredes de vidro, cada sala está numa reunião diferente."),
            ]},
        "casarao_escada_gente": {"tipo": "interno", "lugar": "casarao", "luz": CIDADE_DIA, "olhar": (0.3, 0.9, 1.10, 0.6, 0.2, 1.14),
            "som": "bg startup_coworking_manha", "falas": [
                _("Na escada, quem desce encosta na parede para quem sobe com pressa."),
            ]},
    }

    # (arquivo, x inicial, x final). Uma pessoa, de costas e só na abertura do plano:
    # de rosto visível parecia personagem, e maior que isso tapava a cena.
    CIDADE_PASSANTES = {
        "esquerda": ("esquerda", 2000, -700),
        "direita": ("direita", -700, 2000),
        "chuva": ("chuva", -700, 2000),
    }

    # Bairro de cada lugar decide se o plano combina com o trajeto.
    def _cidade_bairro(lugar):
        return MAPA_LUGARES.get(lugar, {}).get("bairro")

    def cidade_arquivo(pid):
        return "images/cidade/%s.webp" % pid

    def cidade_quadro(pid):
        """O plano montado: cena, chuva e quem passa. Parado quando o movimento está desligado."""
        p = CIDADE_PLANOS[pid]
        parado = Transform(cidade_arquivo(pid), xysize=(1920, 1080))
        cena = At(parado, cidade_olhar(*p["olhar"]))
        if p.get("dentro"):
            cena = At(Fixed(cena, xysize=(1920, 1080)), cidade_balanco)
        camadas = [cena]
        if p.get("passa"):
            arquivo, x0, x1 = CIDADE_PASSANTES[p["passa"]]
            pessoa = Transform("images/cidade/passante_%s.webp" % arquivo, zoom=1.1, blur=8.0,
                matrixcolor=TintMatrix("#5d668c" if p["luz"] == ("noite",) else "#c4c6d2"))
            camadas.append(At(pessoa, cidade_cruza(x0, x1, 3.4)))
        if p.get("chuva") and not p.get("dentro"):
            for nome, t in (("longe", 0.95), ("perto", 0.55)):
                gotas = "images/cidade/chuva_%s.webp" % nome
                camadas.append(At(Fixed(gotas, Transform(gotas, ypos=1080), xysize=(1920, 2160)), cidade_cai(t)))
        return ConditionSwitch(
            "persistent.vida_movimento and _preferences.transitions != 0", Fixed(*camadas, xysize=(1920, 1080)),
            "True", parado)

    for _cidade_id in CIDADE_PLANOS:
        renpy.image("bg cidade_" + _cidade_id, cidade_quadro(_cidade_id))

# Depois de audio_local.rpy (init 20), que lê o manifesto.
init 25 python:
    CIDADE_SONS = {"metro": ("metro", "metro"), "onibus": ("onibus", "onibus"), "chuva": ("cidade", "chuva_abrigo"),
                   "campus": ("campus", "campus"), "campus_noite": ("campus_noite", "campus_noite")}
    for _cidade_id, _cidade_p in CIDADE_PLANOS.items():
        if _cidade_p["som"] in CIDADE_SONS:
            _cidade_m, _cidade_a = CIDADE_SONS[_cidade_p["som"]]
            RW_AUDIO["bindings"]["bg cidade_" + _cidade_id] = {"music": RW_AUDIO_ASSETS["music"][_cidade_m],
                "ambience": RW_AUDIO_ASSETS["ambience"][_cidade_a], "route_music": {}, "layers": []}
        else:
            RW_AUDIO["bindings"]["bg cidade_" + _cidade_id] = RW_AUDIO["bindings"][_cidade_p["som"]]
