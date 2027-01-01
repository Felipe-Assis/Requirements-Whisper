# CGs da onda 1: 17 PNGs opacos, um por arquivo em images/cgs/<id>.png.
# Fichas e prompts em docs/design/cgs-producao-onda1.md; decisões em
# docs/design/cgs-decisoes-producao.md; inserção em docs/design/cgs-integracao.md.
# Os bytes dos PNGs ficam como o gerador entregou: o motor encaixa na tela
# (fit "cover"), sem redimensionar o arquivo.

init -2 python:
    # "momento": onde a CG entra (rótulo verificado no roteiro).
    # "ocultar": telas interativas que ficariam acima da CG e voltam na saída.
    # "noite": escurece à noite, como os fundos dos favores (sem arte própria).
    # "monitor": só C1. Retângulo 3:2 do artefato, em pixels da imagem nativa
    #            (x, y, largura, altura, largura_nativa, altura_nativa). O artefato
    #            original do SGC é desenhado ali sem deformar, sem texto gerado.
    #            Medido pelo produtor (docs/arte/cgs-gerados/startup-corporativo.json);
    #            a área interna do monitor, com as faixas cinza, é 895,174 670x362.
    CGS = {
        "t1": {"momento": "scene_1_quarto", "ocultar": ["quarto_ambiente"]},
        "s1": {"momento": "scene_2_escritorio"},
        "s4": {"momento": "scene_15_aniversario_surpresa"},
        "s6": {"momento": "scene_21_avaliacao_final"},
        "u1": {"momento": "st_01_chegada"},
        "u2": {"momento": "st_05_entrevista"},
        "u5": {"momento": "st_18_lancamento"},
        "u6": {"momento": "st_16b_duas_noites"},
        "j11": {"momento": "cartaz_sopa"},
        "j11_rafa": {"momento": "cartaz_sopa"},
        "j11_lia": {"momento": "cartaz_sopa"},
        "j11_rafa_lia": {"momento": "cartaz_sopa"},
        "c1": {"momento": "co_01_chegada", "monitor": (960, 176, 540, 360, 1672, 941),
               "artefato": "images/artifacts/co_sgc_legado.png"},
        "c2": {"momento": "co_14_comemoracao"},
        "c3": {"momento": "co_18_implantacao_avaliacao"},
        "c4": {"momento": "co_16b_incidente"},
        "j1_seco": {"noite": True, "momento": "favor_jardim_joice"},
        "j1_chuva": {"noite": True, "momento": "favor_jardim_joice"},
        "j2_orla": {"noite": True, "momento": "favor_historia_foto_joice"},
        "j2_cafe": {"momento": "favor_historia_foto_joice"},
        "j2_cafe_noite": {"momento": "favor_historia_foto_joice"},
        "j2_cafe_seco": {"momento": "favor_historia_foto_joice"},
        "j2_cafe_seco_noite": {"momento": "favor_historia_foto_joice"},
        "j3": {"momento": "favor_historia_concurso_joice"},
        "j5_casa": {"noite": True, "momento": "joice_semana_8"},
        "j5_campus": {"noite": True, "momento": "joice_semana_8"},
        "j6_campus": {"momento": "joice_semana_1"},
        "j7_casual_preto": {"momento": "joice_semana_2"},
        "j8_chuva": {"momento": "joice_semana_5"},
        "j9_casa": {"momento": "joice_semana_6"},
        "j9_casa_noite": {"momento": "joice_semana_6"},
        "j10_praia": {"momento": "joice_semana_7"},
    }

    CGS.update({
        "copa_aterro_revisao": {"momento": "copa_encontro_remarcar"},
        "copa_aterro_revisao_noite": {"momento": "copa_encontro_remarcar"},
        "favor_mostra": {"momento": "favor_historia_mostra"},
        "favor_cineclube": {"momento": "favor_historia_cineclube"},
        "favor_portfolio": {"momento": "favor_historia_portfolio"},
        "favor_catalogo": {"momento": "favor_historia_catalogo"},
        "favor_academia": {"momento": "favor_historia_academia"},
        "favor_voluntariado": {"momento": "favor_historia_voluntariado"},
        "favor_animais": {"momento": "favor_historia_animais"},
        "favor_prova": {"momento": "favor_historia_prova"},
        "favor_feira": {"momento": "favor_historia_feira"},
        "favor_feira_noite": {"momento": "favor_historia_feira"},
        "favor_jantar": {"momento": "favor_historia_jantar"},
        "favor_varal_chuva": {"momento": "favor_historia_varal_chuva"},
        "favor_varal_chuva_noite": {"momento": "favor_historia_varal_chuva"},
        "favor_campus_avesso": {"momento": "favor_historia_campus_avesso"},
        "favor_conta_sopa": {"momento": "favor_conta_sopa_procurar"},
        "favor_conta_sopa_noite": {"momento": "favor_conta_sopa_procurar"},
        "favor_conta_sopa_joice": {"momento": "favor_conta_sopa_procurar"},
        "favor_conta_sopa_joice_noite": {"momento": "favor_conta_sopa_procurar"},
        "favor_camisas": {"momento": "favor_camisas_procurar"},
        "favor_camisas_noite": {"momento": "favor_camisas_procurar"},
        "favor_plaquinha": {"momento": "favor_plaquinha_procurar"},
        "favor_plaquinha_noite": {"momento": "favor_plaquinha_procurar"},
        "encontro_sonia": {"momento": "encontro_sonia"},
        "st_vinicius_palco": {"momento": "evolucao_vinicius_palco"},
        # Um convite (story/favores/22_um_convite.rpy) e o desfecho (story/epilogue/desfecho.rpy).
        "encontro_praca": {"momento": "encontro_joice"},
        "encontro_orla": {"momento": "encontro_joice"},
        "encontro_orla_noite": {"momento": "encontro_joice"},
        "encontro_cinema": {"momento": "encontro_joice"},
        "encontro_mostra": {"momento": "encontro_joice"},
        # Os outros looks de Joice (ENCONTRO_LOOKS, em data/namoro.rpy). Sem sufixo: amarelo, e rosa no cinema.
        "encontro_praca_preto": {"momento": "encontro_joice"},
        "encontro_praca_rosa": {"momento": "encontro_joice"},
        "encontro_praca_vermelho": {"momento": "encontro_joice"},
        "encontro_praca_azul": {"momento": "encontro_joice"},
        "encontro_praca_marrom": {"momento": "encontro_joice"},
        "encontro_orla_preto": {"momento": "encontro_joice"},
        "encontro_orla_rosa": {"momento": "encontro_joice"},
        "encontro_orla_vermelho": {"momento": "encontro_joice"},
        "encontro_orla_azul": {"momento": "encontro_joice"},
        "encontro_orla_marrom": {"momento": "encontro_joice"},
        "encontro_orla_noite_preto": {"momento": "encontro_joice"},
        "encontro_orla_noite_rosa": {"momento": "encontro_joice"},
        "encontro_orla_noite_vermelho": {"momento": "encontro_joice"},
        "encontro_orla_noite_azul": {"momento": "encontro_joice"},
        "encontro_orla_noite_marrom": {"momento": "encontro_joice"},
        "encontro_cinema_preto": {"momento": "encontro_joice"},
        "encontro_cinema_amarelo": {"momento": "encontro_joice"},
        "encontro_cinema_vermelho": {"momento": "encontro_joice"},
        "encontro_cinema_azul": {"momento": "encontro_joice"},
        "encontro_cinema_marrom": {"momento": "encontro_joice"},
        "encontro_casa_preto": {"momento": "encontro_joice"},
        "encontro_casa_amarelo": {"momento": "encontro_joice"},
        "encontro_casa_rosa": {"momento": "encontro_joice"},
        "encontro_casa_vermelho": {"momento": "encontro_joice"},
        "encontro_casa_azul": {"momento": "encontro_joice"},
        "encontro_casa_marrom": {"momento": "encontro_joice"},
        "encontro_mostra_preto": {"momento": "encontro_joice"},
        "encontro_mostra_rosa": {"momento": "encontro_joice"},
        "encontro_mostra_vermelho": {"momento": "encontro_joice"},
        "encontro_mostra_azul": {"momento": "encontro_joice"},
        "encontro_mostra_marrom": {"momento": "encontro_joice"},
        "encontro_sim": {"momento": "encontro_sim"},
        "encontro_sim_cinema": {"momento": "encontro_sim"},
        "encontro_sim_preto": {"momento": "encontro_sim"},
        "encontro_sim_vermelho": {"momento": "encontro_sim"},
        "encontro_sim_azul": {"momento": "encontro_sim"},
        "encontro_sim_marrom": {"momento": "encontro_sim"},
        # O beijo no ponto: "entrada" abre a ilustração mais devagar, em segundos.
        "beijo_passeio": {"momento": "encontro_ponto", "entrada": 0.9},
        "beijo_passeio_abertos": {"momento": "encontro_ponto"},
        "beijo_cinema": {"momento": "encontro_ponto", "entrada": 0.9},
        "beijo_cinema_abertos": {"momento": "encontro_ponto"},
        "beijo_preto": {"momento": "encontro_ponto", "entrada": 0.9},
        "beijo_preto_abertos": {"momento": "encontro_ponto"},
        "beijo_vermelho": {"momento": "encontro_ponto", "entrada": 0.9},
        "beijo_vermelho_abertos": {"momento": "encontro_ponto"},
        "beijo_azul": {"momento": "encontro_ponto", "entrada": 0.9},
        "beijo_marrom": {"momento": "encontro_ponto", "entrada": 0.9},
        "beijo_azul_abertos": {"momento": "encontro_ponto"},
        "beijo_marrom_abertos": {"momento": "encontro_ponto"},
        "final_equipe_saude": {"momento": "finais_desfecho"},
        "final_equipe_startup": {"momento": "finais_desfecho"},
        "final_equipe_corporativo": {"momento": "finais_desfecho"},
        "final_despedida": {"momento": "finais_desfecho"},
        "final_joice": {"momento": "finais_fim_de_tarde"},
        "final_turma": {"momento": "finais_fim_de_tarde"},
    })

    for _cid, _dados in CGS.items():
        _dados.setdefault("ocultar", [])
        _dados.setdefault("noite", False)
        _dados["arquivo"] = "images/cgs/%s.png" % _cid

    def cg_cobrir(arquivo):
        # Mesmo papel do bg_cobrir: a imagem cobre a tela inteira, centralizada.
        return Transform(arquivo, fit="cover", xysize=(config.screen_width, config.screen_height))

    def cg_que_chega(cid, movimento):
        # Com movimento reduzido, a mesma imagem fica parada.
        imagem = cg_cobrir(CGS[cid]["arquivo"])
        return ConditionSwitch("persistent.vida_movimento", At(imagem, movimento), "True", imagem)

    def cg_composta(cid):
        # C1: a CG com o artefato original do SGC dentro do retângulo do monitor.
        # A base usa fit "cover" (escala uniforme, corte centralizado); o retângulo
        # sofre a mesma conta, e o artefato (3:2, como o retângulo) entra com
        # fit "contain", então não deforma.
        dados = CGS[cid]
        if dados["monitor"] is None:
            return cg_cobrir(dados["arquivo"])
        x, y, w, h, nativa_l, nativa_a = dados["monitor"]
        larg, alt = config.screen_width, config.screen_height
        escala = max(larg / nativa_l, alt / nativa_a)
        corte_x = (nativa_l * escala - larg) / 2
        corte_y = (nativa_a * escala - alt) / 2
        return Fixed(
            cg_cobrir(dados["arquivo"]),
            Transform(dados["artefato"], fit="contain",
                      xysize=(round(w * escala), round(h * escala)),
                      xpos=round(x * escala - corte_x), ypos=round(y * escala - corte_y)),
            xysize=(larg, alt))

