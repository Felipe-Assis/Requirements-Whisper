# CGs e artefatos de Nina e Lia — 14/11/2026

**Decisão: nenhuma CG ou imagem de artefato precisa ser regenerada para este ajuste de figurinos.** Foram inspecionadas visualmente as 40 CGs atuais e os 12 artefatos/objetos ligados ao concurso e ao jantar. Nina não é desenhada em nenhuma CG. Lia aparece somente em `favor_jantar.png`, usando o figurino principal de cozinha que permanece nesta entrega.

Esta é uma auditoria independente, somente de leitura dos recursos e fontes. Não houve geração de arte, edição de PNGs, execução do SDK, commit ou limpeza. O relatório é o único arquivo permanente produzido por esta frente; as três folhas de inspeção temporárias ficam na pasta exclusiva da coordenação.

## Evidências dos consumidores

| Recurso | O que a imagem mostra e como é usado | Decisão |
|---|---|---|
| `game/images/cgs/j3.png` | Joice usa vestido ocre, ao lado da peça autoral amarela no manequim. Não há Nina; os figurantes ao fundo são pessoas anônimas. A chamada `cg_mostrar("j3")` está na etapa `evento` de `game/story/favores/03_concurso_joice.rpy`. O próprio roteiro confirma na etapa `confirmar` que a peça será mostrada no manequim, sem usar um retrato de Nina. | Preservar. Trocar o vestido de Joice ou a peça autoral anteciparia uma alteração fora deste pedido. |
| `game/images/cgs/favor_jantar.png` | Lia, à esquerda, usa camiseta vermelha, avental claro e calça escura; Guto está à direita. A chamada ocorre na etapa `preparar` de `game/story/favores/05_jantar.rpy`, entre exibições das poses principais de Lia. | Preservar. A mudança solicitada é da roupa alternativa, usada no retorno e na continuidade; essas etapas não chamam uma CG. |
| Demais 38 CGs | As imagens mostram os personagens profissionais das rotas, Joice, os outros personagens de favores/Copa ou ambientes. Não há Nina nem outra ocorrência de Lia. As variantes diurnas/noturnas também foram vistas. | Preservar. |
| Concurso: ficha, convite, regulamento, amostra de tecido e duas peças sobre cadeira | Documentos, desenhos e a peça amarela de autoria de Joice. Não há uma representação de Nina. Os desenhos de moda da ficha não têm sua identidade, afro ou pele. `favor_historia_asset("peca_cadeira")` resolve para a versão original/simplificada da peça conforme a escolha, sem retrato da participante. | Preservar. O novo vestido pessoal de Nina não substitui o projeto de Joice. |
| Jantar: receita, bilhete/tigela, mesa aberta/recolhida, panela e prateleira | Objetos e documentos, sem desenho de Lia ou roupa pessoal. | Preservar. |

Os reencontros de `game/story/intermissoes/convivencia.rpy` usam os sprites alternativos de Nina e Lia por meio da agenda e das poses existentes, sem introduzir CGs. Os retratos do celular/mapa vêm dos caminhos próprios em `game/data/contatos_cidade.rpy` e `game/data/favores_mundo.rpy`; a atualização do retrato de Nina pertence à produção do novo vestido. O retrato de avental de Lia continua coerente com a identidade e o figurino principal preservados.

## Inspeção visual

As duas folhas de CGs foram montadas para inspeção, com vinte imagens identificadas em cada uma. `j3.png` e `favor_jantar.png` também foram abertos individualmente em tamanho próprio para conferir identidade e roupa. Uma terceira folha reúne os doze objetos/artefatos pertinentes.

Temporários descartáveis desta auditoria, sujeitos à limpeza centralizada da coordenação:

- `X:/dev-tmp/requirements-whisper/figurinos-nina-lia-20261114/auditoria-cgs/cgs-1.jpg`
- `X:/dev-tmp/requirements-whisper/figurinos-nina-lia-20261114/auditoria-cgs/cgs-2.jpg`
- `X:/dev-tmp/requirements-whisper/figurinos-nina-lia-20261114/auditoria-cgs/artefatos-1.jpg`

## Hashes dos recursos preservados

SHA256 calculado sobre os arquivos ativos durante a auditoria. A tabela permite conferir que esta entrega de figurinos conservou as CGs e os artefatos abaixo. A leitura dos hashes não substitui a inspeção visual descrita acima.

Referencia Git no inicio da auditoria: `dbcd59fcca32754dcd7c051822d4cea65e8cdb8d`.

