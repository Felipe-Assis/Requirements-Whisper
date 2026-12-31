# Núcleo dos favores: o que está implementado

**Status em 11/11/2026 (Sol).** O núcleo, o mapa, as salas, a posse de objetos e os retornos existem no motor e têm testes. Este documento descreve só o que roda; o que falta está em [Lacunas](#lacunas). Narrativas e contrato: [`favores-integracao-narrativa.md`](favores-integracao-narrativa.md). Regras de conclusão e posse: [`recompensas-favores.md`](recompensas-favores.md).

## Como uma etapa chega ao jogador

1. **Mapa.** Cada etapa dos 14 roteiros é uma ação do tempo livre (`acao = "favor"`) numa sala real. O motor só a oferece se: semana dentro da janela, bloco principal (nenhum favor ocupa as noites reservadas de aula e grupo), etapa ainda não feita, a anterior feita em **semana anterior** (exceção: seleção de fotos e relato de Joice), convite não recusado, Joice conhecida quando a história a envolve, e as condições próprias (duas conversas com Joice antes da foto, conversa da semana 6 antes de confirmar o concurso). A ordem entre favores diferentes nunca é imposta.
2. **Custo.** O trajeto é cobrado ao ir (o jogador foi mesmo). Os minutos e a energia da etapa são cobrados **só depois do aceite** e **uma única vez**: convite recusado ou adiado não custa nada; etapa interrompida depois de iniciada custa uma vez e, retomada, só o trajeto.
3. **Cena.** `favor_executar` chama o label de Astra (`favor_historia_<id>` ou `favor_jardim_joice`) com a etapa já autorizada. Na saída, mesmo com retorno `False`, os contatos voltam à disponibilidade de origem e `favor_pessoa`, `favor_banco`, `joice` e `npc_roommate` são escondidos.
4. **Estado.** Tudo que a narrativa grava passa por `favor_escolher`, `favor_retornar`, `favor_concluir`, `favor_entregar`, `favor_emprestar`, `favor_devolver` e `favor_trocar`. Cada escrita substitui o registro por uma cópia, para o rollback restaurar escolha, item e conclusão juntos. Reconsultar nunca repete uma entrega.

Visitas extras (`continuidade`) exigem favor concluído, reserva combinada na história (`acesso=True`) e uma janela posterior ao combinado (na última semana da janela, a mesma ocasião vale). A sala reservada (bancada, estúdio, sala de fazer) só aparece no mapa nessa janela e some depois; quem está dentro dela não a perde.

## Lugares e salas novos

Cinco lugares no mapa, nas posições conferidas sobre `cidade_base.png`: Mercado das Oficinas (Botafogo), Cineclube do Centro e Galeria Estação (Centro), Academia Passo Livre e Centro Comunitário Pontes (Laranjeiras). A Biblioteca das Palmeiras ficou de fora: os roteiros 02 e 08 usam a sala de estudo que já existe.

Dezessete salas, com o fundo real da pasta `images/favores/bg/`: praça (tarde e feira), cozinha da República, abrigo do Aterro, orla, café, ateliê e salão do mercado, foyer e sala do cineclube, corredor, balcão e bancada da galeria, recepção e estúdio da academia, entrada, sala comunitária e sala de fazer do Centro Pontes. O jardim de Joice é uma etapa própria na casa dela, independente de aceitar a foto.

**Navegação.** Dentro de uma sala, faixas rotuladas (portas) levam às salas do mesmo prédio sem gastar minutos e sem voltar ao mapa; têm destaque no mouse e foco no teclado. O botão **Objetos desta sala** abre os objetos reais que existem em disco e cuja condição vale agora; examinar não gasta tempo, não entrega nem empresta nada.

## O que fica com o jogador

- **Mochila:** objetos próprios e empréstimos (dono e prazo; prazo vencido aparece como pendente).
- **Notebook, aba Favores:** cada favor com etapas, janelas, conclusão e objetos; o jardim de Joice quando visitado. **Documentos:** folha da prova, receita e folhas de catálogo recebidas.
- **Aviso:** aceite e conclusão usam o símbolo do favor e sons que o jogo já tinha (`feedback_positive`, `recompensa`).
- **Epílogo:** a montagem de Astra é chamada uma vez, só para quem tem algo a lembrar.

## Verificação

- **Unitária** (`python -m unittest tools.test_favores_integracao`, 42 casos): posse, prazo, troca, ouvintes de feedback, ordem, janelas, variantes da foto, jardim, cobrança única, restauração de contatos, quarto, balões, folhas com arte real, dados e arquivos.
- **Motor, SDK 8.5.3** (lint sem avisos: 418 imagens, 122 telas): `favores_integracao` (31 casos: mapa, três rotas, custo, recusa, interrupção, rollback, salvar/carregar, mochila, notebook, portas por mouse e teclado, objetos em oito salas, quarto, balões, salas reservadas, epílogo, amizade), `favores_historias_fluxo` (126 percursos de Astra, 14 histórias × 3 rotas × 3 variantes) e `favores_campanha`.
- **Campanha real** (`favores_campanha`, 27 casos aprovados na rodada final): o piloto automático joga cada rota de `Start()` ao epílogo, guiado só no mapa. Três casos levam o jantar da semana 3 ao retorno da semana 4 com salvar/carregar e desfazer; 24 casos (8 conjuntos × 3 rotas) percorrem todos os favores. Em até seis pausas por partida: salvar, apagar o estado, carregar, conferir estado idêntico e invariantes (nada cobrado ou entregue em dobro); na primeira, também desfaz e refaz. Resultado: **todas as etapas definidas dos 14 favores (incluindo continuidade, o relato do concurso, as três visitas ao jardim e as variantes café e saída curta da foto) foram realizadas nas três rotas**; a foto de Joice leva o bilhete ao quarto pela escolha da história. A cobertura exata por favor e rota (JSON por caso e `MATRIZ.txt`) fica em `X:/dev-tmp/requirements-whisper/integracao-favores-orca/sol/cobertura-rodada4`.
- **Regressão**: `ponta_a_ponta`, `mundo_rotina`, `agenda_semanal`, `cidade_aberta`, `joice`, `joice_percurso` aprovadas. Não são falhas do núcleo: `intermissoes.opcoes_tempo_e_energia` (já falha no commit anterior: ignora a visita pública da cidade aberta) e comparações de captura das suítes `favores` e `conquistas_consulta`, que dependem do tamanho da janela e das capturas-base de cada máquina.
- **Defeitos encontrados pela campanha e corrigidos**: conversa de Joice na semana 2 caía em erro (`[joice_fato[titulo]]`); lugares dos favores fechavam em blocos que começam às 18h (achado do auditor); a continuidade de varal e foto pedia uma reserva que as histórias não oferecem; o resumo do tempo livre somava amizade já no máximo.

## Segunda rodada: quarto, arte, salas reservadas e balões

- **Quarto.** Objetos próprios com arte (retrato e bilhete de Joice, impressão do varal, zine de Nara, passe, cartões, suporte de fotos, caderno de campo) podem ficar à vista. A escolha de destino das histórias (`destino_presente`, `destino_impressao`) move o mesmo objeto; a sala **Seu quarto** (na República, só quando há algo seu para deixar ou guardar) deixa mover entre mochila e quarto. Cada objeto tem lugar fixo (mesa, criado-mudo ou parede) e o quarto recusa quando enche, em vez de sobrepor. Em qualquer cena que mostre o quarto (`bg quarto_manha` ou `quarto_noite`) os objetos reaparecem; o que sai por troca ou devolução não volta, nem depois de carregar um save.
- **Arte real.** `favor_item_imagem` liga cada item ao arquivo que existe: folha da prova (corrigida ou revisada), cartão e programa do cineclube (duas peças), impressão da tarde de Iara, cartão da academia (com ou sem carimbo conforme a visita), chave no gancho, receita do jantar, suporte de fotos, cartões da mostra. Itens sem arquivo (desenho e receita da feira, câmera, tigela do jardim, caderno amarelo de Aline) seguem sem imagem. Nenhum nome de arquivo foi aproximado: peças parecidas de outro objeto (`feira_camera`, `bento_tigela`) não substituem o item.
- **Salas reservadas.** A mesa de artistas (corredor da galeria) e a cabine do cineclube viraram salas só da visita combinada, com porta a partir da sala vizinha. Os dois usam fundos que já existem (corredor da galeria e sala de projeção escura); a arte própria da cabine continua pendente.
- **Balões do mapa.** Helena, Nara, Sérgio, Antônio, Aline e Bento aparecem no balão do lugar enquanto há uma etapa aberta de um favor que você aceitou. Ter o nome no catálogo não faz ninguém aparecer, e quem ainda não convidou não aparece. O retrato é um recorte do sprite aprovado; Nair, Lia, Guto, Celina, Ademar, Dora e Iara continuam só por fala.
- **Horário.** Etapas e salas dos favores abrem no tempo livre, inclusive nos blocos que começam às 18h (Startup 6 e Corporativo 8), e fecham nas noites de terça e quinta no campus.
- **Percurso real.** `favores_campanha` joga a campanha pelo piloto automático desde `Start()` até o jantar na semana 3 e o retorno na semana 4, nas três rotas, com salvar/carregar e desfazer no meio.

## Lacunas

- **Sem arte própria**: o desenho e a receita copiada da feira aparecem só como documento de texto. A cabine do cineclube e a mesa de artistas usam o fundo da sala vizinha (sala de projeção e corredor da galeria) até existir arte.
- **Quarto**: os objetos ficam na camada de telas, acima dos sprites; em cenas com personagens à direita podem cobri-los. A tigela do jardim não tem sala própria para aparecer: só na mochila enquanto emprestada.
- **Navegação** (da revisão independente, sem implementação): hotspots dentro da própria sala, portas nos prédios das rotas, lista de salas recolhível, fundos noturnos próprios para o café e o refeitório e transição entre salas sem `with`.
- **Capa e HUD**: fora do escopo desta frente; o título do menu principal sobrepõe o mapa e o caderno na capa nova (ver relatório de entrega).
