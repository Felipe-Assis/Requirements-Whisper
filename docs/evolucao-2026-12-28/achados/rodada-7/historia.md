# História, rodada 7

Quatro propostas: a foto e os recados da Vó, a ficha que volta, a pausa na entrevista das doutoras e "Onde eu parei".
Os desenhos estão em `prototipos/historia7.js` (`vo7`, `ficha7`, `pausa7` e `parei7`). Nada foi alterado em `game/`.
Os números de linha são de 29/12/2026. Confira antes de editar.

Os trechos em `renpy` são roteiro. Ainda não existem, e aparecem só pelo nome: `papo_enfileirar`, `retomada_marcar`, `pausa_de_conversa`, a tela `rw_papo_vo` e as telas `saude_ficha_*`.

## 1. A Vó

### Foto do contato

Recomendo o **autorretrato torto**. Parece foto que ela mesma tirou, tem graça e não mostra o rosto inteiro.

| Opção | A favor | Contra |
|---|---|---|
| Autorretrato torto | Mostra que há uma pessoa ali, mesmo pequeno | Mostra um pedaço do rosto, e as outras duas não |
| Mãos e café | Discreta e bonita | Pequena, vira só uma caneca |
| Portão de casa | Dá um lugar para ela | Pequena, vira só uma casa. A arte foi refeita com o mamoeiro novo e sem fruta, para combinar com a história |

### Áudio da semana 2

- **Quando:** sexta, no começo do tempo livre. O aviso aparece no celular e nada interrompe a cena.
- **Onde entra:** antes de `call im_intermissao(2)`, nas três rotas: `scene_9_retorno_casa_sem2.rpy:3`, `rota_startup.rpy:21` e `rota_corporativo.rpy:22`.
- **Por que não à noite:** o Rafa já manda "mudei de número" nessa noite. Duas mensagens de casa seguidas se atrapalham, e a dele pede desconfiança.
- **Cuidado:** ela não fala de farmácia, posto nem telefone. Os mamões verdes explicam a fruta madura da semana 8.

> **Vó (áudio, cerca de 9 s, leve, quase rindo no fim):** Sabe o mamoeiro que o vento quebrou? Soltou folha! E os mamões que sobraram tão firmes. Verdes ainda, nem adianta vir.

```renpy
# Nas três rotas, logo antes de call im_intermissao(2).
$ papo_enfileirar("vo", "vo_mamoeiro")   # contrato do Papo novo; não abre tela

# Conversa, quando a pessoa abre.
menu (tipo="conversa"):
    "E quando dá pra comer?":
        $ vo_audio_s2 = "comer"
        vo "(mensagem) Demora. Mês que vem, se o passarinho deixar."
    "Que bom, vó!":
        $ vo_audio_s2 = "bom"   # só o visto
```

Dá para fechar sem responder. A resposta não vence e não muda a ligação.

### Ligação da semana 3

O texto é o da rodada 6, sem mudança. Só a foto troca. A chamada perdida entra na mesma conversa do áudio.

### Recado da semana 8

Os doze recados são os aprovados na rodada 6. O que entra agora é a resposta. São sempre duas frases, "Mandar só um coração" ou fechar.
A Vó responde por escrito, uma vez, e a conversa acaba. Assim não há gravação nova. Para o coração, só o visto.

| Rota | Momento | Ponto exato |
|---|---|---|
| Startup | Quinta, 22h, no quarto. O recado chegou às 18h40 | `st_18_lancamento.rpy`, depois da linha 449 e antes da 450 |
| Saúde | Último dia, à noite, no quarto | `scene_21_avaliacao_final.rpy`, depois da linha 186 e antes da 192 |
| Corporativo | **Segunda**, 18h55, no ônibus | `co_18_implantacao_avaliacao.rpy`, depois da linha 358 e antes da 359 |

No Corporativo, a rodada 6 dizia quinta. Só que o Compasso é ligado na madrugada de sábado e a conversa com a central é na segunda. Na quinta, o trabalho ainda não tinha acabado.

