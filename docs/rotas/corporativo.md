# Bíblia da rota Corporativo — Grupo Vértice / Compasso

O Grupo Vértice mantém o legado SGC enquanto constrói o módulo Compasso. Chamados continuam chegando durante a mudança. Valéria e a equipe precisam ouvir atendimento e solicitantes, preservar histórico e permissões, e implantar sem interromper a rotina. O conflito central é evoluir o sistema sem apagar o conhecimento de quem já trabalha com ele.

A ficha canônica com oito semanas, todas as cenas, intermissões, escolhas, condições e recursos por cena está em [docs/roteiros/corporativo.md](../roteiros/corporativo.md). Esta página concentra o contrato de identidade e leitura da rota.

## Identidade e elenco

Valéria (`co_mentora`), Jorge (`co_legado`), Kauã (`co_dev`) e Ingrid (`co_qualidade`) compõem a equipe. Rosângela (`co_supervisora`) e Edson (`co_solicitante`) são stakeholders.

A fonte dos nomes e cores é [character_names.rpy](../../game/data/character_names.rpy). Arquivos e IDs internos mantêm nomes estáveis para preservar saves e referências. Os nomes atuais do produto devem aparecer na história, nos materiais e no guia.

## Estrutura narrativa

A vaga escolhida na abertura liga `chosen_job="corporativo"` e chama a cadeia [rota_corporativo.rpy](../../game/story/rota_corporativo/rota_corporativo.rpy). São 18 cenas de campanha em oito semanas, com pontos de parada e oportunidades opcionais no mapa. As semanas 1–3 concentram descoberta, escuta e especificação; a 4 trata de arquitetura e escopo; a 5 de gestão; as 6–8 de implementação, verificação e entrega.

Os distratores produzem feedback e revisão orientada. A memória da primeira tentativa é preservada, sem transformar revisão assistida em acerto inicial. Almoços, comemorações e conversas têm consequências sociais próprias. Joice e os favores são opcionais e comuns às três campanhas.

## Entrega e desfecho

A oficina demonstra resolução de chamado, RN-07 e três recusas de perfil na amostra do Compasso. Ela verifica os estados e a preservação do histórico, não toda a produção do SGC. Proximidade da equipe exige soma de amizade ≥15; a homenagem a Jorge mantém memória social própria.

A avaliação atual deriva dos casos da oficina incorporados à entrega. Painel e epílogo distinguem consistente, pendente, revisão e não avaliado. A amizade altera a proximidade da despedida, mas não corrige nem aprova um teste. As variáveis históricas de nota são mantidas por compatibilidade.

## Recursos e manutenção

O [roteiro completo](../roteiros/corporativo.md) relaciona cada cena a fundos, sprites, CGs, artefatos e comandos de áudio. Figurinos e mixagem final passam por seleção contextual. Os arquivos `corporativo-assets.json` são especificações de produção de arte; para saber o que aparece hoje, prevalecem declarações do runtime e as referências por cena.

- [Arco de Joice](../roteiros/joice.md)
- [Favores](../roteiros/favores/README.md)
- [Abertura e epílogo](../roteiros/abertura-e-epilogo.md)
- [Atlas integral](../catalogo/integral.html)
