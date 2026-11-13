# Localidades finais e continuidade de Joice — 12/11/2026

> Registro histórico de 12/11, preservado sem substituir suas evidências. Consolidação posterior: `2d30817`; consulte a [matriz atual de 13/11](../mainquests-progresso-2026-11-13/matriz-uso.md), incluindo os sete retratos de fala. Pendências desta janela não são a fila atual.

Runtime desta frente congelado às 19h36; SDK encerrado e liberado ao coordenador. Commit ainda pendente de consolidação. [Galeria atual por localidade](../../catalogo/integral.html), [matriz completa](matriz-uso.md), [QA e hashes](qa-final.json) e [arquivamento](arquivamento.json).

## Alcance e integração

754 arquivos de imagem enumerados em todas as pastas de `game`, incluindo interface: 747 atuais e sete arquivados. Não são 754 cenas testadas. A matriz distingue alias declarado, referência real, seletor dinâmico com condições e reserva sem consumidor demonstrado. A associação por arquivo de cena pode reunir elementos que nunca aparecem simultaneamente. O catálogo oferece os 18 lugares reais do mapa e um grupo compartilhado, sem criar destinos, custos ou exploração nova.

99 arquivos permanecem explicitamente como reserva/alcance não demonstrado: 59 de interface, 23 objetos, 14 personagens e três fundos. A ausência de referência literal não prova desuso; a decisão é preservar, sem inventar encontros ou objetos para consumir arquivos. Os três fundos são copa Casarão vazia e Farol dia/noite vazios, conservados como acervo, sem promover declaração a integração. `main_screen_old.png` permanece atual porque a cena 18.2 o apresenta; `listagem_screen.png` não é substituto equivalente. Os nove quadros de cinema estão ligados ao Cineclube e ao seletor de projeção.

O foyer agora recompõe Celina/cartaz sobre os fundos opacos das visitas e inspeções. O cartaz em preparação não anuncia uma sessão já confirmada. A variante de exposição no abrigo do Aterro aparece somente de dia, após a montagem; fotos e troca continuam condicionais. Pontes permite consultar `pontes_arranjo_dois_turnos` depois da escolha do plano, como ilustração de materiais, com tarde pendente e sem oficina realizada. A consulta preserva retorno e progresso; fonte ampliada usa rolagem existente.

Joice recebeu cinco momentos novos, em seis arquivos (J9 tem dia e noite), somados aos momentos já existentes para cobrir os sete figurinos. Os blocos compartilhados mantêm roupas, escolhas, custos e fallback de campus das três rotas. A semana 6 da Startup começa às 18h e alcança J9 noturna; Saúde alcança a diurna; Compasso alcança a diurna após descanso já oferecido no café, dentro do orçamento. Não se adianta relógio para fabricar a luz. J10 é passeio na praça, não uma viagem à praia. O gesto do chiclete não conta como figurino adicional.

## Evidências estáveis

| Rodada | Casos / asserções | Alcance |
|---|---:|---|
| Joice final | 50 / 326 | Seis imagens × três rotas × duas fontes, escolhas reais, save/load, retorno, custo; gates incompatíveis e agenda natural |
| Rollback J9 noturna | 1 / 5 | Retorno à CG e saída novamente, sem objetos do quarto ou duplicar registro |
| Localidades finais | 11 / 56 | Entrada pelo mapa, foyer/Aterro, dia/noite, fontes, consulta e rollback |
| Conteúdos | 9 / 30 | Estados e consultas, sem antecipar autorização ou participação |
| Pontes proposta visual | 2 / 8 | Fonte normal/ampliada, imagem e condição de proposta, Esc e estado preservados |

73 casos / 425 asserções na rodada final. Lint limpo em 12/11 às 19h36:40. Logs e capturas estão em [evidencias-finais](evidencias-finais/). Complementos anteriores desta integração: helper CG 10/41 (skip, save/load/rollback e preservação de áudio), figurinos 8/54, percurso Joice 6/63, cinema 43/99. Esses complementos têm escopos próprios; não somar como prova de campanha inteira.

As capturas finais foram reinspecionadas: rostos, gesto principal e texto legíveis; caixa ampliada cobre parte inferior das mãos/folhas, precedida de prévia sem diálogo. HUD e avisos de conquista permanecem, sem objetos flutuantes do quarto. As capturas antigas com essas superfícies vieram da preparação incorreta do teste: `cg_retirar(False)` restaurava T1 depois de esconder o quarto. A preparação agora usa `cg_retirar(False, False)`; as evidências finais supersedem aquelas capturas, sem modificar arte para ocultar erro do teste. A captura Pontes mostra rolagem necessária para o último cartão.

O log intermediário com 42 sucessos/2 falhas foi supersedido: os defeitos eram exportador de registros e preparo de horário Compasso. O log estável Joice tem SHA-256 `f92b872cb5124b5136c0b27b6c9a64df5306fbad03bd0b2f89412febe5f31a2a`.

## Catálogo e histórico

O integral atual contém só o acervo atual, com seleção por lugar, busca, tipo, variante de luz, paginação e lightbox que abre o original. Os filtros de luz reconhecem o nome da variante; não equivalem ao gate de horário do jogo, descrito nos vínculos. Links antigos com âncoras seguem para a cópia histórica. Foram preservados 83 movimentos com hashes idênticos: 76 originais documentais e sete fundos de jogo; nenhuma exclusão. A referência diurna de J9 usada pelo produtor continua ativa, inclusive sua cópia de proveniência; não é uma versão superada.

32 testes do gerador integral passaram. Verificação documental: 754 arquivos/hashes/fontes, 2.868 links HTML, 83 movimentos e três regressões de classificação. [Determinismo](determinismo.json) compara quatro saídas byte a byte. Browser: 1440×1000 e 390×844, sem overflow horizontal; 19 seletores, 30 imagens do Cineclube, carregar mais 24→30, vazio de busca/limpeza, URL, lightbox/original, Escape e restauração de foco; nenhum recurso com src definido quebrado na amostra. Capturas [desktop](catalogo-desktop-final.png), [galeria](catalogo-galeria-final.png) e [mobile](catalogo-mobile-filtros-final.png).

A auditoria premium completa foi interrompida após varrer por mais de oito minutos dados gerados volumosos. A checagem restrita aos três arquivos de UI acusou três botões sem ação porque não reconheceu os listeners externos; carregar mais, limpar e fechar foram exercitados no navegador. Não se declara aprovação automática premium.

## Limites e consolidação

Sem audição artística nesta janela: SDL_AUDIODRIVER=dummy. O acervo sonoro e os bindings corrigidos anteriormente foram preservados; testes técnicos de canal não substituem escuta contextual. Não há playtest humano da campanha inteira, Web ou prova visual de cada estado de todos os assets. As 67 famílias e 33 extras são universo histórico da auditoria de fundos, não contagem de arquivos aceitos nesta rodada. Nada nesta entrega autoriza apagar reservas ou alterações de autor/áudio de outra sessão.

As listas seletivas contêm hashes do estado final e movimentos explícitos, para revisão do coordenador antes do commit. Nenhum commit feito por este worker. A única etapa coordenadora permanece em andamento até o commit real.

Limpeza: servidor HTTP próprio encerrado. A remoção de `X:/dev-tmp/requirements-whisper/localidades-final` foi rejeitada pela política após verificação do caminho absoluto; não foi repetida. Evidências duráveis já copiadas; coordenador avisado para limpar a sobra. Snapshots automáticos do Playwright desta rodada permanecem em `.playwright-mcp`, junto a arquivos preexistentes preservados.
