# Figurinos do elenco visual

Data: 09/11/2026. Base: `d76f97b`. Foram adicionadas **20 roupas** às três já integradas de Emily, Lorena e Jorge: **23/23 identidades com sprite têm uma roupa adicional e um encontro jogável que a usa**. As seis pessoas representadas apenas por diálogo estão separadas abaixo e não entram nessa fração.

## Acompanhamento

A ferramenta TodoWrite não está disponível nesta sessão. Registro equivalente:

- [completed] Inventariar as 23 identidades visuais, os seis NPCs por diálogo e as artes da campanha menor.
- [completed] Abrir cada referência com view_image; gerar 20 variantes por identity-preserve no image_gen integrado.
- [completed] Conferir individualmente identidade, acessórios, roupa, pose, corpo inteiro e canal alpha; copiar as 20 artes selecionadas.
- [completed] Declarar os sprites adicionais e escolher encontros com continuidade de roupa.
- [completed] Validar cobertura, originais, alpha e continuidade com quatro testes Python.
- [completed] Rodar a suíte figurinos no SDK e conferir as capturas compostas sobre cenário.
- [completed] Registrar o resultado do motor e entregar os arquivos ao coordenador para integração e limpeza.

## Decisão de integração

Cada nova roupa tem uma pose. A cena usa o atributo `retorno` desde a entrada até a saída; nenhum alias global ou callback troca expressões durante o jogo. Nos vinte encontros escolhidos, as trocas de pose foram explicitamente substituídas pela pose adicional para impedir o retorno involuntário à roupa original. Os diálogos, escolhas, recompensas, custos e relações continuam nos mesmos labels. As demais cenas conservam seus atributos e expressões originais. Essa escolha oferece uma roupa utilizável sem fingir que existem vinte novos bancos completos de emoções.

Os três pares anteriores mantêm suas duas poses: `campo_neutral/campo_thinking`, `pesquisa_neutral/pesquisa_thinking` e `arquivo_neutral/arquivo_thinking`. A decisão é por ocasião, não um calendário automático: a roupa adicional aparece no encontro indicado, não em toda cena futura da pessoa. A roupa de Michelle sem jaleco aparece na revisão administrativa da sala das médicas; o atendimento continua com o jaleco original. Edson conserva colete refletivo, capacete e botas.

## Cobertura e caminho para jogar

As conversas da intermissão são opcionais. Escolha a rota, abra o local e converse com a pessoa na semana ou na ordem de encontro indicada. Os fios da Saúde avançam pelo número de conversas já concluídas com aquela pessoa, independentemente da semana. A roupa não exige um item ou uma compra.