`vo_recado` vale 0 para quem falou do sistema, 1 para quem falou do seu dia, 2 para quem deixou para depois e 3 para quem nunca atendeu nem ligou de volta. Quem fugiu do assunto e depois explicou conta como 0.

**Startup**

| Recado | Resposta | Vó |
|---|---|---|
| 0 | Já dá, vó. E se riscar o errado, dá pra voltar. | Vou falar pra ela. Agora ela risca até o aluguel. |
| 0 | Quarenta e dois reais! Boa, vó. | Boa nada, era meu. |
| 1 | Essa eu conto aí, vó. | Então é pouco. |
| 1 | Foi a senhora que contou direito. | Contei mesmo. Até a hora eu falei. |
| 2 | Tá certo, vó. É computador. | Viu? Eu falei. |
| 2 | Guarda um mamão pra mim. | Guardo um. Vem logo, que o passarinho já achou. |
| 3 | O que deu na farmácia? | Cobraram o remédio duas vezes. Levei as notinhas e devolveram. |
| 3 | Guarda um mamão pra mim. | Guardo um. Vem logo, que o passarinho já achou. |

**Saúde**

| Recado | Resposta | Vó |
|---|---|---|
| 0 | Por enquanto é só aqui no Instituto, vó. | Vou falar pra ela. Até lá eu levo o papel. |
| 0 | Guarda bem esse papel, hein? | Tá na gaveta, junto das contas. |
| 1 | Fala pra ela ir anotando. | Já tá anotando. Deu duas folhas. |
| 1 | A senhora me arrumou serviço, foi? | Arrumei. O posto abre às sete. |
| 2 | E dessa vez a tela não apagou? | Apagou nada. E se apagasse, eu tinha o papel. |
| 2 | Guarda um mamão pra mim. | Guardo um. Vem logo, que o passarinho já achou. |
| 3 | O que deu no posto? | A tela apagou e eu contei tudo de novo. Agora levo num papel. |
| 3 | Guarda um mamão pra mim. | Guardo um. Vem logo, que o passarinho já achou. |

**Corporativo**

| Recado | Resposta | Vó |
|---|---|---|
| 0 | Fala pra ela guardar o número do primeiro chamado. | Já falei. Tá na geladeira dela, com ímã. |
| 0 | Telefone não é comigo, vó. | Eu sei. Mas ela já se animou. |
| 1 | E ele achou? | Achou. Era o poste, como eu disse. |
| 1 | O dia inteiro mesmo. | Coitado desse povo. |
| 2 | Tá certo, vó. É computador. | Viu? Eu falei. |
| 2 | Guarda um mamão pra mim. | Guardo um. Vem logo, que o passarinho já achou. |
| 3 | O que deu no telefone? | Ficou mudo e eles diziam que tava resolvido. Liguei até voltar. |
| 3 | Guarda um mamão pra mim. | Guardo um. Vem logo, que o passarinho já achou. |

```renpy
label vo_recado_semana8:
    call mensagem_recebida_entrada("vo") from _vo_recado_s8
    call screen rw_papo_vo(recado=vo_recado)
    $ vo_resposta_s8 = _return   # 0, 1, "coracao" ou None
    return
```

**Conferido com o jogo:** na Startup, excluir e desfazer já estão no ar na quinta. Na Saúde, o sistema só funciona no Instituto. No Corporativo, nenhuma resposta promete que todo mundo já usa o Compasso, porque num dos caminhos só o piloto usa.

**Estado salvo**

```renpy
default vo_audio_s2 = None      # None, "comer" ou "bom"
default vo_ligacao = None       # None, "perdida", "meio" ou "feita" (já pedido na rodada 6)
default vo_recado = 3           # 0 a 3
default vo_resposta_s8 = None
```

A Vó não entra na contagem de amizade nem na grade de contatos do estágio.

## 2. A ficha que volta

### Onde entra

- **Semana 7, dia dos testes, das 14h45 às 15h15,** no consultório da Dra. Nathalia.
- **Arquivo:** `act5_implementacao/scene_19_testes_seguranca.rpy`, depois da linha 260 (`energia_gastar`) e antes da 263 (`call im_intermissao(7)`).
- **Toda partida da Saúde passa por ela.** Não depende de visita opcional.

