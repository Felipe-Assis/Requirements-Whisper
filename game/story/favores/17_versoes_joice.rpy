# "Final, agora vai": o arquivo que Joice salvou por cima do original.
# O corpo está em favor_historia_versoes_joice_cena; este envelope limpa a cena em qualquer
# saída. As decisões ficam nas escolhas do favor e nunca entram na avaliação do estágio.
label favor_historia_versoes_joice(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_versoes_joice_cena(etapa) from _favor_historia_versoes_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_versoes_joice_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        call favor_versoes_joice_recuperar from _favor_versoes_joice_recuperar
    elif etapa == "retorno":
        call favor_versoes_joice_conferir from _favor_versoes_joice_conferir
    else:
        call favor_versoes_joice_recados from _favor_versoes_joice_recados
    return _return


label favor_versoes_joice_recuperar:
    $ campus_corte("quadro")
    show joice notebook_neutral at g1_vem(620, 0.46, 960, 0.70)
    with corte_de_plano
    "{i}[NOME_JOICE] entra com o notebook aberto no braço, como quem equilibra uma bandeja cheia.{/i}"
    joice "Não me deixa fechar isso! Tô com a impressão de que, se eu fechar, piora."
    $ cam25_foco(0.48, 0.22, z=1.16, t=2.4)
    joice "Sabe o vestido da coleção, com o laço no ombro? Eu tinha que mandar pelo celular, e o arquivo era enorme. Aí eu reduzi a imagem e salvei."
    joice "Com o mesmo nome. Por cima do original."
    "{i}Na barra da janela, o nome termina em ‘final_agora_vai’.{/i}"
    joice "A gráfica tá esperando o arquivo pro painel da turma. Me ajuda uns quarenta e cinco minutos? Se não der, eu desenho de novo. Vou reclamar, mas desenho."
    call favor_historia_convite("versoes_joice") from _favor_versoes_joice_convite
    if not _return:
        joice "Tranquilo. Vou fechar sem salvar e respirar antes de apertar mais algum botão."
        return False

    # O laboratório de sempre, visto da porta; depois, a bancada de perto.
    $ joice_plano("laboratorio")
    show joice notebook_neutral at g1_vem(420, 0.40, 800, 0.52)
    with corte_de_plano
    "{i}O laboratório didático fica no mesmo prédio. A monitoria deixa vocês usarem uma máquina da bancada.{/i}"
    joice "Aqui a tela é grande. Vai dar pra ver todos os detalhes do estrago. Os do desenho é que não."
    $ joice_plano("laboratorio_monitor")
    $ versoes_mostrar("reduzida")
    show joice lab_neutral at planos_pessoa(470, 1330, 0.80)
    with corte_de_plano
    $ cam25_foco(0.62, 0.30, z=1.08, t=2.6, desfoque=0.0)
    joice "Olha isso! Mil e oitenta pontos de largura. A gráfica vai imprimir em A2 e pediu sete mil. E ontem tinha!"
    show joice lab_thinking
    joice "A pasta fica sincronizada com a nuvem, e eu achava que isso era a minha cópia de segurança. Ela copiou o meu erro na mesma hora! Muito prestativa."
    "{i}A nuvem guarda um histórico dos arquivos. Antes de mexer em qualquer coisa, vocês comparam o que ainda existe.{/i}"
    window hide
    call screen versoes_comparar
    window auto
    joice "Por onde a gente começa sem piorar?"
    menu (tipo="conversa"):
        "Parar de salvar e baixar a versão de ontem com outro nome":
            $ favor_escolher("versoes_joice", "recuperar", "historico")
        "Aumentar a imagem até o tamanho que a gráfica pediu":
            $ favor_escolher("versoes_joice", "recuperar", "ampliar")
            $ versoes_mostrar("ampliada")
            $ cam25_foco(0.70, 0.26, z=1.12, t=1.8, desfoque=0.0)
            "{i}Numa cópia de teste, vocês pedem 7016 pontos de largura. O número sobe na hora. O laço continua borrado, só que agora enorme.{/i}"
            joice "O programa inventou o que faltava. E inventou com preguiça."
            "{i}Ampliar só mistura os pontos que sobraram. O detalhe que a redução jogou fora não está mais neles.{/i}"
            $ cam25_foco(0.40, 0.28, z=1.12, t=1.8)
            joice "Ah, então eu posso aumentar isso aqui o quanto eu quiser que o detalhe não volta. Tenho que achar uma versão que ainda tenha o laço direito!"
            "{i}Vocês descartam o teste e voltam ao histórico da pasta.{/i}"
        "Copiar a pasta do pen drive por cima e trocar tudo de uma vez":
            $ favor_escolher("versoes_joice", "recuperar", "pendrive")
            $ versoes_mostrar("pendrive")
            $ cam25_foco(0.70, 0.26, z=1.12, t=1.8, desfoque=0.0)
            "{i}Antes de colar, aparece um aviso: 14 arquivos têm o mesmo nome, e 9 deles são mais novos na pasta do que no pen drive.{/i}"
            $ cam25_foco(0.40, 0.28, z=1.12, t=1.8)
            joice "Nove! São os moldes dessa semana. Eu ia salvar um desenho e perder o resto."
            "{i}Ela tira a mão do mouse. Vocês cancelam, e nada é trocado.{/i}"
            joice "E lá o vestido ainda é o antigo. Era uma cópia, só não era a que eu precisava."
            "{i}Fica uma pergunta para cada cópia: de quando ela é, o que tem dentro e o que se perde ao colar por cima.{/i}"
    $ versoes_mostrar("recuperada")
    $ cam25_foco(0.80, 0.26, z=1.16, t=2.2, desfoque=0.0)
    "{i}Com o editor fechado sem salvar, a versão de ontem desce para a pasta como ‘ombro_recuperado’. O arquivo pequeno continua ao lado, com o nome dele.{/i}"
    show joice lab_positive
    $ cam25_foco(0.34, 0.30, z=1.10, t=2.2)
    joice "Voltou! Olha essa dobra. Nunca fiquei tão feliz de ver um defeito meu em alta definição!"
    joice "O pequeno também fica, porque é ele que cabe no celular. Só vai ganhar outro nome, pra nunca mais encostar no original."
    show joice lab_neutral
    joice "E a nuvem, então? Conta ou não conta como cópia?"
    "{i}Você explica que a sincronização leva tudo, inclusive o engano e o arquivo apagado. O histórico ajuda, mas costuma ter prazo. Por isso muita gente guarda três cópias, em dois tipos de aparelho, com uma delas longe de casa.{/i}"
    joice "Notebook, nuvem e um HD que não more na mesma mochila que o notebook. Dá pra fazer. Agora é eu lembrar de copiar, né?"
    # Ela vai para o canto do quadro: o menu não cobre o rosto.
    $ cam25_foco(0.66, 0.30, z=1.14, t=1.6)
    menu (tipo="conversa"):
        "Combinar um dia fixo, com lembrete no celular":
            $ favor_escolher("versoes_joice", "rotina", "dia")
            joice "Sexta! Depois do almoço, antes de eu achar que mereço ir embora."
        "Combinar que toda peça terminada ganha uma cópia":
            $ favor_escolher("versoes_joice", "rotina", "peca")
            joice "Terminou, copiou. Gostei! Dá até vontade de terminar."
    show joice lab_positive
    $ cam25_sai(1.6)
    joice "Obrigada! Vou mandar pra gráfica antes que eu tenha outra ideia."
    $ favor_retornar("versoes_joice", "preparar")
    return True


label favor_versoes_joice_conferir:
    # O café inteiro primeiro; a câmera chega à mesa quando ela mostra o HD.
    $ joice_plano("cafe")
    $ joice_cafe_mesa()
    show joice hd_neutral at planos_pessoa(*JOICE_LUGARES["cafe"][3:6])
    with corte_de_plano
    "{i}No café da esquina, [NOME_JOICE] já escolheu a mesa. Quando vê você, ergue um HD pequeno como quem mostra um brinco novo.{/i}"
    $ cam25_foco(0.52, 0.53, z=1.26, t=2.6)
    if favor_historia_valor("versoes_joice", "rotina") == "peca":
        joice "Terminei uma peça, copiei a peça! Tô insuportável."
    else:
        joice "Sexta, depois do almoço, com lembrete! Tô insuportável."
    joice "E o painel ficou nítido! Ninguém nem desconfiou que ele quase foi uma figurinha."
    show joice hd_thinking
    joice "Só que o programa disse ‘cópia concluída’, com um tracinho verde, e eu acreditei na hora. Aí lembrei que eu também tinha acreditado no ‘salvar’..."
    joice "Como é que a gente descobre se isso funciona antes de eu precisar?"
    menu (tipo="conversa"):
        "Restaurar um desenho numa pasta separada e abrir em outro computador":
            $ favor_escolher("versoes_joice", "conferir", "restaurar")
            "{i}Você liga o HD no seu notebook e traz um desenho para uma pasta vazia, longe dos originais. Ele abre inteiro, com o laço no lugar.{/i}"
            "{i}Quando ela pede o molde do ombro, a pasta dos moldes não aparece.{/i}"
            joice "Ah, os moldes ficam fora da pasta da coleção. O programa copiou exatamente o que eu pedi. Que decepção!"
        "Confiar no aviso de cópia concluída":
            $ favor_escolher("versoes_joice", "conferir", "aviso")
            joice "Eu queria. Mas vamos fingir que eu perdi o molde do ombro hoje."
            $ cam25_foco(0.53, 0.54, z=1.38, t=1.8, desfoque=6.0)
            "{i}Vocês procuram no HD. A pasta dos moldes não está lá. O aviso só dizia que o programa tinha terminado, e tinha mesmo.{/i}"
            joice "Ele copiou tudo o que eu marquei. Eu é que marquei pouco."
            "{i}Vocês fazem o teste que faltava: trazem um desenho para uma pasta vazia e abrem em tamanho real no seu notebook.{/i}"
        "Contar os arquivos e ver se o número bate":
            $ favor_escolher("versoes_joice", "conferir", "contar")
            "{i}Duzentos e doze de um lado, duzentos e doze do outro. Por curiosidade, vocês abrem um. Nada aparece: ele tem 0 KB.{/i}"
            $ cam25_foco(0.53, 0.54, z=1.38, t=1.8, desfoque=6.0)
            joice "Esse assinou a lista de presença e foi embora."
            "{i}O número bate mesmo com um arquivo vazio, e não conta o que ficou fora da lista: a pasta dos moldes nunca foi copiada.{/i}"
            "{i}No notebook de [NOME_JOICE], o desenho original abre inteiro. Vocês copiam de novo para o HD, trazem essa cópia para uma pasta vazia no seu notebook e abrem. Agora dá até para ver o traço do lápis.{/i}"
    show joice hd_neutral
    "{i}Ela inclui a pasta dos moldes, refaz a cópia e repete o teste. Desta vez, o molde abre.{/i}"
    show joice hd_positive
    $ cam25_foco(0.52, 0.52, z=1.18, t=2.4)
    joice "Então não adianta só copiar, eu tenho que trazer de volta e abrir pra ter certeza. Vou anotar isso num lugar onde eu não consiga salvar por cima."
    $ favor_retornar("versoes_joice", "retorno")
    $ favor_concluir("versoes_joice", "copia_testada")
    call favor_historia_presente("versoes_joice", "versoes_etiqueta", _("Joice tira da bolsa uma etiqueta de algodão que bordou enquanto a cópia andava: ‘agora vai’. A linha solta no fim ficou de propósito.")) from _favor_versoes_joice_presente
    call favor_historia_acesso("versoes_joice", _("Ela quer escrever um recado para cada versão, na mesa de casa, e pergunta se você passaria lá outro dia. A cópia já está pronta; seria só pela companhia.")) from _favor_versoes_joice_acesso
    $ cam25_sai(1.2)
    return True


label favor_versoes_joice_recados:
    # A sala que você já conhece; só depois a mesa, vista da ponta do sofá.
    $ joice_plano("casa")
    show joice casa_positive at g1_pe(1330, 0.66)
    with corte_de_plano
    "{i}[NOME_JOICE] recebe você de cardigã e chinelo e aponta a mesa, lá no canto da sala.{/i}"
    joice "Entra! Hoje a cadeira tá livre. Levei os planos pra parede."
    $ joice_plano("joice_escrivaninha")
    $ versoes_mostrar("recados")
    show joice escrivaninha_neutral at planos_pessoa(*JOICE_ESCRIVANINHA)
    with corte_de_plano
    $ cam25_foco(0.55, 0.34, z=1.08, t=2.6)
    "{i}As versões estão em fila na tela do notebook. Ao lado de cada data, há um espaço em branco.{/i}"
    joice "Agora dá pra voltar pra qualquer uma. Só não sei por que eu ia querer. ‘Final’, ‘final 2’, ‘final agora vai’... Nenhum desses nomes me conta nada!"
    show joice escrivaninha_thinking
    joice "Olha, foi nessa aqui que eu soltei o ombro. O que é que eu escrevo do lado?"
    menu (tipo="conversa"):
        "Ombro solto: o braço levanta sem puxar a costura":
            $ favor_escolher("versoes_joice", "recado", "motivo")
            joice "Boa, diz o que mudou e por quê. Daqui a um mês eu leio isso e lembro da costura puxando."
        "Ajustes":
            $ favor_escolher("versoes_joice", "recado", "ajustes")
            "{i}Vocês fazem um teste: escondem os desenhos e leem só os recados. ‘Ajustes’ poderia ser qualquer uma das versões.{/i}"
            joice "Nesse dia eu ajustei até a minha paciência. Assim eu não acho nada."
            "{i}Você pergunta o que mudou no desenho e o que ela queria resolver. As duas respostas cabem numa linha: ‘Ombro solto: o braço levanta sem puxar a costura’.{/i}"
        "Versão 9, final":
            $ favor_escolher("versoes_joice", "recado", "numero")
            "{i}O número diz a ordem. Para saber qual delas soltou o ombro, ela precisaria abrir uma por uma.{/i}"
            joice "E ‘final’ eu já gastei três vezes."
            "{i}Você pergunta o que mudou no desenho e o que ela queria resolver. As duas respostas cabem numa linha: ‘Ombro solto: o braço levanta sem puxar a costura’.{/i}"
    $ versoes_mostrar("recado_escrito")
    $ cam25_foco(0.80, 0.42, z=1.16, t=2.2, desfoque=0.0)
    "{i}Ela passa o recado do bloco para a tela e confere em voz baixa.{/i}"
    show joice escrivaninha_neutral
    $ cam25_foco(0.60, 0.32, z=1.10, t=2.2)
    joice "E lá no seu estágio, vocês fazem isso também?"
    if current_route() == "saude":
        "{i}Você conta que cada mudança no sistema da clínica leva um recado desses, a mensagem de commit. Quem chega depois lê o motivo antes de mexer. E lembra de duas mensagens do [NOME_DEVELOPER_PROJECT].{/i}"
        developer_project "Se eu escrever ‘corrigi a busca’, amanhã nem eu lembro o que fiz."
        developer_project "Vou escrever ‘Mostrar fichas inativas na busca pra poder restaurar um cadastro’."
    elif current_route() == "startup":
        "{i}Você conta que cada mudança no aplicativo leva um recado desses, a mensagem de commit. Se um total passa a aparecer de outro jeito, dá para achar quando mudou e qual era a intenção.{/i}"
    else:
        "{i}Você conta que cada mudança leva um recado desses, a mensagem de commit. No sistema antigo há trechos em que alguém escreveu só ‘correção’, e a equipe passa a tarde tentando descobrir o motivo.{/i}"
    joice "Commit... Parece passo de dança!"
    # Do rosto dela para os croquis presos na parede.
    show joice escrivaninha_positive
    $ cam25_foco(0.70, 0.12, z=1.14, t=2.8, desfoque=0.0)
    joice "A primeira de todas também ganhou recado: ‘aqui eu ainda não sabia’. Essa eu não quero perder."
    $ cam25_sai(1.8)
    "{i}Vocês escrevem mais alguns. Depois ela fecha o notebook, e a conversa continua sobre outra coisa.{/i}"
    $ favor_retornar("versoes_joice", "continuidade")
    return True
