# Seis ideias de engajamento · conferência independente

30/12/2026 · Orca, gpt-6.3-astra high · leitura local de `evo-r12` em `70583849` e da pasta de trabalho `evo-1c` em `20716339`. Referências pelo início do nome do arquivo em `game/story/`, salvo indicação. Ganho estimado por leitura, sem partida.

**Prioridade 1, 4 e túnel da 2.** A 1 aparece já na primeira partida em qualquer rota. A 4 dá mais retorno por hora de trabalho. Cortaria a 6, que depende de repetir o jogo e de uma coincidência sem base no calendário.

## O que conferi

- **25 títulos “Fim da Semana”, 24 fechamentos com lição, 22 com lição no próprio cartão.** Na Saúde, a lição vem separada em `scene_4:101–108` e `scene_21:192–194`. Só `st_18:460` fecha sem lição. A semana 6 da Saúde escolhe entre `scene_18:169–170,225` e `scene_18_2:183`. São oito por partida e sete paradas.
- **1C ainda não mudou esses 25 textos.** A R6 já propôs rever 15 fechamentos, contando as duas saídas da Saúde e o corte da moral final (`achados/rodada-6/textos-antes-e-depois.md:22–43,68–86,148–152`). Os lotes de falas da R8 não incluem esses títulos. “Quantos vão voltar?” já existe em `st_14:171`.
- **Três escolhas sem leitura posterior pela história.** `flag_risco`, `flag_prioridade` e `joseph_recado`. Há reações imediatas. Renan já responde conforme a existência de `joseph_relato` (`evolucao_joseph:49–59,86–90`). `flag_festa_seguranca` sempre vira verdadeira, sem escolha (`scene_15:158–160`). A identidade de Valéria na foto só é contada a quem pergunta (`co_12:66–69`).
- Reproduzi por script as sete contagens de palavras e falas. **Retirar “sem nenhuma ação”.** Há atividade em `scene_10:26`, minijogo e decisões em `co_16b:62,87–89`, escolha de foto em `scene_21:178,213` e ramos incompatíveis em `st_18:361–380`. Entre os 755 e os 475 há menu e exploração (`st_01:147,187`). As quatro citações sobre estar online conferem. A frase de capacidade só aparece se algo ficou de fora (`mapa_screen:1068–1070`).

## O que entra, por ganho e trabalho

**1 · Última imagem.** Encontros, cenas e agenda separam cartão e parada (`scripts/mechanics/intermissao_fluxo.rpy:220–244`). **1C** revê os cartões. **2A** põe a imagem na parada (`mapa_screen.rpy:1079–1115`). Continuar já tem foco. Manter Salvar, Menu e resumo consultável. O salvamento automático é opcional (`logic/autosave_marcos:10–12`). Mover o resumo exige 2B. Preservar ligações de 3E antes de salvar e a retomada T05.

- Testar dois lançamentos de **um** biscoito (`st_03:151–161 → st_04:46`), a novidade da Nathalia sem revelar os dez minutos (`scene_17b:20,32–40`) e 48213 sem solução (`co_01:90–92 → co_04:27,91–99`). Perguntar o que a pessoa espera ver depois.
- Mil cadastros e 22% em 30 dias, envio à loja e aposentadoria já estão na R6. Jorge fica até março. Usar a lista do vigia (`co_18:16–21`). Só anunciar o protótipo na semana 6. `st_15:307` já encerrou a 5. O teste falha às **3h**. 2h59 inicia a leitura do registro, pista opcional de César (`intermissoes/saude/s07:20–37`).

**4 · Combinado. 3B** lê `flag_risco` antes do menu (`scene_16:149–168 → scene_20_deploy_final:170–173`). Na reunião diária, César pede a última contagem que passou. Com documento, Daiana procura o limite. No improviso, Emily organiza a conversa. Não inventar aviso ontem, autoria, atraso ou causa. Manter pista e selos. G14 só proíbe dar nota ao texto livre. Preservar maturidade do time e evidências ao encurtar relatórios (`scene_19:182–201`, `scene_21:139–163`).

**2 · Túnel.** Na **3A**, substituir `st_18_lancamento.rpy:168`. Quinta às 14h20, trânsito rumo à Aceleradora, chegada às 15h. A quarta da R8 marca o tempo livre, dia do plantão. Omitir a hora intermediária e o total diário, ambos inventados. Reaproveitar o desenho de `st_03:170–260`, que hoje fixa sábado, biscoito e dois registros. Salvar na entrada. A confirmação se perde. Esperar ou reenviar **o mesmo pedido**. Um café de R$ 5 em ambos. Dois cafés comprados de fato continuam dois (`st_fluxo_duplicado:15–28`). Preservar avanço rápido, teclado, Texto maior e opção sem movimento. Para o motor, usar ambiente `onibus`. O antigo `bus.ogg` aponta para a porta (`data/audio_local.json:132,2828`).

