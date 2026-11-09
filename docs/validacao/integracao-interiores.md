# Validação da integração dos interiores

Data: 09/11/2026. Estado: contratos executados e capturas revisadas no motor; janela exclusiva devolvida ao baseline. Ownership: `game/tests/interiores_integracao.rpy`, extensão de `game/tests/inspecao_integracao.rpy` e este relatório.

## Acompanhamento

TodoWrite não está disponível nesta sessão. Registro equivalente:

- [completed] Conferir lógica, tela, três chamadas reais, aliases e padrões dos testes existentes.
- [completed] Preparar testes de contrato, modal, persistência e retorno dos sublocais.
- [completed] Ampliar capturas de objetos, folhas e personagens sobre os fundos por horário.
- [completed] Conferir estaticamente e comunicar selectors para reservar a janela exclusiva do SDK.
- [completed] Executar na janela liberada e revisar capturas reais; registrar resultados e problemas concretos.
- [completed] Recapturar `inspecao_integracao::oficinas` após a correção de fonte maior na prévia Trocado; conferir composição e retorno sem novo estado.
- [in_progress] Limpar os temporários próprios: bloqueado pela política de execução; caminho exato e responsabilidade de limpeza repassados ao coordenador.

## Escopo conferido

As três chamadas existem ao fim dos labels de conteúdo:

| Evidência | Rota | Label de origem |
|---|---|---|
| saude_ficha | saude | im_saude_s4_observar_ambulatorio |
| trocado_roteiro | startup | im_startup_s2_estudar_sala_vidro |
| farol_atendimento | corporativo | im_corporativo_s1_observar_central |

`interior_examinar` recusa rota incompatível; a tela abre uma folha antes de registrar. Esc fecha a folha e só então permite sair do objeto; Seguir devolve a cena. `interior_anotar` registra em conjunto persistente de save, recusa duplicatas e alimenta Documentos do notebook pela rota. Os custos das ações originais continuam com o motor de intermissões, fora dessa inspeção.

Nenhuma mudança no produto está autorizada nesta frente sem relato ao coordenador. A revisão estática não equivale a aprovação da composição ou dos fluxos no motor.

## Testes preparados

Suite `interiores_integracao`, 30 casos parametrizados:

| Caso | O que confere |
|---|---|
| rota_id_e_duplicata | ID inválido, rota errada, primeira nota aceita, duplicata recusada, documento único e filtro de rota |
| examinar_nao_avanca_e_guardar_confirma | Clique no objeto abre a folha sem retornar a cena ou registrar; Guardar registra e retorna |
| esc_fecha_uma_camada_e_seguir_nao_anota | Enter abre, primeiro Esc fecha a folha, segundo Esc retorna; Seguir também retorna sem anotação |
| documento_sobrevive_save_e_volta_ao_notebook | Nota salva/carregada, conteúdo preservado e abertura em Documentos com retorno à cena |
| chamadas_dos_tres_sublocais_retornam | Executa os três labels reais de origem, chega à inspeção e retorna sem custo adicional |
| fundo_segue_relogio_existente | Horas 5, 6, 17, 18 e 23 usam a variante adequada pelo relógio existente |

Asserções com efeito ficam fora de `assert eval`, seguindo o runner existente que pode avaliar a expressão duas vezes. Os snapshots incluem hora/minuto, tempo disponível da intermissão, energia, aprendizagem, registros e inventário. Saves são do perfil de teste, slot `rw_interiores`, sem usar a partida do autor.

## Capturas preparadas

Seletores da suite desligada por padrão `inspecao_integracao`:

- `interiores_objetos`: três objetos sobre os próprios fundos, dia e noite (6 PNGs).
- `interiores_folhas`: três folhas, fonte normal/maior, topo e página rolada (12 PNGs).
- `interiores_personagens`: personagem do contexto à direita, objeto à esquerda, dia e noite (6 PNGs). São composições de inspeção, não novas cenas narrativas.
- `figurinos`: ampliado para as seis poses dos três conjuntos, incluindo Lorena thinking corrigida.

Os arquivos vão para `RW_INSPECAO_DIR/RW_INSPECAO_FASE` pelo helper existente, com nomes `interior_objeto_<evidencia>_<dia|noite>`, `interior_folha_<evidencia>[_rolada][_maior]` e `interior_personagem_<evidencia>_<dia|noite>`. As capturas finais estão registradas abaixo.

## Conferência estática e janela

Sem executar o SDK, foram analisados com AST 129 blocos/expressões Python dos dois arquivos de teste; os três labels/calls reais e seis aliases de fundo foram localizados. `git diff --check` não apontou erro. Isto **não comprova** sintaxe completa Ren'Py, sucesso dos testes ou qualidade visual.

Janela exclusiva solicitada ao coordenador e ao responsável pelo baseline. A execução foi iniciada somente após liberação explícita do processo global. Usou savedir próprio no X: e os parâmetros já adotados pelo projeto, sem segunda instância concorrente.

## Critérios da revisão visual

Conferir apoio/perspectiva dos três props, luz noturna, contornos/escala dos personagens, botões, fonte maior e alcance da última linha. A opacidade dos três neutral já havia sido aprovada pelo coordenador. A revisão executada e os limites estão descritos a seguir.

## Execução final no motor

Executado na janela exclusiva liberada pelo responsável do baseline, com SDK Ren'Py **8.5.3.26051504** existente no cache. Processos em série, `Start-Process -WindowStyle Hidden`, renderer `angle2`, áudio `dummy`, janela fora da área visível e savedir próprio no X:. A partida do autor não foi usada. Todos os seis stderr finais estavam vazios.

