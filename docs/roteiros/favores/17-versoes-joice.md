# Final, agora vai

**História opcional implementada nas três rotas.** Identificador: `versoes_joice`.

Joice reduziu a imagem do vestido para mandar pelo celular e salvou por cima do original. A gráfica espera o arquivo para o painel da turma. A história vai do susto à cópia testada e termina, para quem quiser, com um recado em cada versão.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · O arquivo que encolheu | 4–7 | `predio_projeto` | 45 min | -1 |
| `retorno` · A cópia volta quando precisa? | 5–8 | `cafe_esquina` | 30 min | +0 |
| `continuidade` · Um recado para cada versão | 6–8, com a visita combinada | `casa_joice` | 30 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

| Decisão | Adequada | Distratoras e o que acontece |
|---|---|---|
| Como começar sem piorar | Parar de salvar e baixar a versão de ontem com outro nome | Ampliar a imagem: o número sobe e o laço continua borrado. Colar o pen drive por cima: nove moldes mais novos seriam trocados |
| Como saber se a cópia funciona | Restaurar um desenho numa pasta separada e abrir em outro computador | Confiar no aviso: a pasta dos moldes ficou fora. Contar os arquivos: o número bate com um arquivo vazio |
| O recado da versão | O que mudou e por quê | "Ajustes" serve para qualquer versão. "Versão 9, final" só diz a ordem |

As distratoras acontecem como ensaio, sem perda, e a revisão é feita com Joice. Todos os caminhos chegam ao mesmo desfecho. O combinado da cópia (sexta ou a cada peça terminada) muda a fala de abertura do café. O exemplo da mensagem de commit muda com a rota.

Exige Joice conhecida. Conclui `copia_testada` no retorno; a visita à casa é opcional. As decisões ficam nas escolhas do favor e não entram em `aprendizagem` nem em `registros`.

**Conteúdo técnico.** Ampliar uma imagem reduzida não recupera detalhe. Sincronização replica o erro e a exclusão; o histórico de versões ajuda, mas costuma ter prazo. Três cópias, em dois tipos de aparelho, com uma fora de casa. Cópia só está conferida depois de restaurada. Mensagem de versão diz o que mudou e o motivo.

## Elenco, encenação e recursos

**Pessoas:** Joice.

**Salas:** mural e laboratório didático do prédio de projeto; favor_cafe_esquina; favor_joice_mesa (sala e escrivaninha da casa dela). O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e os planos em [game/data/cenarios_joice.rpy](../../../game/data/cenarios_joice.rpy).

**CGs chamadas nesta história:** nenhuma; a cena usa planos com câmera.

