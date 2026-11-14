# Nomes ficcionais apresentados no jogo

O colega de república se chama **Rafa**. O projeto clínico pertence ao **Instituto de Saúde Respiratória da Universidade da Guanabara (ISR-UG)**, instituição ficcional que evoca um ambiente universitário de atendimento respiratório sem usar o nome de uma instituição real.

`NOME_NPC_ROOMMATE` centraliza Rafa; o `Character` continua sendo `npc_roommate`, com o mesmo sprite, e o empréstimo da panela identifica seu proprietário pelo nome central. `NOME_INSTITUTO_SAUDE` centraliza a instituição na empresa da rota Saúde, no anúncio da vaga, no documento de acompanhamento, no relatório de cadastro e no cabeçalho da oficina. O anúncio também apresenta o produto ByeByeFumo em lugar de “Sistema XYZ”.

São mudanças de apresentação solicitadas pelo usuário. Não renomeiam labels, defaults, contatos, imagens ou IDs de rota. A revisão de preservação mantém os hashes originais e as revisões anteriores, acrescentando a justificativa desta mudança. Nenhum asset foi substituído para acompanhar os nomes.

Os testes de notebook verificam a identificação ISR-UG na interface. Lint e resultados de execução estão no [relatório da campanha](revisao-integral-2026-11-14.md). Os índices gerados devem ser atualizados para exibir Rafa e a instituição a partir dos nomes centrais.

A fala do anúncio mantém o ID explícito `scene_1_quarto_391c4e45`; o bloco correspondente em `tl/english` recebeu o mesmo texto atual. Isso evita uma tradução órfã e conserva a referência recuperada, sem regenerar o acervo inteiro.