**Por que ali**

- Na semana 6 o código ainda está sendo feito. Na 8, a Dra. Nathalia já usa o sistema com paciente de verdade e confia no "Salvo às 10:42". Falta mostrar de onde veio a confiança.
- Na semana 8 ela já diz "não o César fingindo que tem sessenta anos" (`intermissoes/saude/s08.rpy:59`). Hoje ninguém viu isso acontecer.
- De manhã, na mesa da equipe, o César já mostrou o teste animado e ele passou ([celular.md](celular.md)). No consultório aparece o que a mesa não mostrou: com uma pessoa falando, a última resposta volta cortada.
- O quadro de rastreabilidade já tem o teste `teste_autosave_queda_conexao`. A cena é esse teste fora da mesa da equipe.
- O tempo livre começa às 15h30, com o César no escritório e as doutoras no ambulatório. O horário fecha.

### Quem está e o que sabe

| Pessoa | Sabe | Não sabe |
|---|---|---|
| Dra. Nathalia | Perdeu uma consulta inteira. Hoje é teste | Em que hora a rede vai cair |
| César | O teste passou na mesa dele | Se ela vai confiar |
| Quem joga | O relato da semana 2. Talvez tenha visto uma ficha sumir | Quanto vai voltar |

A Emily, o Heitor e a Dra. Michelle não estão. A ficha é inventada e traz a marca "FICHA DE TESTE".

### Roteiro

