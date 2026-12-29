# A Joice e os joguinhos, e a noite em que o Jorge descobre a TIA NEIDE

Proposta. Nada mudou em `game/`. Parte de [jogos-na-historia.md](../rodada-9/jogos-na-historia.md), já aprovado, e só acrescenta.

## Em resumo

| # | O que é | Quando | Jogo | Quem vê |
|---|---|---|---|---|
| 1 | Ela para a pilha no meio porque ficou bonita | Semana 4, na mesa do campus | Cabe Mais Um | Quem baixou e está numa conversa leve |
| 2 | Um pombo de verdade pousa na janela | Semana 5, na chuva | Xô, Pombo! | Todo mundo que encontra a Joice; uma resposta a mais para quem baixou |
| 3 | Ela chama para uma partida enquanto a cola seca | Semana 7, mensagem | Frescobol | Quem conhece a Joice |
| 4 | Ela confessa por que parou a pilha | Num encontro | Cabe Mais Um | Quem marcou encontro e viveu a 1 |
| 5 | Uma fala depois da partida | Encontro ou mensagem seguinte | Frescobol | Quem jogou a 3 |

Todas têm escolha de resposta, menos a 5, que é uma fala só, como as outras da mesma tabela. Nenhuma dá ponto de amizade, registro ou conquista.

**A Joice tem recorde?** Não tem linha própria em nenhuma tabela. Ela joga no seu celular e para quando a pilha fica bonita, então a rodada nunca termina e nada é gravado. No Frescobol ela aparece só na sua linha, como “Você e Joice”. As tabelas aprovadas ficam iguais.

**Quem nunca joga** não perde nada. A 1 e a 4 não aparecem, e ninguém comenta. Na 2, a cena é a mesma, sem uma das respostas. Na 3, dá para baixar na hora ou dizer que hoje não.

## 1. A pilha, semana 4

**Onde entra:** `game/story/joice.rpy`, entre as linhas 324 e 325, em `joice_semana_4`. Ela ainda está sentada.

**Condição:** `"louca" in jogos_tem` e `joice_escolha in ("ouvir", "compartilhar")`. Se você pediu abraço ou companhia, o jogo não entra.

```renpy
    if "louca" in jogos_tem and joice_escolha in ("ouvir", "compartilhar"):
        call jogos_joice_pilha from _jogos_joice_pilha
```

```renpy
label jogos_joice_pilha:
    "{i}Seu celular está em cima da mesa, com o jogo da louça aberto.{/i}"
    menu (tipo="conversa"):
        "Virar a tela para ela ver":
            pass
        "Guardar o celular":
            return
    joice "Pera. É um jogo de louça? E você joga por vontade própria?"
    menu (tipo="conversa"):
        "É só empilhar. A louça já vem limpa.":
            joice "Ah, então é arquitetura! Me empresta."
        "Jogo. E ainda sobra louça na pia de casa.":
            joice "Não vou falar nada. No meu tempo livre eu desmancho costura. Me empresta."
    "{i}Ela empilha algumas peças bem devagar. Aí afasta o celular e inclina a cabeça.{/i}"
    joice "Pronto."
    "{i}Lá em cima, um copo ainda espera a vez dele.{/i}"
    joice "Eu vi o copo. Mas olha isso! A panela e o prato ficaram tortos pro mesmo lado. Se eu puser mais um, estraga."
    menu (tipo="conversa"):
        "Soltar o copo mesmo assim":
            "{i}Cai tudo. Ela tapa a boca com a mão e ri.{/i}"
            joice "Eu avisei! Mas foi uma queda linda."
        "Deixar do jeito que está":
            joice "Obrigada! Ninguém respeita uma pilha que já acabou."
        "Contar que o jogo guarda recorde":
            joice "Guarda? Então deixa ele guardar o dos outros. Eu já fiz a minha."
    $ jogos_conversas.add("joice_pilha")
    return
```

A rodada dela não conta para o seu recorde, nem quando você solta o copo.

## 2. O pombo de verdade, semana 5

Ela diz nesta cena que não quer passar o intervalo olhando uma tela (`game/story/joice.rpy:349`). Por isso o assunto chega pela janela, sem celular.

**Onde entra:** `game/story/joice.rpy`, entre as linhas 385 e 386, em `joice_semana_5`. **Condição:** nenhuma.

