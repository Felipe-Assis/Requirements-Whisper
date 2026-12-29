# A TIA NEIDE, semana 8: diálogo refeito

Proposta. Nada mudou em `game/`. Substitui o bloco da seção “A TIA NEIDE, semana 8” de [joice-e-jogos.md](../rodada-10/joice-e-jogos.md).

Você pediu um diálogo mais natural. Agora o Jorge descobre na hora, na frente de quem joga. Ele estranha um horário, pega o celular e mostra a tela. As duas horas não ficam mais na mesma fala: uma ele lê, a outra está no celular. **Quem joga junta as duas**, ou tenta livrar a Ingrid.

## 1. A cena

Entra em `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy`, entre as linhas 206 e 207, com `call jogos_fim_tia_neide from _co18_tia_neide`. Todo mundo do Corporativo vê.

```renpy
label jogos_fim_tia_neide:
    $ cam25_sai()
    show co_legado thinking at corp_pos(1080, 0.56)
    "{i}[NOME_CO_LEGADO] relê o registro dos backups e para numa noite de semanas atrás.{/i}"
    co_legado "Ué. Você estava aqui às onze e doze da noite?"
    co_qualidade "Estava. Fui conferir a cópia. Por quê?"
    "{i}Ele não responde. Tira o celular do bolso e vira a tela para você.{/i}"
    "{i}É um jogo de espantar pombo. Em primeiro lugar está TIA NEIDE, o apelido do servidor velho. Ninguém sabe quem joga com esse nome.{/i}"
    "{i}O recorde é daquela mesma noite, às 23h10.{/i}"

    menu (tipo="conversa"):
        co_legado "Olha a hora disso!"

        "São dois minutos de diferença.":
            co_legado "Pois é. [NOME_CO_QUALIDADE]?"

        "Pode ser coincidência.":
            co_qualidade "Pode."
            co_legado "[NOME_CO_QUALIDADE]..."

        "Eu não vi nada." if "ingrid" in jogos_conversas:
            co_legado "Ah, você já sabia!"

        "Nessa hora você já estava dormindo." if "jorge" in jogos_conversas:
            co_legado "Estava! E ainda vieram me dar parabéns."

    show co_legado neutral at corp_pos(1080, 0.56)
    show co_qualidade thinking at corp_pos(640, 0.68)
    co_qualidade "Tá. Sou eu. Eu jogo lá embaixo, esperando a cópia terminar."
    co_legado "Você bate o recorde e vai registrar o backup?!"
    co_qualidade "Eu conferi. Ia deixar sem registro? Eu troco esse nome hoje."
    co_legado "Não, deixa. Eu achava que a máquina passava a noite sozinha."
    if mentoria_passos.get("corporativo", 0) >= 1:
        co_legado "A dona Neide ia pedir uma foto disso."
    co_legado "Depois de março eu quero abrir o jogo e achar esse nome aí. E me ensina, vai! Eu nunca cheguei a seiscentos."
    show co_qualidade neutral at corp_pos(640, 0.68)
    co_qualidade "Agora? São quatro da manhã!"
    $ jogos_segredo = True
    return
```

Logo depois vem a fala já aprovada, sem mudança: “Vão para casa, que eu e a Tia Neide cuidamos do resto. Brincadeira, eu também vou.” Agora ela responde à Ingrid.

- **Respostas:** duas aparecem sempre. As outras duas são de quem já conversou sobre o jogo com a Ingrid ou com o Jorge.
- **Dona Neide e Tia Neide:** a dona Neide só é citada para quem ouviu a história do batismo. O Jorge diz “a máquina”, para ninguém achar que ele fala da dona Neide.
- **Seiscentos:** na tabela aprovada, o Jorge tem 560 na semana 8.
- **Câmera:** a primeira linha abre o quadro para mostrar os dois. É a única novidade fora do texto.

## 2. Antes e depois

