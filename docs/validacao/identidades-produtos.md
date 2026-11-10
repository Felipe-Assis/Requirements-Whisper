# Identidades dos produtos — verificação de 10/11/2026

GranaGo, Compasso e ByeByeFumo foram conferidos nas oficinas, nas consultas de artefatos vivos e nas cópias apresentadas a Joice. A rodada atual usa `1.4.3-identidades`. As marcas usam texto nativo; os símbolos transparentes aparecem em 48 × 48 px sobre uma pequena superfície branca. A primeira direção financeira, Miúdo, fica registrada separadamente como histórica.

## Resultado

| Verificação no Ren’Py 8.5.3 | Casos executados | Asserções | Resultado |
| --- | ---: | ---: | --- |
| `test oficina_trocado` | 9 | 49 | Passou |
| `test oficina_farol` | 10 | 53 | Passou |
| `test oficina_saude` | 8 | 32 | Passou |
| `test artefatos_vivos` | 6 | 46 | Passou |
| `test joice_previa` | 12 | 36 | Passou |
| `test inspecao_integracao::oficinas` | 2 | 0 | Capturas geradas |
| `test inspecao_joice::previa_compartilhada` | 6 | 6 | Passou e gerou capturas |

São 45 casos funcionais e 216 asserções nas cinco suítes principais, mais oito casos de captura e seis asserções. Todos os processos terminaram com exit 0. O runner lista as outras suítes como ignoradas porque a seleção foi focal; esta rodada não executou a suíte global.

O lint desta rodada GranaGo compilou os scripts sem erros ou avisos: 103 screens e 373 declarações de imagem. Os 33 testes Python direcionados de contraste, artefatos, prévia de Joice, entrega e desfecho da Saúde também passaram após a mudança de paleta. Nenhuma expectativa foi relaxada ou regra de pontuação alterada para obter esses resultados; o teste de contraste foi ampliado para incluir controles desabilitados.

## O que foi observado

- **GranaGo:** violeta, seleção lima, papel quase branco, valores destacados e composição vertical. A carteira com seta aparece ao lado do nome em caixa mista. O organizador mostra os três módulos e mantém o retorno acessível com a fonte maior. A ordem escolhida reaparece na prévia de Joice.
- **Compasso:** ameixa, seleção cobre clara e separação entre gestão interna e consulta pública. O antes/depois usa o estado registrado no ensaio. O histórico apresenta os eventos existentes, sem acrescentar etapas concluídas por decoração.
- **ByeByeFumo:** azul clínico, ficha e rastro em papel frio. A tentativa recusada depois de gravar continua mostrando a ficha indevida. A prévia de Joice conserva os campos presentes e omite seu conteúdo pessoal.
- Os cabeçalhos, símbolos e textos foram inspecionados com fonte normal e maior. Não foi encontrado recorte fora das áreas roláveis nas composições examinadas. Conteúdo longo continua na rolagem; ações de retorno ficam fora dela. Não foi necessário reduzir fonte ou alterar dimensões dos componentes nesta rodada.

As suítes exercitam cancelamento, confirmação e desfazer; revisão que invalida evidência; seleção de chamados; consulta pública e interna; reabertura; teclado, saída e save/load; e compartilhamento da cópia sem efeitos sobre o estágio ou amizade. O teste de contraste calcula os pares de cores dos estilos; não substitui essa inspeção visual.

## Capturas finais

As vinte imagens atuais abaixo são capturas do motor em **1920 × 1080**, copiadas sem redimensionamento. Oito são novas capturas do GranaGo; os doze arquivos de Compasso e ByeByeFumo também foram atualizados nesta rodada, incluindo o texto desabilitado com contraste maior. Cada par mostra fonte normal e maior. São estados de teste preparados, não uma partida humana completa.

