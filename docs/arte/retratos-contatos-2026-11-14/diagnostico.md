# Diagnóstico de crop e escala nos contatos

Escopo somente leitura. Não rodei SDK, editei fontes/PNG/testes, fiz commit ou tentei limpeza. O único arquivo produzido é este parecer.

## Causa e evidências

1. `game/data/contatos_cidade.rpy:79–125` aponta 16 contatos para sprites (neutral, positive ou poses da Copa), e `:127–131` aplica a todos o recorte genérico `(160, 0, 704, 704)`. Esse quadrado termina em y=704 e conserva bastante tronco. Ele não constitui um retrato dedicado. A auditoria visual independente da outra frente confirmou 16 recortes excessivamente abertos e 31 retratos próprios.
2. Não há evidência documental de que `crop` seja ignorado por `fit`. A documentação oficial LOCAL do SDK em `C:/Program Files (x86)/renpy-8.5.3-sdk/doc/transform_properties.html:797–803` define crop como `(x, y, width, height)`; `:1093–1100` fixa a ordem: crop primeiro, xysize depois. Componentes inteiros são coordenadas absolutas; crop_relative não muda esses inteiros.
3. Para um sprite1024×1536 com crop704×704, o resultado geométrico esperado é um quadrado704×704 antes da escala. No chat (`game/scripts/mechanics/chat_screen.rpy:50`), crop+xysize96+contain já estão no mesmo Transform, portanto a documentação prevê96×96 do recorte. Na grade (`contacts_screen.rpy:58,60`), há um Transform interno com crop/contain e outro externo `contact_icon` (`:11–12`) que força140×140 sem fit. Um recorte quadrado não muda de proporção; um retrato próprio não quadrado pode ser esticado pelo Transform externo depois do contain interno.
4. O SDK encaminha o render para `RenderTransform(self).render` em `renpy/display/transform.py:1070–1099`. A implementação Cython/biblioteca desse renderer não está como fonte Python no SDK instalado; este diagnóstico não substitui a reprodução do coordenador no motor.

## Correção mínima recomendada

A decisão da coordenação de produzir 16 retratos próprios resolve a raiz visual. Mudar seus campos portrait para os novos arquivos e retirar a atribuição genérica de portrait_crop. Manter os 31 retratos próprios já corretos e o retrato novo de Nina.

Na grade, colocar caminho, `xysize=(140,140)` e `fit="contain"` no MESMO Transform e remover o redimensionamento externo `at contact_icon`. Manter `at grayscale_icon` apenas no estado indisponível; ele altera cor/alpha, não geometria. No chat, conservar o mesmo padrão com96×96, retirando a consulta de crop quando não houver mais cadastros que o usem. Não é necessário um serviço, novo formato de dados ou uma segunda lista de retratos.

Para preservar rigorosamente o espaço reservado de140×140 na grade (os retratos existentes têm proporções variadas), pode-se usar um `fixed`140×140 com a imagem contain centralizada dentro. Esse wrapper é só um slot de layout e NÃO deve reescalar o filho; evita variar a altura da linha/nome quando um retrato é mais largo que alto. Uma transformação externa140×140 voltaria a causar o problema. O mesmo princípio vale ao slot96 do cabeçalho, caso seja necessário manter sua largura reservada.

## Consumidores e cobertura

- Só as duas telas citadas consomem `portrait_crop` no código atual; não há máscara circular nessas telas. Os círculos96/144 dos relatórios anteriores são provas de QA, não um mecanismo de renderização do jogo.
- `chat_amigo` passa o portrait do contato ao screen (`chat_screen.rpy:181–195`). chat_abrir mantém chat_contato_ativo, e o after-load restaura o mesmo id; não achei um reset de id que explique crop ausente nessa passagem.
- `tools/test_chat_roteiro.py:61–65` chama o cadastro de retratos reais, mas verifica apenas47 registros e existência do arquivo. `game/tests/chat_roteiro.rpy:26–30` também verifica apenas quantidade/loadable. Esses checks aceitam um sprite de corpo inteiro.
- `game/tests/contatos_completos.rpy:36–67` testa quantidades, rolagem/capturas e retorno da tela; `:69–106` cobre teclado/chat e filtro de conhecidos. Nenhuma asserção diferencia retrato de sprite nem mede proporção da imagem.

Verificações proporcionais:47 caminhos devem resolver para retratos dedicados (incluindo os paths especiais Lorena/Bia/Celina), sem crop de sprite; conferência visual dos47 a140px e96px; casos disponível/indisponível e viewport normal/ampliado no motor. Um exemplo não quadrado ajuda a confirmar que contain preserva a proporção em vez de esticar o rosto.
## Adendo — chat salvo com argumento de imagem antigo

A coordenação reproduziu no motor uma segunda causa concreta: um chat salvo aberto pode conservar no argumento `char_image` o caminho de sprite usado antes da troca do cadastro. O contato ativo continuava correto; o problema era o argumento persistido. Na reprodução controlada, os dois casos normal/ampliado falharam ao conferir o arquivo efetivamente usado pelo widget. Essa evidência complementa o diagnóstico inicial de enquadramento; não significa que o renderer ignore crop.

Revisão somente leitura da correção em `game/scripts/mechanics/chat_screen.rpy`: a tela mantém a assinatura anterior e calcula `retrato_atual = AMIGOS_DATA.get(chat_contato_ativo, {}).get("portrait", char_image)` a cada interação, passando essa variável ao Transform96×96 com contain. Para contatos válidos, o cadastro atual prevalece sobre o argumento antigo. Para um id ausente, o argumento original continua sendo o fallback. O catálogo auditado tem portrait não nulo e existente nos47 contatos; não há um caso real de chave portrait=None que prejudique esse fallback.

Não encontrei regressão concreta no fluxo nem no after-load. O único chamador de produção é `chat_amigo`: ele executa chat_abrir, que define chat_contato_ativo para o contato selecionado, e depois passa nome/imagem ao screen. Ao carregar, `__reset_chat_transient` limpa somente estado transitório e chama chat_restaurar_historico; esta função restaura o id válido a partir de chat_contato_ativo ou amigo_selecionado e reinicia a interação. Assim a consulta usa a identidade correta e o catálogo novo. O argumento antigo e a pilha do call screen são mantidos, preservando compatibilidade do save. Não há outro chamador de produção com um id ativo divergente do contato mostrado.

O novo testcase `retrato_atual_ao_carregar_chat_com_argumento_antigo` é adequado: prepara Rafa ativo, chama a tela com o sprite antigo, confere o arquivo de folha do widget `chat_retrato`, salva/carrega e confere novamente o id ativo e o arquivo efetivo. Os dois parâmetros cobrem texto normal/ampliado. O helper de teste percorre os filhos dos Transforms até o Image.filename; isso verifica a imagem renderizada, enquanto a checagem anterior de scope.char_image sozinha comprovava apenas o argumento encaminhado. A saída por Esc e a fala final também verificam que a chamada continua no mesmo fluxo.

**Correção aprovada, sem achado bloqueante no escopo desta revisão.** Não executei SDK/testes, editei código/PNG, fiz commit ou limpeza. Somente este adendo foi acrescentado. O resultado da rodada final do motor pertence à execução serial da coordenação; a análise acima não o antecipa.