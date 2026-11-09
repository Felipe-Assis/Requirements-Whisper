# Campus 1.4 — entrega em revisão

9 de novembro de 2026. Runtime final integrado na main local em `a52dd6d`. **A global canônica de `1709f7c` passou; os três percursos posteriores ao ajuste de relógio também passaram. O build final passou com lint limpo e ZIP validado.** Este documento consolida cobertura e evidências específicas; não soma resultados de rodadas diferentes.

## Cobertura dos pedidos

A matriz separa exploração e documentos/produto, reunidos na tarefa 4 do [plano de continuidade](../superpowers/plans/2026-11-09-continuidade-visual.md).

| Frente | Implementação e evidência disponível | Limite |
| --- | --- | --- |
| 1. Recuperação do inglês | Fontes originais recuperáveis, IDs conferidos e atributos corrigidos. [Relatório de localização](localizacao-continuidade.md). | 554 blocos ativos continuam em português; 174 estão arquivados. Nenhuma rota recebeu revisão editorial integral em inglês. |
| 2. Seis participantes com rosto e retorno | Sônia, Seu Ivo, Dona Célia, Joana, Rayane e Ítalo têm arte, expressões e roupas; retornos dependem de apresentação e ocasião. [Procedência](../arte/elenco-continuidade-proveniencia.json) e [revisão](revisao-continuidade-joice.md). | Presença no acervo não prova todos os encontros em todas as partidas. |
| 3. Atuação dos figurinos anteriores | Estados complementares e roupas preservam identidade; Bia e Lorena receberam acabamento harmonizado. [Matriz de atuação](../arte/figurinos-matriz-atuacao.json) e [revisão no motor](revisao-harmonizacao-mapa.md). | Expressão, alias e roupa são contados separadamente; uma composição não valida todo o elenco. |
| 4. Exploração dos ambientes | Objetos separados, inspeção, perguntas guardadas, água e empréstimo/devolução nos ambientes previstos. [Contrato dos seis ambientes](../design/exploracao-seis-ambientes.md). | Inspecionar não cobra novamente o tempo nem produz recompensa infinita; a nota não comprova solução implementada. |
| 5. Documentos e produto da partida | Escrita, planejamento, rastreabilidade e oficinas usam estado salvo. Incorporar uma revisão guarda cópia independente da bancada e de seus ensaios. [Contrato da entrega](entrega-continuidade.md). | As amostras são fictícias. Ilustração, documento e protótipo interativo têm funções distintas. |
| 6. Resultado, aprendizagem e relações | Painéis e finais separam evidência técnica, primeira tentativa e vínculos. [Revisão de continuidade](revisao-final-continuidade.md). | Amizade não compensa falha técnica; falta de observação não vira aprovação ou reprovação inventada. |
| 7. Agenda e renegociação | Reserva, acordo confirmado e presença têm estados separados; mudar reserva conserva o combinado anterior. [Cronologia](../design/cronologia-semanal.md). | Reservar não realiza a atividade. Acordo exige conversa e pode precisar de nova confirmação. |
| 8. Terça e quinta jogáveis | Blocos próprios nas semanas previstas, um relógio, custos e agregado semanal preservado. [Cronologia e migração](../design/cronologia-semanal.md). | Save antigo conclui a semana pelo fluxo legado; não recebe noites retroativas. |
| 9. Celular e contexto factual | Lista filtrada por contatos conhecidos, rolagem e teclado; respostas locais usam rota, marco explícito e fatos conhecidos pelo NPC. [Contatos](contatos-completos.md), [contrato do chat](../design/contrato-chat-contextual.md) e [testes locais](chat-contextual.md). | O POST existente foi preservado. Deployment e extensão factual do serviço remoto não foram comprovados. |
| 10. Playtest e duração | [Protocolo](../pesquisa/playtest-continuidade.md) e planilha preparados. | Nenhuma sessão humana realizada; duração, ritmo, compreensão e diversão não foram medidos com jogadores. |
| 11. Atlas e rastreio | [Atlas integral](../catalogo/integral.html) distingue implementação, cenário no motor, dependência externa e conceito; [manifesto](capturas-continuidade.json) registra ciclos e hashes. | Capturas são fixtures preparadas. A regeneração final aguarda o fechamento dos documentos de validação. |

## Ampliação Joice, campus e ícone

Joice participa opcionalmente das três rotas, com projeto próprio, cinco roupas, expressões e rotina. A abertura mostra retrato e caderno anexado à mensagem; ouvir ou adiar preserva o contato. A casa é ficcional, com quatro fundos e visita condicionada a convite/presença. Caderno e cartão de tecidos são objetos separados. Referências pessoais originais não foram copiadas para o jogo ou atlas. [Especificação](../superpowers/specs/2026-11-09-joice-campus-design.md), [procedência](../arte/joice-proveniencia.json) e [casa, mapa, caderno e ícone](../arte/joice-cenarios-icone-proveniencia.json).

