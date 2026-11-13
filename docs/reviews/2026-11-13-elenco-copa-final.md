# Revisão independente — sete personagens (42 sprites) + Copa do Aterro (18 sprites, 2 CGs)

13/11/2026 · revisor Sonnet, somente leitura · pasta canônica, HEAD `619e2be` + árvore de trabalho.
Saída estruturada: [`2026-11-13-elenco-copa-final.json`](2026-11-13-elenco-copa-final.json).

## Resultado

**Nenhum P1 e nenhum P2 confirmado.** Os conflitos de integração entre as duas frentes que eu procurei (registros compartilhados, limpeza de cena, retrato × corpo × CG, acesso, Varal, cobrança, rascunho, recusa, idempotência, itens, documento) não produziram um defeito concreto. Há 3 achados P3 (continuidade/apresentação, 1 deles com evidência de código e captura) e 6 observações P4/informativas. Nenhuma falta de teste está declarada como bug.

Por isso não enviei alerta antecipado ao coordenador: nada bloqueia o commit.

## O que eu verifiquei (não só os relatórios)

| Verificação | Como | Resultado |
|---|---|---|
| 42 PNGs dos sete | SHA-256 contra `lote-a/b/manifesto.json` | 42/42 iguais; 1024×1536 RGBA |
| 18 PNGs + 2 CGs da Copa | SHA-256 contra `arte/manifesto-final.json` | 20/20 iguais; sprites 1024×1536 RGBA, CGs 1672×941 |
| Retratos dos sete | `git status` em `favor_*/portrait.png` | não alterados |
| Lista seletiva dos sete | 21 arquivos, hash × disco | 21/21 iguais |
| `snapshot-final.json` (Copa) e `snapshot-integracao-final.json` (sete) | 46 + 61 hashes | sem divergência |
| `registros-sha256.txt` | 9 arquivos | 8 iguais; `game/logic/favores_mundo.rpy` difere de propósito (ver P4-2) |
| Fontes depois do lint final | `find -newer lint-final.txt` | só ferramentas de catálogo (frente do coordenador); nenhum `.rpy`, `.png` ou `.svg` de jogo mudou depois das 13h42 |
| Testes CPU (Python, sem SDK) | `unittest` dos 5 módulos + `tools.test_corpos_favores` | **86 testes OK** (82 da Copa/legado + 4 dos corpos) |
| Alfa | componentes conexos de alfa>0 em 60 sprites | resíduo só com alfa <16 (invisível); nenhum >50 px visível |
| Pés | base alfa≥128 | Copa e elenco no mesmo enquadramento do canônico (figura ocupa ~98 % do canvas, como `developer_requirements` e `joice`) |
| Capturas (7 abertas) | `trio_b_revisao_saude`, `tomas_aberto_renato_narrando_saude`, `revisao_cg_saude`, `revisao_cg_startup`, `mapa_mesa_exposicao`, `comparacao-elenco` | ver identidade abaixo |

Não executei SDK, Docker nem WSL, nem refiz lint/testes de motor; confio nos logs do implementador apenas onde o VCS confirma que as fontes não mudaram depois deles.

## Conflitos de integração: o que li e concluí