| Personagem / ID | Ocasião | Label real | Atributo |
| --- | --- | --- | --- |
| Lucas / `developer_ai` | Segundo encontro do fio de conversas | `im_saude_fio_developer_ai_2` | `retorno` |
| Joseph / `developer_coding` | Segundo encontro do fio de conversas | `im_saude_fio_developer_coding_2` | `retorno` |
| Robert / `developer_management` | Segundo encontro do fio de conversas | `im_saude_fio_developer_management_2` | `retorno` |
| Daiana / `developer_quality` | Segundo encontro do fio de conversas | `im_saude_fio_developer_quality_2` | `retorno` |
| Heitor / `developer_project` | Segundo encontro do fio de conversas | `im_saude_fio_developer_project_2` | `retorno` |
| Mateus / `developer_security` | Segundo encontro do fio de conversas | `im_saude_fio_developer_security_2` | `retorno` |
| César / `developer_test` | Terceiro encontro: testes improváveis | `im_saude_fio_developer_test_3` | `retorno` |
| Nathalia / `doutora_2` | Terceiro encontro: revisão dos avisos da tela | `im_saude_fio_doutora_2_3` | `retorno` |
| Michelle / `doutora_1` | Semana 4: revisão administrativa na sala das médicas | `im_saude_s4_conversar_doutora_1` | `retorno` |
| Tainá / `st_mentora` | Semana 4: sexta-feira dos mil cadastros | `im_startup_s4_conversar_st_mentora` | `retorno` |
| Otávio / `st_techlead` | Semana 4: sexta-feira dos mil cadastros | `im_startup_s4_conversar_st_techlead` | `retorno` |
| Davi / `st_mobile` | Semana 4: sexta-feira dos mil cadastros | `im_startup_s4_conversar_st_mobile` | `retorno` |
| Vinícius / `st_ceo` | Semana 4: sexta-feira dos mil cadastros | `im_startup_s4_conversar_st_ceo` | `retorno` |
| Bia / `st_estudante` | Semana 4: sexta-feira dos mil cadastros | `im_startup_s4_conversar_st_estudante` | `retorno` |
| Valéria / `co_mentora` | Semana 4: almoço após o acordo de escopo | `im_corporativo_s4_conversar_co_mentora` | `retorno` |
| Kauã / `co_dev` | Semana 4: almoço após o acordo de escopo | `im_corporativo_s4_conversar_co_dev` | `retorno` |
| Ingrid / `co_qualidade` | Semana 4: almoço após o acordo de escopo | `im_corporativo_s4_conversar_co_qualidade` | `retorno` |
| Rosângela / `co_supervisora` | Semana 4: almoço após o acordo de escopo | `im_corporativo_s4_conversar_co_supervisora` | `retorno` |
| Edson / `co_solicitante` | Semana 3: retorno de campo para rever a tela | `im_corporativo_s3_conversar_co_solicitante` | `retorno` |
| Colega de República / `npc_roommate` | Fim da semana 1: conversa em casa | `st_03_casa_sem1` | `retorno` |
| Emily / `developer_requirements` | Segundo encontro: experiência no suporte | `im_saude_fio_developer_requirements_2` | `campo_neutral` |
| Lorena / `st_qualidade` | Semana 7: retorno de pesquisa | `im_startup_s7_conversar_st_qualidade` | `pesquisa_neutral` |
| Jorge / `co_legado` | Semana 5: conversa no arquivo | `im_corporativo_s5_conversar_co_legado` | `arquivo_neutral` |

O colega usa a roupa adicional ao voltar para casa na rota Startup na semana 1; nas outras primeiras apresentações, o sprite original continua presente. As roupas de Emily, Lorena e Jorge já existiam na base e não foram regeneradas.

## Arquivos, prompts e proveniência

As vinte saídas finais estão em `game/images/evolucao/figurinos/<id>_retorno.png`. Cada arquivo é uma cópia sem alteração da saída do **image_gen integrado** em `C:/Users/Felipe/.codex/generated_images/01a1c17c-8291-7670-9ec7-f32e8a5c1fab/`. Não houve CLI/API nem remoção de fundo por código. As imagens originais em `game/images/characters/` não foram alteradas.

`docs/arte/figurinos-proveniencia.json` contém para cada uma das vinte saídas: referência original, prompt completo enviado, gerador, origem exata, destino final, hashes, formato e contagem de alpha. O prompt define a imagem original como alvo e única referência de identidade; pede mudança somente de roupa e preserva rosto, cabelo, pele, acessórios, gesto, enquadramento e estilo.

### Conferência individual