```renpy
label jogos_joice_pombo:
    "{i}Um pombo encharcado pousa do lado de fora da janela e sacode as asas.{/i}"
    if im_local == "joice_casa":
        joice "Se ele sentar no meu tecido, eu me mudo e deixo a casa pra ele."
    else:
        joice "Olha a cara dele. Tá escolhendo mesa."
    menu (tipo="conversa"):
        "Deixar que ele espere a chuva ali":
            joice "Tá bom. Mas é visita, viu, moço? Passou a chuva, tchau."
            "{i}O pombo fecha os olhos. A visita vai ser longa.{/i}"
        "Abanar a mão para ele ir embora":
            "{i}Ele olha a sua mão, dá meio passo para o lado e fica.{/i}"
            joice "Eu entendo ele. Também não saía nessa chuva."
        "Contar que você molha pombo no celular" if "pombo" in jogos_tem:
            joice "De propósito? Então hoje o céu tá ganhando de você."
            "{i}O pombo vira de costas para os dois.{/i}"
    $ jogos_conversas.add("joice_pombo")
    return
```

Não há arte nova: o pombo fica do lado de fora do quadro. Um som curto de asas ajuda.

## 3. Uma partida enquanto a cola seca, semana 7

**Onde entra:** na fila do Papo, na virada da semana 7, junto das chamadas `agenda_entrar_semana(7)`: `game/script.rpy:46`, `game/story/rota_startup/rota_startup.rpy:46` e `game/story/rota_corporativo/rota_corporativo.rpy:47`. Como os convites da rodada 9, espera no Papo e não abre tela.

**Condição:** `joice_conhecida`.

**Limite de mensagens.** A semana 7 não tem outra mensagem de jogo prevista. Na Saúde, a Joice já pode pedir a cozinha para o risoto; com esta, são no máximo duas dela, dentro das três pessoais. Se a mensagem atrasada do Seu Ivo ou da Joana cair na mesma semana, a da Joice espera a 8. É sempre uma de jogo por semana.

```renpy
label jogos_joice_frescobol:
    joice "(mensagem) Colei o forro da peça e tenho que ficar 10 min sem encostar. Eu vou encostar"
    joice "(mensagem) Baixei um de frescobol pra me segurar. Joga uma comigo?"
    menu (tipo="conversa"):
        "Bora" if "frescobol" in jogos_tem:
            $ namoro_mensagem(_("Bora"))
            joice "(mensagem) Só aviso q eu corro pra bola errada"
        "Peraí que eu baixo" if "frescobol" not in jogos_tem:
            $ namoro_mensagem(_("Peraí que eu baixo"))
            $ jogos_tem.add("frescobol")
            joice "(mensagem) Espero. A cola tb"
        "Hoje não consigo":
            $ namoro_mensagem(_("Hoje não consigo"))
            joice "(mensagem) Tranquilo! Vou ficar olhando pra cola então. Ela responde menos q vc 😅"
            $ namoro_mensagem()
            return
    $ namoro_mensagem()
    # Abre o Frescobol com ela. Dá para sair no meio; a conversa segue igual.
    call jogos_partida("frescobol", "joice") from _jogos_joice_partida
    joice "(mensagem) A cola secou e eu nem vi. Funcionou!"
    if namorando():
        joice "(mensagem) A próxima é na areia. Eu levo a canga e vc me ensina a acertar a bola 💛"
    else:
        joice "(mensagem) Um dia a gente joga um de verdade, na areia. Eu levo a canga"
    $ jogos_conversas.add("joice_frescobol")
    return
```

`jogos_partida` é um nome provisório para a chamada que abre uma rodada com uma pessoa certa. `namoro_mensagem` já existe e mostra a sua mensagem. A canga combina com o que ela diz em `game/story/joice.rpy:486`, mas a frase funciona para quem não ouviu.

**Parceira.** Em `parceiros.quando_conhecer`, entra:

```json
{"quem": "joice", "jeito": "guto", "como": "corre para a bola errada e ri"}
```

## 4. A confissão, num encontro

Usa a lista de lembranças que os encontros já têm. Só aparece para quem marcou encontro e viveu a 1.