```renpy
# scene_19, entre as linhas 260 e 263
call saude_ficha_volta from _s19_ficha_volta

label saude_ficha_volta:
    $ time_at_least(14, 45)
    call cidade_passagem("interno", "instituto") from _cv_sa_ficha_volta
    scene bg escritorio_medica_mesa
    show doutora_2 mesa neutral at cafe_lugar
    show developer_test mesa confident at saude_paciente_lugar
    with corte_de_plano

    "{i}No consultório da ala antiga, o [NOME_DEVELOPER_TEST] abre a versão de teste no notebook e puxa o cabo de rede até a parede.{/i}"
    developer_test "Doutora, hoje eu tenho sessenta anos e fumo desde os quinze."
    show doutora_2 mesa positive
    doutora_2 "Sessenta, com essa barba? Tá. Senta aí."

    show doutora_2 mesa serious
    if pista_tem("saude_p_autosave"):
        # Serve para as duas visitas: a dela, na semana 3, e a da Dra. Michelle, na semana 4.
        doutora_2 "Você já viu ficha sumir aqui dentro, né? Então nem explico."
    else:
        doutora_2 "Você só me ouviu reclamar, não viu acontecer. Eu digitando, o paciente falando, e a ficha em branco. Foi assim."
    doutora_2 "Fica perto do cabo, então. E não me avisa quando for tirar. Naquele dia ninguém me avisou."

    # A tela mostra a ficha. "Tirar o cabo" aparece a partir da segunda resposta.
    show doutora_2 mesa neutral
    $ saude_ficha_corte = 0
    developer_test "Uns vinte por dia. Já foi mais."
    call screen saude_ficha_teste(resposta=0)

    $ saude_ficha_corte = 1
    developer_test "Parei duas vezes. Na segunda eu fiquei três meses."
    call screen saude_ficha_teste(resposta=1, cabo=True)      # "cabo" ou "esperar"
    if _return == "esperar":
        $ saude_ficha_corte = 2
        developer_test "Voltei numa festa. Um amigo ofereceu."
        call screen saude_ficha_teste(resposta=2, cabo=True)
    if _return == "esperar":
        $ saude_ficha_corte = 3
        developer_test "A pior hora é depois do café da manhã."
        call screen saude_ficha_teste(resposta=3, cabo=True, esperar=False)

    # Rede fora.
    show screen saude_ficha_quadro(corte=saude_ficha_corte, conexao=False)
    show doutora_2 mesa serious
    doutora_2 "Ih. Parou."
    developer_test "Agora a pior parte. Fecha tudo e abre de novo."
    doutora_2 "Eu não. Fecha você."
    hide screen saude_ficha_quadro
    call screen saude_ficha_teste(conexao=False, acao=_("Pôr o cabo e abrir de novo"))

    "{i}O sistema leva uns segundos para abrir.{/i}"
    call screen saude_ficha_lista(corte=saude_ficha_corte)    # botão "Continuar consulta"

    show screen saude_ficha_quadro(corte=saude_ficha_corte, volta=True)
    window hide
    pause 1.2
    window show
    "{i}Ela passa o dedo pela tela, linha por linha.{/i}"
    show doutora_2 mesa neutral
    doutora_2 "Tá aqui. Só faltou o fim dessa última."
    if saude_ficha_corte == 1:
        doutora_2 "A maior durou quanto?"
        developer_test "Três meses, doutora."
    elif saude_ficha_corte == 2:
        doutora_2 "Numa festa, um am... um amigo?"
        developer_test "Um amigo. Ofereceu."
    else:
        doutora_2 "Depois do ca... do quê?"
        developer_test "Do café da manhã, doutora."
    show doutora_2 mesa positive
    if saude_pausa_nathalia:
        doutora_2 "Uma pergunta só. Da outra vez eu refiz a consulta, e umas três eu pus de cabeça."
    else:
        doutora_2 "Uma pergunta só. Da outra vez foi a consulta inteira."
    "{i}O café dela já esfriou. Ela toma assim mesmo.{/i}"
    hide screen saude_ficha_quadro

    show doutora_2 mesa neutral
    menu (tipo="conversa"):
        developer_test "Anotei aqui: “voltou”. Voltou tudo?"
        "Quase. O fim da última frase não voltou.":
            doutora_2 "Essa eu perguntei de novo. Foi rápido."
            developer_test "Boa. Vai assim pro registro, com o horário."
        "Voltou tudo.":
            doutora_2 "Tudo, não. O fim da última eu tive que perguntar."
            developer_test "Então escrevo “quase”, com o horário."
        "E se a rede ficar fora a tarde toda?":
            developer_test "Aí não salva nada novo. A tela avisa, e quem atende escreve no papel."
            doutora_2 "Papel eu tenho. O que eu não tinha era o aviso."

    show screen saude_ficha_registro
    developer_test "[NOME_DEVELOPER_PROJECT] ia perguntar o que ficou salvo. Agora tá escrito."
    doutora_2 "Posso ficar com essa hoje?"
    developer_test "Hoje não, doutora. Semana que vem."
    show doutora_2 mesa positive
    doutora_2 "Semana que vem. Tá. Vou cobrar."
    hide screen saude_ficha_registro

    $ saude_ficha_voltou = True
    $ time_at_least(15, 15)
    scene bg escritorio_interior_tarde_ocupado   # a abertura do tempo livre narra sobre este fundo
    with corte_de_plano
    return
```

### O limite, como aparece no registro

- **Guarda:** tudo que foi digitado até o horário do "Salvo às".
- **Não guarda:** o que foi digitado depois desse horário, o que o paciente falou e ninguém digitou, e nada novo enquanto a rede estiver fora.
- Rascunho não conta como consulta terminada. Falta ela concluir.

### O que muda em outras cenas

- `s08.rpy:59` não precisa mudar. A frase passa a lembrar uma cena vista.
- `s08.rpy:64`: trocar "Você percebe que ela olha para aquele canto duas vezes" por "Ela olha para aquele canto duas vezes". É só o guia de texto.
- `s07.rpy:155` continua certa. A Dra. Michelle não esteve no teste.
- A cena não gasta energia além do ponto que o dia já cobra.

### Estado salvo e arte

```renpy
default saude_ficha_corte = 0       # 1, 2 ou 3: até onde foi antes de tirar o cabo
default saude_ficha_voltou = False
```

Falta uma pose: **César sentado numa cadeira de madeira do consultório**. O desenho usa a pose à mesa, que traz a cadeira azul do escritório. `saude_paciente_lugar` é a posição nova dele, à esquerda, com a base atrás da caixa de fala.