- **Registros compartilhados.** O diff dos 9 arquivos é aditivo (`copa_aterro` entra no catálogo, sala, fundo, porta, POI, itens, quarto, pessoas; as 7 tags entram em `FAVORES_TAGS_CENA`). As duas frentes escreveram em `logic/favores_mundo.rpy` em janelas diferentes; o arquivo final reúne os dois deltas e bate com o hash da lista dos sete. Não há chave de dicionário duplicada (`FAVORES_PORTAS`, `FAVORES_SALAS`, `FAVORES_BG`: `copa_mesa` e `favor_aterro` aparecem uma vez cada).
- **Despacho e limpeza.** `favor_op_fechar` restaura `disponivel_*` e chama `favor_cena_limpar()` (agora com as 3 tags Copa + 7 corpos). `favor_historia_copa_aterro` não usa o par `guardar/restaurar` dos outros roteiros, mas esconde as 3 tags, `varal_exposicao`, a tela do site e a CG em todos os caminhos de retorno reais. Isso é seguro porque o chamador nunca mostra essas tags antes. Os cinco roteiros antigos ganharam o invólucro `_cena` com `guardar/restaurar` e o contrato exigia isso.
- **Retrato × corpo × CG.** `retrato_remoto_na_fala` devolve o retrato na caixa só se a pessoa do favor *não* estiver em cena com corpo (ou estiver com `retrato_remoto`); as falas da Copa não usam retrato na caixa; `copa_retrato` recorta o sprite aprovado para os balões do mapa (capturado e coerente). As CGs ficam na camada `cg` e cobrem os sprites da camada master; `cg_retirar` é chamado no fim de `remarcar` e no fechamento.
- **Acesso e Varal.** `copa_mesa` não é sala reservada, por contrato (visita pública da semana 3 à 8 nos blocos principal/legado); as etapas só abrem pelas regras de `favor_etapa_bloqueio` (convite recusado, ordem, janela, semana anterior). A exposição do Varal aparece na mesa quando concluída (mesma condição em `conteudos_localidades`, `_favor_sala_bg_dia` e no roteiro). A porta `favor_aterro ↔ copa_mesa` usa o mesmo atalho nas duas pontas sem conflito.
- **Cobrança, rascunho, recusa.** `favor_op_abrir` só cobra se já aceito; `_favor_pagar` guarda por `cobradas`; `im_aplicar_recompensa` retorna se `[poi, acao, alvo]` já está em `reg["acoes"]`, então retomar não repete minuto, energia nem recompensa. O desvio em `im_ja_feita` permite retomar a mesma etapa da Copa sem afetar as demais ações (só esse prefixo). Convite adiado/recusado antes do aceite não cobra e não registra etapa.
- **Idempotência, itens, documento.** `favor_entregar` não duplica (CPU: segunda entrega falha); `copa_testar`, `copa_publicar`, `copa_confirmar_teste` são idempotentes; `copa_documento` só lê. O cartão e o documento ficam vinculados por `FAVORES_ITEM_FAVOR`.
- **Cronologia.** Textos coerentes com as janelas 3–4 / 4–5 / 6 / 7–8 e com R1 s5, R2 s6, R3 s7. A frase "até a semana 4/5" do convite adiado bate com a janela.

## Identidade e proporção (capturas atuais)

- **Copa** (`trio_b_revisao_saude`, `…startup`): Tomás ruivo, sardas, corpo largo; Danilo negro, cabelo crespo curto, magro; Renato com óculos e rabo de cavalo. Os três em **uniforme B atual** (amarelo/verde, vermelho/preto listrado, azul/branco/vermelho), não em roupa civil antiga. Roupa A esportiva casual (regata, camiseta, moletom) em `tomas_aberto_renato_narrando_saude`. Acabamento (contorno, sombra, mãos) coerente com Emily/César/Joice e com os sete; enquadramento igual (alfa 6–1520 de 1536).
- **Sete** (`comparacao-elenco.png`): proporção e acabamento alinhados com `developer_requirements`, `joice` e os `favor_*`; roupas coerentes com as CGs de origem.
- **Escala**: a Copa usa `fit contain` 470×940 (≈0,46) → figura de ~705 px; os corpos dos sete usam 0,47–0,55. O resultado é visualmente coerente nas capturas; é preferência, não defeito (P4-5).

## Achados

### P3 — F1: o colega de República fala fora de cena depois de `hide npc_roommate`
`game/story/favores/05_jantar.rpy:14` esconde `npc_roommate` logo na primeira fala; ele continua falando em `:19`, `:53`, `:57` e `:75` sem sprite e sem retrato (o retrato na caixa só existe para as 7 pessoas dos favores). Ele é um participante do jantar; Guto não deve substituí-lo (contrato do integrador: "alternando presença do colega quando necessário"). Impacto: falas de alguém presente sem presença visual. Bug de apresentação, não de estado; os testes não cobrem a presença do colega nessas linhas. Correção sugerida: reexibir `npc_roommate` (posição livre) antes das linhas `:53`, `:57` e `:75`, ou trocar por narração.

### P3 — F2: a mesa da Copa usa o fundo pós-chuva do Varal
`game/data/favores_mundo.rpy:159` mapeia `copa_mesa` → `favor_aterro_abrigo` (sala descrita em `:111` como "abrigo do parque depois da chuva"). Nas capturas `trio_*`, `tomas_aberto_*` e `mapa_mesa_exposicao` o piso está molhado e há pingos nas palmeiras, inclusive na semana 4; a CG diurna da revisão (`revisao_cg_saude`) mostra o mesmo lugar seco e ensolarado. O contrato e o brief de áudio pedem ambiente seco e "não herdar chuva do Varal". Impacto: continuidade visual entre cena e CG, e entre arte e áudio; sem efeito de estado. Decisão do coordenador: aceitar como fundo existente ou usar outro fundo do Aterro (sem criar arte).