### 40 CGs

| Arquivo | SHA256 |
|---|---|
| `game/images/cgs/c1.png` | `7acf697f6811d01483a9a1ffd40c42cd5002dc1a829665817b85aa4faf920234` |
| `game/images/cgs/c2.png` | `935e1e7a5ae50b810644ad2e00d361b1c449af34d53df57e2279605482d18f6f` |
| `game/images/cgs/c3.png` | `1bd910170401ddb3826fb1298b15ee2b95a440a9164d8b8751cb3c3aa3aad717` |
| `game/images/cgs/copa_aterro_revisao.png` | `30396b5a0c1b81ba3824786acf72b748fad62f12b22dffe162d021b4996b9fe3` |
| `game/images/cgs/copa_aterro_revisao_noite.png` | `a294efb9dcaf58dac82ecb148c7ebdd484a87cce73586793181e0bd13a3cd449` |
| `game/images/cgs/favor_academia.png` | `be87c79ac26074b51d22d5a95f277249f531109c9b5e1ba7647ecabf2b85d211` |
| `game/images/cgs/favor_animais.png` | `a210dcccdd3e1a98f3fb3ccbe5f52e229092b77560a3457acc8ad8b28ec9cc85` |
| `game/images/cgs/favor_campus_avesso.png` | `99ad3a4eb5fc0622e21762814075a7ed6b0de506622bbd3f8babaa890d978d93` |
| `game/images/cgs/favor_catalogo.png` | `f75b7f33594b82d3e8441a52d2d9e5583af89c27427fe21aaf8e98df85f8ad99` |
| `game/images/cgs/favor_cineclube.png` | `25ea0ca5d2a9304102e6b27855f0726e0e7f149f68e5087d60061081cbfa7e59` |
| `game/images/cgs/favor_feira.png` | `c381b81a4414a6e727cd707557e2054d5629f55fdcea98916f87f8ee5d9dfba9` |
| `game/images/cgs/favor_feira_noite.png` | `539355e58bc9d2e73d645be17d3ce888ec6f12c5404ffaf11c748e74bdaef814` |
| `game/images/cgs/favor_jantar.png` | `1c4a498c08bd4c70beebb43715751c1099ac93c9c752799d309b4a127db80bef` |
| `game/images/cgs/favor_mostra.png` | `4b1f6b1dd1674cc69899ed90d19d7b01b285ce3d67f7a0ede7ae0c51bc5652da` |
| `game/images/cgs/favor_portfolio.png` | `d2e2781d16d80af3a75e600b5f6f865b5bf6014b264d4dd5ba903d2f81d726e5` |
| `game/images/cgs/favor_prova.png` | `550a37b169d22be8fcf897e232937df109ac1d388e9394f25d1857607b00c3f1` |
| `game/images/cgs/favor_varal_chuva.png` | `2336b9384d32828ac2e7f16ce503eb692e469cc25f35f21162a22744d47b76b6` |
| `game/images/cgs/favor_varal_chuva_noite.png` | `34d9b1cc559b497417362296f6b9cb1eabd115fa6fe87023d0353d445e0654d0` |
| `game/images/cgs/favor_voluntariado.png` | `100edb681af0abe6bc316f3e70943c2c2fd94500f9f18304aca1fa0c9fd0a818` |
| `game/images/cgs/j10_praia.png` | `ecefbd6110da115fbaa0edaac23e52e3bda2ba1b56a380e41de9d5e7e7113f3b` |
| `game/images/cgs/j1_chuva.png` | `373c7958fd82953faf01ddb04b9c0d4f057732024f21fb1534b1ab42c9ee4489` |
| `game/images/cgs/j1_seco.png` | `68f6e747f51b3f82527c7344ad41f0106348cb3dacaa4b4bd92147346cc7d9d5` |
| `game/images/cgs/j2_cafe.png` | `290728e20a0c2c1bed0406b4f73075467319b3ec3cdc417fbcf7804c04b7f0ec` |
| `game/images/cgs/j2_cafe_noite.png` | `f17595742558286619adf234e8fbc048447f7732c4b5917b1caded8e33d994b0` |
| `game/images/cgs/j2_orla.png` | `a379317ff64542e399a3efd9296ebc91872046b88625776ac4737c667585dec8` |
| `game/images/cgs/j3.png` | `2603fd618950b5e03ef52173b0f43ea2b148584826633d731caaa4ec80460db9` |
| `game/images/cgs/j5_campus.png` | `28bdaa6fb32ecdef4f2840684c598c8e219c31d00d0d5f4e7fa6b0d2f423dddf` |
| `game/images/cgs/j5_casa.png` | `b0ed4dac23d88ff6c8701dc9f29f1d364119e9e5ecf0338f0b55a6ebd3cbe7ce` |
| `game/images/cgs/j6_campus.png` | `aeeaf8e8fc614d45732801015662f6fe1b27e79015e81ef7443ce031bf8eaee0` |
| `game/images/cgs/j7_casual_preto.png` | `d0ee343359cd9c906d147e61eab2b253592d60e88823ffabd8b9b854151aed75` |
| `game/images/cgs/j8_chuva.png` | `c5c9dca300fa82f380038379ae5a93f08f2f8e2e04cfa0cd4ec53d04edbeee73` |
| `game/images/cgs/j9_casa.png` | `361160bf9a9fe8aad6a0817bf41f1c116dd9cda54cf0d68310184586d134520e` |
| `game/images/cgs/j9_casa_noite.png` | `26a14908e227114a58ff7f0b2e231b4e9aeb920f83ebe7fa340be3d21f0986f6` |
| `game/images/cgs/s1.png` | `174de547274e21ec8fa2c422c471a6cbb6a0253494f69ad255b0510c59b6229b` |
| `game/images/cgs/s4.png` | `dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe` |
| `game/images/cgs/s6.png` | `2cdf1d42867c657e4d97fe6aa0d7e89791b6c7b7f92a0f81c4ecdbdb6a71582e` |
| `game/images/cgs/t1.png` | `7ecde768916ac0586d71220fad553f1e4e6495f212a1039dfc19a67fc6275977` |
| `game/images/cgs/u1.png` | `493632fcee7b53b2928957ec8120ba1a3aa7f2f6ece53ea495e5641389880c32` |
| `game/images/cgs/u2.png` | `06971287dc9bf1f4e3d6596f7b6a8d285b42c99a93252fa067d66c7d829aa417` |
| `game/images/cgs/u5.png` | `dc32b494f4c708293ac2cfc70ffcec0ed7a55edfc8614f78992a413d2310db11` |