Mostrar a interface a Joice exige escolha explícita: a cópia disponível identifica origem e revisão; só confirmar guarda recorte e comentário. Notebook e telefone retomam essa memória, sem acompanhar edições futuras da bancada. A conversa não aprova produto, publica revisão ou altera tempo, amizade e aprendizagem. [Contrato da prévia](../design/joice-previa-projeto.md).

As três aulas usam folhas fictícias de hierarquia, critério e capacidade. A linha de capacidade compara 75 e 105 minutos com prazo fixo de 90; a aula continua custando os 60 minutos previstos. Guardar ideia e aplicá-la são eventos distintos. [Contrato didático](../design/aulas-universidade.md). PNG de janela e ICO do pacote representam o mesmo ícone integrado.

## O que foi observado

As capturas publicadas mostram encontros, roupas, mapa, prévias das três rotas, contatos, aulas, anexo da abertura e objetos da casa. Foram renderizadas e inspecionadas no motor; não são uma partida humana.

Resultados específicos informados pelo coordenador: prévia compartilhada, 12 casos/36 asserções; contatos, 9/48; harmonização, 14/32; universidade ciclo14, 6/21; casa ciclo14, 6/6; abertura ciclo15, 5/9. As duas falhas da global anterior ocorreram antes do save e foram tratadas nas fixtures; as suítes repetidas passaram. [Diagnóstico e repetição](global-ciclo13-duas-falhas.md), [revisão dos refinamentos](revisao-abertura-joice.md) e [verificação do atlas](../catalogo/INTEGRAL-VERIFICACAO.md).

A global canônica de `1709f7c` passou com **323 casos, 1.393 asserções, 572 hooks e 31 suítes**, em 919,279 segundos, com stderr vazio. O resultado antecede o ajuste de relógio de `a52dd6d` e não é atribuído automaticamente a ele. Depois do ajuste, as três rotas completas passaram no SDK: **3 casos, 36 asserções e 7 hooks**, em 192,353 segundos; seis testes diretos Python também passaram. Esses tempos são do runner, não duração humana. [Revisão do relógio e retornos](relogio-retornos.md).

A conferência manual encontrou o notebook assumindo Saúde antes da escolha da vaga e permitiu reproduzir uma reserva vinculada à rota errada. A correção mostra o notebook pessoal antes da escolha e mantém a Agenda indisponível até existir projeto ou evidência legítima do legado Saúde. Joice ou notas da faculdade não liberam uma rota. A suíte específica passou com **9 casos/44 asserções**, e os cinco testes Python foram aprovados. [Revisão independente](revisao-notebook-inicial.md).

## Preservação e fechamento

A revisão estática confirmou a cadeia anterior da abertura, das três rotas, viagens e finais. Quarto, mochila, escolha da vaga, mapa, inventário e telefone continuam no fluxo existente; Joice e campus são acréscimos opcionais. A campanha reduzida/doadora não substituiu o roteiro canônico. [Revisão dos fluxos](revisao-final-continuidade.md).

Saves preparados no motor da base anterior foram carregados no atual: base, 4 casos/10 asserções; atual, 4/46. O estado comparado foi preservado, com repetição de duas falas em um checkpoint por diferenças de identidade dos compilados. Depois do primeiro build canônico, 12/12 identificadores da amostra conservaram texto, falante e identidade. Isso não prova compatibilidade universal nem ausência de replay em toda fala editada. [Evidência e limites de compatibilidade](compatibilidade-saves.md).

Pacote definitivo de `a52dd6d`: `TheRequirementsWhisperer-1.4-campus-win.zip`, SHA-256 `4cc083b6d8d0e63e9bee9669022e5ba226329c250779187aac667c60e2d0faf0`. Lint sem avisos e ZIP validado; 899 arquivos de jogo conferem byte a byte com o canônico, além dos dois metadados oficiais do SDK Ren’Py 8.5.3/1.4-campus. O pacote anterior foi substituído. Na [conferência manual](pacote-campus-manual.md), coleta de objetos, mochila e notebook foram observados; a entrada de texto funcionou, mas a injeção externa de Enter não avançou. Esse limite da automação não é apresentado como falha confirmada do input, que tem testes próprios. O diálogo padrão de saída ainda tem texto em inglês.

Os **196 testes Python** passaram em `1709f7c`, antes do último ajuste; os seis testes diretos posteriores passaram separadamente. A preservação estática passou em 508 verificações, sem erros ou desvios. Firefox 159 conferiu o atlas offline anterior, filtros e modais; Chromium complementou o viewport de 390px. O manifesto agora tem 42 capturas, incluindo o notebook antes da escolha e nas três rotas. A fotografia final do atlas aguarda a regeneração no checkout canônico após o merge dos relatórios. Continuam externas a revisão integral do inglês, a validação do chat remoto e as sessões humanas.

[Limites independentes da entrega](limites-entrega-campus.md): inglês parcial, ausência de playtest humano, serviço remoto não validado e alcance limitado das fixtures permanecem explícitos.