## 3. A pausa na entrevista das doutoras

### Que fala ganha a pausa

`act2_levantamento/scene_6_entrevista_stakeholders.rpy`, linha 58. A fala da Dra. Nathalia é partida em duas. A pausa vem depois de "com a sala de espera cheia", e a frase dos campos obrigatórios fica para depois.

**Por que ali:** é a única hora da entrevista em que ela conta algo que a constrange. Hoje ela emenda no assunto dos campos, como quem muda de conversa.

**Quem espera** fica sabendo que ela completou três respostas de memória. A Dra. Michelle resolve na hora: vai conferir com o paciente no retorno.

**Quem não espera** perde só esse detalhe. Os requisitos, as decisões e os registros são os mesmos.

**A segunda pausa não rende.** Fica depois da linha 62. A Dra. Michelle não completa. Isso combina com o jogo: no tempo livre da mesma semana ela diz "Não contei a pior parte" (`s02.rpy:126`).

### Roteiro

```renpy
# Substitui as linhas 57 a 63 da scene_6
show doutora_2 mesa serious
show doutora_1 mesa serious
show developer_requirements entrevista thinking
$ cam25_foco(0.76, 0.36, 1.14)
doutora_2 "Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia."
menu (tipo="conversa"):
    "(Esperar.)":
        $ saude_pausa_nathalia = True
        window hide
        $ cam25_foco(0.76, 0.36, 1.18, t=2.0)
        call pausa_de_conversa from _pausa_nathalia      # ver abaixo
        window show
        doutora_2 "Tudo, não. Umas três respostas eu pus de cabeça. Ele já tava de pé, eu não ia segurar mais."
        $ cam25_foco(0.49, 0.38, 1.18)
        doutora_1 "Isso você não me contou."
        show doutora_2 mesa neutral
        doutora_2 "Tô contando agora."
        show doutora_1 mesa thinking
        doutora_1 "Me passa o nome dele depois. A gente confere no retorno."
        show doutora_2 mesa serious
        $ cam25_foco(0.76, 0.36, 1.14)
    "E o que mais atrapalhou nesse dia?":
        pass
doutora_2 "E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar."

show doutora_1 mesa serious
$ cam25_foco(0.49, 0.38, 1.20)
doutora_1 "Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando."
doutora_1 "Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias."
menu (tipo="conversa"):
    "(Esperar.)":
        window hide
        $ cam25_foco(0.49, 0.38, 1.24, t=2.0)
        call pausa_de_conversa from _pausa_michelle
        window show
        show doutora_1 mesa thinking
        doutora_1 "É isso. Pode perguntar."
    "(Seguir com a entrevista.)":
        pass
$ advance_minutes(4)
# Continua na linha 65 de hoje: cam25_sai() e a fala da Emily.
```

`pausa_de_conversa` é o mesmo recurso proposto para a pausa da Bia e também ainda não existe. A caixa some e quem fala respira. O sinal de continuar está na tela desde o começo. Com avanço automático, dura cerca de dois segundos. Não há contagem nem jeito de errar o tempo.

**Estado salvo:** `default saude_pausa_nathalia = False`. Só é lido na cena da ficha. A segunda pausa não guarda nada.

**Outras mudanças:** partir a fala da linha 58 muda o identificador dela. Não encontrei tradução em inglês dessa frase, mas confira ao gerar o esqueleto. Se já houver voz gravada, corte o áudio no mesmo ponto. As falas seguem [falas-para-falar.md](falas-para-falar.md).

## 4. Onde eu parei

### Regra

1. Ao carregar uma partida, a tela aparece uma vez, antes da cena.
2. Mostra três linhas: **Você acabou de**, **Ficou no meio** e **Vem agora**. Linha sem conteúdo não aparece.
3. Se passaram três dias ou mais desde o salvamento, entra a fala de um colega **na mesma tela**.
4. O colega é quem orienta a rota: Emily na Saúde, Tainá na Startup, Valéria no Corporativo. Só fala se já foi apresentado.
5. Antes disso, no quarto do primeiro dia, vem só o resumo.
6. Partida antiga mostra a data e a imagem do salvamento.
7. "Não mostrar mais ao voltar" desliga. Preferências liga de novo.

