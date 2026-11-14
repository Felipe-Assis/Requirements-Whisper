# Bíblia da rota Startup — GranaGo

O aplicativo GranaGo ajuda universitários a acompanhar gastos. Um almoço duplicado e a impossibilidade de excluir com segurança revelam um problema de confiança no total. Ao longo de oito semanas, a equipe investiga, especifica, corrige, testa e lança uma versão antes do começo do semestre, chegando ao demo day da Aceleradora Maré.

A ficha canônica com oito semanas, todas as cenas, intermissões, escolhas, condições e recursos por cena está em [docs/roteiros/startup.md](../roteiros/startup.md). Esta página concentra o contrato de identidade e leitura da rota.

## Identidade e elenco

Tainá (`st_mentora`), Otávio (`st_techlead`), Davi (`st_mobile`) e Lorena (`st_qualidade`) compõem a equipe. Vinícius (`st_ceo`) e Bia (`st_estudante`) são stakeholders. Joana, Rayane e Ítalo participam do Clube das Testers em intermissões.

A fonte dos nomes e cores é [character_names.rpy](../../game/data/character_names.rpy). Arquivos e IDs internos mantêm nomes estáveis para preservar saves e referências. Os nomes atuais do produto devem aparecer na história, nos materiais e no guia.

## Estrutura narrativa

A vaga escolhida na abertura liga `chosen_job="startup"` e chama a cadeia [rota_startup.rpy](../../game/story/rota_startup/rota_startup.rpy). São 18 cenas de campanha em oito semanas, com pontos de parada e oportunidades opcionais no mapa. As semanas 1–3 concentram descoberta, escuta e especificação; a 4 trata de arquitetura e escopo; a 5 de gestão; as 6–8 de implementação, verificação e entrega.

Os distratores produzem feedback e revisão orientada. A memória da primeira tentativa é preservada, sem transformar revisão assistida em acerto inicial. Almoços, comemorações e conversas têm consequências sociais próprias. Joice e os favores são opcionais e comuns às três campanhas.

## Entrega e desfecho

A oficina demonstra cancelar, confirmar e desfazer exclusão na amostra de lançamentos, com total e conservação dos dados esperados. Não comprova sincronização, segurança financeira integral ou funcionamento das lojas. Proximidade da equipe exige soma de amizade ≥15; Joice e stakeholders não entram nessa soma.

A avaliação atual deriva dos casos da oficina incorporados à entrega. Painel e epílogo distinguem consistente, pendente, revisão e não avaliado. A amizade altera a proximidade da despedida, mas não corrige nem aprova um teste. As variáveis históricas de nota são mantidas por compatibilidade.

## Recursos e manutenção

O [roteiro completo](../roteiros/startup.md) relaciona cada cena a fundos, sprites, CGs, artefatos e comandos de áudio. Figurinos e mixagem final passam por seleção contextual. Os arquivos `startup-assets.json` são especificações de produção de arte; para saber o que aparece hoje, prevalecem declarações do runtime e as referências por cena.

- [Arco de Joice](../roteiros/joice.md)
- [Favores](../roteiros/favores/README.md)
- [Abertura e epílogo](../roteiros/abertura-e-epilogo.md)
- [Atlas integral](../catalogo/integral.html)
