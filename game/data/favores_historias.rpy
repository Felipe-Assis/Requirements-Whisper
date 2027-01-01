# Conteúdo narrativo. Agenda, posse e transições pertencem a logic/favores.rpy.
define NOME_FAVOR_HELENA = _("Helena Duarte")
define NOME_FAVOR_NARA = _("Nara")
define NOME_FAVOR_SERGIO = _("Sérgio")
define NOME_FAVOR_MALU = _("Antônio")
define NOME_FAVOR_ALINE = _("Aline")
define NOME_FAVOR_BENTO = _("Bento")
define NOME_FAVOR_NINA = _("Nina")
define NOME_FAVOR_NAIR = _("Dona Nair")
define NOME_FAVOR_LIA = _("Lia")
define NOME_FAVOR_GUTO = _("Guto")
define NOME_FAVOR_CELINA = _("Celina")
define NOME_FAVOR_ADEMAR = _("Seu Ademar")
define NOME_FAVOR_DORA = _("Dora")
define NOME_FAVOR_IARA = _("Iara")

define favor_helena = Character(NOME_FAVOR_HELENA, color="#D7B46A", image="favor_pessoa")
define favor_nara = Character(NOME_FAVOR_NARA, color="#C6A0D7", image="favor_pessoa")
define favor_sergio = Character(NOME_FAVOR_SERGIO, color="#D7B46A", image="favor_pessoa")
define favor_malu = Character(NOME_FAVOR_MALU, color="#8DD694", image="favor_pessoa")
define favor_aline = Character(NOME_FAVOR_ALINE, color="#9BB8F0", image="favor_pessoa")
define favor_bento = Character(NOME_FAVOR_BENTO, color="#C6A0D7", image="favor_pessoa")
define favor_nina = Character(NOME_FAVOR_NINA, color="#D7B46A", image="favor_nina")
define favor_nair = Character(NOME_FAVOR_NAIR, color="#D7B46A", image="favor_nair")
define favor_lia = Character(NOME_FAVOR_LIA, color="#D7B46A", image="favor_lia")
define favor_guto = Character(NOME_FAVOR_GUTO, color="#9BB8F0", image="favor_guto")
define favor_celina = Character(NOME_FAVOR_CELINA, color="#C6A0D7")
define favor_ademar = Character(NOME_FAVOR_ADEMAR, color="#D7B46A", image="favor_ademar")
define favor_dora = Character(NOME_FAVOR_DORA, color="#9BB8F0", image="favor_dora")
define favor_iara = Character(NOME_FAVOR_IARA, color="#C6A0D7", image="favor_iara")