Ninguém comenta que você sumiu. Para o colega não passou tempo nenhum.

### Exemplos

| | Startup, semana 3, segunda, 9h | Saúde, semana 4, 9h | Corporativo, semana 3, segunda, 9h |
|---|---|---|---|
| Você acabou de | terminar a semana 2. Na sexta, a Bia mandou a foto do caderno em que ela confere os gastos. | terminar a semana 3. O documento de requisitos ficou pronto. | terminar a semana 2. O Kauã emoldurou o aviso "NAO MEXER", de 2010. |
| Ficou no meio | O Otávio ficou de cruzar o horário do gasto repetido com os registros do servidor. | Salvar a ficha durante a consulta está no documento. Ainda ninguém fez. | Sua pergunta no caderno: os chamados dizem uma coisa e quem atende diz outra. Quem está certo? |
| Vem agora | Escrever com a equipe o que o app tem que fazer. | Conversar sobre a arquitetura do sistema. | Transformar o que vocês ouviram em histórias e critérios. |
| Fala | **Tainá:** Essa semana, aquele gasto repetido vai parar no quadro. Vamos escrever o que o app tem que fazer. | **Emily:** Essa semana a gente senta com a equipe de arquitetura. Traz suas anotações da especificação. | **Valéria:** Vamos transformar o que ouvimos em histórias e critérios. Reabertura de chamado vai render conversa. |

As três falas já existem em `AGENDA_FALAS_SEMANA` (`game/logic/agenda_semanal.rpy:25`), que cobre as semanas 2 a 8.

**Fala que envelhece:** no meio da semana, "essa semana a gente ouve as médicas" pode já ter acontecido. A fala da agenda só vale até o trabalho principal da semana. Depois dele, a tela mostra o resumo sem fala, a menos que o marco traga uma própria. A semana 1 também precisa de uma fala por rota, se o dono quiser.

### Roteiro e estado

```renpy
default persistent.retomada_ativa = True
default retomada_marco = None   # {"semana", "titulo", "lugar", "acabou", "meio", "agora", "fala_ate"}

# Em cada marco que já pede salvamento automático, e no começo de cada cena principal:
$ retomada_marcar(acabou=_("..."), meio=_("..."), agora=_("..."))
```

- `config.after_load_callbacks` (já usado em `logic/autosave_marcos.rpy`) prepara a tela.
- A diferença de dias vem do `_ctime` do salvamento, lido por `renpy.slot_json(slot)`. Relógio adiantado ou data no futuro conta como mesmo dia.
- O mesmo `retomada_marco` serve para a lista de Carregar. É o arquivo `game/logic/retomada.rpy` do plano.
- Voltar uma fala não reabre a tela.

Ponto de atenção: durante o carregamento, o estado da partida substitui o que estava na memória. O horário do slot precisa ser lido antes, ou guardado fora do estado salvo.

## O que foi testado

- Os quatro protótipos em 1500 e 390 px, no estilo da página, sem texto cortado nem rolagem lateral. O único erro é o conhecido, do script de votos.
- Por script: as três fotos; as três rotas; os doze recados com as três respostas; as três horas do cabo com e sem a pista; esperar e não esperar; os casos de retomada e o botão de desligar.
- Em 390 px, os botões repetidos embaixo da tela têm pelo menos 44 px de altura.
- Os roteiros acima não rodaram no Ren'Py.

## Dúvidas para o dono

1. **O estágio é pago?** A Vó pergunta "Pagam, né?" num dos recados aprovados. Não achei resposta no jogo, então quem joga desconversa.
2. **O recado no Corporativo pode ir para segunda?** Recomendo que sim, pelo motivo explicado acima.
3. **A cena da ficha é obrigatória na Saúde.** Dura uns dois minutos. Se preferir opcional, ela vira visita do tempo livre, mas parte das pessoas continua sem ver a promessa cumprida.