- **Lucas**: A jaqueta jeans está aberta sobre a camiseta ocre. Lucas puxa uma cadeira para mostrar o teste que fez. Identidade e acessórios comparados com `developer_ai/positive.png`; corpo inteiro e pés preservados.
- **Joseph**: De cardigã azul-petróleo e camisa clara, Joseph apoia a caneca e retoma uma história de outro emprego. Identidade e acessórios comparados com `developer_coding/neutral.png`; corpo inteiro e pés preservados.
- **Robert**: Hoje Robert trocou a camiseta listrada por uma camisa verde com bolso. A prancheta continua junto dele. Identidade e acessórios comparados com `developer_management/serious.png`; corpo inteiro e pés preservados.
- **Daiana**: Daiana chega com um cardigã terracota sobre a blusa clara e o caderno de sempre debaixo do braço. Identidade e acessórios comparados com `developer_quality/positive.png`; corpo inteiro e pés preservados.
- **Heitor**: Heitor afrouxa o blazer azul-marinho e mostra uma anotação no celular. Identidade e acessórios comparados com `developer_project/confident.png`; corpo inteiro e pés preservados.
- **Mateus**: O colete de bolsos está aberto sobre a camiseta cinza. Mateus pega o celular para mostrar uma foto. Identidade e acessórios comparados com `developer_security/serious.png`; corpo inteiro e pés preservados.
- **César**: De moletom aberto e jeans, César já está com o celular na mão, pronto para inventar outro teste. Identidade e acessórios comparados com `developer_test/confident.png`; corpo inteiro e pés preservados.
- **Nathalia**: Sem o jaleco, de camisa azul-clara, Nathalia aproveita a pausa fora das consultas para rever os avisos da tela com você. Identidade e acessórios comparados com `doutora_2/neutral.png`; corpo inteiro e pés preservados.
- **Michelle**: Fora do atendimento, Michelle veste um cardigã castanho sobre a camisa clara. A conversa de hoje é sobre a pilha de relatórios. Identidade e acessórios comparados com `doutora_1/neutral.png`; corpo inteiro e pés preservados.
- **Tainá**: Tainá está de blazer leve e jeans nesta sexta. O caderno com abas continua a postos. Identidade e acessórios comparados com `st_mentora/neutral.png`; corpo inteiro e pés preservados.
- **Otávio**: Otávio trocou o cardigã pela camisa de mangas curtas. Na mão, a mesma caneca de borda azul. Identidade e acessórios comparados com `st_techlead/neutral.png`; corpo inteiro e pés preservados.
- **Davi**: Davi chega de jaqueta azul-petróleo e jeans, com os fones no pescoço. Identidade e acessórios comparados com `st_mobile/neutral.png`; corpo inteiro e pés preservados.
- **Vinícius**: O blazer claro de Vinícius parece escolhido para a foto da comemoração. Identidade e acessórios comparados com `st_ceo/neutral.png`; corpo inteiro e pés preservados.
- **Bia**: Bia está de moletom lilás e calça de bolsos. O golfinho rosa continua pendurado na mochila. Identidade e acessórios comparados com `st_estudante/neutral.png`; corpo inteiro e pés preservados.
- **Valéria**: Valéria veste um cardigã azul-petróleo nesta sexta. As pastas vinho vieram junto. Identidade e acessórios comparados com `co_mentora/neutral.png`; corpo inteiro e pés preservados.
- **Kauã**: Kauã aparece de jaqueta jeans, sem largar o notebook com os adesivos de natureza. Identidade e acessórios comparados com `co_dev/neutral.png`; corpo inteiro e pés preservados.
- **Ingrid**: Ingrid está com um colete de bolsos sobre a camiseta clara, tablet e caneta já na mão. Identidade e acessórios comparados com `co_qualidade/neutral.png`; corpo inteiro e pés preservados.
- **Rosângela**: Rosângela trocou a camisa verde por um blazer vinho. Os fones continuam no pescoço, prontos para a próxima chamada. Identidade e acessórios comparados com `co_supervisora/neutral.png`; corpo inteiro e pés preservados.
- **Edson**: Sob o colete refletivo, Edson veste uma camisa de trabalho clara, com as mangas dobradas. Identidade e acessórios comparados com `co_solicitante/neutral.png`; corpo inteiro e pés preservados.
- **Colega de República**: Seu colega está de moletom verde e calça de malha, com a caneca na mão. Os fones descansam no pescoço. Identidade e acessórios comparados com `amigo/base.png`; corpo inteiro e pés preservados.

Todas as saídas são PNG RGBA 1024×1536. O alpha produzido varia de 0 a 254; há mais de 40% de pixels totalmente transparentes e mais de 15% de pixels acima de 239 em cada arte. As cores escondidas nos pixels com alpha zero podem aparecer como brilho no preview bruto, mas esses pixels são transparentes na composição do jogo. O canal foi preservado.

## Reuso da campanha menor