| Antes | Depois | Por quê |
|---|---|---|
| “Já que está tudo registrado, falta um chamado meu. Quem é a TIA NEIDE...?” | “Ué. Você estava aqui às onze e doze da noite?” | Ele estranha, não abre um interrogatório |
| “O recorde foi às onze e dez da noite. Hoje eu abri o registro do backup...” | “Olha a hora disso!”, com o celular virado para você | A tela mostra a prova, e ele só reage |
| “Está em apuração.” | “Estava. Fui conferir a cópia. Por quê?” | Ela ainda não sabe que foi pega |
| “E você, sabia disso?” | “São dois minutos de diferença.” ou “Pode ser coincidência.” | Quem joga participa da descoberta |
| “Eu terminei a rodada e fui conferir a cópia. Não me orgulho da ordem.” | “Tá. Sou eu. Eu jogo lá embaixo, esperando a cópia terminar.” | Confissão simples, sem frase de efeito |
| “E ela confere tudo três vezes! Estava na cara.” | “Você bate o recorde e vai registrar o backup?!” / “Eu conferi. Ia deixar sem registro?” | A piada central fica numa troca só |
| “Eu devia ter pedido para usar o nome.” e “Eu troco o apelido hoje.” | “Eu troco esse nome hoje.” | Uma frase já mostra que ela ficou sem graça |
| “Eu achava que só eu conversava com ela. É bom saber que de noite ela tem companhia.” | “Não, deixa. Eu achava que a máquina passava a noite sozinha.” | O carinho aparece sem ser explicado |
| “Quero abrir esse jogo de pijama e ver a Tia Neide em primeiro.” | “Depois de março eu quero abrir o jogo e achar esse nome aí.” | Mais direto. O pijama já aparece em outra cena |
| “Vai. Mas confere a cópia primeiro.” | “Agora? São quatro da manhã!” | Acaba em cansaço e puxa o “Vão para casa” |

## 3. Direção de voz, frase por frase

As falas tn1 a tn10 formam o caminho principal e estão em [tia-neide.json](tia-neide.json).

| Fala | Quem | Frase | Emoção |
|---|---|---|---|
| tn1 | Jorge | Ué. | confusion |
| | | Você estava aqui às onze e doze da noite? | confusion |
| tn2 | Ingrid | Estava. | nenhuma |
| | | Fui conferir a cópia. | nenhuma |
| | | Por quê? | confusion |
| tn3 | Jorge | Olha a hora disso! | surprise |
| tn4 | Jorge | Pois é. | amusement |
| | | Ingrid? | amusement |
| tn5 | Ingrid | Tá. | shame |
| | | Sou eu. | shame |
| | | Eu jogo lá embaixo, esperando a cópia terminar. | shame |
| tn6 | Jorge | Você bate o recorde e vai registrar o backup?! | surprise |
| tn7 | Ingrid | Eu conferi. | nenhuma |
| | | Ia deixar sem registro? | confusion |
| | | Eu troco esse nome hoje. | shame |
| tn8 | Jorge | Não, deixa. | affection |
| | | Eu achava que a máquina passava a noite sozinha. | affection |
| tn9 | Jorge | Depois de março eu quero abrir o jogo e achar esse nome aí. | longing |
| | | E me ensina, vai! | enthusiasm |
| | | Eu nunca cheguei a seiscentos. | amusement |
| tn10 | Ingrid | Agora? | surprise |
| | | São quatro da manhã! | amusement |
| Coincidência | Ingrid | Pode. | nenhuma |
| | Jorge | Ingrid... | amusement |
| Não vi nada | Jorge | Ah, você já sabia! | amusement |
| Dormindo | Jorge | Estava! | surprise |
| | | E ainda vieram me dar parabéns. | amusement |
| Foto | Jorge | A dona Neide ia pedir uma foto disso. | affection |

**Jeito geral:** voz baixa, de fim de madrugada. O Jorge não acusa, ele se diverte. No “Pode.”, a Ingrid responde rápido demais. No “Ia deixar sem registro?”, ela pergunta a sério.

Nada foi gravado nem testado no jogo.
