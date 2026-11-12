# Correção de público — festa e cinema

Entrega de 12/11/2026, por `image_gen` built-in: quatro PNGs 1536×1024, inspecionados individualmente. Prompts, SHA-256, origens e referências em `correcao-publico-festa-cinema.json`; arquivos anteriores em `correcao-publico-festa-cinema-originais/`. Sem edição Python, SDK, runtime, HTML, áudio, CG ou commit.

## Arquivos e seleção

- `game/images/bg/escritorio_interior_festa.png`: substituição autorizada. Três colegas anônimos sentados, sem repetir o elenco da S4; computadores ligados com editor, chat, requisitos, wireframe e formulário de protótipo. Sem gráfico de vitória ou deploy concluído. Mantidos bolo, decoração, apoios, câmera e corredor central.
- `game/images/favores/bg/cine_sala_acesa_publico.png`: doze espectadores diversos, sentados de costas ou três-quartos, em pequenos grupos com cadeiras livres. Sala iluminada para acolhimento/conversa.
- `game/images/favores/bg/cine_sala_projecao_publico.png`: mesmas pessoas, lugares e roupas; luz da tela nas cabeças, ombros e poltronas, teto/arandelas apagados. Tela vazia para overlay real, não representa filme sozinha.
- `game/images/favores/bg/cine_sala_escura_publico.png`: mesmos espectadores no blackout/fim da curta; tela sem emissão, balizamento discreto. Necessário para não fazer a plateia desaparecer no fim.

Contrato confirmado pelo integrador `ctx_025ed6959295`, mensagem `msg_680ad0f75dd0`: público somente no evento do favor, incluindo acolhimento, curta e blackout. Visita à cabine, filmes alternativos e lembrança de cadeiras vazias mantêm bases vazias. As três bases originais `cine_sala_acesa/escura/projecao.png` foram comparadas por hash às cópias anteriores e permanecem intactas.

## Tela e composição

Framing 3:2 preservado; nenhuma pessoa invade a tela, o corredor direito ou as cadeiras mais próximas da câmera. A variante acesa foi inspecionada antes de derivar projeção e blackout. As doze posições e identidades visuais continuam nos três estados; nenhuma pessoa é um NPC nomeado do roteiro.

Overlay existente em `cinema_quadro`: `(560,122,1010,435)` no canvas 1920×1080. A tela nativa ocupa aproximadamente x447–1257/y178–525. Verificação por gradiente local nas bordas: acesa base `(448,1257,180,521)` e povoada `(448,1257,179,521)`; projeção base `(447,1257,179,522)` e povoada `(447,1257,179,523)`, na ordem esquerda/direita/topo/base. Laterais coincidem; há 1px de diferença vertical na transição de luminância. Isso confirma enquadramento visual muito próximo, mas não identidade pixel a pixel. Conferir o overlay aprovado em captura; não alterar a proporção para compensar sem necessidade.

Roda continua acontecendo **entre as fileiras**, como no roteiro; não foram inventadas cadeiras em círculo. Conteúdo da tela, fotografia, créditos e autorização continuam responsabilidade dos estados reais. Pessoas são fundo, nunca substituem Celina/Ademar ou sprites de conversa.

## Festa e S4

Consumidor: `scene_15_aniversario_surpresa`, após montagem da decoração, durante chegada de Security e conversa após S4. Os colegas anônimos estão sentados discretamente, sem aplauso pintado antes da surpresa. Bolo e piso central ficam livres. A colega de cabelo prateado ocupa a região média direita e pode ser coberta pelo sprite direito; validar sobreposição no motor.

S4 foi vista, comparada e preservada. Ela mantém bolo, bandeirinhas, balões, arquivo azul e mobiliário compatíveis em câmera complementar; seus monitores aparecem escuros, enquanto o novo fundo os liga. Registrar essa diferença e conferir o corte, sem regenerar a CG automaticamente. Os figurantes adicionais não copiam as cinco aparências destacadas na S4.

Os monitores apresentam conteúdos distintos pertinentes à etapa de trabalho; textos rasterizados são pequenos, parcialmente em inglês e podem ser imprecisos. O formulário sugere ByeByeFumo, mas não é reprodução certificada da interface nem artefato legível do projeto. Requisitos e decisões essenciais permanecem na UI existente. Nenhuma informação de paciente real ou resultado futuro foi inserida.

## QA e limites

Todas as quatro saídas foram inspecionadas, decodificadas e medidas; hashes registrados. As bases vazias do cinema continuam disponíveis e intactas. Falta validação do integrador com filme sobreposto, atores, diálogo, fonte maior, troca de estados e S4. Nenhum teste de runtime ou lint foi executado nesta frente.

TodoWrite não está disponível nesta sessão; rastreio, contrato, produção, inspeção e manifesto concluídos. Nenhum temporário descartável criado; originais preservados são proveniência.