Foram examinados `X:/dev-tmp/Requirements-Whisper/campanha-completa/worktree/docs/ARTES-ROUPAS-CARLOS-RODRIGO.md`, `ARTES-ROUPAS-LIA-JULIO.md` e os sprites de Carlos, Rodrigo, Júlio, Lia e Sabrina. Carlos e Rodrigo lembram César e Robert pela ideia visual, mas os desenhos são reinterpretações: proporções e linhas diferentes, sem os mesmos objetos e identificação. Júlio usa uma representação bem mais simples e sem os objetos de Joseph. Lia tem pele, rosto e cabelo diferentes de Daiana e Emily; Sabrina também não é uma identidade atual equivalente. Não foram associados por nome parecido ou renomeados para completar a contagem. As novas roupas partem dos sprites canônicos da base atual.

## Seis pessoas sem sprite

São participantes em cena por fala e narração, sem image tag, declarações de imagem ou arte base. Não têm roupa visual adicional nesta entrega e **não estão cobertas pelos 23/23**. Adicionar um sprite a elas exige primeiro criar uma identidade base; não é correto contar uma imagem isolada como variante.

| Pessoa / ID | Participação atual | Caminho para eventual arte base + alternativa |
| --- | --- | --- |
| Sônia / `saude_npc_recepcao` | Recepção na mentoria de Nathalia; conversa sobre acesso à agenda | Base de expediente da recepção e uma segunda blusa de trabalho no retorno; preservar a mesma identidade, sem vestir jaleco clínico. |
| Seu Ivo / `saude_npc_ivo` | Paciente do ambulatório no segundo encontro | Roupa civil de consulta e outro conjunto civil num retorno; não inferir uniforme ou condição física pelo tabagismo. |
| Dona Célia / `saude_npc_celia` | Paciente que experimenta o questionário na mentoria | Roupa civil confortável e uma peça de sobreposição no retorno; aparência própria, sem copiar a médica. |
| Joana / `st_npc_joana` | Estudante de Letras com baixa visão, Clube das Testers | Conjunto cotidiano de campus e outra blusa/cardigã em novo teste; manter celular e forma de uso por áudio; baixa visão não define rosto ou figurino. |
| Rayane / `st_npc_rayane` | Educação Física, entrega por bicicleta aos sábados, Clube das Testers | Roupa cotidiana de campus e roupa de dia de entrega, se esse encontro for escrito; não introduzir uniforme ou marca sem contexto. |
| Ítalo / `st_npc_italo` | Calouro de Engenharia, primo de Rayane; entra no quarto encontro | Conjunto de matrícula e outra camisa no teste seguinte; criar a mesma pessoa em duas ocasiões, sem reutilizar o corpo de Davi. |

Os caminhos acima são propostas de direção, não artes existentes nem tarefas concluídas. Não foram inventados rostos para contornar a falta de referências.

## Verificação

- `python -m unittest tools.test_figurinos -q`: **4 testes passaram**. Verificam conjunto exato de 23 identidades, declaração e uso em label real, nenhuma volta à roupa original dentro do encontro, arquivos distintos das referências, alpha, formato e presença dos atributos originais nas demais cenas.
- `game/tests/figurinos.rpy`: **24/24 casos e 25 asserções passaram no motor**, incluindo os 23 caminhos reais e a conferência das declarações. Log da rodada coordenada: `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-root/figurinos.log`.
- `inspecao_figurinos`: **4/4 casos passaram**. Foram inspecionadas as composições reais de Michelle, Davi, Ingrid e colega em `qa-root/capturas/depois/figurino_*.png`: rostos e acessórios reconhecíveis, roupa legível e fundo visível junto do recorte, sem halo opaco. São quatro amostras de composição; não se afirma captura individual de todos os 23 encontros.
- A primeira rodada parou no caminho do colega porque a tela de contatos prevista pela cena exige ser fechada. O teste e a captura passaram a usar o botão de fechar antes de seguir até o figurino; a repetição completa passou. Nenhuma alteração de história foi feita para contornar o harness.
- As apresentações novas usam as constantes `NOME_*` do jogo, assim como as novas reações narrativas. A tabela documental conserva os nomes visíveis atuais para facilitar a conferência.
- Preservação dos originais: nenhum PNG em `game/images/characters/` foi editado. Nenhuma imagem foi criada em um caminho que já existia.