init -1 python:
    # (etapa, título, primeira semana, última semana, lugar, minutos, energia)
    _FAVOR_ETAPAS_HISTORIAS = {
        "copa_aterro": ("retorno", [
            ("combinar", _("O quarto time · combinar a copa"), 3, 4, "aterro", 30, 0),
            ("conferir", _("Duas partidas, um campo · conferir"), 4, 5, "aterro", 30, -1),
            ("remarcar", _("O aviso que chegou pela metade"), 6, 6, "aterro", 30, 0),
            ("retorno", _("Quem olhou antes de sair"), 7, 8, "aterro", 15, 0)]),
        "mostra": ("evento", [
            ("preparar", _("Preparar os três cartões"), 3, 3, "predio_projeto", 30, 0),
            ("evento", _("Participar da mostra"), 4, 4, "aceleradora", 60, -1),
            ("retorno", _("A pergunta que sobrou"), 5, 8, "predio_projeto", 15, 0),
            ("continuidade", _("Visita de montagem com Helena"), 6, 8, "aceleradora", 20, 0)]),
        "prova": ("retorno", [
            ("preparar", _("Estudo ou descanso antes da prova"), 3, 3, "predio_projeto", 30, 0),
            ("evento", _("Fazer a prova de consulta"), 4, 7, "predio_projeto", 60, -1),
            ("retorno", _("Receber a devolutiva"), 5, 8, "predio_projeto", 15, 0),
            ("continuidade", _("Rever um caso com Helena"), 6, 8, "predio_projeto", 30, 0)]),
        "concurso_joice": ("retorno", [
            ("preparar", _("Observar a peça em movimento"), 4, 5, "mercado", 45, -1),
            ("confirmar", _("Combinar a apresentação após a revisão"), 6, 6, "predio_projeto", 15, 0),
            ("evento", _("Acompanhar a apresentação da Joice"), 7, 7, "mercado", 60, -1),
            ("retorno", _("O que fica na pasta"), 8, 8, "predio_projeto", 15, 0),
            ("continuidade", _("Experimentar um retalho com Joice"), 8, 8, "mercado", 30, -1)]),
        "feira": ("preparar", [
            ("preparar", _("Passear entre as mesas da feira"), 7, 7, "praca_campus", 60, 0),
            ("retorno", _("Voltar à mesa de retirada"), 8, 8, "praca_campus", 15, 0)]),
        "jantar": ("preparar", [
            ("preparar", _("Preparar e dividir a refeição"), 3, 4, "republica", 60, -1),
            ("retorno", _("Voltar à cozinha"), 4, 8, "republica", 15, 0),
            ("continuidade", _("Planejar a prateleira compartilhada"), 5, 8, "republica", 15, 0)]),
        "cineclube": ("evento", [
            ("preparar", _("Conferir a cópia que chegou"), 5, 6, "cineclube", 45, 0),
            ("evento", _("Participar da sessão combinada"), 6, 7, "cineclube", 60, 0),
            ("retorno", _("Rever o programa no foyer"), 7, 8, "cineclube", 15, 0),
            ("continuidade", _("Conhecer a cabine com Celina"), 7, 8, "cineclube", 20, 0)]),
        "varal_chuva": ("preparar", [
            ("preparar", _("Montar a exposição coberta"), 5, 6, "aterro", 45, -1),
            ("retorno", _("Ver o abrigo depois da montagem"), 6, 8, "aterro", 15, 0),
            ("continuidade", _("Conversar sobre a impressão"), 7, 8, "aterro", 15, 0)]),
        "campus_avesso": ("selecionar", [
            ("preparar", _("Primeiro passeio de fotografias"), 4, 5, "predio_projeto", 30, 0),
            ("evento", _("Segundo passeio de fotografias"), 6, 6, "predio_projeto", 30, 0),
            ("selecionar", _("Montar e destinar a série"), 6, 6, "predio_projeto", 15, 0),
            ("retorno", _("Três lugares ocupados"), 7, 8, "predio_projeto", 15, 0),
            ("continuidade", _("Oficina de enquadramento"), 8, 8, "predio_projeto", 30, -1)]),
        "foto_joice": ("preparar", [
            ("preparar", _("Passeio e escolha do retrato"), 4, 7, "orla", 45, 0),
            ("retorno", _("Perto do copo de lápis"), 5, 8, "predio_projeto", 15, 0),
            ("continuidade", _("Um canto para a lembrança"), 6, 8, "predio_projeto", 15, 0)]),
        "portfolio": ("preparar", [
            ("preparar", _("Montar a abertura com Nara"), 3, 7, "galeria", 45, -1),
            ("retorno", _("Rever a placa da exposição"), 4, 8, "galeria", 15, 0),
            ("continuidade", _("Uma dobra na mesa de artistas"), 5, 8, "galeria", 30, -1)]),
        "catalogo": ("retorno", [
            ("preparar", _("Revisar o catálogo com Sérgio"), 3, 7, "galeria", 45, -1),
            ("retorno", _("Conferir a atualização de Sérgio"), 4, 8, "galeria", 15, 0),
            ("continuidade", _("Usar a bancada acompanhada"), 5, 8, "galeria", 30, -1)]),
        "academia": ("preparar", [
            ("preparar", _("Revisar a chegada com Antônio"), 3, 7, "academia", 45, -1),
            ("retorno", _("Conferir o quadro na recepção"), 4, 8, "academia", 15, 0),
            ("continuidade", _("Conhecer o grupo no estúdio"), 5, 8, "academia", 30, -1)]),
        "voluntariado": ("retorno", [
            ("preparar", _("Combinar a manhã de oficinas"), 4, 7, "pontes", 45, -1),
            ("retorno", _("Ouvir o que aconteceu no sábado"), 5, 8, "pontes", 30, 0),
            ("continuidade", _("Fazer um caderno com Aline"), 6, 8, "pontes", 45, -1)]),
        "animais": ("retorno", [
            ("preparar", _("Revisar a apresentação de Jujuba"), 4, 7, "pontes", 45, -1),
            ("retorno", _("Ouvir a pergunta que chegou"), 5, 8, "pontes", 15, 0),
            ("continuidade", _("Passeio acompanhado com Pingo"), 6, 8, "pontes", 20, -1)]),
        "versoes_joice": ("retorno", [
            ("preparar", _("O arquivo que encolheu"), 4, 7, "predio_projeto", 45, -1),
            ("retorno", _("A cópia volta quando precisa?"), 5, 8, "cafe_esquina", 30, 0),
            ("continuidade", _("Um recado para cada versão"), 6, 8, "casa_joice", 30, 0)]),
        "pagina_joice": ("robo", [
            ("preparar", _("Uma foto sem a sombra dela"), 3, 7, "predio_projeto", 30, -1),
            ("catalogo", _("Uma frase para cada desenho"), 4, 7, "cafe_esquina", 30, 0),
            ("cor", _("Que cor você daria?"), 5, 7, "casa_joice", 45, 0),
            ("bilhetes", _("Os pedidos em bilhetes"), 5, 8, "predio_projeto", 30, -1),
            ("painel", _("Um painel no lugar dos bilhetes"), 6, 8, "predio_projeto", 45, -1),
            ("robo", _("As regras do robô"), 7, 8, "casa_joice", 30, 0),
            ("continuidade", _("As tulipas de Bento"), 8, 8, "pontes", 20, 0)]),
        "conta_sopa": ("retorno", [
            ("preparar", _("A quinta da sopa dá prejuízo"), 4, 7, "republica", 45, -1),
            ("retorno", _("Sessenta reais por extenso"), 5, 8, "republica", 30, 0),
            ("continuidade", _("Quem avisa até terça"), 6, 8, "republica", 15, 0)]),
        "camisas": ("retorno", [
            ("preparar", _("Nove pessoas, oito camisas"), 4, 7, "mercado", 45, -1),
            ("retorno", _("Quem fica com a 10"), 5, 8, "aterro", 30, 0),
            ("continuidade", _("A camisa que sobrou"), 6, 8, "mercado", 15, 0)]),
        "plaquinha": ("retorno", [
            ("preparar", _("O que cabe na coleira"), 4, 7, "pontes", 45, -1),
            ("retorno", _("Perdido de mentira"), 5, 8, "pontes", 30, 0),
            ("continuidade", _("Uma ligação de verdade"), 6, 8, "pontes", 15, 0)]),
        "robo": ("retorno", [
            ("preparar", _("Um jogo no chão da sala"), 3, 8, "pontes", 30, 0),
            ("retorno", _("O robô sobe a ladeira"), 4, 8, "pontes", 30, 0),
            ("continuidade", _("Um bilhete no mural"), 5, 8, "pontes", 0, 0)]),
    }
    FAVORES_HISTORIAS = {}
    for _fh_id, (_fh_conclusao, _fh_etapas) in _FAVOR_ETAPAS_HISTORIAS.items():
        FAVORES_HISTORIAS[_fh_id] = {
            "label": "favor_historia_" + _fh_id, "conclusao": _fh_conclusao,
            "etapas": [dict(zip(("id", "titulo", "semana_min", "semana_max", "lugar", "minutos", "energia"), e)) for e in _fh_etapas],
        }

