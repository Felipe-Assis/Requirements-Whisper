# Rua da Ladeira · Crítica à síntese

## 1. O que cortar

Tiraria o degrau solto, o giz “achatado”, a cópia da Aline e a previsão de chuva. Saber que a vizinha vai recolher a roupa estraga o bilhete. A mãe diz “Samuca, espera a Aline pra subir”. No mural ficam a tira e o bilhete da Yasmin.

## 2. A laje fica. Noventa segundos, não

Quarenta segundos dentro dos cinco minutos do largo. Depois da primeira chegada à birosca e do tchau consertado, antes de Pingo ocupar D3. Um motivo basta. Yasmin quer chamar Pingo lá de cima quando ele dobrar a esquina. Aline sobe junto.

Deixaria só o ponto. “Cadê a fila?” Yasmin aponta pro toldo. “De tarde é ali.” Uma pessoa espera junto à placa, no sol. Você escolhe “Eu faço igualzinho” ou “Olha lá, vem vindo!”. Na primeira, a mão de quem joga sobe junto com a de quem espera. Na segunda, a fila sai inteira da sombra. Água entre os telhados, silêncio até o próximo toque. “Pingo!” Bento olha. “O outro, Bento!” Descem. Cortaria os três diálogos sobre o estágio. A viagem já está ali.

## 3. Contracampo às 17h30

- Em `r19/largo-b2.webp`, janela azul à esquerda, birosca à direita. Da laje olhando de volta, birosca à esquerda e janela à direita. A escada existe, o último acesso à laje fica escondido. Tirar menino, linha e pipa do fundo quando Samuel desce.
- Em `favores/bg/pontes_exterior.png` e `planos_g2/pontes_rua_fundo.webp`, subindo, Pontes à esquerda e casa amarela com varal à direita. Descendo, telhado do Pontes à direita, casa amarela à esquerda. Cristo atrás, fora. Bento surge no trecho visível da curva. Não identificar prédio dele. Toldo e ônibus vêm de `cidade/onibus_ponto_manha.webp`. A fila deslocada é nova.
- Em `mapa/cidade_base.png`, `mapa_cidade.rpy` e `favores_mundo.rpy`, projetaria de Pontes (350,570) pra Torre (1180,600), sem cravar leste. Perto, copas de Laranjeiras. Centro em frente, topo da Torre com antenas, sem pisca inventado (`mapa/lugares/torre_vertice.png`). Guindaste do Cais à esquerda. Ponte e ilha se sobrepõem à direção do Centro. Ocultaria ambas. Aterro, baía, barco e brilho da enseada de Botafogo à direita. Casarão encoberto. Pão de Açúcar à direita do quadro, pico maior à esquerda do menor como em `cidade/onibus_janela_tarde.webp`, invertidos na base. Sol baixo, com variante dourada de B2 (`state_time.rpy`). `corporativo/s01.rpy:207` só confirma barco, nenhum horário.

## 4. Um Samuel

Funciona se riscar, narrar e marcar forem a mesma brincadeira. Troco “quer ver errar” por “quer replay”. Yasmin decide se vale e reescreve. Tampinhas numeram passadas, inclusive na leitura em voz. Não prometam posições diferentes por robô. Acertar tudo é possível. Só o desvio garante E2 com Pingo deitado e E3 de pé.

## 5. Passeio livre

Bloco principal, uma vez, com resposta ou despedida. Horas por rota, já considerando trajeto. Conferi `fatos.json`, `intermissoes_*.rpy`, `favores_historias.rpy` e `convivencia.rpy`. Se houver compromisso em `favor_locais`, `convivencia_ocupados` ou `convivencia_agenda`, omitir.

| Semana | Pessoa | Saúde | Startup | Corporativo | Prioridade |
|---|---|---|---|---|---|
| 3 | Rafa | 16h | 16h | 16h | Jantar. Praça só da 4 em diante |
| 4 | Antônio | 14h | 15h | 14h | Academia. Sexta, aula quarta |
| 5 | Sérgio | 17h | 17h | 17h | Catálogo. Feira na 7 |
| 6 | Ademar | 17h | 18h30 | 17h | Cineclube. Galeria na 7 |
| 7 | Rayane | 16h30 | 13h | 15h | Orla na Startup |

Janelas de quinze minutos a partir da hora indicada. Sai Edson. Na 6 está no café da Torre (`intermissoes_corporativo.rpy:88`), e o apagão de `jogos_convivencia.rpy:240` não localiza serviço. Rayane pedala por gosto (`chat_roteiros.rpy:94`). Entrega é sábado (`startup/mentoria.rpy:33`).

## 6. Reservar em vez de esperar

Saúde 4/8, Startup 7/8 e Corporativo 4/7 acabam cedo. Startup 6 e Corporativo 8 começam às 18h. Ao aceitar no Pontes até a 7, reservar a sala noutra tarde daquela semana e o largo numa tarde da próxima, às 17h30, em cenas próprias fora do bloco. Mostrar ambas na agenda. Fecho gratuito no Pontes em outro dia, ainda na semana do largo. Exige exceção ao calendário dos favores. Nunca avançar o relógio de Saúde 8 por cima da avaliação das 14h.

## 7. Falas

Na leitura com a voz local Maria, manteria o “uns três”, Rafa, Sérgio e o convite sem quinta. Encurtaria o resto.

- Yasmin “Risca aí, Samuca. Eu escrevo.” Samuel “Ih, deitou! Vale!” Yasmin “Não vale. Ele chegou depois!” Samuel “Volta, volta! Quero ver de novo!”
- Antônio “Deixa eu ver se ainda dá pra cochilar.” Ademar “Disse que saía quando perdesse. Isso foi ontem.” Rayane “Parei pra beber água. Essa parada não conta.”
- Cartão “VIRA PRO LADO DA SUBIDA”. Mostrar a rua à direita. Pendurar a tira da sala no mural. É o varal dela que sumiu.

## 8. Uma piada de celular

No largo, com Aline, só se `jogos.recorde("pombo")` não for `None` e Pingo aparecer em `jogos.linhas("pombo")` (semana 5 em diante, contato do Bento). Você escolhe “Contar dos dez pontos do Pingo” ou “Voltar pro giz”. Samuel “De pata? Vale isso?” Yasmin “Vale. Ele só tem pata.” Se você passou de dez, Samuel completa “Ele quer revanche. Olha a orelha.” Cortaria o placar na parede e a partida extra. Sem acesso ao aparelho, cadastro ou prêmio. Recorde zero também vale. Ver `data/joguinhos.rpy:86` e `scripts/mechanics/joguinhos.rpy:101–124,154–168`.
