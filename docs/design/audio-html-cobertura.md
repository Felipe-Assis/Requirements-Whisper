# Audição no catálogo HTML

Pedido de 11/11/2026: atualizar o HTML com amostras e conferir a cobertura. Preservar o atlas existente e os arquivos dos outros agentes. TodoWrite não está disponível nesta sessão; acompanhamento aqui.

1. **Concluído:** reconferir personagens, cenários, etapas de favores, objetos e avisos contra os arquivos produzidos.
2. **Concluído:** gerar amostras locais e atualizar o HTML com audição, filtros e pendências explícitas.
3. **Concluído:** verificar reprodução, navegação, estados de erro e tela estreita; registrar resultados e commit na main.

Direção: reutilizar `integral.css`, seus tokens e controles nativos. A página de áudio terá amostras locais portáveis de cada tomada, busca e paginação; o atlas integral terá acesso direto e a prévia. Arquivos completos e modelos permanecem em X:. Não haverá reprodução automática nem mudança nos gatilhos do jogo.


## Resultado

- 600 tomadas com hash conferido, mais a prévia de 38 s. O Chromium abriu as 601 amostras locais, sem falha de decodificação ou erro JavaScript.
- 44 personagens declarados atualmente, todos incluídos nas 59 fichas de casting. Seis referências fixadas; 53 escolhas pendentes. Isso não significa 59 bancos de interjeição prontos.
- 87 aliases de cenário mapeados. A nova variante nublada do jardim de Joice foi acrescentada ao inventário; chuva depende de presença no roteiro.
- 14 favores e suas 49 etapas conferidos nos dados atuais; 595 indicações de inserção com caminhos existentes. 40 âncoras deslocadas pela revisão paralela foram reencontradas por comparação com a captura, sem âncora pendente.
- 49 avisos originais de UI e nove gestos curtos. Energia reutiliza tons suaves existentes; relógio recebe avanço confirmado. Tique-taque contínuo foi deliberadamente omitido. Música pode ceder ao silêncio na prova/projeção.
- Joice: sete roupas na mesma grade. Novos conceitos Casual preto (Base/Chiclete) e Praia (chinelos) usam os três PNGs já gerados; não criam integração no runtime.

## Verificação

33 testes das ferramentas de áudio passaram. No navegador foram conferidos paginação de 12, filtro dos 72 complementos, busca sem resultado e limpeza, referência da Joice vinda de Tainá B, reprodução exclusiva, falha de arquivo com orientação, largura de 390 px sem overflow, sete roupas, troca Base/Chiclete, modal de Praia, Esc e retorno de foco. Capturas foram inspecionadas no desktop e tela estreita.

O auditor estático foi executado sobre os HTML/JS/CSS tocados. O inventário JS gerado foi excluído desse passe após o auditor completo não terminar em tempo útil. O passe delimitado apontou seletores nativos sem decisão legível por máquina e botões sem ação reconhecível pelo analisador. A decisão de seletor nativo já está no DESIGN.md; os handlers são listeners registrados por ID/delegação e foram exercitados no navegador. Não se apresenta esse resultado como auditoria estática limpa. Não há CRUD, backend ou mudança de estado do jogo nessa página.

Relatórios e capturas deste passe ficam em `X:\audio-local\producao\requirements-whisper-20261111\revisao-fluxo-20261111\provenance\audioteca-html`. A geração registra fonte e hash por amostra. Os arquivos completos, referências selecionadas e roteiros não foram alterados por esta entrega.

A exclusão de `X:\dev-tmp\Requirements-Whisper\audio-html` foi recusada pela revisão automática com “blocked by policy”. A pasta temporária foi preservada, sem nova tentativa por outro método.

## Atualização após a direção do casting

A audioteca foi ampliada para 2.017 tomadas mais a prévia. As 59 referências estão definidas (6 diretas preservadas, 53 por direção delegada), incluindo três retomadas C. O banco vocal tem 1.534 takes e 767 indicações. A conferência atual reencontrou 64 âncoras deslocadas, sem caminho, personagem, cenário ou âncora ausente. Os 39 testes passaram e as 2.018 mídias abriram no Chromium. Não há escolha A/B aguardando o autor. Integração no runtime permanece uma etapa separada. Consulte `audio-casting-direcao-final.md` para as decisões individuais.
