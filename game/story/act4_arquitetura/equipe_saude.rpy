label sa_equipe_apaga:
    scene bg escritorio_manha_bancada
    show developer_project thinking at sa_lugar(center_zoom, 900, 0.70)
    with corte_de_plano
    "{i}No intervalo, [NOME_DEVELOPER_PROJECT] abre um protótipo que montou pra testar essa ideia das versões e passa o mouse pra você. Na lista de pacientes, só tem um nome.{/i}"
    developer_project "Paciente Zero. Inventei agora. Olha a ficha dele."
    $ cam25_foco(0.47, 0.34, 1.14)
    "{i}Tem duas consultas. Na primeira, ele fumava dez cigarros por dia. Na segunda, três.{/i}"
    show developer_project serious
    developer_project "Apaga."
    "{i}Você clica na lixeira e confirma. A lista fica vazia.{/i}"
    developer_project "Agora me devolve o Zero."
    menu (tipo="conversa"):
        "Cadastrar de novo. Eu lembro até quantos cigarros ele fumava.":
            "{i}Você digita “Paciente Zero”. O nome é o mesmo, mas o número da ficha mudou. Consultas: nenhuma.{/i}"
            developer_project "Esse é outro Zero. Cadê as datas? E quem atendeu?"
            "{i}Você cancela o cadastro e abre o histórico da ficha original.{/i}"
        "Procurar a ficha no histórico, com o filtro de ativos desligado.":
            "{i}Você desmarca “Só ativos”. Lá está o Zero, com o mesmo número de ficha e as duas consultas.{/i}"
            developer_project "Confere a última versão."
    "{i}A última linha diz “Inativo” e tem o horário do seu clique. Você abre a versão anterior e escolhe “Restaurar”.{/i}"
    $ cam25_sai()
    show developer_project confident
    "{i}O Zero volta à lista. Dez cigarros na primeira consulta, três na segunda. No histórico, uma linha nova registra a restauração.{/i}"
    developer_project "E se amanhã eu precisar saber quem apagou, vai dar pra ver também."
    "{i}Ele aponta pro seu nome na linha de cima.{/i}"
    hide developer_project
    return


default sa_aviso_testes = ""

label sa_equipe_avisos:
    scene bg escritorio_tarde_bancada
    show developer_ai positive at sa_lugar(center_zoom, 900, 0.70)
    with dissolve
    $ rw_audio_sfx("cell_vibration_message", 1.0)
    "{i}O celular de [NOME_DEVELOPER_AI] vibra na mesa. Ele vira a tela pra baixo, sem olhar.{/i}"
    developer_ai "Quarenta avisos. Só hoje. Adivinha quem teve a brilhante ideia de mandar um toda vez que os testes rodam?"
    "{i}Você vira a tela de volta. Entre dois “Tudo certo” de manhã, tem um “Testes interrompidos”. Ninguém abriu.{/i}"
    show developer_ai concentrated
    developer_ai "Ih, esse eu perdi. O pessoal também. Bora dar um jeito nisso antes de entrar a bateria da semana que vem?"
    $ cam25_foco(0.47, 0.34, 1.14)
    developer_ai "Teste que passou fica no painel. Agora, se o sistema aceitou uma ficha que devia recusar, chama a gente na hora."
    developer_ai "E se a máquina de testes ficar sem responder? Ela tenta de novo sozinha, cinco minutos depois."
    menu (tipo="conversa"):
        "Avisar na primeira queda. Dá tempo de procurar outra máquina.":
            $ sa_aviso_testes = "primeira"
            developer_ai "Fechou. Se voltar sozinha, a gente já vai ter largado o que tava fazendo. Mas dá pra adiantar a troca."
        "Só avisar se a segunda tentativa também falhar.":
            $ sa_aviso_testes = "segunda"
            developer_ai "Boa. Se voltar sozinha, ninguém para. Se continuar fora, a gente perde cinco minutos."
    $ cam25_sai()
    show developer_ai positive
    developer_ai "Pronto. Agora pode deixar o celular virado pra cima."
    hide developer_ai
    with dissolve
    return

label sa_equipe_retorno:
    if sa_aviso_testes == "primeira":
        $ rw_audio_sfx("cell_vibration_message", 1.0)
        "{i}O celular vibra. “Máquina de testes sem resposta.” [NOME_DEVELOPER_AI] larga a xícara e abre a lista de máquinas livres.{/i}"
        developer_ai "Tem uma sobrando. Segura meu café?"
        $ advance_minutes(6)
        "{i}Quando ele acaba de reservar a outra máquina, a primeira volta sozinha. Os testes passam. O café esfriou.{/i}"
        developer_ai "Deu pra soltar a reserva. Agora me arruma mais um pouquinho desse café aí."
    else:
        $ advance_minutes(6)
        "{i}O café já está pela metade, e nenhum celular vibrou. [NOME_DEVELOPER_AI] abre o painel e aponta duas linhas com cinco minutos de diferença.{/i}"
        developer_ai "Olha aqui. A máquina de testes parou de responder bem na hora que eu servi o café. Na segunda tentativa, passou tudo."
        developer_ai "Eu ia largar a xícara e sair correndo atrás de outra máquina."
    return
