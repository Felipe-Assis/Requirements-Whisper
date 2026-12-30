# Os dois pés no chão

Em *Florence*, desligar um alarme já põe minha mão na rotina de outra pessoa. Aqui, acordo antes de ter nome.  
Em *Papers, Please*, basta entender uma regra pra começar a procurar uma brecha. Aqui, dá pra burlar a regra sem sair da cama.  
Em *Gone Home*, um objeto comum me faz imaginar quem mora ali. Um pedaço de chão pode contar como é dividir casa com o Rafa.

## Duas manhãs

**1. Os dois pés no chão.** Pedi ao Rafa pra me tirar da cama no dia de mandar o currículo. Ele quer ouvir dois passos. Da cama, alcanço uma tábua solta. Dá pra enganar o Rafa com um pé só?

**2. Minha primeira resposta.** No quarto da república, no Rio, toco em “Enviar currículo”. O celular vibra. Abro o e-mail. “De mim · Para mim”. Deslizo. Mais quatro testes. *Pô, eu já sei que o PDF abre.* No anexo, o 4º período de Computação na Universidade da Guanabara. Na outra aba, minha parte do aluguel. Hoje abrem as vagas com bolsa. *Eu quero tanto ver alguém usar o que eu fiz. Por que é que eu travo na hora de mandar?* Toco em “Trocar destinatário”. Abre o currículo pra revisão.

## A primeira em cena · cerca de 85 segundos

**0–10 s.** “Rio de Janeiro, Brasil · Janeiro · Segunda-feira”. Orla de Botafogo, tela cheia. Uma ponta da espuma chega antes da outra. Fica um brilho na areia quando a água recua. Som da orla. **Molhar o pé** ao tocar na água. Bipe. Corte seco no mesmo ponto da tela, agora no piso ao lado da cama. Cessa o som da orla.

**10–20 s.** “República das Amendoeiras · Laranjeiras · 7h”. Plano da cabeceira, ponteiros do despertador ajustados pras sete. **Tocar no despertador** cala o bipe.  
**[NOME_NPC_ROOMMATE], do corredor** “Você que pediu, hein. Eu só saio daqui quando ouvir os dois pés no chão.”  
**Pensamento** *Dá pra alcançar aquela tábua daqui.*

**20–30 s.** **Tocar na madeira** entre a cama e o tapete. Toc. A câmera continua no travesseiro.  
**Rafa** “Um.”  
**Bater o mesmo pé outra vez** → Toc idêntico. **Rafa** “Um de novo.” **Narração** “Você tira a cabeça do travesseiro. Dessa vez, levanta.”  
**Levantar de uma vez** → Dois passos até a mesa. **Rafa** “Aí. Vou passar o café.”

**30–45 s.** Entra a música do quarto. Breve plano `t1`, depois a mesa.  
**Pensamento** *Eu que pedi. Ontem eu passei a manhã trocando a fonte do currículo. Hoje eu vou mandar. Antes do café.*  
**Tocar no notebook.** No currículo, “Universidade da Guanabara · Ciência da Computação · 4º período concluído”.

**45–60 s.** Vibração. **Pegar o celular.** “Estágios com bolsa · Três vagas · Início hoje”.  
**Pensamento** *Hoje mesmo?*  
*Se a bolsa cobrir minha parte do aluguel, já dá pra separar o dinheiro do ônibus.*  
*Mas se me pedirem pra fazer alguma coisa hoje e eu nem souber por onde começar?*

**60–85 s.** **Narração** “Você tira o bloco da mochila. A caneta azul marca a página de Engenharia de Software.”  
**Pensamento** *Aquele programa que eu fiz pra aula… Queria tanto ter visto alguém tentar usar.*  
*Eu ia ficar do lado, só olhando. Ia me coçar pra não apontar onde clica.*  
**Narração** “Você puxa a cadeira pra perto.” Nome e gênero só aqui. Sem rosto ou voz de quem joga.

## Onde mexer

Em `game/story/act1_descoberta/scene_1_quarto.rpy`, entrar após a linha 4. Trocar a abertura de 6–34 e as falas de 37–75 pelo texto acima. Manter as coletas de 35 e 45, os quatro itens, os minutos e o mural. Em 76–81, abrir o formulário. Da segunda partida em diante, **Ir ao currículo** retoma em 76 com os quatro itens às 7h08. Joice, portal, convite e tutorial seguem iguais. Usar `praia_areia_manha`, `quarto_manha_cabeceira`, `alarm_clock`, `walk_wood` e `orla_parque`. Novas camadas de espuma, brilho e ponteiros. Com movimento reduzido, mar parado. Toque ou Enter, sem tempo limite e com “Toc” visível.

## O que os dois toques provam?

Após cada fala indicada, duas notas no bloco repetem o ritmo dos passos. Caminhos em `game/story/`.

- **Saúde** · `act2_levantamento/scene_6_entrevista_stakeholders.rpy:161` · “Duas fichas.” / “Uma pessoa.” 
- **Startup** · `rota_startup/st_05_entrevista.rpy:84` · “Dois toques em Salvar.” / “Um almoço.” 
- **Corporativo** · `rota_corporativo/co_05_entrevista.rpy:82` · “Chamado resolvido na véspera.” / “Wellington parado o dia inteiro.” 
- **Epílogo** · `epilogue/scene_epilogo_conquistas_final.rpy:87`, dentro de `game/scripts/mechanics/epilogo_vivo.rpy:247–249`. À noite, antes de explorar o quarto, **Bater o mesmo pé duas vezes**. Toc, toc. Do outro lado da parede, dois toques de volta. Sem legenda de fala.

**Ponto fraco.** O sonho pode parecer uma promessa de explorar a praia. Por isso, só a água responde ao toque.

**Para decidir.** Curso, período, aluguel como motivo, acordo com Rafa e trabalho de aula são propostas. O roteiro confirma a disciplina (`act2_levantamento/scene_9_retorno_casa_sem2.rpy:54`), o semestre seguinte em oito semanas (`rota_startup/st_01_chegada.rpy:138`) e o aluguel dividido (`rota_startup/st_03_casa_sem1.rpy:95`). Bolsa em H04. Base `06f6a407`.