# Termina antes de o texto voltar, para o quadro seguinte começar no mesmo tamanho.
transform cg_aproxima:
    subpixel True
    align (0.5, 0.5) zoom 1.0
    ease 4.0 zoom 1.04

transform cg_perto:
    align (0.5, 0.5) zoom 1.04

image cg_copa_aterro_revisao = cg_cobrir(CGS["copa_aterro_revisao"]["arquivo"])
image cg_copa_aterro_revisao_noite = cg_cobrir(CGS["copa_aterro_revisao_noite"]["arquivo"])

image cg_t1 = cg_cobrir(CGS["t1"]["arquivo"])
image cg_s1 = cg_cobrir(CGS["s1"]["arquivo"])
image cg_s4 = cg_cobrir(CGS["s4"]["arquivo"])
image cg_s6 = cg_cobrir(CGS["s6"]["arquivo"])
image cg_u1 = cg_cobrir(CGS["u1"]["arquivo"])
image cg_u2 = cg_cobrir(CGS["u2"]["arquivo"])
image cg_u5 = cg_cobrir(CGS["u5"]["arquivo"])
image cg_c2 = cg_cobrir(CGS["c2"]["arquivo"])
image cg_c3 = cg_cobrir(CGS["c3"]["arquivo"])
image cg_c4 = cg_cobrir(CGS["c4"]["arquivo"])
image cg_u6 = cg_cobrir(CGS["u6"]["arquivo"])
image cg_j11 = cg_cobrir(CGS["j11"]["arquivo"])
image cg_j11_rafa = cg_cobrir(CGS["j11_rafa"]["arquivo"])
image cg_j11_lia = cg_cobrir(CGS["j11_lia"]["arquivo"])
image cg_j11_rafa_lia = cg_cobrir(CGS["j11_rafa_lia"]["arquivo"])
image cg_j1_seco = cg_cobrir(CGS["j1_seco"]["arquivo"])
image cg_j1_chuva = cg_cobrir(CGS["j1_chuva"]["arquivo"])
image cg_j2_orla = cg_cobrir(CGS["j2_orla"]["arquivo"])
image cg_j2_cafe = cg_cobrir(CGS["j2_cafe"]["arquivo"])
image cg_j2_cafe_noite = cg_cobrir(CGS["j2_cafe_noite"]["arquivo"])
image cg_j2_cafe_seco = cg_cobrir(CGS["j2_cafe_seco"]["arquivo"])
image cg_j2_cafe_seco_noite = cg_cobrir(CGS["j2_cafe_seco_noite"]["arquivo"])
image cg_j3 = cg_cobrir(CGS["j3"]["arquivo"])
image cg_j5_casa = cg_cobrir(CGS["j5_casa"]["arquivo"])
image cg_j5_campus = cg_cobrir(CGS["j5_campus"]["arquivo"])
image cg_c1 = cg_composta("c1")
image cg_j6_campus = cg_cobrir(CGS["j6_campus"]["arquivo"])
image cg_j7_casual_preto = cg_cobrir(CGS["j7_casual_preto"]["arquivo"])
image cg_j8_chuva = cg_cobrir(CGS["j8_chuva"]["arquivo"])
image cg_j9_casa = cg_cobrir(CGS["j9_casa"]["arquivo"])
image cg_j9_casa_noite = cg_cobrir(CGS["j9_casa_noite"]["arquivo"])
image cg_j10_praia = cg_cobrir(CGS["j10_praia"]["arquivo"])

