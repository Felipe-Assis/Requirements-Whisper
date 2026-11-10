# Atlas — revisão de 10 de novembro

O atlas continua uma consulta offline do checkout, destinada ao autor. A nova revisão precisa tornar visíveis os espaços públicos, a oficina com Daiana e os artefatos que acompanham as escolhas, além de permitir comparar as artes anteriores e atuais de Joice, Rayane e Ítalo.

Reaproveitar os seletores nativos, cartões, modal, foco e tokens de `docs/catalogo/DESIGN.md`. A comparação usa duas imagens lado a lado, no mesmo fundo quadriculado e na mesma altura. Em tela estreita, as figuras empilham. Personagem e pose têm seletores explícitos; as legendas “Antes” e “Atual no checkout” permanecem. O retrato de Joice, sem mudança, é identificado como igual. Fotos pessoais e o estudo intermediário de Rayane não entram na galeria final.

Os pares vêm de caminhos exatos de referência, sem busca por nome aproximado. Originais preservados em `docs/arte/referencias-2026-11-10` não contam como mídias de `game/`. `artRevisions` é um índice separado, com hashes e caminhos locais. O gerador continua lendo arquivos rastreados, sem executar o código do jogo, sem rede e sem inferir estado de save.

O mapa acrescenta os POIs literais de `CIDADE_POIS_PUBLICOS` às três rotas e aponta para a fonte correta. Visitas públicas custam 15 minutos; oficina abre na semana 2, custa 45 minutos/1 energia e guarda a escolha da semana. Pessoas não são inventadas nos balões da agenda. Daiana é facilitadora convidada; não se afirma uma professora permanente nem um novo contato liberado.

Artefatos descrevem estado consultável, não uma entrega aprovada. O atlas mostra capturas reais, com seu escopo. Clima continua restrito à ocasião narrada de Joice na semana 5 e às ilustrações da casa; não há clima global nem troca automática de roupa.

O pacote de 9/11 e os testes anteriores ficam nomeados como históricos. A revisão atual não herda a aprovação daquele ZIP. A identificação do código usa o último commit, enquanto o digest cobre os arquivos atuais; ambos são apresentados com essa diferença.

TodoWrite não está disponível. A lista registra as etapas concluídas:

- concluído: auditar a UI, fontes, dados e escopo aprovado;
- concluído: estender gerador, comparações e conteúdo da revisão;
- concluído: gerar dados após a revisão final dos sprites entrar no índice e validar o inventário;
- concluído: verificar navegação offline, teclado, imagens e tela estreita no Chromium e Firefox e registrar as evidências em `docs/validacao/atlas-nov10.md`.
