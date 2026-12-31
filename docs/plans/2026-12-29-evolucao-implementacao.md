# Plano de implementação da evolução

**Em execução desde 29/12/2026, com autorização do dono.** Ele estará ausente e revisa depois. Ver [Execução sem o dono](#execução-sem-o-dono). A [rodada 9 foi votada](../evolucao-2026-12-28/votos.md#rodada-9-29122026). A [rodada 10 foi votada](../evolucao-2026-12-28/votos.md#rodada-10-29122026). A [rodada 11 está na página](../evolucao-2026-12-28/index.html).

## Antes de começar

1. Autorização registrada em [votos.md](../evolucao-2026-12-28/votos.md). Não há parada por onda.
2. Os documentos de outras sessões entraram no commit `1eb8c9d3`, como o dono pediu.
3. Conferir `git status --short`, `git rev-parse HEAD` na `main` local, `git show HEAD:docs/evolucao-2026-12-28/votos.md | Select-Object -Last 12` e `git ls-files --error-unmatch docs/restricoes-e-decisoes.md`. Confirmar as decisões da R9 e da R10 e as fontes da R11. Se alguma ficar fora da base, fornecer a versão autorizada para consulta no despacho. Ninguém começa com referência faltando.
4. Anotar o SHA da base e criar `git branch backup/antes-da-evolucao HEAD` uma vez. Se já existir, conferir o destino e preservar a cópia. Criar pelo Orca uma pasta por frente a partir dessa base. Conferir o SHA e as fontes em cada uma.
5. Em cópia isolada, guardar o inventário de IDs de `localizacao`, partidas sintéticas e resultados das três rotas para comparação. Incluir duas rotas com saves manuais e automáticos sem o novo contexto.

## Execução sem o dono

- Onde o plano diz que o dono escolhe, lê, joga ou ouve antes de seguir, a coordenação decide e segue. Consulta Claude Fable 5.2 e GPT-6.3-Astra, compara com os votos e registra a escolha, o motivo e como desfazer em `docs/evolucao-2026-12-28/decisoes-na-ausencia.md`.
- Voto do dono vence parecer. Nenhum parecer reabre o que ele aprovou.
- **Push: autorizado ao fechar cada onda.** Antes, conferir segredos e tamanho. Os arquivos `.codex/hooks` ficam fora.
- Só ficam para ele: publicação, gasto, abrir mão de algo aprovado, fato de história que contradiga o roteiro e teste em aparelho físico.
- Cada escolha vira commit separado quando der, para poder sair com `git revert`.
- As escolhas já feitas e os pareceres estão em [decisões na ausência](../evolucao-2026-12-28/decisoes-na-ausencia.md). Leia a parte da sua frente.
- **Ciclo de cada onda:** reservar arquivos, abrir uma pasta por frente a partir da `main`, implementar com prova, revisar em outra execução, corrigir, juntar uma por vez, rodar a fila conjunta e as nove partidas, atualizar a tabela final. A frente seguinte cujos arquivos já estão livres começa sem esperar a onda inteira.
- **Modelos, por ordem do dono:** implementam GPT-6.3-Astra e Claude Opus 5.6, sem economia. Onde as tabelas dizem Sol na execução, vale Astra High em regra, estado e concorrência, e Opus High em tela, texto e jornada. A revisão é do outro modelo: Opus revisa Astra, Astra revisa Opus. Essa troca de revisor é escolha da coordenação, porque ele liberou os dois modelos sem economia. Vale no lugar de Sol e Sonnet nas tabelas abaixo.
- Até quatro frentes escrevendo ao mesmo tempo. As pastas ficam sem a mídia pesada de `docs/`. Testes e capturas vão para o X:.

## Como trabalhar

- O aceite de cada código vem de “Vale hoje” e de [Comportamento aprovado, item a item](../evolucao-2026-12-28/decisoes.md#comportamento-aprovado-item-a-item). Valem as regras G01 a G22 de [decisoes.md](../evolucao-2026-12-28/decisoes.md). As fontes da R10 indicadas abaixo atualizam os pontos correspondentes. Divergências voltam à coordenação. A frente só fecha com prova de cada código. O que não couber volta com o motivo, e ninguém corta sozinho. As suítes somam ao aceite, não o substituem.
- **Toda tela, cena ou efeito segue um esboço aprovado.** [esbocos.md](../evolucao-2026-12-28/achados/implementacao/esbocos.md) diz qual protótipo vale para cada código, em que página ele está e que imagens abrir. A entrega traz a captura do jogo ao lado do esboço, e a revisão compara as duas.
- Usar o [mapa técnico](../evolucao-2026-12-28/achados/rodada-6/mapa-tecnico.md) para localizar o código. As reservas e os testes deste plano já incluem os ajustes da [revisão com evidências](../evolucao-2026-12-28/achados/rodada-10/revisao-do-plano.md). Caminhos do jogo partem de `game/`. Telas sem pasta ficam em `scripts/mechanics/`.
- Um responsável por arquivo de cada vez. Pedir os encaixes a ele. A coordenação confere as reservas antes de distribuir. Uma pessoa cuida do autopiloto. Integrar uma frente por vez, com um commit local por funcionalidade. Usar `git revert` da entrega local para desfazer. Push e publicação exigem pedido próprio.
- Preservar labels, variáveis salvas, retornos `from` e `id` de fala traduzida. Declarar cada estado novo uma vez com `default`. Testar salvar, carregar e voltar a fala. O dono decidiu em 24/12/2026, em outra conversa, que saves de versões antigas não precisam funcionar. Dentro da mesma versão, salvar e carregar continuam valendo. Conferir data e miniatura dos saves antigos e a falta de contexto.
- Cada frente entrega texto e IDs com a mudança. A coordenação faz uma extração por lote com `& $python $renpy $copia translate english`, revisa o diff em `tl/english/` e incorpora as traduções. Repetir `localizacao` e `traducao_abertura` em cópia atualizada.
- Seguir [personagens](../personagens.md), [guia de texto](../evolucao-2026-12-28/achados/rodada-6/guia-de-texto.md) e protótipos. Manter função e acabamento. Joice é coadjuvante. Quem joga não desenha nem tem gênero definido. Tudo funciona sem internet, turma ou professor.
- Conferir catálogo e cotas no Orca antes de distribuir. Registrar modelo e esforço pedidos e efetivos. Aqui Astra é GPT-6.3-Astra, Sol é GPT-6.2-Sol, Opus e Sonnet são Claude 5.6. GPT-6.1 Terra Low roda e coleta, Medium faz capturas. A sessão principal coordena.
- Revisão independente, só leitura, em outra execução. High para estado salvo, concorrência e demais mudanças de alto risco. Medium basta para risco médio, uma vez por lote e depois só no que mudou. A coordenação confere testes e capturas de baixo risco.

### Verificação local

Conferir o SDK, o volume X e o Pillow. Usar Ren’Py 8.5.3 e o [preparo da cópia](../evolucao-2026-12-28/achados/rodada-6/mapa-tecnico.md#comandos-de-verificação), linhas 187–199, com `$frente` definida. Até três filas. Cada uma tem pasta inédita em `X:\dev-tmp\requirements-whisper\evolucao` e cópia fixa sem saves, cache ou compilados. Avisar antes de abrir janelas.
Redirecionar capturas fixas na cópia. Ver [perfis de teste](../APRENDIZADOS.md). Antes do preparo, prever limpeza em `finally`. Ao fim, preservar as provas úteis e limpar só a pasta da execução após conferir caminho e ausência de links.

Este é o primeiro lote. Usar `0A`, `0B` ou `0C` no preparo. Usar `conjunto` para a junção. Para as ondas seguintes, cadastrar a lista da frente antes de chamar. Exigir casos executados e aprovados em cada relatório detalhado.

```powershell
$filas = @{
    '0A' = 'evo_retomada','evo_conversas','chat_roteiro','chat_contextual','chat_presenca','correspondencia','autosave_marcos','retomada_interface'
    '0B' = 'evo_defeitos','avaliacao_projeto','evolucao_saude','finais','intermissoes','favores','favores_joice_trio','portal_vagas','music_player','localizacao'
    '0C' = 'evo_quadro','atividades','documentos','evolucao_corporativo','g1_planos','planos_g2','oficina_farol','autosave_marcos'
    'conjunto' = 'autosave_marcos','evo_retomada','retomada_interface','chat_contextual','rotas'
}
if (!$filas.ContainsKey($frente) -or !$filas[$frente].Count) { throw "Fila ausente ou vazia ($frente)" }
$env:RW_COBERTURA_DIR = Join-Path $qa 'cobertura'
$env:RW_INSPECAO_DIR = Join-Path $qa 'capturas'
$locais = Join-Path $copia 'game/saves'
if (Test-Path -LiteralPath $locais) { throw 'A cópia já contém saves' }
foreach ($nome in (@('lint') + $filas[$frente])) {
    $perfil = Join-Path $qa ("perfil-" + [guid]::NewGuid().ToString('N'))
    $env:RENPY_PATH_TO_SAVES = $perfil
    $env:RW_INSPECAO_FASE = $nome
    New-Item -ItemType Directory -Path $perfil,(Join-Path $env:RW_INSPECAO_DIR $nome) -Force | Out-Null
    try {
        if ($nome -eq 'lint') { & $python $renpy $copia lint }
        else { & $python $renpy $copia test $nome --savedir $perfil --report-detailed }
        if ($LASTEXITCODE) { throw "Falhou $nome" }
    } finally {
        if (Test-Path -LiteralPath $locais) {
            Move-Item -LiteralPath $locais -Destination "$perfil-local" -ErrorAction Stop
        }
    }
}
```

- Ler o lint inteiro. Por lote, exigir lint limpo, índices, IDs e testes afetados, inclusive dos consumidores. Percorrer a rota se mudar o fluxo. Conferir foco, toque, contraste e capturas no tamanho normal, com Texto maior e com movimento desligado. Medir o peso antes e depois quando mudar imagem ou áudio.
- Na base e na versão integrada de cada onda, usar uma cópia limpa. Rodar `powershell -File (Join-Path $copia 'game/tests/autopiloto.ps1') -Saida $qa -Rotas saude,startup,corporativo -Modos primeira,ultima,aleatorio:3`. Exigir saída zero e nove JSON com epílogo. Comparar `rota`, `modo`, `final_rota`, `decisoes`, `amizade_equipe`, `interacoes` e `segundos` com os mesmos modos e sementes. Explicar diferenças. Cronometrar também a leitura humana.
- Depois de cada junção, rodar lint e as suítes da frente na versão junta.
- Na junção, registrar por código a prova, revisão e pendência na tabela final. A coordenação mantém os guias comuns, `CHANGELOG.md` e aprendizados. Conferir a integração antes de retirar pastas de trabalho e temporários. Mostrar ao dono um roteiro curto por onda.
- **Fechamento, depois da onda 4 e antes de dizer que terminou.** Percorrer as três rotas e conferir deslocamentos, fachadas, mapa e onde cada pessoa está. Conferir o equilíbrio de cenas do elenco. Rever cada código de `decisoes.md` contra o jogo, um por um, com prova. Rodar uma leitura com as personas de `docs/PERSONAS.md` sobre capturas reais, rotulada como simulação. O que não bater volta à frente dona.

### Conferência de consistência

Pedido do dono em 30/12. O roteiro está em [consistencia.md](../evolucao-2026-12-28/achados/implementacao/consistencia.md): personagens, encaixe, cenários, telas, fatos, falas, som e movimento. Roda por programa a cada junção e inteira no fim de cada onda, na versão conjunta. **A onda só fecha e só vai ao GitHub sem contradição grave em aberto.** Astra High prepara e confere; Opus High vê as mesmas pranchas em separado.

### Guia visual

Atualizado no fim de cada onda e fechado antes de publicar, pela lista em [guia-visual.md](../evolucao-2026-12-28/achados/implementacao/guia-visual.md). Opus High faz, a coordenação confere no navegador e abre para o dono. A onda não fecha sem a parte dela.

## Ondas

| Ordem | Entrega | Depende de |
|---|---|---|
| 0 | Base comum, nove verificações de D00 e dois textos do tocador | Autorização e base conferida |
| 1 | Movimento, telas, texto e bancadas, incluindo D7 e D12 | 0 |
| 2 | Aparelhos, mensagens, cidade e aplicativos, incluindo D10 | 0 e telas da 1 |
| 3 | Atividades, cenas e finais | 1 e 2 |
| 4 | Voz, versões e créditos | Texto fechado da 3 para gravar |

### Onda 0. Primeiro lote

| Frente | Códigos | Execução | Revisão |
|---|---|---|---|
| 0A Estado comum | D11 e contratos de C03, C07, C09, C11, C16, J01, J14, M06, T03, T04, T05 | Sol High | Outro Sol High |
| 0B Regras e textos | D1, D2, D5, D6, D8 e tocador | Sol Medium | Sonnet Medium |
| 0C Quadro e salvamento | D3, D4, D9 | Sol High | Outro Sol High na entrega completa |

Abrir A, B, C e o diagnóstico em paralelo. Cada defeito precisa de prova antes e depois. Usar as filas acima.

**A · `evo-0a-estado`.** Criar `logic/retomada.rpy`, `logic/conversas.rpy` e os testes `tests/evo_retomada.rpy` e `tests/evo_conversas.rpy`. Adaptar `logic/chat_contexto.rpy` e `logic/chat_roteiro.rpy`. Reservar `logic/correspondencia.rpy` e `scripts/mechanics/mensagens_recebidas.rpy`.

- D11 retira o texto de sistema do cabeçalho. C03 guarda uma conversa por pessoa ou grupo, com texto, citação, foto e áudio. Usar uma escrita só, ID por entrega e leitura comum aos aparelhos.
- Até 2A, manter `chat_guardar` e a lista de pares para `chat_screen.rpy`, `logic/namoro.rpy` e `python/chat_backend.rpy`. Testar Joice, grupo, entrega repetida, resposta pendente e releitura nos dois aparelhos. Salvar, carregar e voltar sem duplicar mensagem nem amizade.
- Gravar contexto serializável com `config.save_json_callbacks` no próprio slot manual ou automático. Conferir semana, assunto, pendência e próximos passos em dois slots de rotas distintas. A integração dos marcos fica com C.

**B · `evo-0b-defeitos`.** Criar `tests/evo_defeitos.rpy`. A coordenação olha energia, convite, portal e tocador.

- D1 em `logic/evolucao_saude.rpy`. Sem entrega, excluir “0 casos” da pendência e do próximo passo.
- D2 em `logic/avaliacao_projeto.rpy`. Usar `FINAIS_PREFIXOS[rota]`. Conferir 21 decisões da Saúde e um subconjunto, com a nota intacta.
- D5 nos três `story/intermissoes/*/s01.rpy` de rota. Usar “No mapa, a energia aparece ao lado do relógio.” Entregar as três chaves à 1C.
- D6 em `story/favores/00_comum.rpy`. Manter “Aceitar este favor” com o título público traduzido de `logic/favores_mundo.rpy`. Testar dois convites e uma surpresa. Conferir `rg -n -F 'Aceitar este favor' game/tests`.
- D8 em `scripts/mechanics/portal_vagas.rpy`. Distinguir Instituto e prédio do projeto pelo cadastro em `data/mapa_cidade.rpy`. Em `data/music_player.rpy` trocar “Trocado” por “GranaGo” nos dois textos e preservar a chave.

**C · `evo-0c-marcos`.** Reservar `scripts/mechanics/learning_activities.rpy`, `logic/autosave_marcos.rpy`, `tests/autosave_marcos.rpy` e o novo `tests/evo_quadro.rpy`.

- D3 em partida real em `scene_16_reuniao_gerenciamento.rpy` e `co_15_gestao.rpy`. Capturar nos dois tamanhos antes e depois de preencher duas vagas. Ver se “Conferir este plano” aparece inteiro e funciona por teclado e toque. Repetir o teste de salvar e voltar de `documentos`. Só alterar o quadro se reproduzir. Caso contrário, registrar e fechar.
- D9 corrige a orientação sobre o prazo ausente no Compasso. Reproduzir D4 e guardar a falha antes da integração.
- D4 depois de A. Ligar os marcos ao contexto do slot. Desligar `config.autosave_on_choice` e `config.autosave_on_input`. Conferir marco seguido de onze menus e entrada de texto, opção desligada, save manual e carregamento sem outro automático.

**Diagnóstico · Astra High, só leitura.** Conferir a ordem entre chat, gravação e resumo. Seguir as semanas 1–7 em `intermissao_fluxo.rpy`, a 8 em `story/epilogue/scene_epilogo_conquistas_final.rpy` e a restauração em `python/chat_backend.rpy`. Relatar repetições de slot, conversa ou tela. A coordenação confronta com A e C.

**Junção.** Integrar A e depois B após revisão. C atualiza a base, fecha D4 e passa pela revisão. Integrar C e rodar a fila `conjunto` e as nove partidas. A onda continua aberta.

### Onda 0. Segundo lote de 0A

Só 0A cria estado compartilhado. O que uma função só usa fica com o dono dela, com nome combinado com a coordenação: nota do livro (2B), três empresas e coração da foto (3D), print riscado (3E). Para cada contrato, incluir teste de salvar, carregar e voltar, sem mudar amizade. Outro Sol High revisa.

| Reserva | O que provar |
|---|---|
| `data/fases_produtos.rpy`, `data/fases_startup.rpy`, `data/fases_saude.rpy` e `data/fases_corporativo.rpy` | Quatro momentos por produto e amostras com somas certas. Usar a [linha do tempo](../evolucao-2026-12-28/achados/rodada-6/linha-do-tempo-produtos.md) em J01, J02, J09, C06, C07, C08 e D12. |
| `story/rota_startup/estado_startup.rpy` | J01 já está alinhado em `decisoes.md`. Guardar candidata original na semana 6, efetiva após Rafa, revisão na 7 e versão liberada a 10% na 8 até o plantão. Testar a matriz da 3A. |
| `data/apps_dispositivos.rpy` | Abertura por aparelho e semana. Wiki móvel só para ler, SGC só no notebook. Guardar por ID, entre partidas, o lugar, a barra e os Guardados. O papel de parede e quais aplicativos existem recomeçam em cada partida. |
| `logic/movimento_ambientes.rpy` | Pausar em escolha, bancada, leitura e pausa dramática. Desligar movimento deixa a ilustração parada. |
| `data/tempo.rpy` | Rota, semana e dia narrativo explícitos. Celular, mapa e falas concordam. Conferir toda chuva escrita, inclusive `story/joice.rpy` e `scene_18_codificacao_implementacao.rpy`. |
| `logic/state_progress.rpy` | Declarar `default rw_bastao_avisos` uma vez. Cada rota escreve dois avisos para o epílogo. |

### Lotes das ondas 1 a 4

Um lote é o que cabe numa revisão. Cada um fecha com lint, suítes afetadas e commit. Nomes de arquivo e suíte conferidos pelo Astra na base `22ca5e7c`.

| Frente | Lotes, em ordem | Só depois de |
|---|---|---|
| 1A | Piloto do Mercado; M01 e M02 por grupo de locais; M03 por sequência; M04 em três lotes (servidores, janela do Compasso e Café da Saúde; Galeria Estação, Academia Passo Livre e Centro Pontes; auditório e praça da despedida) | 0A, segundo lote |
| 1B | Estilos, pausa e J10; Preferências; slots e retomada | 0A e 0C |
| 1C | Consertar `emotes_cenas.json:705`; aplicador em conferência; H01, H02, H03 e H13; os 11 lotes de H10 | 0B |
| 1D | Espera de `tests/oficina_trocado.rpy`; componente C07; régua J07 e J08; D7 e J15; amostras D12 | 0A, segundo lote; estilos da 1B |
| 2A | Início e ordem dos aplicativos; Papo, mapa e tempo; encaixes em `intermissao_fluxo.rpy` | 1B |
| 2B | Mesa e navegação; leitura e Histórico; as duas barras de `screens.rpy` | 1B |
| 2C | Catálogo e fila; uma rota por lote; encaixes de 2D a 2G | 1C |
| 2D | Um produto por lote | 2B |
| 2E | Vagas e wiki; Copa e página da Joice; Contas e Portal; Tocador | 2A e 2B |
| 2F | Prova do JPEG; câmera; álbum e retornos | 2B, para o botão |
| 2G | Núcleo e tabela; um jogo por lote; convites e cenas | 2A; convites depois de 2C |
| 3A | J09 e piloto de J05; J06; candidata e C06; J01 com a matriz; J12; J03 | 2D |
| 3B | Balcão e perda da ficha; H11 e confirmação do CPF | 1C |
| 3C | J13 com os três pares; reabertura | 1C |
| 3D | Álbum, J11 e quarto; J04 e H05; leitura de J14 | 2F; J14 nas três rotas |
| 3E | Ligações por calendário; C08; H09 | 2A e 2C |
| 4A | Amostras em vaga livre; três cenas piloto | texto fechado da cena |
| 4B | Corte, repetição e retorno | 1B e 2B |
| 4C | Pilotos; depois lotes por rota | 3 e 4A |
| 4D | Empacotamento em paralelo; créditos em `screens.rpy` | 4B |

**Reservas que faltavam**

- 1D: `coworking_tela.rpy`, `universidade.rpy` e `transferencia_reserva.rpy`. As duas últimas passam à 2E depois de J15.
- 2A: a lógica de `agenda_semanal.rpy`. É a única que edita `intermissao_fluxo.rpy` na onda 2. Na 3, ele passa à 3E.
- 2C: `data/recados_semanais.rpy`, `data/chat_roteiros.rpy`, `python/chat_backend.rpy` e `logic/namoro.rpy`. Depois, `data/namoro.rpy` e `logic/namoro.rpy` passam à 2G.
- 2E: `scripts/mechanics/campeonato.rpy`. Mudança em `story/favores/18_conta_sopa.rpy` vai como encaixe à 2C.
- 3E: `story/momentos_curtos.rpy`, `story/encontros_semana7.rpy` e, depois da 2C, `script.rpy`.
- Os três índices de linha (`audio_voice_cues`, `emotes_cenas` e `audio_sfx_cues`) são conferidos também nas ondas 2 e 3. Qualquer chamada nova desloca linhas.

**Provas que precisam existir cedo**

| Risco | Prova |
|---|---|
| H10 troca de ramo ou perde ID | Prévia por chave e contexto, que recusa ambiguidade, e inventário de `localizacao` antes e depois |
| Mensagem repetida, semana errada ou contexto do slot errado | Duas rotas, manual e automático, Joice com resposta pendente, grupo, quarta mensagem e leitura cruzada |
| Versão errada na loja | Sem bancada, A ou B, com o Rafa recusado ou aceito, com e sem conserto. A candidata original fica intacta |
| Peso e saves | Mercado com transições 2 e 0, álbum cheio, tempo de salvar no computador e na web |
| Voz aprovada só por número | Três cenas piloto: avançar, repetir, voltar e inglês sem fala em português |

O autopiloto prova que a rota chega ao fim. Não prova nível 5 nem combinação de versões: `evo_jogos` e `evo_plantao` precisam registrar o estado alcançado.

### Onda 1. Movimento, telas, história e bancadas

| Frente | Códigos | Execução | Revisão |
|---|---|---|---|
| 1A Movimento | M01, M02, M03, M05, M06, M07 e proposta M04 | Opus High dirige. Astra High mede o Mercado e diagnostica quedas com pausa, câmera e som. | Sol High em M06, Sonnet Medium no restante |
| 1B Telas | T01, T02, T03, T04, T05, J10 e toque de H12 | Opus High nas telas, Sol High na leitura dos saves | Outro Sol High na retomada, Sonnet Medium no restante |
| 1C História | H01, H02, H03, H10, H13 | Opus High no texto e nos ramos, Sol Medium na aplicação e conferência, Sonnet Medium na tradução | Outro Sonnet Medium em contexto, testes e IDs. Sol High se mudar estado salvo. |
| 1D Bancadas | D7, D12, J07, J08, J15, C07 e moldura de T02 | Opus High no fluxo, Opus Medium nas telas, Sol High nas regras | Outro Sol High na régua e evidência, Sonnet Medium nas telas |

**1A.** Reservar `ui/styles/movimento_ambientes.rpy`, `data/movimento_ambientes.rpy`, `data/cidade_viva.rpy`, `data/backgrounds.rpy` e `data/cenarios_corp.rpy`. Fornecer a pausa a 1B, 1C e 1D. Cada uma liga os efeitos nos seus arquivos.

1. Começar pelo Mercado. A 1C coloca a chamada antes da tela em `story/interiores/cenarios_novos.rpy`, onde se exibe a imagem com `what=`. Repetir no mesmo horário com `cenario_chegada("mercado", forcar=True)`.
2. Criar `evo_mercado`. Os testes comuns desligam transições. Cruzar transições 2 e 0 com movimento ligado e desligado. Conferir avanço, save, retorno e imagem parada idêntica à base. Inspecionar a sequência, rostos, letreiros, hora e clima.
3. Medir tempo por quadro, texturas recusadas e bytes antes e depois no computador, navegador e celular real. Se pesar no aparelho, usar a imagem parada. Sem aparelho, deixar a prova pendente. A coordenação aprova o piloto antes dos lotes.
4. Para a web, conferir arquivos novos rastreados. Gerar o pacote, extrair e servir localmente pelo mapa técnico, linhas 243–252. Usar Playwright e Chromium disponíveis. Conferir o caminho em cache abaixo. A emulação usa SwiftShader e só prova o toque. Atualizar os passos conforme a interface e encerrar o servidor ao terminar.

```powershell
$env:RW_PLAYWRIGHT = "$env:LOCALAPPDATA\npm-cache\_npx\360550e4913b8759\node_modules\playwright"
node -e "const p=require(process.env.RW_PLAYWRIGHT); if(!require('fs').existsSync(p.chromium.executablePath())) process.exit(1)"
if ($LASTEXITCODE) { throw 'Conferir Playwright e Chromium' }
node tools/verificar-toque-web.cjs http://127.0.0.1:8086/index.html (Join-Path $qa 'toque-web')
```

O primeiro lote cobre as oito cenas da R4 e seis chegadas. Torre, Saúde, Mercado e Cineclube seguem a R6. Café da esquina e Copa da Torre seguem a R5. Além das duas chegadas da R5, conferir o interior do café da R6, com vapor nas xícaras e a árvore do lado de fora. Incluir as telas acesas com luz para a frente a 150%. Depois vêm os doze momentos de M03. M04 vem depois, em três lotes, sem parar para voto. As demais fachadas ganham chegada própria (M08), com Pular a partir da segunda vez. Os dois primeiros lotes entram no roteiro que o dono vai rever.
Suítes: `camera25d`, `cenarios_vida`, `cenarios_novos`, `cenarios_transicoes`, `quadros_cena`, `cenario_frente`, `cgs`, `rostos_vivos`.

**1B.** Reservar `screens.rpy`, `logic/audio_local.rpy`, `ui/styles/produtos.rpy`, `chat_screen.rpy` e `learning_activities.rpy`. Entregar os estilos a 1D e a palavra tocável de J10 a 1C.

- Conferir ícones, verde do GranaGo e quatro páginas de Preferências sem rolagem em ambos os tamanhos. Texto maior começa desligado. Testar separadamente voz de cena desligada, reações ligadas e movimento, cada um com botão de teste. Telefone vibra por padrão, com toque opcional.
- Salvar e Carregar mostram semana, assunto e pendência. Separar automáticos. Ler `FileJson` e `_ctime` do slot escolhido. Testar duas rotas, contexto ausente, opção desligada e exibição única ao carregar. A fala do colega entra na mesma tela às 72h, ausente às 71h59.
- Pausar pessoas, fundo e som no incidente de `co_16b_incidente.rpy`. A 1C marca o momento. Testar retorno e avanço. Escolhas, mensagens, atividades e comparações param o fundo suavemente. Avançar corta o movimento.

Suítes: `interface`, `retomada_interface`, `plano_retomada`, `paletas_interface`, `teclado_toque`, `rolagem_toque`, `dispositivos`, `destaque_nomes`, `localizacao`.

**1C.** Reservar `story/` inteiro nesta onda, `data/chat_roteiros.rpy`, os índices de áudio e emotes e testes de texto, exceto os reservados. Encaixar o Mercado já no piloto, os termos de J10 e as bancadas em `co_16_codificacao.rpy`. Separar uma amostra das falas para o dono ler depois.

- H01 traz a foto da blusa. H02 cobre as onze falas. H03 tem cinco momentos. São “Caiu?”, aposentadoria do Jorge, silêncio opcional na entrevista da Bia, incidente e entrevista das doutoras. Nesta, quem espera ouve a Nathalia contar que completou três respostas de cabeça. Com a Michelle, o silêncio não rende nada. Nenhum caminho perde requisito, e o sinal de continuar fica na tela.
- Tainá rascunha a exclusão na semana 1 e Davi faz a tela clicável na 3. Contar a entrega do conserto do gasto repetido entre as semanas 6 e 7, antes do discurso que a cita. Nenhuma fala contradiz quem desenhou a tela. Em `co_13_arquitetura.rpy`, o Compasso envia o pedido e o chamado fica no SGC. Dizer quem da clínica confirmou a ficha sem CPF na semana 8.
- Incluir os 31 consertos de [H13](../evolucao-2026-12-28/achados/rodada-8/incoerencias.md). Conferir também as falas de figurantes e os textos guardados em dados. Uma contagem achou 46 falas fora dos lotes e outra, 49 entre os 19 figurantes sem voz definida. Cruzar as duas por pessoa, cena e ID. A revisão do texto cobre também opções de escolha e mensagens.

**Aplicação de H10.** O que já soa natural fica. Preservar fatos, ramo, conhecimento de cada pessoa, efeito da escolha e exclamações aprovadas. Aplicar por [lote da R8](../evolucao-2026-12-28/achados/rodada-8/falas/LEIA.md).

1. Corrigir primeiro `data/emotes_cenas.json:705`, que cita `scene_20_deploy_final.rpy:226` em vez de 224 na base conferida. Rodar `py -3 -B -m unittest tools.test_linhas_citadas tools.test_audio_npc_direction tools.test_emotes` antes e depois de cada lote.
2. Criar o aplicador em modo de conferência. Validar os 11 pares TSV/JSONL e as 4.554 chaves da base `a651dc6c`, excluindo `*-revisao.jsonl`. Cruzar arquivo, linha original, locutor, texto e contexto do ramo. Há 31 repetições com o mesmo locutor no arquivo. Parar em divergência ou ambiguidade.
3. Nas mesmas chaves, [Copa e Bento](../evolucao-2026-12-28/achados/rodada-11/copa-e-periferia.jsonl) da R11 e [Rafa](../evolucao-2026-12-28/achados/rodada-10/rafa-tom.md) da R10 prevalecem sobre a R8. Incluir as duas mensagens do Rafa em `data/chat_roteiros.rpy:38,581`. Conciliar H01, H02, H03 e H13 antes de escrever. Validar o texto final das três chaves D5 já resolvidas pela 0B.
4. Atualizar posição e texto em `audio_voice_cues.json` e `emotes_cenas.json`. Conferir `audio_sfx_cues.json`. O reparo de `tools/linhas_citadas.py` só ajusta linhas. Preservar IDs e revisar traduções. Texto, índices, traduções e esperas dos testes do lote entram no mesmo commit.
5. Buscar esperas por fala em todos os testes afetados. Manter as provas de estado e as preparações históricas de `tests/compatibilidade_continuidade.rpy:106,113` da base `76dda90`. A 1D ajusta primeiro a espera por “Guardei” em `tests/oficina_trocado.rpy` para verificar a pendência mesmo com “Deixei”.
6. Rodar `revisao_percursos` inteira com `RW_COBERTURA_DIR` inédito. Conferir os 13 arquivos e `alcance-consolidado.json`.

Suítes: `temas_restantes`, `joice_celular`, `revisao_percursos`, `revisao_aprendizagem`, `localizacao`, `traducao_abertura`, `narracao_continuidade`, `rotas`.

**1D.** Sol reserva `logic/oficina_*.rpy` e os testes de regra. Opus reserva `scripts/mechanics/oficina_*.rpy`, o novo `teste_animado.rpy` e testes de tela separados. Usar os estilos da 1B e a pausa da 1A.

- C07 fornece palpite, passos, velocidade, versão parada e prática livre. As rotas 3A, 3B e 3C usam o mesmo componente duas vezes cada, nas [cenas da R7](../evolucao-2026-12-28/achados/rodada-7/celular.md).
- J07 e J08 usam 4319, 4320 e 4321 minutos. Mostrar 71h59, 72h00 e 72h01 no mesmo instante do Rio e de Manaus. A rotina correta recusa só o primeiro. Separar as três cópias do Kauã, que fecham cedo, na hora e tarde. Preservar a trilha, a evidência `rotina72` e o erro de fuso do relatório legado.
- D7 explica junto ao botão por que falta a versão anterior mesmo após três acertos. J15 substitui “Ideias da aula”.
- D12 mostra os dados da 0A com verde e ícones, inclusive em `coworking_tela.rpy`. Conferir centavos na amostra. Iniciar com 10.000, cancelar mantém 10.000, confirmar AL-18 deixa 8.000 e desfazer volta a 10.000. Em `co_sgc_legado.png`, Edson abre a VPN 48213 do Wellington. A senha é 48215.
- A 1C liga as imagens em `st_01_chegada.rpy`, `st_09_historias.rpy`, `st_16_codificacao.rpy`, `co_01_chegada.rpy`, `co_04_preparacao.rpy` e `co_09_historias.rpy`.

- Conferir os três passos da bancada mostrados na [R3](../evolucao-2026-12-28/propostas-rodada-3.md), com as ações de hoje, os ícones e a cara de cada empresa. Registrar qualquer diferença.

Suítes: `oficina_trocado`, `oficina_farol`, `oficina_saude`, `st_fluxo_duplicado`.

### Acabamento e vontade de continuar, rodada 12

Os aceites estão em [decisões, P01 a P16](../evolucao-2026-12-28/decisoes.md). Quem já é dono do arquivo recebe o item. Só quatro frentes são novas.

| Frente | Códigos | Execução | Revisão | Depende de |
|---|---|---|---|---|
| 1E Luz e sombra | P01; prova de P02 | Astra High | Opus High | P01 já; dados de plano depois do Encaixe |
| 1F Emotes | P05 | Astra High | Opus Medium | arte e tela já; lista de falas depois da 1C |
| 1G Sons | P07, P08; vibração e foto de P09 | Astra High | Opus Medium e escuta do dono | amostras já; entram depois da escuta |
| 1H Detalhes próximos | prova de P03 | Astra High | dono vê | vaga livre na máquina |
| 1I Letreiro do lugar | M09 | Opus High | Astra Medium | junta com a 1A em `cenario_endereco` |

| Item | Vai para |
|---|---|
| P06, restante das placas | Letreiros; o cabeçalho de `st_vidro_coluna` depois do Encaixe |
| P09, retorno nas três bancadas | 1D |
| P09, mochila e favores | 2A |
| P09, foto do quarto | 3D |
| P10 e P16, textos dos cartões | 1C |
| P10 e P16, tela do fim da semana | 2A; lição no caderno pela 2B |
| P11 e relatórios da Saúde | 3B |
| P12, P13 (papel da Lorena) e P14 | 3A |
| P13 (placa do Kauã) | 3C |
| P15 | 3E guarda a vaga vista; 3D mostra no epílogo |

P02, P03 e P07 foram aprovados em 30/12 ([votos](../evolucao-2026-12-28/votos.md)).

### Onda 2. Celular, notebook e cidade

**Começo antecipado, 30/12.** 2A, 2B, 2D, 2E e 2F começam pelos arquivos próprios enquanto 1B e 1C terminam. Os arquivos ainda reservados às duas (`screens.rpy`, `chat_screen.rpy`, `produtos.rpy`, `story/`) ficam para o segundo lote de cada frente. Todos os testes passam pela fila `vez.sh`, com quatro jogos abertos no máximo.

Opus High cuida das telas e falas. Sol High cuida da fila, fotos e persistência. Astra High diagnostica falha de JPEG, retomada web ou duplicação entre Papo e cenas. Outro Sol High revisa C03, C09, C14 e progresso salvo. Sonnet Medium revisa as demais regras e telas.

| Frente | Códigos | Reserva |
|---|---|---|
| 2A Celular | C01, C02, C05, C09, C12, C13, C16 | `contacts_screen.rpy`, `chat_screen.rpy`, `inventory_screen.rpy`, `mapa_screen.rpy`, `favores_screen.rpy`, `intermissao_fluxo.rpy` e novo `celular_home.rpy` |
| 2B Notebook | C10, C11, D10, H06, H07 | `notebook_screen.rpy` e `screens.rpy`, incluindo Histórico e câmera nas duas barras |
| 2C Mensagens | C03, C04 e mural de C12 | `logic/conversas.rpy` e os quatro arquivos existentes de 0A ligados a mensagens. Também `script.rpy` e cenas existentes em `story/`, incluindo entradas das rotas. |
| 2D Empresas | C07 | Um arquivo por produto |
| 2E Outros aplicativos | C09, T06 | Um arquivo por aplicativo, incluindo `portal_vagas.rpy`, `pagina_joice.rpy`, `universidade.rpy` e `music_player.rpy` |
| 2F Câmera | C14 | `logic/fotos.rpy`, `scripts/mechanics/camera.rpy` e `story/fotos_retorno.rpy` |
| 2G Joguinhos | C15, C17 | Sol Medium nas regras. Reservar `cabe_mais_um.rpy`, `joguinhos.rpy`, `frescobol.rpy`, `xo_pombo.rpy`, `data/joguinhos.rpy`, `story/louca.rpy`, `story/joguinhos.rpy` e atalho em `epilogo_vivo.rpy`. |

**2A e 2B** entregam primeiro as telas que abrem os aplicativos. 2D e 2E podem testar cada aplicativo isolado até essa junção. 2C recebe os pedidos de encaixe de 2F e 2G nas cenas.

- 2A aplica a arrumação inteira da [R7](../evolucao-2026-12-28/achados/rodada-7/celular.md#regras-da-arrumação): mudar de lugar, escolher os quatro da barra, guardar na pasta Guardados, trocar o papel de parede por cenas já vistas e voltar ao original com Desfazer. Tudo por teclado e toque, com a ordem guardada por ID. Novos avisos preservam as posições. O quadro some ao ver, abrir o aviso ou guardar o aparelho, e o histórico fica em Avisos. Guardar um aplicativo não o apaga nem impede uma cena de abri-lo. Em partida nova, lugares, barra e Guardados continuam; aplicativos disponíveis e papel de parede recomeçam. Por dentro dos aplicativos entram, com as [cenas da R8](../evolucao-2026-12-28/achados/rodada-8/celular.md): receitas e lista de compras em Notas; lembrete, cineclube, feira e aviso com data na Agenda; quanto demora o ônibus no Mapa. Nenhum vira ícone novo. Incluir Avisos, tempo abaixo da hora, chamadas recentes em Contatos e câmera em Fotos. Suítes: `chat_roteiro`, `celular_feedback`, `contatos_completos`, `mapa_convites`, `mapa_presenca`, `favores`, `dispositivos`.
- 2B anuncia a aba ativa na leitura em voz. Conferir nota opcional, marca no Histórico, exceção junto do registro e reabertura no mesmo ponto. Manter por padrão o correio de trabalho separado de Papo. Suítes: `notebook`, `notebook_acoes`, `notebook_leitura`, `correspondencia`.
- 2C liga as cenas à conversa única, uma rota por vez. Até três mensagens pessoais por semana, sem prazo, cobrança ou remetente na sala. Incluir a semana 8 de Startup e Corporativo. Testar cada entrega após carregar e voltar. Suítes: `chat_presenca`, `presenca_elenco`, `cronologia_semanal`, `joice_celular`.
- 2D confere os quatro momentos e ações pela linha do tempo. SGC permanece. ByeByeFumo começa como página na semana 1.
- 2E mostra os aplicativos já apresentados, com o mesmo capricho dos aplicativos das empresas: conteúdo da história, mais de uma tela e algo para fazer. O dono achou os da R5 "muito mais simples". Vagas permanece, com marca na rota já concluída (T06), e as três mostram “Estágio com bolsa”, coerente com a conversa com a Vó e a fala do Vinícius. Contas lança valor no celular e só edita fórmula no notebook. Suítes: `portal_vagas`, `universidade`, `music_player`, `pagina_joice`, `campeonato`.
- 2F testa JPEG em memória no Windows, Linux e web antes de montar a tela. Se falhar, usar PNG menor e 12 fotos. Com JPEG, testar 24. Capturar sem interface e com câmera 2.5D parada. Conferir seis filtros, legenda, falas de Joseph e Kauã, tempo de salvar com álbum cheio, carregar e voltar. Fotos só no save da partida. O leitor de código fica dentro da câmera, serve à plaquinha do Pingo e ao golpe da rede, e mostra o endereço antes de abrir. Ver [celular da R8](../evolucao-2026-12-28/achados/rodada-8/celular.md).

**2G.** Seguir [jogos](../evolucao-2026-12-28/achados/rodada-10/jogos.md), [Joice e jogos](../evolucao-2026-12-28/achados/rodada-10/joice-e-jogos.md) e os [protótipos da R11](../evolucao-2026-12-28/prototipos/jogos11.js). No Xô, Pombo!, coisa leve sobe mais rápido (1,6 s) e coisa pesada, mais devagar (3 s), com a mesma pontuação e o rótulo legível. Aprovado em 29/12: ver [itens do pombo](../evolucao-2026-12-28/achados/rodada-11/itens-do-pombo.md). A cena da TIA NEIDE é a [da R11](../evolucao-2026-12-28/achados/rodada-11/tia-neide.md), para todo mundo do Corporativo. Completar com [história da R9](../evolucao-2026-12-28/achados/rodada-9/jogos-na-historia.md) e resolver os pontos de jogos da [revisão de código](../evolucao-2026-12-28/achados/rodada-9/revisao-codigo.md).

- Um ícone reúne os três jogos. Manter dificuldade e cinco níveis de Cabe Mais Um. No trabalho, uma partida gasta a pausa. Frescobol ganha fases e eventos. Xô, Pombo! tem fases com e sem pão. Comparar resultados em Python e JavaScript com entradas iguais. Medir os níveis dos dois novos com gente jogando.
- Incluir os dez fatos aprovados e o primo Léo. **Jorge descobre na semana 8 que TIA NEIDE é a Ingrid.** Testar as interações opcionais de Joice, sem prêmio: quatro com escolha de resposta e uma fala de retorno. Ela só aparece na tabela em dupla.
- Usar a fila de 2C nas semanas 3, 4 e 5. Sem ela, entregar jogos e tabela, e os convites entram depois. Um convite por rota, semana e assunto, sem ocupar a resposta pendente do chat. Filtrar contatos pela grade e testar exceções. Conferir cada número falado com a tabela da rota e semana. Dar acesso pelo quarto no epílogo, independente da ligação da Vó.
- A integração cria `evo_jogos`. Nas três rotas, testar sem jogar e com nível 5. Exigir estados atingidos e epílogo no JSON. Nenhuma habilidade bloqueia a história.

### Onda 3. O que se joga

Opus High escreve as rotas. Sol High cuida da liberação e dos dados persistentes. Astra High confere a combinação de versão, falas e evidências do plantão. Outro Sol High revisa versões e dados salvos. Sonnet ou Sol Medium revisa o restante.

| Frente | Códigos | Reserva |
|---|---|---|
| 3A Startup | J01, J03, J06, J09, J12, C06, J05, J14 | `story/rota_startup/`, `story/intermissoes/startup/`, bancada, fases da Startup e tela própria de J06 |
| 3B Saúde | J02, H11, H15, J05, J14 | `story/act1_*` até `story/act5_*`, `story/intermissoes/saude/`, bancada e fases da Saúde |
| 3C Corporativo | J13, J16, J05, J14 | `story/rota_corporativo/`, `story/intermissoes/corporativo/`, bancada, fases do Corporativo e tela própria de J13 |
| 3D Fim e quarto | J04, J11, H05, H08, leitura de J14 e reposição da ordem de C09 | `epilogo_vivo.rpy`, `finais_tela.rpy`, `logic/finais.rpy`, `story/epilogue/` e `quarto_objetos.rpy` |
| 3E Cenas comuns | C08, H04, H09, H12 | Arquivos novos, incluindo ligações e o print riscado. Pedir encaixes à rota responsável. |

Cada rota encaixa os dois testes de C07 e os avisos de J14. No fim da onda, 1A confere o movimento nas cenas novas.

**3A.** Começar por J09 e J05. J05 vai às outras rotas depois que o piloto da Startup passar pela revisão. Seguir com J06, C06, J01, J12 e J03.

- A integração cria `evo_plantao`. Combinar ausência de bancada (padrão A), A ou B com recusa ou participação com Rafa e com ou sem conserto quando possível. Consertar em casa leva B ao plantão sem apagar a candidata original. Quem chega à Bia é a versão que vale depois desse conserto.
- A perde o gasto ao abrir ou cancelar. B permite cancelar, mas precisa distinguir dois almoços. Conferir ID e data na correção com Bia. Só ampliar os 10% após a resposta da equipe. Exigir no JSON versão, evidência, resultado e epílogo.

Suítes: `rotas`, `ponta_a_ponta`, `oficina_trocado`, `revisao_aprendizagem`, `kanban_granago`, `favores`, `cronologia_semanal`.

**3B.** H15 abre a chegada da Saúde em `scene_2_escritorio`: ligação, pergunta à escolha, ponto do cadastro na tela e retorno na reunião. Testar as escolhas e a ausência de efeito nas outras rotas. Manter o sistema antigo de C07 no balcão e a perda da ficha na semana 3. H11 fica na sequência principal da semana 7. De manhã, o teste animado passa. À tarde, César faz o paciente, a Nathalia digita e quem joga escolhe quando tirar o cabo. **Quase tudo volta, e a última resposta volta cortada**, então ela pergunta só essa de novo. No fim, uma folha mostra o que o rascunho guarda e o que não guarda. Um rascunho perfeito apaga o motivo da cena. Usar ficha fictícia. Suítes: `retornos_continuidade`, `oficina_saude`, `mentoria_saude_sonia`, `evolucao_saude`.

**3C.** Escolher duas das três fontes. Testar as três combinações. J16 liga `co_15_gestao.rpy`, `co_17_testes_seguranca.rpy`, `co_18_implantacao_avaliacao.rpy` e a oficina do Farol: três anexos possíveis, validade perdida ao mudar a solução e retomada no sábado. Testar os três e a troca depois de anexar. Suítes: `documentos`, `evolucao_corporativo`, `co_cartao_chamado`, `rotas`.

**3D.** O curta usa até três lembranças vistas. Uma imagem fica na parede, outra pode ser salva ou enviada com frase opcional. Quem recebe responde no Papo sobre aquela imagem, com as [66 respostas da R6](../evolucao-2026-12-28/achados/rodada-6/ligacao-e-curta.md). O coração só aparece na foto enviada quando o quarto volta, sem aviso. Sem envio, não há coração. Após duas rotas, rever os dois curtas. Reutilizar `persistent.rw_finais`. Testar zerar separadamente rotas concluídas, coração da foto e ordem de aplicativos. Preservar álbum e preferências. Só esses três dados novos atravessam partidas. Fotos de C14 ficam na partida de origem.
Suítes: `epilogo_vivo`, `finais`, `finais_telas`, `quarto_interativo`, `quarto_progresso`.

**3E.** Cenas opcionais, sem pontos ou prêmio. C08 identifica a demonstração da outra rota. Para [ligações](../evolucao-2026-12-28/achados/rodada-8/ligacoes.md), onze no catálogo e até cinco por partida, incluindo a Vó. Sônia depende do convite de Joice. Permitir “Agora não” sem efeito no final. Pode-se ouvir Jorge sem ele saber, sem guardar transcrição.
A Vó usa o autorretrato torto. O estágio tem bolsa. A Vó manda áudio do mamoeiro na semana 2. Na 8, quem joga pode responder ao recado dela.
Suítes: `joice_celular`, `mundo_rotina`, `dispositivos`, `rolagem_toque`.

### Onda 4. Voz e entrega

| Frente | Códigos | Execução | Revisão |
|---|---|---|---|
| 4A Vozes | V02, V05 e direção de H04 e H12 | Coordenação e Opus High | Dono ouve e decide |
| 4B Tocador | V01. E04 fica guardado | Sol High | Outro Sol High |
| 4C Gravação | V03, V04 | Opus High dirige a geração local | Escuta por pessoa e cena pelo dono |
| 4D Versões e créditos | E01, E02. E03 já feito em `e6694f3d` | Sol Medium | Sonnet Medium |

**4A.** Depois do ok, pode andar em paralelo. A regra única é [docs/vozes/README.md](../vozes/README.md). A R9 aprovou o método de uma matriz por pessoa. O dono ainda confere os timbres. Usar `elenco.json`, `fichas.md` e `fichas.json` em `docs/vozes/`.

- Usar a receita 3 no Higgs Audio v3 e seguir [Como dirigir o Higgs](../vozes/diretrizes-higgs.md). Toda frase com `!` ou `?` leva uma das emoções do catálogo, escolhida pela cena; a frase comum entra como `neutral` no pedido e chega ao modelo **sem tag nenhuma**. Exclamação dita baixo leva `[baixo]`. `gera.py` recusa a que vier sem e refaz a exclamação ou pergunta fraca até três vezes. Manter o texto da tela intacto. **Não voltar à receita 2, sem emoção:** o dono a achou monótona. Ver [voz da R11](../evolucao-2026-12-28/achados/rodada-11/voz.md). Português do Brasil natural, com o Rio como ambiente e a história de cada pessoa preservada: Lorena é de Campina Grande e diz “oxe”, Vinícius é de Campinas e Dona Nair, de Feira de Santana. Não inventar força de sotaque. Conferir vírgulas, impacto de “Égua”, HAD e AUDIT ditas como palavras e timbre estável.
- Aplicar voz ou direção nova às cenas da Copa e a dez pessoas conforme as fichas. Michelle usa a segunda voz, de médica, calma e distinta de Nathalia. A Vó usa a primeira voz idosa, com mais afeto e pergunta viva. A R9 não trouxe comentário sobre as novas amostras de H04 e H12.
- Conferir em especial o timbre de Bia e Renato, a entonação de Danilo e Tomás e a idade aparente de Bento e Rafa. Rafa fala em tom brincalhão. Joseph usa a terceira voz da R11, rouca e impaciente, escolhida pelo dono em 29/12. A da R10 foi recusada. Não reusar Rafa r1 nem Vinícius v2, da R8. Conferir a segunda ligação do Vinícius e as duas falas do Edson contra a gravação de cada um.
- Antes do volume, regravar com texto vivo as gravações mais monótonas: Sérgio, Neusa, Jorge, Dona Nair, Dona Célia, Ítalo, Daiana, Seu Ivo, Heitor, Joice e Emily. Partir da própria gravação, exigir semelhança de 0,95 ou mais e mostrar ao dono, porque ele já aprovou o timbre delas.
- Em `docs/vozes/`, rodar `py -3 -B confere.py --consistencia saida`. Exigir recibo por fala e zero `revisar`. As marcadas `ouvir` ficam numa lista para a escuta do dono. **O dono aprovou a direção em 29/12: "Sim, pode gravar o jogo assim".** O volume da 4C não espera mais escuta. Espera só o texto fechado.

**4B.** Criar o tocador em `logic/voz_cena.rpy` (não confundir com `data/music_player.rpy`). Reservar também `logic/audio_local.rpy` e `screens.rpy` para Repetir no Histórico. Integrar antes de passar `screens.rpy` à 4D. Voz de cena desligada por padrão. Testar avanço, retomada, repetição, inglês sem fala em português e reação curta sem sobrepor vozes. Astra High diagnostica concorrência, retomada ou peso se necessário.

**4C.** Gravar só texto fechado. A narração, quem joga, opções de escolha, mensagens escritas e falas com nome dinâmico de quem joga ficam sem voz. Recontar palavras, duração e peso pela lista de falas elegíveis, inclusive favores. Ligar clipe ao ID. Dar matriz aos figurantes e refazer reações curtas de quem mudou de voz. Antes do volume, medir idade e semelhança entre as vozes que dividem cena.
Começar pela entrevista da Saúde, depois Bia e ligação do incidente com Kauã e Jorge. A coordenação confere cenas inteiras pelas medidas e avança por lote e rota, com amostra por pessoa para o dono ouvir quando quiser. Uma cena só entra completa.

**4D.** Mesmos originais para web leve e computador completo. **As duas têm voz:** a leve baixa cada fala quando precisa, a completa já traz todas. Foi a [tabela aprovada na R4](../evolucao-2026-12-28/propostas-rodada-4.md#versão-leve-e-completa). A leve usa imagens comprimidas e menos partículas. Testar a leve com o cache vazio e com a rede lenta, sem travar a fala escrita. Se algo não for possível, registrar a pendência; ninguém corta a voz da web por conta própria. Conferir mídia, download e peso. Creditar arte e voz por IA na tela Sobre e na loja. Incluir Boson AI em destaque, registrar licenças e conferir de novo antes de venda.
Suítes: `audio_direction`, `audio_reacoes`, `evolucao_corporativo`, `localizacao`. Rodar também `tools/test_build_itch_web.py`.

## Riscos e registro

Se faltar prova ou uma mudança afetar outra frente, registrar a pendência e chamar a coordenação antes de fechar. Medir tempo de leitura e tamanho dos pacotes contra a base. Movimento e voz podem ser desligados separadamente.
**O guia visual acompanha cada junção.** O que quem joga percebe entra em `docs/catalogo/guia.html` no mesmo lote, pela curadoria de `tools/guia/`, sem retirar o que ainda vale. Só o que já está na `main`. Cada frente aponta o que ficou desatualizado. A coordenação consolida `CLAUDE.md`, `AGENTS.md`, `docs/jogo-atual.md`, `docs/guia/mecanicas.md`, `docs/rotas/`, `docs/personagens.md`, `docs/PERSONAS.md`, `tools/audio/README.md` e `docs/itch/` conforme o impacto.

## Acompanhamento

O estado de cada proposta fica em [andamento](../evolucao-2026-12-28/andamento.md). O que uma frente deixa para outra fica em [encaixes](../evolucao-2026-12-28/achados/implementacao/encaixes.md). Antes de abrir ou juntar uma frente, leia as linhas dela; ao fechar, marque o que foi cumprido e acrescente o que surgiu. A coordenação atualiza esta tabela a cada junção. Estados: a fazer, em andamento, em revisão, junto na main, visto pelo dono. Base das partidas automáticas: 9 de 9 com epílogo e sem erro em `22ca5e7c`.

| Frente | Estado | Commit | Provas | Pendências |
|---|---|---|---|---|
| 0A, primeiro lote | junto na main | `9c9f418b` a `a6c59b53` | 80/80 casos na branch; revisão do Opus corrigida e relida | cabeçalho sem linha vazia na 2A; ID fixo das entregas na 2C; tradução por lote |
| 0A, segundo lote | junto na main | até `0ccbbe4d` | 17/17 nas suítes da frente e lint limpo; revisão do Opus corrigida e relida | Compasso na semana 8, tempo e arrumação. Para a 1A: `bg transito_noite` é pintado com chuva e aparece em sextas secas das semanas 2 e 3 |
| 0B | junto na main | `8e7745a5` a `1fbc7143`; legendas em `2f0e23d6` | `evo_defeitos` 10 falhas em 11 antes, 11/11 depois; nove suítes; revisão do Astra: pode entrar | tradução por lote; três falas da energia protegidas na 1C |
| 0C | junto na main | até `02d3f6c5` | 47/47 casos e lint limpo; revisão do Opus corrigida e relida | |
| Encaixe (D13) | na main | `691e0b1f`, junção `1fbb231e`; bancos `26a3e200`, junção `4c5d7f8c` | lint e onze suítes na junção dos bancos; revisão do Astra | corpos cortados que a caixa de fala escondia (`encaixes.md`) |
| 1A | na main em `eee91a8b` | `e31aa269` a `18c6be5e` | lint e 31 suítes na junção (`provas/1a/junta`), 0 falhas | conferir na web e em celular |
| 1B | na main em `e7e9045f` | `48823662` a `80ef2b45` | lint e dez suítes na junção (`provas/1b/junta`); revisão do Astra até a última linha | Salvar rápido do motor para com erro se o rápido anterior tiver JSON que não é objeto; tradução |
| 1C | encerrada na main | `ebd054be`, `44f9b3b6`, junções `820dd8b6` e `f44a8d2a` | lint, percursos, nove suítes nas junções e testes Python | falta a tradução, num lote só |
| Letreiros | junto na main | `024344ec` | 105 casos em sete suítes; pacote Windows aberto em duas cenas; revisão do Opus corrigida | folhas da prova na 1C; `coworking_tela.rpy` vai para a 1D depois |
| 1D | na main | `b277d0ae`, `2175f853`, junção `95f8aa4c` | lint e quatro suítes na junção; oito na branch | encaixes para 2A, 2B e 3A em `provas/1d/relatorio.md` |
| 1E | luz, sombra e nitidez na main | luz `dd0279c4`, junção `08c9d999`; sombra e nitidez `2b269d3f`, junção `ed7f800f` | lint e quatro suítes na junção; duas revisões Opus | conferir na web e em celular |
| 1F | na main em `f68c5800` | `0bfb1a8f` | sete suítes na junção (`provas/1f-d/junta`), 0 falhas | três sinais do celular: aplicar `provas/1f-d/encaixe-testes.patch` depois da 2A |
| 1G | na main | `cfa8dc11` | 17 pares para ouvir | trecho das cenas com a 1C |
| 1H | na main | `da8d853b`, `aa9bf57c`, junção `db9db138` | lint e quatro suítes na junção; onze pranchas aceitas | — |
| Fonte (D14) | aprovada: A no jogo e nas bancadas, opção 1 no celular e no notebook, DejaVu no SGC | `d37ea6ac` e `872eaf5b` (páginas) | páginas conferidas em 1500 e 390 px | troca depois de 2A, 2B, 2D e 2E na main e antes das imagens do guia |
| 1I | na main, ainda desligada | b2bcc4a9 | Astra Medium, junto com os dois patches | encaixe com a chegada da 1A e com `cenario_endereco` da 1C |
| Caixa (T07) | em andamento | | | Opus High; Astra revisa; sobre `48823662` da 1B, `screen say` só |
| Consistência | preparo em andamento | | | conferência inteira no fim da onda 1 |
| Guia visual | primeira parte na main; quatro atualizações agendadas | `7c12c93b` | página conferida em 1500 e 390 px | [lista](../evolucao-2026-12-28/achados/implementacao/guia-visual.md), no fim de cada onda e antes de publicar |
| 2A | na main em `8bbf15a0` | `1f8f5c76`, `157c2ee3` | lint e 21 suítes na junção (`provas/2a/junta`) | 2C: nome de quem manda o jogo no aviso; tradução |
| 2B | primeiro lote pronto em `615a25dc`, em revisão | `7af14468` a `615a25dc` | lint e 21 suítes na versão conjunta | Astra; junta depois da 1B; câmera nas duas barras depois da 2F |
| 2C | começou às 20h35, sobre `3ded2641`; Claude Opus 5.6 high, revisão do Astra | | | as três rotas aprovadas pelo Astra em `14ceb55b`; **na main em `74254d6c`**, 31/12, provas em `provas/lote2/junta` (repetir a leitura no notebook e a largura das fotos de grupo com a 2B; dez minutos em `co_08_casa_sem2.rpy:119`); pedido em [pedidos](../evolucao-2026-12-28/achados/implementacao/pedidos/2c.md) |
| 2D | na main em `df8573a6` | `42e4ab73` | oito suítes na junção (`provas/2d/junta`), seis partidas inteiras | repetir `evo_produtos` com a 2A e a 2B; letra dos aparelhos (D14); 252 textos para traduzir |
| 2E | sete aplicativos prontos em `7d42c67d`, em revisão | `c219b479` a `7d42c67d` | lint, `evo_aplicativos` 30, cinco suítes vizinhas | Astra; liga as cinco cenas que eram da 2C |
| 2F | na main em `e7d325a2` | `ed1cfd03` | sete suítes na junção (`provas/2f-e/junta`); sinal fora da foto provado | aplicar `provas/2f-b/encaixe-2a.patch` depois da 2A; fotos com mais gente e câmera na missão da Joice: votadas em 30/12, a fazer |
| 2G | junto na main, ainda sem entrada na história | `c1998009` | 33 casos de `evo_jogos`; quatro suítes vizinhas; duas revisões do Astra corrigidas, a última correção relida pela coordenação | ícone na 2A; convites depois da 2C; tradução |
| 3A | todos os códigos em commit até `748369e3`; piloto do J05 (`568f1f4a`) liberado pelo Astra como modelo em `b8d5d198`; restante da rota revisado: corrigir antes (`relatorios/rev-3a-rota.md`); escolhas do tempo livre em andamento, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/3a.md) | | | Opus faz; Astra revisa J05 e a cadeia J01 e C06 |
| 3B | primeira parte (`33c76e49`) com oito achados do Astra em correção desde 31/12; J05 em prova, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/3b.md) | | | J05 liberado: textos já, código depois da 3A na main |
| 3C | em andamento, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/3c.md) | | | primeira parte na main em `cdb5826d` (Astra aprovou `98cb1ba4`; provas em `provas/3c/junta`); tempo livre e respostas aparadas (`bbc06011`) na main em `74254d6c`; J05 em prova na branch |
| 3D | em andamento desde 31/12, adiantada sobre `evo/3f`, [pedidos](../evolucao-2026-12-28/achados/implementacao/pedidos/3d.md) | | | J14 por último, quando estiver nas três rotas |
| Fotos, segunda parte | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/fotos.md) | | | C14 ampliada; Opus faz, Astra revisa |
| Sons dos lugares novos | aprovada em `b1e7b702`, 31/12; entra no lote 3, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/sons-lugares.md) | | | ladeira, padaria, campo e abertura; Astra |
| Tradução, primeira leva | em andamento desde 31/12 | | | textos que já estão na main; Opus |
| Conferência dos combinados | feita em 31/12, [relatório](../evolucao-2026-12-28/achados/implementacao/entregas/conferencia-31-12.md) | | | 51 itens baixados, 96 com dono e tempo; repetir no fim da onda |
| Conversas dos joguinhos | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/jogos-conversas.md) | | | C15 e C17 estavam sem dono; Opus faz, Astra revisa |
| Miúdos aprovados | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/miudos.md) | | | nove itens que ficaram entre frentes; Opus faz, Astra revisa |
| Catálogo e contrato | na main em `6b8e6365` | `49ba9db2`, `3ef4b61b` | 606 verificações sem falha; `test_catalog_preservation` 34 | registrar de novo no fim da onda, lendo `--changes` |
| 3E | pedido escrito em [pedidos](../evolucao-2026-12-28/achados/implementacao/pedidos/3e.md) | | | em andamento desde 31/12, 9h50; Claude Opus 5.6 high, revisão do Astra |
| 3F | na main local em `23644e1a`, 31/12 (provas em `provas/lote1/junta`), [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/3f.md) | | | abertura e cozinha (H16, H17); Opus faz, Astra revisa |
| 3G | na main em `94c635af` | `e59e6fe6`, `25de9067`, `a5e9c6d6` | lint e 15 suítes na junção (`provas/3g/junta`), 0 falhas | traduzir; conferir na web |
| 3H | na main local em `013289e6`, 31/12 (provas em `provas/lote1/junta`), [jogo](../evolucao-2026-12-28/achados/implementacao/pedidos/3h.md) e [arte](../evolucao-2026-12-28/achados/implementacao/pedidos/3h-arte.md) | | | J17; Opus faz o jogo e a história, Astra faz a arte, um revisa o outro; imagens aprovadas; primeira revisão do Astra em 31/12 sobre `6d776812`: corrigir antes (câmera, nota e final, volta na semana 8, tira adiantada, salvar no tabuleiro); relida em `1872ffdc`: aprovada pelo Astra em `56575512`; faltam autopiloto, a fala da Aline sem tempo e a junção |
| J18 | pronta em `87538e71`; revisada pelo Astra em 31/12: tela aprovada, cinco pontos a corrigir antes, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/j18.md) | | | jogo da rede no centro da tela; Opus faz, Astra revisa |
| J19 arte | na main em `db85c490`, ainda sem uso na história | `1f447284`, `a303afc0` | lint, rotas e sombras na junção (`provas/gente-arte/junta`) | roupa da Nina e uniformes na lista de figurinos e no guia visual, quando a história entrar |
| J19 história | revista pelo Astra em 31/12: corrigir antes (`relatorios/rev-gente.md`); correção em andamento, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/gente-historia.md) | | `evo_gente` 56, `convivencia` 34 | padaria no mapa e retratos da Nina com a roupa nova em `evo/mapa-arte`; ao juntar, `{ladeira, campo}` em `evo_lugar_titulo`; `category()` do catálogo não conhece `evolucao/gente/` |
| J19 Saúde e Rafael | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/gente-saude.md) | | | parte da `main` com o lote 3; Astra faz, Opus revisa |
| Tradução, segunda leva, primeira parte | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/traducao-2a.md) | | | Astra faz, Opus revisa |
| Textos que faltavam revisar | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/textos-finais.md) | | | Astra faz, Opus revisa |
| Pés, emendas e céu | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/pes-e-ceu.md) | | | Astra faz, Opus revisa |
| Encaixe 2 | na main em `c0f7b70f` | `4769b47d`, `9bf16502` | lint e nove suítes na junção (`provas/enc2/junta`), 0 falhas | traduzir a frase da Rayane na orla |
| 4A | falas em escolha desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/vozes-falas.md) | | Na R9, 42 de 48 vozes “Combina”, cinco “Quase” e uma “Não combina” (Rafa); trocas da R10 aceitas; Joseph terceira voz e direção aprovadas em 29/12 | regravar as onze monótonas |
| 4B | em andamento desde 31/12, [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/vozes-tocador.md) | | | |
| 4C | autorizada em 31/12; espera as falas e a placa de vídeo livre | | | |
| 4D | em andamento desde 31/12, 16h13, sobre `6070c197`; Claude Opus 5.6 medium | | | [pedido](../evolucao-2026-12-28/achados/implementacao/pedidos/4d.md); quem publica é a coordenação |
| Web (E01) | na main em `5c324a1b` | `b2765ef3` a `f96004f6` | cinco suítes na junção (`provas/web-b/junta`), três percursos com toque | medir o pacote de novo com 1A, 1E e 2F; celular de verdade; frase do aviso em inglês; formato das vozes antes da 4C |

## Costura final (31/12, 18h20)

Pedido do dono: o jogo precisa parecer uma obra só. Coisa nova entra só para preencher lacuna ou ligar duas partes. Procurar erros e diferença de qualidade.

- [ ] História: erros, ligações que faltam entre favores, passeios, celular e trabalho, e cenas mais fracas que as vizinhas.

- [ ] Juntar `evo/fotos`, `evo/3e` e `evo/relogio` depois da prova.
- [ ] Regra única de cena: cortes, passagem de tempo, entrada de pessoa, câmera, luz e som, com a lista do que foge dela.
- [ ] Regra única de tela: título, Voltar, abas, avisos, cartões, espaçamento e cor por empresa, com a lista do que foge dela.
- [ ] Aplicar as duas listas em `evo/junta`, cada uma conferida pelo outro modelo.
- [ ] Um percurso por rota, do começo ao fim, com imagem de cada passo, visto em sequência.
- [ ] Pendências já planejadas: letra A, inglês, vozes, guia, itens da conferência de 31/12.
- [ ] Junção na main, push, pacotes e publicação.
