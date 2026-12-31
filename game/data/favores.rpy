# O catálogo identifica os roteiros; só um aceite em cena o revela na partida.
init -2 python:
    FAVORES = {
        "copa_aterro": {"titulo": _("A tabela também joga"), "icone": "gui/favores/copa_aterro.svg", "alt": _("Calendário com dois horários deslocados"), "resumo": _("Revisar inscrições, horários e avisos da copa com Tomás, Danilo e Renato.")},
        "mostra": {"titulo": _("Mostra dos três minutos"), "icone": "gui/favores/mostra.svg", "alt": _("Três cartões sobrepostos"), "resumo": _("Preparar uma pequena apresentação com espaço para uma dúvida.")},
        "prova": {"titulo": _("Prova de consulta"), "icone": "gui/favores/prova.svg", "alt": _("Folha dobrada com anotações a lápis"), "resumo": _("Estudar junto e participar da avaliação com consulta.")},
        "concurso_joice": {"titulo": _("Bonita quando se move"), "icone": "gui/favores/concurso_joice.svg", "alt": _("Carretel coral com uma ponta de linha solta"), "resumo": _("Ajudar Joice a anotar os movimentos que ela quer observar na peça.")},
        "feira": {"titulo": _("Feira das coisas que ainda servem"), "icone": "gui/favores/feira.svg", "alt": _("Caixa aberta com duas abas"), "resumo": _("Passear entre objetos e histórias na Praça das Palmeiras.")},
        "jantar": {"titulo": _("Jantar para sete, panelas para três"), "icone": "gui/favores/jantar.svg", "alt": _("Panela com duas alças e tampa levantada"), "resumo": _("Combinar uma refeição que também deixe quem cozinha sentar.")},
        "cineclube": {"titulo": _("O filme que termina antes da hora"), "icone": "gui/favores/cineclube.svg", "alt": _("Quadro de filme com bordas perfuradas"), "resumo": _("Acompanhar a preparação de uma sessão de bairro.")},
        "varal_chuva": {"titulo": _("O varal depois da chuva"), "icone": "gui/favores/varal_chuva.svg", "alt": _("Prendedor de madeira com mola aparente"), "resumo": _("Ajudar a reorganizar a exposição no abrigo do parque.")},
        "campus_avesso": {"titulo": _("Campus pelo avesso"), "icone": "gui/favores/campus_avesso.svg", "alt": _("Três fotografias em leque presas por um clipe"), "resumo": _("Contar um passeio pelo campus em três imagens.")},
        "foto_joice": {"titulo": _("Uma foto só minha"), "icone": "gui/favores/foto_joice.svg", "alt": _("Moldura azul com fita no canto"), "resumo": _("Passear com Joice e ajudá-la a escolher uma lembrança sua.")},
        "portfolio": {"titulo": _("Uma vitrine, duas histórias"), "icone": "gui/favores/portfolio.svg", "alt": _("Duas páginas abertas de um zine"), "resumo": _("Revisar com Nara a apresentação dos seus trabalhos.")},
        "catalogo": {"titulo": _("O catálogo que ficou grande demais"), "icone": "gui/favores/catalogo.svg", "alt": _("Etiqueta de papel com furo e cordão"), "resumo": _("Experimentar com Sérgio uma apresentação menor da loja.")},
        "academia": {"titulo": _("Tem lugar para mim nessa aula?"), "icone": "gui/favores/academia.svg", "alt": _("Banco de apoio com assento largo"), "resumo": _("Revisar com Antônio as informações para escolher uma aula.")},
        "voluntariado": {"titulo": _("Sábado não tem gente infinita"), "icone": "gui/favores/voluntariado.svg", "alt": _("Mesa comunitária com três assentos"), "resumo": _("Ajudar Aline a combinar uma atividade com quem pode participar.")},
        "animais": {"titulo": _("Conhecer antes de levar"), "icone": "gui/favores/animais.svg", "alt": _("Tigela com uma pequena onda de água"), "resumo": _("Revisar com Bento uma apresentação para conhecer Jujuba.")},
        "versoes_joice": {"titulo": _("Final, agora vai"), "icone": "gui/favores/versoes_joice.svg", "alt": _("Três folhas empilhadas com uma seta de voltar"), "resumo": _("Ajudar Joice a recuperar um desenho e a confiar na cópia de segurança.")},
        "pagina_joice": {"titulo": _("Uma página para os desenhos"), "icone": "gui/favores/pagina_joice.svg", "alt": _("Uma página aberta com uma flor desenhada"), "resumo": _("Ajudar Joice a mostrar os desenhos numa página, com o nome dela, e a cuidar dos primeiros pedidos.")},
        "conta_sopa": {"titulo": _("A conta que não fecha"), "icone": "gui/favores/conta_sopa.svg", "alt": _("Tigela de sopa com um sinal de igual"), "resumo": _("Descobrir com Guto por que a sopa de quinta sempre sai do bolso dele.")},
        "camisas": {"titulo": _("Dois camisas 10"), "icone": "gui/favores/camisas.svg", "alt": _("Duas camisas de time sobrepostas"), "resumo": _("Ajudar Danilo a fechar a lista de uniformes do time.")},
        "plaquinha": {"titulo": _("A plaquinha do Pingo"), "icone": "gui/favores/plaquinha.svg", "alt": _("Medalha redonda presa a uma coleira"), "resumo": _("Escolher com Bento o que a plaquinha do Pingo precisa dizer.")},
        "robo": {"titulo": _("O robô sou eu"), "icone": "gui/favores/robo.svg", "alt": _("Seta de fita sobre um quadriculado"), "resumo": _("Fazer ao pé da letra o jogo que Yasmin escreveu para o chão da sala.")},
        # Fora do mapa (FAVORES_ORDEM): é combinado pelo celular. Ver logic/namoro.rpy.
        "convite_joice": {"titulo": _("Um convite"), "icone": "gui/favores/convite_joice.svg",
            "alt": _("Dois copos de café com um coração no vapor"), "resumo": _("Um encontro com Joice, marcado pelo celular, do jeito de vocês.")},
    }