init python:
    # IDs consumidos pelas narrativas; o núcleo decide posse, lugar e devolução.
    FAVORES_HISTORIAS_ITENS = {
        "copa_casos": {"nome": _("Casos que a tabela aprendeu"), "tipo": "documento", "asset": None},
        "copa_cartao": {"nome": _("Cartão da Copa do Aterro"), "tipo": "proprio", "asset": "copa_cartao"},
        "cartoes_mostra": {"nome": _("Três cartões da mostra"), "tipo": "proprio", "asset": "cartoes_mostra"},
        "passe_colaborador": {"nome": _("Passe da edição da mostra"), "tipo": "proprio", "asset": "passe_colaborador"},
        "folha_prova": {"nome": _("Folha corrigida da optativa"), "tipo": "documento", "asset": "folha_prova", "pasta": "artefatos"},
        "amostra_tecido": {"nome": _("Amostra da peça da Joice"), "tipo": "proprio", "asset": "amostra_tecido"},
        "feira_luminaria": {"nome": _("Luminária de Nair"), "tipo": "emprestimo", "asset": "feira_luminaria"},
        "feira_caixa_costura": {"nome": _("Caixa de costura trocada na feira"), "tipo": "proprio", "asset": "feira_caixa_costura"},
        "feira_porta_retrato": {"nome": _("Porta-retrato restaurado"), "tipo": "proprio", "asset": "feira_porta_retrato"},
        "feira_desenho": {"nome": _("Desenho da curva da luminária"), "tipo": "documento", "asset": None},
        "feira_receita": {"nome": _("Receita de Nair, com lacuna anotada"), "tipo": "documento", "asset": None},
        "jantar_receita": {"nome": _("Receita da refeição compartilhada"), "tipo": "documento", "asset": "jantar_receita", "pasta": "artefatos"},
        "jantar_panela_funda": {"nome": _("Panela do colega"), "tipo": "emprestimo", "asset": "jantar_panela_funda"},
        "cine_cartao_programa": {"nome": _("Cartão e programa da sessão"), "tipo": "proprio", "asset": "cine_cartao_programa"},
        "varal_impressao": {"nome": _("Impressão da janela da tarde · Iara"), "tipo": "proprio", "asset": "varal_impressoes", "pasta": "artefatos"},
        "campus_suporte_fotos": {"nome": _("Suporte de papel para três imagens"), "tipo": "proprio", "asset": "campus_suporte_fotos"},
        "campus_camera": {"nome": _("Câmera da oficina do campus"), "tipo": "emprestimo", "asset": "campus_camera"},
        "convite_desenho": {"nome": _("Desenho que Joice fez de vocês"), "tipo": "proprio", "asset": "convite_desenho"},
        "foto_joice_moldura": {"nome": _("Moldura com retrato privado autorizado"), "tipo": "proprio", "asset": "foto_joice_moldura"},
        "foto_joice_bilhete": {"nome": _("Bilhete da Joice sobre o passeio"), "tipo": "proprio", "asset": "foto_joice_bilhete"},
        "jardim_tigela": {"nome": _("Tigela para entregar no jardim"), "tipo": "transferencia", "asset": "jardim_tigela"},
        "nara_zine": {"nome": _("As casas acordadas · exemplar de Nara"), "tipo": "proprio", "asset": "nara_zine"},
        "sergio_folha_catalogo": {"nome": _("Catálogo anotado de Sérgio"), "tipo": "documento", "asset": "sergio_folha_catalogo", "pasta": "artefatos"},
        "academia_cartao": {"nome": _("Cartão do grupo Passo Livre"), "tipo": "proprio", "asset": "academia_cartao"},
        "pontes_chave": {"nome": _("Chave da sessão na sala de fazer"), "tipo": "emprestimo", "asset": "pontes_chave_gancho"},
        "pontes_caderno": {"nome": _("Caderno feito no Centro Pontes"), "tipo": "proprio", "asset": "pontes_caderno_amarelo"},
        "bento_caderno_campo": {"nome": _("Caderno de campo do Pátio Animal"), "tipo": "proprio", "asset": "bento_caderno_campo"},
        "versoes_etiqueta": {"nome": _("Etiqueta bordada por Joice"), "tipo": "proprio", "asset": "versoes_etiqueta"},
        "pagina_peca": {"nome": _("Peça que você coloriu no ateliê da Joice"), "tipo": "proprio", "asset": None},
        "guto_conta_lapis": {"nome": _("Conta a lápis da sopa"), "tipo": "proprio", "asset": "guto_conta_lapis"},
        "danilo_etiqueta_a0": {"nome": _("Etiqueta A0 do time"), "tipo": "proprio", "asset": "danilo_etiqueta_a0"},
        "bento_plaquinha_teste": {"nome": _("Chaveiro da primeira plaquinha"), "tipo": "proprio", "asset": "bento_plaquinha_teste"},
    }

    FAVOR_CAMPUS_QUADROS = {
        "banco": (_("Banco reparado"), _("Uma emenda mantém o assento inteiro, vista entre duas plantas.")),
        "corrimao": (_("Corrimão"), _("Marcas de mãos no apoio da passagem.")),
        "sala": (_("Sala aberta"), _("Porta aberta e uma cadeira disponível, na luz do bloco vivido.")),
        "silencio": (_("Silêncio"), _("A placa e o carrinho refletido, sem pessoa identificável.")),
        "cadeiras": (_("Cadeiras"), _("Uma fileira inteira diante de uma parede vazia.")),
        "cartaz": (_("Cartaz"), _("O papel torto entre linhas retas.")),
        "janelas": (_("Janelas"), _("Uma persiana pela metade quebra a repetição.")),
        "sombra": (_("Sombra"), _("A palmeira desenha uma curva na parede.")),
        "reflexo": (_("Reflexo"), _("O corredor refletido, sem terceiros identificáveis.")),
    }

    def favor_historia_valor(favor_id, chave, padrao=None):
        return favor_estado(favor_id).get("escolhas", {}).get(chave, padrao)

    def favor_historia_asset(nome, tipo="objetos"):
        if nome in FAVORES_ASSET_COMPOSTOS:
            return favor_asset_composto(nome)
        if nome == "cartoes_mostra":
            cartoes = tuple("images/favores/objetos/cartoes_mostra_" + cor + ".png" for cor in ("petroleo", "amarelo", "branco"))
            return cartoes if all(renpy.loadable(c) for c in cartoes) else None
        if nome == "peca_cadeira":
            nome = "peca_cadeira_original"
        caminho = "images/favores/{}/{}.png".format(tipo, nome)
        return caminho if renpy.loadable(caminho) else None

    def favor_historia_pessoa(nome, expressao="neutral", lugar=None):
        # Conceitos de documentação não substituem sprites produzidos.
        caminho = "images/characters/{}/{}.png".format(nome, expressao)
        if lugar:
            # A cena escolheu onde a pessoa está (planos_pessoa) e cuida dos objetos em volta.
            config.show("favor_pessoa", what=rosto_vivo(caminho, "favor_pessoa", "favor_" + nome), at_list=[lugar])
            return
        renpy.hide("favor_pessoa")
        renpy.hide("favor_banco")
        if nome == "malu" and expressao.startswith("retorno_"):
            banco = "images/favores/objetos/academia_banco.png"
            if renpy.loadable(caminho) and renpy.loadable(banco):
                renpy.show("favor_banco", what=Image(banco), at_list=[favor_banco_pose], zorder=0)
                config.show("favor_pessoa", what=rosto_vivo(caminho, "favor_pessoa", "favor_" + nome), at_list=[favor_malu_sentado], zorder=1)
                return
            caminho = "images/characters/malu/neutral.png"
        if renpy.loadable(caminho):
            posicao = left_zoom if nome == "helena" and renpy.showing("bg mostra_auditorio") else right_zoom
            config.show("favor_pessoa", what=rosto_vivo(caminho, "favor_pessoa", "favor_" + nome), at_list=[posicao])

    def favor_nome_gato_validar(texto):
        return " ".join(str(texto).split())[:24].strip()

    def favor_prova_nota(primeira, segunda):
        return {"registro_verificacao": 4, "registro": 2, "aparencia": 0}.get(primeira, 0) + (6 if segunda in ("ambiguidade", "hipotese") else 0)

    def favor_historia_recordacao(favor_id):
        """Texto de fechamento; consultas não realizam nenhuma etapa."""
        if not favor_estado(favor_id).get("concluido"):
            return ""
        escolhas = favor_estado(favor_id).get("escolhas", {})
        if favor_id == "mostra":
            formato = {"mesa": _("o semicírculo em volta da mesa"), "seta": _("a seta grande"), "dupla": _("os dois lugares de fala")}.get(escolhas.get("formato"), _("a composição apresentada"))
            return __("No mural da Maré dá para ver {formato} e os créditos do grupo. Ainda falta decidir se dá para fazer a devolução em outra sala.").format(formato=__(formato))
        if favor_id == "prova":
            return _("Helena conservou sua primeira resposta ao lado dos comentários. A optativa terminou sem substituir a avaliação do estágio.")
        if favor_id == "concurso_joice":
            if escolhas.get("modalidade") == "aberta":
                return _("Joice guardou os dois desenhos e a ficha da mostra aberta, sem classificação de júri. A peça continua dela.")
            return _("Joice guardou os comentários e a peça simplificada. Mesmo sem ganhar um prêmio, quis comemorar os estudos que fez até chegar àquela versão.")
        if favor_id == "feira":
            if escolhas.get("escolha") == "luminaria" and not escolhas.get("luminaria_devolvida"):
                return _("A visita à feira terminou, mas a luminária continua sendo empréstimo de Nair. A entrega ainda está pendente.")
            if escolhas.get("luminaria_devolvida"):
                return _("A luminária voltou à mesa de Nair. A lembrança do canto iluminado ficou com você.")
            return _("Da feira você trouxe o que combinou na troca ou a ideia que anotou no papel. As outras peças que você parou para olhar ficaram lá na mesa da feira.")
        if favor_id == "jantar":
            if escolhas.get("panela") == "emprestada":
                return _("A refeição aconteceu e Lia sentou com o grupo. A panela do colega ainda tem devolução pendente.")
            return _("O bilhete da cozinha registra as contribuições confirmadas. Lia também sentou para comer; o combinado não ficou todo nas mãos dela.")
        if favor_id == "cineclube":
            filmes_vistos = [titulo for fid, titulo in (("mare_estrelas", _("Maré de Estrelas")), ("ponte_nuvens", _("A Ponte das Nuvens")), ("cidade_orbital", _("Cidade Orbital"))) if escolhas.get(fid + "_assistido")]
            if filmes_vistos:
                return _("Sessões alternativas assistidas até o fim: ") + ", ".join(filmes_vistos) + _(". O programa original continua registrado; a cópia longa de Quando a rua acorda permanece indisponível.")
            if escolhas.get("formato") == "roda":
                return _("O cartaz do cineclube registra a roda realizada. A exibição longa continua sem confirmação; ninguém a marcou como assistida.")
            return _("O programa do cineclube conserva a duração e os créditos da sessão que vocês realmente fizeram.")
        if favor_id == "varal_chuva":
            if escolhas.get("composicao") == "segunda_etapa":
                return _("No abrigo, vocês montaram o que dava para mostrar naquele dia. Ainda não ficou marcada a segunda etapa da série das três janelas.")
            return _("O abrigo ficou com passagem livre e a composição combinada com as autoras. Iara continuou decidindo como mostrar suas janelas.")
        if favor_id == "campus_avesso":
            if escolhas.get("destino") == "descartado":
                return _("As fotografias foram descartadas. O banco reparado ficou na lembrança dos dois passeios, sem cópias escondidas.")
            if escolhas.get("destino") == "privado":
                return _("A série do campus ficou no álbum privado, na ordem escolhida. Não apareceu num mural que vocês não autorizaram.")
            return _("A série do campus teve a ordem e os créditos escolhidos. Participar não trouxe um prêmio automático.")
        if favor_id == "foto_joice":
            if escolhas.get("versao") == "descartada":
                return _("A moldura da Joice ficou vazia por escolha dela. O passeio continuou sendo uma boa tarde, sem retrato guardado.")
            if not escolhas.get("copia"):
                return _("Joice ficou com o retrato que escolheu. Você conservou a lembrança do passeio, sem uma cópia da fotografia.")
            return _("O retrato escolhido por Joice permaneceu privado, como vocês combinaram. A fotografia não precisou virar apresentação de trabalho.")
        if favor_id == "copa_aterro":
            return _("A revisão da copa conservou o antes, o depois e quem conferiu cada parte. O relato não atribui um resultado esportivo a você.")
        if favor_id == "portfolio":
            return (_("Na galeria, a janela apresenta as histórias de Nara antes da seção de encomendas.") if escolhas.get("abertura") == "tema" else _("Na galeria, as duas impressões abrem a conversa sobre o processo de Nara. A primeira tentativa continua tendo lugar."))
        if favor_id == "catalogo":
            return _("Sérgio atualizou o catálogo sozinho quando a luminária saiu. Quem consulta a página agora vê que a peça já não está no balcão.")
        if favor_id == "academia":
            if escolhas.get("visita"):
                return _("Antônio reconhece sua visita ao grupo. O cartão só ganhou marca depois de você comparecer, se aceitou guardá-lo.")
            return _("Quadro e página da academia dizem que a chegada precisa de confirmação. Um pedido recebido continua diferente de uma vaga.")
        if favor_id == "voluntariado":
            return _("Aline contou como foi o sábado. No mural dá para ver o que a turma fez de manhã e o que ficou para combinar. Você ouviu o relato, mas não participou da oficina.")
        if favor_id == "animais":
            return _("O cartaz de Jujuba conserva a pergunta ainda aberta. Pingo continua vivendo com Bento; a conversa não virou adoção nem prêmio.")
        if favor_id == "pagina_joice":
            return _("A página da Joice continua no ar, com o nome dela em cada desenho. Os pedidos chegam pelo painel, o robô responde o que é fácil, e ela voltou a ter tempo para pintar.")
        if favor_id == "versoes_joice":
            return _("Joice guardou o desenho inteiro, o pequeno e o primeiro de todos. A cópia de segurança passou no teste de voltar, e agora ela repete o teste sem esperar um susto.")
        if favor_id == "conta_sopa":
            return _("A quinta da sopa continua. Quando alguém muda a planilha, Guto refaz aquele primeiro mês do papel antes de confiar no total.")
        if favor_id == "camisas":
            return _("As camisas das Amendoeiras têm códigos que ninguém vê. Danilo joga com a 23 e diz a quem pergunta que é metade de dez, arredondada com boa vontade.")
        if favor_id == "plaquinha":
            return _("Pingo continua com a plaquinha virada para fora. Na geladeira de Bento há três nomes, e um deles é o seu.")
        if favor_id == "robo":
            troca = ladeira_lembranca(4).get("troca")
            if troca == "peças":
                return _("No jogo da Yasmin e do Samuel, é só cair na estrela que as tampinhas trocam de mão.")
            if troca == "lugares":
                return _("No jogo da Yasmin e do Samuel, quem cai na estrela muda de lugar e deixa a tampinha onde estava.")
            return _("A tira da Yasmin já roda sem você. Outra pessoa fica no xis, e o cartão que não funciona ela mesma troca.")
        if favor_id == "convite_joice":
            return (_("Você e Joice começaram a namorar. O desenho que ela fez de vocês ainda tem uma linha torta, e ela não deixa consertar.") if namorando()
                    else _("Você e Joice saíram juntos e escolheram continuar amigos, sem sumir."))
        return ""