### 12 artefatos e objetos

| Arquivo | SHA256 |
|---|---|
| `game/images/favores/artefatos/concurso_convite_mostra_aberta.png` | `e40ac631b17e95fc1217bea8b9701ab170a781e800984ace5c7639cb4710fcf5` |
| `game/images/favores/artefatos/concurso_ficha.png` | `43505fa814b57dc1d9c8e7f1d4c050e65f3db6ecf9d0652b5277499444fc484d` |
| `game/images/favores/artefatos/concurso_regulamento.png` | `26abee3786203cce8924637acd1a1ac48888b8a9dd73a3f3cd243efbc4681e52` |
| `game/images/favores/artefatos/jantar_receita.png` | `8eee60b8573c43d42d578181dbc3c38bb3e366070125d2c527c651773a6a6e7d` |
| `game/images/favores/objetos/amostra_tecido.png` | `527d96817f15d9676334b465017b3df041051a7ab950ba15acc174f5f7e994ae` |
| `game/images/favores/objetos/jantar_bilhete_tigela.png` | `ae0b8ca7c06bf3c272b8f9029e94901fe4765d91598f4e7f359a399530d3ac5c` |
| `game/images/favores/objetos/jantar_mesa_aberta.png` | `a03995d495c73095b37cb0e775bdf61df6caa27cdd26e35a86f1346c12a9917a` |
| `game/images/favores/objetos/jantar_mesa_recolhida.png` | `e7b11ef05663ed42f3c0e35c9217c9453c4e86734ae9885a64e7fda4d1a6e042` |
| `game/images/favores/objetos/jantar_panela_funda.png` | `0a042c7443ba1df6b5187c142d0d587bae5146fffab454661b4aa4e43a934d56` |
| `game/images/favores/objetos/jantar_prateleira_comunitaria.png` | `acf36b9bcb1d6fbb9f7e34a11b41ac7a1d41e03ce822e9ea77599800e2b2044f` |
| `game/images/favores/objetos/peca_cadeira_original.png` | `04eebcfeaf915db3fa097c046e031b02e859ca1f99e2c98594c021ff6153bf1d` |
| `game/images/favores/objetos/peca_cadeira_simplificada.png` | `cf010a3d05621ff33f6d170dd6245b3d6095a741384ee2622674c0cfc2843b1e` |