| Onde | O que entra |
|---|---|
| `game/data/namoro.rpy`, em `ENCONTRO_LEMBRANCAS` (l.67) | A entrada abaixo, depois de `"plaquinha"`, entre as mais leves |
| `game/logic/namoro.rpy`, no dicionário `valem` (l.196 a 216) | `"pilha": "joice_pilha" in store.jogos_conversas` |
| `game/data/namoro.rpy`, em `ENCONTRO_PONTO_LEMBRANCAS` (l.192) | `"pilha": _("Ainda penso naquela pilha de louça. Ia cair, tá? Eu é que não quis ver."),` |

```renpy
        ("pilha", _("Sabe a pilha de louça, na mesa do campus? Eu falei que parei porque tava bonita. Parei porque ia cair."), [
            (_("Eu sabia."), _("Sabia e não falou nada? Que pessoa boa."), 2),
            (_("Era bonita mesmo assim."), _("Era, né? Por uns três segundos foi a minha melhor obra."), 2)]),
```

O valor 2 é o que as outras lembranças já usam para o clima do encontro; não é ponto de jogo. O teste `game/tests/namoro.rpy:735` exige a mesma chave nas duas listas, por isso as duas mudam juntas.

## 5. Uma fala depois da partida

Mais uma linha na tabela “Quem jogou com você comenta depois”:

| Quem | Fala |
|---|---|
| Joice | "Eu corri pra bola errada umas cinco vezes. E me diverti nas cinco!" |

Por mensagem: “corri pra bola errada umas 5 vezes. me diverti nas 5”.

---

## A TIA NEIDE, semana 8

> **Refeito na rodada 11.** Vale o diálogo de [tia-neide.md](../rodada-11/tia-neide.md). O texto abaixo fica como histórico.

Você votou: “Ele descobre na semana 8”.

**A graça:** quem entrega a Ingrid é o rigor da própria Ingrid. Ela registra tudo, até o visto de dois minutos depois do recorde. **O afeto:** o Jorge conversa com aquela máquina há anos, vai embora em março e descobre que ela tem companhia à noite.

**Onde entra:** `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy`, entre as linhas 206 e 207. Às 4h15 os dois já estão em cena, sem mudar arte nem fundo. A linha 206 termina em “Está registrado”, e a 208 (“a Tia Neide e eu cuidamos do resto”) passa a ter dois sentidos sem mudar uma palavra.

**Condição:** nenhuma. Vale para quem nunca jogou, e por isso a primeira fala explica o jogo. Fica antes do gasto de energia e não muda a hora.

```renpy
label jogos_fim_tia_neide:
    co_legado "Já que está tudo registrado, falta um chamado meu. Quem é a TIA NEIDE que está em primeiro naquele jogo de pombo do celular?"
    co_legado "Você me disse que ia apurar."
    show co_qualidade thinking at corp_pos(640, 0.68)
    co_qualidade "Está em apuração."
    co_legado "Então eu ajudo. O recorde foi às onze e dez da noite. Hoje eu abri o registro do backup, e nessa mesma noite tem um visto às onze e doze. No seu nome."
    "{i}[NOME_CO_QUALIDADE] procura uma saída no próprio registro. Não tem.{/i}"
    co_qualidade "Eu terminei a rodada e fui conferir a cópia. Não me orgulho da ordem."
    menu (tipo="conversa"):
        co_legado "E você, sabia disso?"
        "Sabia. Mas eu não vi nada." if "ingrid" in jogos_conversas:
            co_legado "E não me contou. Está certo. Quem cuida da máquina a gente não entrega."
        "Eu achei a hora estranha. Você já estava dormindo." if "jorge" in jogos_conversas:
            co_legado "Dormindo e acordando. Eu devia ter pensado em quem estava trabalhando."
        "Nem desconfiei.":
            co_legado "Nem eu. E ela confere tudo três vezes! Estava na cara."
        "Eu apostava na própria máquina.":
            co_legado "Eu também. Torci por ela até o fim."
    co_qualidade "Eu devia ter pedido para usar o nome."
    co_legado "Devia nada. Eu achava que só eu conversava com ela. É bom saber que de noite ela tem companhia."
    if mentoria_passos.get("corporativo", 0) >= 1:
        co_legado "Quando a máquina ganhou o nome, a dona Neide pediu uma foto. Dessa tela eu também quero uma."
    co_qualidade "Eu troco o apelido hoje."
    co_legado "Não troca, não. Em março eu vou para casa. Quero abrir esse jogo de pijama e ver a Tia Neide em primeiro."
    co_qualidade "Então eu vou ter que continuar jogando."
    co_legado "Vai. Mas confere a cópia primeiro."
    show co_qualidade neutral at corp_pos(640, 0.68)
    $ jogos_segredo = True
    return
```