| Seletor executado | Casos aprovados | Asserções | Tempo | Resultado |
|---|---:|---:|---:|---|
| `interiores_integracao` | 30 | 105 | 10,576 s | PASSED |
| `inspecao_integracao::interiores_objetos` | 6 | 0 | 15,565 s | PASSED |
| `inspecao_integracao::interiores_folhas` | 6 | 12 | 13,439 s | PASSED |
| `inspecao_integracao::interiores_personagens` | 6 | 0 | 16,947 s | PASSED |
| `inspecao_integracao::figurinos` | 6 | 0 | 14,058 s | PASSED |
| `inspecao_integracao::oficinas` | 2 | 0 | 7,521 s | PASSED |

O primeiro contrato passou em 30 casos/102 asserções. Após corrigir a preparação visual, três asserções adicionais exigem ausência da tela da abertura; a execução final acima passou com 105. Nenhuma condição de estado, save/load ou retorno foi retirada para passar.

## Diagnóstico da preparação das capturas

A primeira rodada executou sem falhas, mas mostrou o notebook e o celular da abertura flutuando sobre os três interiores. Causa confirmada: `Start()` parava na primeira fala do quarto com `quarto_ambiente` ainda ativa. `im_mostrar_local` limpa o master, mas não remove screens. O fluxo normal esconde essa screen ao terminar a abertura; as capturas pulavam essa parte.

Correção limitada ao harness: a preparação dos interiores esconde `quarto_ambiente`; a inspeção de figurinos faz o mesmo. Oficinas escondem tanto `quarto_ambiente` como `say`, reproduzindo a janela oculta do fluxo produtivo. As capturas contaminadas foram substituídas, sem alterar o produto.

## Revisão das capturas finais

Pasta final preservada para o catálogo: `X:/dev-tmp/Requirements-Whisper/integracao-original/capturas/primeira-integracao/`. Foram produzidos **24 PNGs dos interiores**, seis dos figurinos e recapturados os 14 das oficinas. As capturas dos interiores foram abertas e conferidas como PNG; são imagens reais do motor, sem composição por script.

- **Objetos, dia/noite:** prancheta, pasta e terminal ficam sobre os apoios previstos, sem duplicata pintada no fundo, sem contorno opaco/halo e sem objetos da abertura. A luz noturna conserva legibilidade e o relógio mostra 19:00; de dia mostra 14:00. O coordenador também aprovou apoio, perspectiva e luz dos três props.
- **Folhas com fonte maior:** as três folhas usam tamanho 34, confirmado pela tela no teste. Títulos, origem e botões cabem. PageDown permite alcançar o final, incluindo o limite da evidência em Saúde/Farol e o último parágrafo da Trocado. O corte durante a rolagem é o recorte normal do viewport, não perda de conteúdo.
- **Personagens sobre os fundos:** médica, mentora Trocado e supervisora Farol à direita deixam os objetos à esquerda acessíveis. Rostos, contornos e escala combinam com o cenário; céu/janelas e móveis mantêm a geometria no par dia/noite. Essas imagens são montagens de inspeção usando o renderer e as artes reais, não prova de presença de cada NPC em todo horário.
- **Lorena thinking corrigida:** captura real mostra alfa limpo e uma tatuagem no braço direito, à esquerda da imagem, igual ao neutral aprovado. A roupa e o rosto continuam coerentes.
- **Prévia Trocado maior:** `produto_trocado_maior.png` foi substituída pela rodada final sem BIP nem props do quarto atrás. Conteúdo maior, título, legenda neutra e botão Voltar cabem. O coordenador aprovou a apresentação. Esta captura não cria estado de entrega do produto.

### Observação de apresentação mantida por decisão do coordenador

O rodapé de orientação aparece antes do hover e ocupa aproximadamente 18–20% da altura com dois botões grandes. É utilizável e não encobre rostos ou os três objetos na captura normal, mas é mais presente que a direção de instruções discretas por hover. Foi relatado; o coordenador decidiu mantê-lo nesta entrega. Nenhum ajuste de produto foi feito nesta frente.

## Encerramento

Janela do SDK devolvida explicitamente ao baseline após o último processo, PID 11180. Conferência CIM não encontrou Ren'Py desta rodada ativo no momento da liberação. Depois disso, esta frente somente leu imagens e escreveu este relatório; nenhuma execução paralela foi iniciada.

Os 24 PNGs dos interiores e as recapturas permanecem como entregáveis para o catálogo do coordenador. Logs e savedir próprios ficaram em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa/arte-interiores` durante a conferência; a limpeza desses temporários é registrada abaixo. O slot duplicado pelo SDK em `game/saves/6-rw_interiores-LT1.save` é desta frente e deve ser removido pelo coordenador ao terminar a janela compartilhada; não foi removido enquanto o baseline usa o diretório.

**Limpeza bloqueada:** a política de execução rejeitou o comando nativo PowerShell `Remove-Item -LiteralPath $rwTarget -Recurse -Force` antes de executá-lo, mesmo com verificação do caminho absoluto esperado. Permanecem 28 arquivos próprios de logs/saves em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa/arte-interiores`. O coordenador recebeu o caminho e assume a remoção; não foi tentado contorno da política. Os resultados finais estão consolidados acima e as capturas entregáveis devem ser preservadas.