### P3 — F3: cabelo de Renato mais longo/solto na CG do que no sprite
Em `revisao_cg_saude`/`revisao_cg_startup` o cabelo de Renato é mais comprido e ondulado que em `trio_b_*` (rabo de cavalo mais arrumado). Óculos, idade e traços mantidos; Tomás e Danilo consistentes. Preferência de acabamento, não erro de identidade.

### P4 — F4: SVGs novos têm BOM e nunca foram vistos renderizados
`game/gui/favores/copa_aterro.svg` e `game/images/favores/objetos/copa_cartao.svg` começam com BOM UTF-8; os SVGs existentes do projeto não. Os testes só afirmam `renpy.loadable` e XML válido; não há captura do ícone (aviso de aceite, notebook, HUD) nem do cartão (mochila, quarto, pop-up). Pelo comportamento do SDL_image/nanosvg o BOM é tolerado, mas **não foi observado**. Lacuna de verificação, não bug confirmado. Remover o BOM é trivial e sem risco.

### P4 — F5: `registros-sha256.txt` está desatualizado para um arquivo, de propósito
`game/logic/favores_mundo.rpy` mudou depois do snapshot da devolução (as 7 tags). O hash vigente é o da lista seletiva dos sete e do `snapshot-final.json`. O coordenador deve usar esses e commitar o arquivo uma vez, com os dois deltas.

### P4 — F6: arquivos soltos que não devem entrar em `git add`
Vazios: `128][`, `20000])`, `t` (13/11 11:24 e 11:43) na raiz e `game/II'` (11/11) dentro de `game/` (seria empacotado em build). Também fora desta entrega: `AGENTS.md` (não rastreado e defasado do `CLAUDE.md`: descreve só a rota de saúde e "não há suíte de testes"), `.codex/`, ~30 PNGs/`debug.log` de outra sessão na raiz e as modificações em `.claude/`, `CLAUDE.md`, `docs/catalogo/*`, `tools/*catalog*`. Os 63 autorais e o áudio não aparecem como alterados.

### P4 — F7: lista seletiva cobre fontes, não os binários
`arquivos-seletivos.txt` e `lista-seletiva-integracao.json` listam fontes e docs. Para o commit é preciso incluir também por caminho: `game/images/characters/{copa_tomas,copa_danilo,copa_renato}/` (18), os 7 diretórios `favor_*/` (42 novos; `portrait.png` não muda), `game/images/cgs/copa_aterro_revisao{,_noite}.png`, `game/gui/favores/copa_aterro.svg`, `game/images/favores/objetos/copa_cartao.svg`, `game/tests/campeonato.rpy`, `tools/test_campeonato.py`, `docs/arte/{campeonato,corpos-favores}-2026-11-13/`, os dois planos e `docs/restricoes-e-decisoes.md` (se for do escopo). Já conferido: tudo isso existe e bate com os manifestos.

### P4 — F8: "Pessoa repetida: sim" só gera erro se houver conflito com time confirmado
`game/logic/campeonato.rpy:216` coloca "A0" no time B–E; o erro só aparece se A já estiver confirmado. O caso `repetido` fixo (`COPA_CASOS`) sempre erra, então a regra está coberta; mas alguém que marque o botão sem confirmar A verá o pedido "validado". Nuance de design, não defeito.

### P4 — F9 (informativo): resíduos de alfa e etiqueta desconhecida
Todos os 60 sprites têm pontos de alfa 1–15 fora do corpo (máx. 7.174 px em `copa_tomas/a_aberto`), invisíveis em fundo real; igual ao limite já declarado no manifesto. `favor_historia_copa_aterro` com etapa desconhecida retorna antes da limpeza (`16_campeonato.rpy:15-16`), mas `favor_alvo` valida a etapa antes, então é inalcançável hoje.

### P4 — F10 (informativo): saves
Os roteiros 04–07 foram divididos em invólucro + `_cena`. Saves gravados no meio dessas histórias com a versão anterior podem não retomar; irrelevante para partidas novas e coerente com a política de `docs/restricoes-e-decisoes.md`.

## Limites desta revisão

Sem SDK, sem Docker/WSL, sem áudio, sem Web, sem campanha completa. Não reproduzi lint nem os 28/207, 62/308, 11/36, 16/79 e 32/146 do motor: usei os logs deles e conferi que nenhuma fonte de jogo mudou depois. Inspecionei 7 capturas de um conjunto de dezenas (amostragem, 3 rotas só por `startup` e `saude`); os demais PNGs foram verificados por hash, dimensão, alfa e escala, não um a um. Nenhum arquivo do projeto foi editado, e nenhum temporário foi criado ou removido.
