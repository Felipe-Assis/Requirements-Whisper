#amizade.rpy
# Variáveis de amizade, uma para cada personagem principal (começam do zero)
default amizade_developer_test = 0.0
default amizade_developer_coding = 0.0
default amizade_developer_management = 0.0
default amizade_developer_requirements = 0.0
default amizade_developer_ai = 0.0
default amizade_developer_quality = 0.0
default amizade_developer_project = 0.0
default amizade_developer_security = 0.0

default amizade_doutora_1 = 0.0
default amizade_doutora_2 = 0.0

# Rota Startup
default amizade_st_mentora = 0.0
default amizade_st_techlead = 0.0
default amizade_st_mobile = 0.0
default amizade_st_qualidade = 0.0
default amizade_st_ceo = 0.0
default amizade_st_estudante = 0.0

# Rota Corporativo
default amizade_co_mentora = 0.0
default amizade_co_legado = 0.0
default amizade_co_dev = 0.0
default amizade_co_qualidade = 0.0
default amizade_co_supervisora = 0.0
default amizade_co_solicitante = 0.0

# Contatos que já cruzaram para 10 nesta partida (um aviso por contato).
# None até o primeiro ganho: um save antigo marca quem já estava em 10, sem aviso retroativo.
default amizade_laco_avisados = None


init python:
    # Ouvintes visuais: fn(character_id, antes, depois), depois de gravar o valor.
    # Com ouvinte registrado (HUD), o aviso de texto não aparece.
    AMIZADE_EVENTOS = []
    # Ouvintes visuais de contato novo: fn(contact_id). Com ouvinte, o texto padrão não aparece.
    CONTATO_EVENTOS = []

    AMIZADE_MAXIMO = 10

    class _AmizadeEvento(NoRollback):
        """Último ganho em processamento; criado no init, não vai para o save."""
        def __init__(self):
            self.cid = None
            self.laco = False

    _amizade_evento = _AmizadeEvento()

    def amizade_no_maximo(valor):
        # Comparação exata: o clamp grava 10 e os passos de 0,5 são exatos.
        return valor == AMIZADE_MAXIMO

    def amizade_fmt(valor):
        """Fração curta: 7, 9,5 (vírgula em PT-BR). Nunca mostra 10 para menos de 10."""
        v = round(valor, 2)
        if v >= AMIZADE_MAXIMO and valor < AMIZADE_MAXIMO:
            v = 9.99
        texto = "{:g}".format(v)
        if _preferences.language is None:
            texto = texto.replace(".", ",")
        return texto

    def amizade_laco_registrar(cid, antes, depois):
        """True só na primeira vez que o contato chega a 10 nesta partida."""
        if store.amizade_laco_avisados is None:
            ja = set()
            for outro in AMIGOS_DATA:
                valor = antes if outro == cid else getattr(store, "amizade_" + outro, 0)
                if amizade_no_maximo(valor):
                    ja.add(outro)
            store.amizade_laco_avisados = ja
        if amizade_no_maximo(antes) or not amizade_no_maximo(depois) or cid in store.amizade_laco_avisados:
            return False
        store.amizade_laco_avisados = store.amizade_laco_avisados | {cid}
        return True

    def amizade_laco_novo(cid):
        """Para os ouvintes: o ganho em curso é o primeiro 10 deste contato."""
        return _amizade_evento.cid == cid and _amizade_evento.laco

    def add_contact(contact_id):
        # store.contacts é garantido pelo `default contacts = set()` em state_flags.rpy
        # Adiciona ao set, se ainda não estiver
        if contact_id not in store.contacts:
            store.contacts.add(contact_id)
            # Tenta setar a variável booleana global correspondente (ex: contato_developer_ai)
            var_name = "contato_" + contact_id
            if hasattr(store, var_name):
                setattr(store, var_name, True)
            if CONTATO_EVENTOS:
                for ouvinte in list(CONTATO_EVENTOS):
                    ouvinte(contact_id)
                return
            # Notifica nome amigável, se possível
            try:
                nome = AMIGOS_DATA[contact_id]["name"]
                renpy.notify(__("Contato adicionado: {nome}").format(nome=nome))
            except:
                renpy.notify(__("Contato adicionado: {nome}").format(nome=contact_id.replace('_',' ').capitalize()))
        else:
            renpy.notify(_("Contato já adicionado."))


    def add_friendship_point(character_id, amount=0.5):
        """
        Adiciona pontos de amizade ao personagem e notifica o jogador.
        O valor resultante é mantido no intervalo 0..10 (clamp).
        Exemplo: $ add_friendship_point("developer_requirements")
        """
        var_name = "amizade_" + character_id
        if hasattr(store, var_name):
            current = getattr(store, var_name)
            new_value = min(max(current + amount, 0), 10)
            setattr(store, var_name, new_value)
            _amizade_evento.cid = character_id
            _amizade_evento.laco = amizade_laco_registrar(character_id, current, new_value)
            if AMIZADE_EVENTOS:
                try:
                    for ouvinte in list(AMIZADE_EVENTOS):
                        ouvinte(character_id, current, new_value)
                finally:
                    _amizade_evento.cid = None
                renpy.log(f"Pontos de amizade de {var_name}: {new_value}")
                return
            laco = _amizade_evento.laco
            _amizade_evento.cid = None
            # Notificação: tenta usar nome bonito se existir em AMIGOS_DATA
            try:
                nome = AMIGOS_DATA[character_id]["name"]
            except:
                nome = character_id.replace('_',' ').capitalize()
            aviso = __("Pontos de amizade com {nome} +{amount} (Total: {new_value})").format(nome=nome, amount=amizade_fmt(amount), new_value=amizade_fmt(new_value))
            if laco:
                aviso += " " + __("Laço firme.")
            renpy.notify(aviso)
            # Debug opcional no log
            renpy.log(f"Pontos de amizade de {var_name}: {new_value}")
        else:
            renpy.log(f"Personagem não encontrado: {var_name}")

    def get_friendship_point(character_id):
        """
        Retorna os pontos de amizade do personagem.
        """
        var_name = "amizade_" + character_id
        if hasattr(store, var_name):
            return getattr(store, var_name)
        else:
            renpy.log(f"Personagem não encontrado: {var_name}")
            return 0

    def friendship_color(level):
        """
        Cor da barra de amizade (escada única de 5 limiares, usando >=).
        Será ligada à UI de contatos numa fase posterior.
        """
        if level >= 10:
            return "#44D067"
        elif level >= 8:
            return "#A4EB9E"
        elif level >= 5:
            return "#FFEB3B"
        elif level >= 3:
            return "#FFA149"
        else:
            return "#FF5353"
