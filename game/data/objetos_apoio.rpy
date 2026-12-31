# Objetos colados num cenário: onde está o desenho dentro do arquivo e que sombra ele faz.
# Com isso, a posição usada pelas cenas é a do apoio (centro e base visíveis), sem contar a margem
# transparente do PNG. tools/test_objetos_apoio.py confere a área com o arquivo.
init python:
    # arquivo: ((x, y, largura, altura) do desenho, sombra)
    # sombra: "deitado" acompanha a silhueta; (largura, deslocamento, giro) é a mancha sob a base, em
    # fração da largura do desenho e graus; None quando já está preso em outra peça.
    OBJETOS_APOIO = {
        "images/evolucao/objetos/bloco_de_notas.png": ((322, 118, 883, 821), "deitado"),
        "images/evolucao/objetos/caneta.png": ((349, 55, 952, 903), "deitado"),
        "images/evolucao/objetos/garrafinha.png": ((420, 75, 414, 1070), (1, 0, 0)),
        "images/evolucao/interiores/saude_prancheta.png": ((150, 65, 1861, 600), "deitado"),
        "images/evolucao/interiores/trocado_pasta_recibo.png": ((115, 143, 1919, 482), "deitado"),
        "images/evolucao/interiores/farol_terminal.png": ((188, 180, 1125, 691), (0.95, 0, 0)),
        "images/evolucao/joice/caderno_colecao.png": ((6, 10, 1526, 1011), "deitado"),
        "images/evolucao/joice/amostras_tecido.png": ((186, 137, 639, 1245), "deitado"),
        "images/favores/objetos/nara_banca.png": ((86, 25, 1364, 975), (0.98, 0, 0)),
        "images/favores/objetos/nara_folha_tema.png": ((251, 100, 451, 330), None),
        "images/favores/objetos/nara_folha_processo.png": ((251, 100, 451, 330), None),
        "images/favores/objetos/sergio_luminaria.png": ((419, 70, 711, 875), (0.56, -0.22, 0)),
        "images/favores/objetos/sergio_expositor_catalogo.png": ((230, 136, 1075, 738), (0.9, 0.03, -8)),
        "images/favores/objetos/sergio_expositor_vitrine.png": ((230, 136, 1077, 739), (0.9, 0.03, -8)),
        "images/favores/objetos/sergio_caixa.png": ((165, 100, 1206, 826), (0.86, 0.03, -9)),
        "images/favores/objetos/sergio_vaso.png": ((468, 76, 583, 875), (0.55, 0, 0)),
        "images/favores/objetos/academia_banco.png": ((133, 126, 1267, 780), (0.92, 0, -7)),
        "images/favores/objetos/carretel_coral.png": ((312, 22, 911, 905), (0.6, 0.02, -8)),
        "images/favores/objetos/cine_envelope.png": ((346, 62, 842, 895), (0.9, 0, -7)),
        "images/favores/objetos/bento_tigela.png": ((192, 160, 1149, 714), (1, 0, 0)),
        "images/favores/objetos/jantar_panela_funda.png": ((204, 50, 1129, 937), (0.72, 0, 0)),
        "images/favores/objetos/jantar_bilhete_tigela.png": ((233, 119, 1025, 813), (0.45, 0.02, 0)),
        "images/favores/objetos/peca_cadeira_original.png": ((168, 69, 780, 1258), (0.9, -0.02, 0)),
        "images/favores/objetos/peca_cadeira_simplificada.png": ((194, 63, 768, 1207), (0.9, -0.02, 0)),
        "images/favores/objetos/manequim_joice.webp": ((0, 0, 344, 953), (0.8, 0, 0)),
        "images/favores/objetos/panela_secando.webp": ((10, 7, 481, 339), (0.85, 0, 0)),
        "images/favores/objetos/jardim_tigela.png": ((237, 203, 1059, 618), (0.55, 0, 0)),
        "images/favores/objetos/jantar_travessa_arroz.png": ((0, 0, 480, 196), (0.6, 0, 0)),
        "images/favores/objetos/jantar_cesta_pao_fruta.png": ((0, 0, 480, 298), (0.7, 0, 0)),
        "images/favores/objetos/passe_colaborador.png": ((225, 12, 1071, 1004), "deitado"),
        "images/favores/objetos/amostra_tecido.png": ((238, 45, 1068, 934), "deitado"),
        "images/favores/objetos/nara_zine.png": ((356, 42, 807, 917), "deitado"),
        "images/favores/objetos/foto_joice_moldura.png": ((313, 106, 910, 791), "deitado"),
        "images/favores/objetos/foto_joice_bilhete.png": ((362, 114, 796, 755), "deitado"),
        "images/favores/objetos/academia_cartao_com_carimbos.png": ((257, 144, 1024, 696), "deitado"),
        "images/favores/objetos/academia_cartao_sem_carimbos.png": ((259, 144, 1022, 696), "deitado"),
        "images/favores/objetos/bento_caderno_campo.png": ((350, 103, 836, 823), "deitado"),
        "images/favores/objetos/pontes_caderno_amarelo.png": ((320, 87, 880, 853), "deitado"),
        "images/favores/objetos/versoes_etiqueta.png": ((0, 0, 620, 255), "deitado"),
        "images/favores/objetos/guto_conta_lapis.png": ((252, 42, 1031, 940), "deitado"),
        "images/favores/objetos/danilo_etiqueta_a0.png": ((48, 46, 1440, 932), "deitado"),
        "images/favores/objetos/bento_plaquinha_teste.png": ((211, 42, 1112, 940), "deitado"),
        "images/favores/objetos/cine_cartao_participante.png": ((243, 131, 1063, 753), "deitado"),
        "images/favores/objetos/cine_programa.png": ((336, 35, 862, 945), "deitado"),
        "images/favores/objetos/campus_suporte_fotos.png": ((137, 80, 1261, 824), (0.95, 0, -6)),
        "images/planos_g2/pessoas/banco_vazio.webp": ((10, 833, 976, 382), (0.95, 0, 0)),
        "images/favores/objetos/sacola_camisas.webp": ((0, 0, 800, 591), (0.95, 0, 0)),
    }

    # O quarto à noite só tem a luz fria da janela e a do corredor.
    def quarto_tom():
        return TintMatrix("#a9a6c4") if time_period() == "noite" else None

    def objeto_tom():
        """Luz de lâmpada sobre a arte dos objetos, que foi pintada de dia."""
        return TintMatrix("#eaceb0") if time_period() == "noite" else None

    def objeto_apoiado(caminho, largura, altura=None, brilho=0.0, lado=1, tom=None):
        """O desenho no tamanho pedido, com a sombra de contato. Não ocupa mais que o próprio desenho:
        a sombra vaza da caixa, então a base continua sendo a borda de baixo."""
        area, sombra = OBJETOS_APOIO[caminho]
        if altura is None:
            altura = int(round(area[3] * largura / float(area[2])))
        tom = tom or objeto_tom()
        cor = BrightnessMatrix(brilho)
        if tom:
            cor = tom * cor
        peca = Transform(caminho, crop=area, xysize=(largura, altura), matrixcolor=cor)
        if not sombra:
            return Fixed(peca, xysize=(largura, altura))
        # O contorno escurecido, um pouco abaixo, segue pés e bases inclinados.
        contorno = Transform(caminho, crop=area, xysize=(largura, altura), matrixcolor=TintMatrix("#000000"))
        desce = max(2, min(8, int(largura * 0.03)))
        # A folga em volta evita que o desfoque termine em linha reta na borda do desenho.
        folga = desce * 3
        contorno = Fixed(Transform(contorno, pos=(folga, folga)), xysize=(largura + 2 * folga, altura + 2 * folga))
        partes = [Transform(contorno, blur=max(1.5, desce * 0.8), alpha=0.5, subpixel=True,
                            pos=(absolute(lado * desce * 0.6 - folga), desce - folga))]
        piso = sombra_piso_do_plano(plano_nome()) if caminho in SOMBRA_ASSENTOS else None
        if piso:
            z = largura / float(area[2])
            partes.insert(0, Transform(Fixed(sombra_assento(caminho, piso, vazio=True), xysize=renpy.image_size(caminho)),
                zoom=z, pos=(absolute(-area[0] * z), absolute(-area[1] * z))))
        elif sombra != "deitado":
            base, desvio, giro = sombra
            sw = largura * base * 1.3
            partes.insert(0, Transform("images/planos/sombra.webp", xysize=(int(sw), max(10, int(sw * 0.31))),
                rotate=giro or None, rotate_pad=False, anchor=(0.5, 0.6), subpixel=True, alpha=0.95,
                pos=(int(largura * (0.5 + desvio) + lado * sw * 0.05), int(altura - abs(giro) * largura * 0.007))))
        return Fixed(*(partes + [peca]), xysize=(largura, altura))