- J01 trata da **exclusão**. A perde ao abrir ou cancelar, B conserva, mas confunde almoços. Sem bancada vale A, conserto com Rafa leva B. Só ampliar os 10% depois do plantão. Rever `st_18:67,102,311` com a versão efetiva, sobretudo “semana passada… consegui apagar”. Mostrar antes que a correção da duplicação chegou ao beta. Lorena já testa o café em `st_16:289`. A ligação opcional de Davi trata também do total atrasado. Preservar H12.
- **3C** já tem o efeito mais forte em `co_18:213–251`. Segunda às 15h, Rosângela dá 18% e 11%, Edson reabre e ninguém liga. Mostrar Neusa sem trocar de aba antes do número. Dispensar novo interlocutor e estagiário atendendo. Em `co_04:91`, 1C já mudou doze para **quase** vinte anos (H13).
- **3B** corta o apagão na foto. H15 trata do cadastro, H11 da última resposta clínica cortada. Sônia não deve abrir histórico restrito nem afirmar recuperação perfeita. A foto tem 24 disparos e escolha própria (`scene_19:220–228`, `scene_21:199–227`). Manter ficha fictícia fora da foto e respeitar C14.

**5 · Objeto.** **3C** mostra a placa pronta uma vez em `co_09_historias.rpy`. Jorge pediu placa, Kauã já escolheu a legenda e mandou imprimir. “Semana seguinte” só se aprende depois, num ramo (`co_07:121`, `intermissoes/corporativo/s02:36–46`, `co_08:54–73`). **3A** guarda em `estado_startup.rpy` apenas se houve o brinde do bug (`st_14:119–124`) e mostra no monitor em `st_16`, com descrição. **3B** mantém o azul de G09. “Verdinha” é piada da Nathalia (`scene_6:166`), sem escolha. Cortar a faixa verde e a montagem em todos os planos.

**3 · Aviso às 212 pessoas. 3A** guarda a frase em `estado_startup.rpy`. Davi diz “eu estou vendo o telefone da Bia”. O protótipo saiu do ar. Às 16h10 de sexta, Vinícius se oferece para assinar. O aviso sai antes das 18h (`st_16b:58–66,119–121,188–205`). Completar **todo** rascunho com exposição desde quarta à noite, acesso fechado, alerta de que Vinícius não liga sobre a bolsa, contato e apuração pendente. Na semana 7, Bia pode citar a frase e perguntar se alguém copiou a lista. O roteiro não confirma cópia, onze acessos, origem comum, inscrição de Rayane ou golpe. Cortar esse gancho. `st_17:177–182` é sobre excluir conta.

## Roteiro A e falas

Sexta da semana 3, em casa, 28 °C e vento. Otávio já recebeu o horário do biscoito, sábado às 19h40 no percurso atual, sexta no legado (`st_08:63–69`). Quem foi à sala de vidro já ouviu a promessa (`intermissoes/startup/s03:58–80`). **2C e 3A** usam o grupo da Lorena em `st_12:72–86`, sem duplicar Otávio no convite opcional. Manter o link do Rafa antes dos contatos. Conversa pessoal iniciada em cena conta em C04 (`decisoes-na-ausencia.md`).

Cortar 20h50 e a saída às nove. Um caminho passa das 21h antes dos contatos, e o corte marca 22h30 (`st_12:18,30–35,70,91`). A regra é não **consertar** depois das nove (`intermissoes/startup/s07:35`). Usar uma imagem dos aparelhos de teste sem expor dados reais. Segunda às 10h, caneca na mão junto ao desenho no vidro. A linha 22 trata do almoço da Bia. A explicação vem em `st_13:56–74,119`.

Ouvi as falas uma por uma com a voz local Microsoft Maria. Manter Vinícius e Tainá. Além dos cortes, faria cinco ajustes.

- Otávio, em vez da descoberta repetida ou do suspense forçado — “Achei o lanche das 19h40. Davi, traz os três celulares segunda?”
- Otávio, sem culpar o dedo após reproduzir a falha — “Olha a segunda linha. O próprio app mandou de novo.”
- Lorena, sem recapitular a semana 1 — “E aí, vai arriscar um café?”
- Neusa, sem explicar a piada — “Ué. Nem abri o e-mail.”
- Jorge, em vez da frase de efeito — “Kauã, precisava ser dourada?”

## 6 · Trocar o ônibus pela vaga que você viu

Saúde vai ao Instituto às 14h no “último dia”, sem dia civil. Startup vai à Aceleradora na quinta. A previsão de céu limpo e 24 °C não comprova um trajeto comum (`achados/rodada-8/celular.md:182–189`, `scene_21:37–47`). Emily entrega o caderno a quem conversou com ela (`intermissoes/saude/s08:18–46`). As vagas são caminhos alternativos para a mesma pessoa.

**Minha proposta para 3E e 3D.** Na cozinha da semana 7 (C08), guardar só nesta partida a última empresa que a pessoa explorou com Rafa. No epílogo, o portal já acende. Em vez da rotação fixa, mostrar aquela vaga com um detalhe reconhecível da demonstração e a pergunta original. Dois almoços para GranaGo, ficha fictícia interrompida para Saúde ou manchete de 2008 para Compasso. Sem visita, manter a ordem fixa atual. Sem enviar mensagem, prêmio ou lembrança entre partidas. Texto legível sem som ou movimento. Custo pequeno, risco de sugerir a vaga errada ao carregar. Conferir recusa e cada destino. Arquivos de C08 e `scripts/mechanics/epilogo_vivo.rpy:44–49,189–193,521–532`, preservando `scene_epilogo_conquistas_final:90–103`. A demonstração entre rotas já foi aprovada (`votos.md:148`). Esta ligação com o portal ainda é proposta.