image cg_favor_mostra = cg_cobrir(CGS["favor_mostra"]["arquivo"])
image cg_favor_cineclube = cg_cobrir(CGS["favor_cineclube"]["arquivo"])
image cg_favor_portfolio = cg_cobrir(CGS["favor_portfolio"]["arquivo"])
image cg_favor_catalogo = cg_cobrir(CGS["favor_catalogo"]["arquivo"])
image cg_favor_academia = cg_cobrir(CGS["favor_academia"]["arquivo"])
image cg_favor_voluntariado = cg_cobrir(CGS["favor_voluntariado"]["arquivo"])
image cg_favor_animais = cg_cobrir(CGS["favor_animais"]["arquivo"])

image cg_favor_prova = cg_cobrir(CGS["favor_prova"]["arquivo"])
image cg_favor_feira = cg_cobrir(CGS["favor_feira"]["arquivo"])
image cg_favor_feira_noite = cg_cobrir(CGS["favor_feira_noite"]["arquivo"])
image cg_favor_jantar = cg_cobrir(CGS["favor_jantar"]["arquivo"])
image cg_favor_varal_chuva = cg_cobrir(CGS["favor_varal_chuva"]["arquivo"])
image cg_favor_varal_chuva_noite = cg_cobrir(CGS["favor_varal_chuva_noite"]["arquivo"])
image cg_favor_campus_avesso = cg_cobrir(CGS["favor_campus_avesso"]["arquivo"])

