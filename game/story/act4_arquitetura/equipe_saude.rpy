label sa_equipe_apaga:
    scene bg escritorio_manha_bancada
    show developer_project mesa thinking at sa_lugar(left_zoom)
    with corte_de_plano
    "{i}No intervalo, [NOME_DEVELOPER_PROJECT] abre uma cópia de teste e passa o mouse pra você. Na lista de pacientes, só tem um nome.{/i}"
    developer_project "Paciente Zero. Inventei agora. Olha a ficha dele."
    $ cam25_foco(0.36, 0.34, 1.14)
    "{i}Tem duas consultas. Na primeira, ele fumava dez cigarros por dia. Na segunda, três.{/i}"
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
    "{i}O Zero volta à lista. Dez cigarros na primeira consulta, três na segunda. No histórico, uma linha nova registra a restauração.{/i}"
    developer_project "E se amanhã eu precisar saber quem apagou, vai dar pra ver também."
    "{i}Ele aponta pro seu nome na linha de cima.{/i}"
    hide developer_project
    return