| Produto e contexto | Fonte normal | Fonte maior |
| --- | --- | --- |
| GranaGo · bancada de exclusão | [Abrir](capturas/identidades-produtos/granago-oficina.png) | [Abrir](capturas/identidades-produtos/granago-oficina_maior.png) |
| GranaGo · organizar a lista | [Abrir](capturas/identidades-produtos/granago-organizador.png) | [Abrir](capturas/identidades-produtos/granago-organizador_maior.png) |
| GranaGo · quadro com evidência | [Abrir](capturas/identidades-produtos/granago-quadro.png) | [Abrir](capturas/identidades-produtos/granago-quadro_maior.png) |
| GranaGo · prévia de Joice | [Abrir](capturas/identidades-produtos/granago-previa-joice.png) | [Abrir](capturas/identidades-produtos/granago-previa-joice_maior.png) |
| Compasso · bancada | [Abrir](capturas/identidades-produtos/compasso-oficina.png) | [Abrir](capturas/identidades-produtos/compasso-oficina_maior.png) |
| Compasso · antes/depois | [Abrir](capturas/identidades-produtos/compasso-antes-depois.png) | [Abrir](capturas/identidades-produtos/compasso-antes-depois_maior.png) |
| Compasso · prévia de Joice | [Abrir](capturas/identidades-produtos/compasso-previa-joice.png) | [Abrir](capturas/identidades-produtos/compasso-previa-joice_maior.png) |
| ByeByeFumo · bancada | [Abrir](capturas/identidades-produtos/byebyefumo-oficina.png) | [Abrir](capturas/identidades-produtos/byebyefumo-oficina_maior.png) |
| ByeByeFumo · fichas antes/depois | [Abrir](capturas/identidades-produtos/byebyefumo-fichas.png) | [Abrir](capturas/identidades-produtos/byebyefumo-fichas_maior.png) |
| ByeByeFumo · prévia de Joice | [Abrir](capturas/identidades-produtos/byebyefumo-previa-joice.png) | [Abrir](capturas/identidades-produtos/byebyefumo-previa-joice_maior.png) |

## Histórico: primeira direção financeira

As oito imagens `miudo-*` continuam preservadas como registro da direção terracota rejeitada. Elas não mostram a marca atual do aplicativo:

| Contexto histórico | Fonte normal | Fonte maior |
| --- | --- | --- |
| Miúdo · bancada | [Abrir](capturas/identidades-produtos/miudo-oficina.png) | [Abrir](capturas/identidades-produtos/miudo-oficina_maior.png) |
| Miúdo · organizador | [Abrir](capturas/identidades-produtos/miudo-organizador.png) | [Abrir](capturas/identidades-produtos/miudo-organizador_maior.png) |
| Miúdo · quadro | [Abrir](capturas/identidades-produtos/miudo-quadro.png) | [Abrir](capturas/identidades-produtos/miudo-quadro_maior.png) |
| Miúdo · prévia de Joice | [Abrir](capturas/identidades-produtos/miudo-previa-joice.png) | [Abrir](capturas/identidades-produtos/miudo-previa-joice_maior.png) |

## Ambiente e limites

Foi reutilizado o SDK instalado em `C:/Program Files (x86)/renpy-8.5.3-sdk`. Os processos usaram renderer `angle2`, áudio dummy, `RENPY_HIGHDPI=1`, janela fora da área visível e saves/logs isolados em `X:/dev-tmp/requirements-whisper/identidades-cidade-nov10-qa/ui`. A rodada GranaGo gravou em `capturas/granago` dentro dessa pasta. As execuções usaram `--report-detailed --overwrite-screenshots`; sobrescrever capturas temporárias de inspeção não alterou expectativas de teste.

A primeira tentativa de selecionar um caso isolado usou ponto e foi rejeitada na inicialização. A seleção correta é `suite::caso`; a execução corrigida passou. As capturas iniciais em DPI 150% foram substituídas por novas saídas do motor em DPI 1, sem redimensionar PNGs.

Na rodada GranaGo foram geradas 40 capturas temporárias e preservadas vinte atuais. Somadas às oito históricas Miúdo, o relatório referencia 28 PNGs. Esta rodada não certifica serviços externos, mídia histórica ou uma partida completa. Nenhum recurso Docker foi criado ou modificado. O SDK foi liberado após os processos de teste.

A revisão automática da ferramenta rejeitou o comando de limpeza PowerShell com a mensagem “blocked by policy”, sem motivo adicional. O coordenador recebeu os caminhos para remover: `X:/dev-tmp/requirements-whisper/identidades-cidade-nov10-qa/ui` e os arquivos ignorados `traceback.txt` e `log.txt` na raiz deste worktree. Os temporários ficam sob responsabilidade da integração até essa limpeza; as capturas preservadas já estão no repositório.