image cg_favor_conta_sopa = cg_cobrir(CGS["favor_conta_sopa"]["arquivo"])
image cg_favor_conta_sopa_noite = cg_cobrir(CGS["favor_conta_sopa_noite"]["arquivo"])
image cg_favor_conta_sopa_joice = cg_cobrir(CGS["favor_conta_sopa_joice"]["arquivo"])
image cg_favor_conta_sopa_joice_noite = cg_cobrir(CGS["favor_conta_sopa_joice_noite"]["arquivo"])
image cg_favor_camisas = cg_cobrir(CGS["favor_camisas"]["arquivo"])
image cg_favor_camisas_noite = cg_cobrir(CGS["favor_camisas_noite"]["arquivo"])
image cg_favor_plaquinha = cg_cobrir(CGS["favor_plaquinha"]["arquivo"])
image cg_favor_plaquinha_noite = cg_cobrir(CGS["favor_plaquinha_noite"]["arquivo"])
image cg_encontro_sonia = cg_cobrir(CGS["encontro_sonia"]["arquivo"])
image cg_st_vinicius_palco = cg_cobrir(CGS["st_vinicius_palco"]["arquivo"])

image cg_encontro_praca = cg_cobrir(CGS["encontro_praca"]["arquivo"])
image cg_encontro_orla = cg_cobrir(CGS["encontro_orla"]["arquivo"])
image cg_encontro_orla_noite = cg_cobrir(CGS["encontro_orla_noite"]["arquivo"])
image cg_encontro_cinema = cg_cobrir(CGS["encontro_cinema"]["arquivo"])
image cg_encontro_mostra = cg_cobrir(CGS["encontro_mostra"]["arquivo"])
image cg_encontro_praca_preto = cg_cobrir(CGS["encontro_praca_preto"]["arquivo"])
image cg_encontro_praca_rosa = cg_cobrir(CGS["encontro_praca_rosa"]["arquivo"])
image cg_encontro_praca_vermelho = cg_cobrir(CGS["encontro_praca_vermelho"]["arquivo"])
image cg_encontro_praca_azul = cg_cobrir(CGS["encontro_praca_azul"]["arquivo"])
image cg_encontro_praca_marrom = cg_cobrir(CGS["encontro_praca_marrom"]["arquivo"])
image cg_encontro_orla_preto = cg_cobrir(CGS["encontro_orla_preto"]["arquivo"])
image cg_encontro_orla_rosa = cg_cobrir(CGS["encontro_orla_rosa"]["arquivo"])
image cg_encontro_orla_vermelho = cg_cobrir(CGS["encontro_orla_vermelho"]["arquivo"])
image cg_encontro_orla_azul = cg_cobrir(CGS["encontro_orla_azul"]["arquivo"])
image cg_encontro_orla_marrom = cg_cobrir(CGS["encontro_orla_marrom"]["arquivo"])
image cg_encontro_orla_noite_preto = cg_cobrir(CGS["encontro_orla_noite_preto"]["arquivo"])
image cg_encontro_orla_noite_rosa = cg_cobrir(CGS["encontro_orla_noite_rosa"]["arquivo"])
image cg_encontro_orla_noite_vermelho = cg_cobrir(CGS["encontro_orla_noite_vermelho"]["arquivo"])
image cg_encontro_orla_noite_azul = cg_cobrir(CGS["encontro_orla_noite_azul"]["arquivo"])
image cg_encontro_orla_noite_marrom = cg_cobrir(CGS["encontro_orla_noite_marrom"]["arquivo"])
image cg_encontro_cinema_preto = cg_cobrir(CGS["encontro_cinema_preto"]["arquivo"])
image cg_encontro_cinema_amarelo = cg_cobrir(CGS["encontro_cinema_amarelo"]["arquivo"])
image cg_encontro_cinema_vermelho = cg_cobrir(CGS["encontro_cinema_vermelho"]["arquivo"])
image cg_encontro_cinema_azul = cg_cobrir(CGS["encontro_cinema_azul"]["arquivo"])
image cg_encontro_cinema_marrom = cg_cobrir(CGS["encontro_cinema_marrom"]["arquivo"])
image cg_encontro_casa_preto = cg_cobrir(CGS["encontro_casa_preto"]["arquivo"])
image cg_encontro_casa_amarelo = cg_cobrir(CGS["encontro_casa_amarelo"]["arquivo"])
image cg_encontro_casa_rosa = cg_cobrir(CGS["encontro_casa_rosa"]["arquivo"])
image cg_encontro_casa_vermelho = cg_cobrir(CGS["encontro_casa_vermelho"]["arquivo"])
image cg_encontro_casa_azul = cg_cobrir(CGS["encontro_casa_azul"]["arquivo"])
image cg_encontro_casa_marrom = cg_cobrir(CGS["encontro_casa_marrom"]["arquivo"])
image cg_encontro_mostra_preto = cg_cobrir(CGS["encontro_mostra_preto"]["arquivo"])
image cg_encontro_mostra_rosa = cg_cobrir(CGS["encontro_mostra_rosa"]["arquivo"])
image cg_encontro_mostra_vermelho = cg_cobrir(CGS["encontro_mostra_vermelho"]["arquivo"])
image cg_encontro_mostra_azul = cg_cobrir(CGS["encontro_mostra_azul"]["arquivo"])
image cg_encontro_mostra_marrom = cg_cobrir(CGS["encontro_mostra_marrom"]["arquivo"])
image cg_encontro_sim = cg_cobrir(CGS["encontro_sim"]["arquivo"])
image cg_encontro_sim_cinema = cg_cobrir(CGS["encontro_sim_cinema"]["arquivo"])
image cg_encontro_sim_preto = cg_cobrir(CGS["encontro_sim_preto"]["arquivo"])
image cg_encontro_sim_vermelho = cg_cobrir(CGS["encontro_sim_vermelho"]["arquivo"])
image cg_encontro_sim_azul = cg_cobrir(CGS["encontro_sim_azul"]["arquivo"])
image cg_encontro_sim_marrom = cg_cobrir(CGS["encontro_sim_marrom"]["arquivo"])
image cg_beijo_passeio = cg_que_chega("beijo_passeio", cg_aproxima)
image cg_beijo_passeio_abertos = cg_que_chega("beijo_passeio_abertos", cg_perto)
image cg_beijo_cinema = cg_que_chega("beijo_cinema", cg_aproxima)
image cg_beijo_cinema_abertos = cg_que_chega("beijo_cinema_abertos", cg_perto)
image cg_beijo_preto = cg_que_chega("beijo_preto", cg_aproxima)
image cg_beijo_preto_abertos = cg_que_chega("beijo_preto_abertos", cg_perto)
image cg_beijo_vermelho = cg_que_chega("beijo_vermelho", cg_aproxima)
image cg_beijo_vermelho_abertos = cg_que_chega("beijo_vermelho_abertos", cg_perto)
image cg_beijo_azul = cg_que_chega("beijo_azul", cg_aproxima)
image cg_beijo_marrom = cg_que_chega("beijo_marrom", cg_aproxima)
image cg_beijo_azul_abertos = cg_que_chega("beijo_azul_abertos", cg_perto)
image cg_beijo_marrom_abertos = cg_que_chega("beijo_marrom_abertos", cg_perto)
image cg_final_equipe_saude = cg_cobrir(CGS["final_equipe_saude"]["arquivo"])
image cg_final_equipe_startup = cg_cobrir(CGS["final_equipe_startup"]["arquivo"])
image cg_final_equipe_corporativo = cg_cobrir(CGS["final_equipe_corporativo"]["arquivo"])
image cg_final_despedida = cg_cobrir(CGS["final_despedida"]["arquivo"])
image cg_final_joice = cg_cobrir(CGS["final_joice"]["arquivo"])
image cg_final_turma = cg_cobrir(CGS["final_turma"]["arquivo"])