Logo depois vem a linha 208, como na rodada 8: “Vão para casa, que eu e a Tia Neide cuidamos do resto. Brincadeira, eu também vou.”

`"ingrid"` e `"jorge"` são as marcas das conversas 8 e 7 em `jogos_conversas`; use os nomes que a implementação escolher. Quem perdeu as duas ainda tem duas respostas.

**Coerência**

- **Dona Neide e Tia Neide.** A dona Neide, da limpeza, batizou o servidor e pediu foto (`game/story/intermissoes/corporativo/mentoria.rpy:27`). A linha da foto só aparece para quem ouviu essa história. As outras falas dizem “jogo”, “máquina” ou “ela” logo depois de “máquina”.
- **O backup da meia-noite.** Às 0h05 o Jorge confere a cópia na sala dos servidores (`co_18`, l.46 a 53). É aí que ele abre o registro.
- **Os vistos da Ingrid.** Ela marca três por dia (`game/story/intermissoes/corporativo/s07.rpy:240`).
- **A despedida.** A aposentadoria em março foi anunciada na semana 4 (`co_14_comemoracao.rpy:75`), e o pijama está em `s08.rpy:162`. A caneca, mais adiante na mesma cena, continua sendo a despedida de verdade (`co_18`, l.323).
- **Conversas 7 e 8** ficam iguais. O “ia apurar” da Ingrid agora tem resposta.

## O que muda em jogos-na-historia.md

| Trecho | Como está | Como fica |
|---|---|---|
| Em resumo, “As conversas” (l.11) | dez assuntos opcionais, com 15 pessoas ao todo | dez assuntos opcionais, três da Joice e uma cena da semana 8, com 16 pessoas ao todo |
| Seção 2, tabela dos apelidos (l.146) | Todo mundo acha que é o Jorge | Igual, com o fim: “O Jorge descobre na semana 8” |
| Seção 2, depois da tabela | “Descobrir não dá nada além da conversa” | Igual. No Corporativo, quem não descobriu antes vê “Ingrid (TIA NEIDE)” a partir da semana 8 |
| Seção 3 | Dez assuntos | Entram as interações 1, 2 e 3 e a cena `jogos_fim_tia_neide` |
| “O que cada pessoa sabe” (l.353) | “Jorge não sabe que é a Ingrid, e ninguém conta” | “Jorge só descobre na semana 8, pelo registro da própria Ingrid. Até lá, ninguém conta” |
| “Quem não joga” (l.367) | tem as dez conversas | tem as dez conversas, o pombo na janela, a mensagem da Joice e a cena do Jorge |
| “Quem jogou com você comenta depois” (l.379) | Sete pessoas | Oito, com a Joice |
| `parceiros.quando_conhecer` (l.515) | Lia, Guto e Danilo | Entra a Joice |
| “O que fica salvo” (l.538 a 540) | `jogos_conversas`: quais das dez | Quais das treze. `jogos_segredo` também vira verdadeiro na cena da semana 8 |
| Fato novo 3 (l.564) | “e não conta ao Jorge” | “e só conta ao Jorge quando ele descobre, na semana 8” |
| Dúvida 2 (l.580) | Aberta | Resolvida pelo seu voto |

Não mudam: os números das tabelas, os convites, as conversas 7 e 8 e o “Troféu desenhado pela Joice”, que continua fora.

## Dúvidas para o dono

1. **O visto das onze e doze é detalhe novo.** O jogo mostra os vistos da Ingrid e o backup das dez, mas não a hora de um visto. Pode?
2. **A Ingrid no backup em outras noites:** resolvida. Você liberou todos os fatos novos da rodada 9.
3. **Joice baixar o Frescobol e virar parceira** também é novo. Tudo bem?
4. **A cena da TIA NEIDE é para todo mundo do Corporativo**, até para quem nunca abriu um jogo. Prefere que só apareça para quem ouviu a conversa 7?

## O que não foi testado

Nada foi jogado nem ouvido. O código serve para mostrar onde entra e com que condição. A partida, a fila do Papo e as marcas de conversa ainda não existem no jogo.