**Direção sonora:** tema `favor_joice`; prédio de projeto, café e casa dela. [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `versoes_etiqueta` | Etiqueta bordada por Joice | presente; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/17_versoes_joice.rpy](../../../game/story/favores/17_versoes_joice.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/tests/versoes_joice.rpy](../../../game/tests/versoes_joice.rpy) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/17_versoes_joice.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_versoes_joice_recuperar` · linha 60 | Parar de salvar e baixar a versão de ontem com outro nome | `favor_escolher("versoes_joice", "recuperar", "historico")` |
| `favor_versoes_joice_recuperar` · linha 62 | Aumentar a imagem até o tamanho que a gráfica pediu | `favor_escolher("versoes_joice", "recuperar", "ampliar")`; `versoes_mostrar("ampliada")`; `cam25_foco(0.70, 0.26, z=1.12, t=1.8, desfoque=0.0)`; `cam25_foco(0.40, 0.28, z=1.12, t=1.8)` |
| `favor_versoes_joice_recuperar` · linha 72 | Copiar a pasta do pen drive por cima e trocar tudo de uma vez | `favor_escolher("versoes_joice", "recuperar", "pendrive")`; `versoes_mostrar("pendrive")`; `cam25_foco(0.70, 0.26, z=1.12, t=1.8, desfoque=0.0)`; `cam25_foco(0.40, 0.28, z=1.12, t=1.8)` |
| `favor_versoes_joice_recuperar` · linha 96 | Combinar um dia fixo, com lembrete no celular | `favor_escolher("versoes_joice", "rotina", "dia")` |
| `favor_versoes_joice_recuperar` · linha 99 | Combinar que toda peça terminada ganha uma cópia | `favor_escolher("versoes_joice", "rotina", "peca")` |
| `favor_versoes_joice_conferir` · linha 126 | Restaurar um desenho numa pasta separada e abrir em outro computador | `favor_escolher("versoes_joice", "conferir", "restaurar")` |
| `favor_versoes_joice_conferir` · linha 131 | Confiar no aviso de cópia concluída | `favor_escolher("versoes_joice", "conferir", "aviso")`; `cam25_foco(0.60, 0.34, z=1.38, t=1.8, desfoque=6.0)` |
| `favor_versoes_joice_conferir` · linha 138 | Contar os arquivos e ver se o número bate | `favor_escolher("versoes_joice", "conferir", "contar")`; `cam25_foco(0.60, 0.34, z=1.38, t=1.8, desfoque=6.0)` |
| `favor_versoes_joice_recados` · linha 175 | Ombro solto: o braço levanta sem puxar a costura | `favor_escolher("versoes_joice", "recado", "motivo")` |
| `favor_versoes_joice_recados` · linha 178 | Ajustes | `favor_escolher("versoes_joice", "recado", "ajustes")` |
| `favor_versoes_joice_recados` · linha 183 | Versão 9, final | `favor_escolher("versoes_joice", "recado", "numero")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `favor_historia_versoes_joice_cena` | `if etapa == "preparar"` |
| 17 | `favor_historia_versoes_joice_cena` | `elif etapa == "retorno"` |
| 19 | `favor_historia_versoes_joice_cena` | `else` |
| 36 | `favor_versoes_joice_recuperar` | `if not _return` |
| 117 | `favor_versoes_joice_conferir` | `if favor_historia_valor("versoes_joice", "rotina") == "peca"` |
| 119 | `favor_versoes_joice_conferir` | `else` |
| 194 | `favor_versoes_joice_recados` | `if current_route() == "saude"` |
| 196 | `favor_versoes_joice_recados` | `elif current_route() == "startup"` |
| 198 | `favor_versoes_joice_recados` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 26 | `show joice notebook_neutral at g1_vem(620, 0.46, 960, 0.70)` |
| 42 | `show joice notebook_neutral at g1_vem(420, 0.40, 800, 0.52)` |
| 48 | `show joice lab_neutral at planos_pessoa(470, 1330, 0.80)` |
| 52 | `show joice lab_thinking` |
| 85 | `show joice lab_positive` |
| 89 | `show joice lab_neutral` |
| 102 | `show joice lab_positive` |
| 113 | `show joice hd_neutral at planos_pessoa(1075, 1010, 0.52)` |
| 122 | `show joice hd_thinking` |
| 145 | `show joice hd_neutral` |
| 147 | `show joice hd_positive` |
| 161 | `show joice casa_positive at g1_pe(1330, 0.66)` |
| 167 | `show joice escrivaninha_neutral at planos_pessoa(*JOICE_ESCRIVANINHA)` |
| 172 | `show joice escrivaninha_thinking` |
| 191 | `show joice escrivaninha_neutral` |
| 202 | `show joice escrivaninha_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_versoes_joice` | `call favor_historia_versoes_joice_cena(etapa) from _favor_historia_versoes_joice_cena` |
| 16 | `favor_historia_versoes_joice_cena` | `call favor_versoes_joice_recuperar from _favor_versoes_joice_recuperar` |
| 18 | `favor_historia_versoes_joice_cena` | `call favor_versoes_joice_conferir from _favor_versoes_joice_conferir` |
| 20 | `favor_historia_versoes_joice_cena` | `call favor_versoes_joice_recados from _favor_versoes_joice_recados` |
| 35 | `favor_versoes_joice_recuperar` | `call favor_historia_convite("versoes_joice") from _favor_versoes_joice_convite` |
| 56 | `favor_versoes_joice_recuperar` | `call screen versoes_comparar` |
| 152 | `favor_versoes_joice_conferir` | `call favor_historia_presente("versoes_joice", "versoes_etiqueta", _("Joice tira da bolsa uma etiqueta de algodão que bordou enquanto a cópia andava: ‘agora vai’. A linha solta no fim ficou de propósito.")) from _favor_versoes_joice_presente` |
| 153 | `favor_versoes_joice_conferir` | `call favor_historia_acesso("versoes_joice", _("Ela quer escrever um recado para cada versão, na mesa de casa, e pergunta se você passaria lá outro dia. A cópia já está pronta; seria só pela companhia.")) from _favor_versoes_joice_acesso` |

</details>

<!-- story-docs:end -->
