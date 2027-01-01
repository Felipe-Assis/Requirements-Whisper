# game/scripts/mechanics/oficina_farol.rpy:280
translate english co_oficina_resolucao_51e398db:

    # co_legado "Deixei três chamados na bancada. Compare o fechamento antigo com a mudança. Depois rode a RN-07 e confira o Histórico do chamado 48215. São 72 horas sem resposta. O fuso do Norte fica fora desta RFC." id co_oficina_resolucao_51e398db
    co_legado "I put three tickets on the test bench. Compare the old closing process with the new one. Then run RN-07 and check the history for ticket 48215. It’s 72 hours without a reply. The northern region’s time zone is outside the scope of this RFC." id co_oficina_resolucao_51e398db

# game/scripts/mechanics/oficina_farol.rpy:292
translate english co_oficina_resolucao_bancada_55209acc:

    # co_dev "Os quatro casos dessa versão passaram. Só mudou o chamado que a gente escolheu e, quando a RN-07 rodou, apareceu o texto com “sistema” como autor. Vou mandar esse ensaio em anexo pra Ingrid."
    co_dev "All four cases passed in this version. Only the ticket we picked changed. When RN-07 ran, the message came up with “system” as the author. I’ll send Ingrid the test run as an attachment."

# game/scripts/mechanics/oficina_farol.rpy:294
translate english co_oficina_resolucao_bancada_75d04a75:

    # co_dev "Guardei os resultados. Falta rodar o fechamento antigo pra comparar. Vou anotar isso e os outros casos que faltam no anexo. Agora vamos pro PR."
    co_dev "I saved the results. We still need to run the old closing process for comparison. I’ll note that and the other cases we missed in the attachment. Now for the PR."

# game/scripts/mechanics/oficina_farol.rpy:296
translate english co_oficina_resolucao_bancada_0c96e3c9:

    # co_dev "Guardei os testes que você rodou. Vou pôr no anexo o que falta testar nessa versão. Agora vamos pro PR."
    co_dev "I saved the tests you ran. I’ll list what’s left to test in this version in the attachment. Now for the PR."

# game/scripts/mechanics/oficina_farol.rpy:304
translate english co_oficina_perfis_ee64ff9f:

    # co_qualidade "Agora tente por fora da tela. O Edson consegue abrir o chamado de outra pessoa? E o atendente, consegue entrar em outro setor ou ver a trilha? Quero ver se recusa e se registra quem tentou."
    co_qualidade "Now try bypassing the screen. Can Edson open someone else’s ticket? Can the agent get into another department or see the audit trail? I want to see if the system blocks them and logs who tried."

# game/scripts/mechanics/oficina_farol.rpy:312
translate english co_oficina_perfis_bc8b8c4b:

    # co_qualidade "Aqui na bancada o sistema barrou as três tentativas e registrou cada uma. Para a regressão da RFC, ainda precisamos seguir o roteiro que foi preparado para ela."
    co_qualidade "Here on the bench, the system blocked and logged all three attempts. We still need to follow the regression test plan for the RFC."

# game/scripts/mechanics/oficina_farol.rpy:314
translate english co_oficina_perfis_96a95a94:

    # co_qualidade "Ainda tem uma permissão que a gente não conferiu ou que deixou passar quem não devia. Anotei isso no anexo. Vamos continuar a revisão da RFC."
    co_qualidade "There’s still a permission we either haven’t checked or that let the wrong person through. I noted it in the attachment. Let’s get back to reviewing the RFC."

# game/scripts/mechanics/oficina_farol.rpy:322
translate english co_oficina_reabertura_a2038c3b:

    # co_solicitante "Na amostra do Wellington eu consigo conferir o que aparece de cada lado. Vou escrever o motivo da reabertura, como fiz no celular."
    co_solicitante "Wellington’s sample lets me check what shows up on each side. I’ll enter the reason for reopening it, just like I did on my phone."

# game/scripts/mechanics/oficina_farol.rpy:329
translate english co_oficina_reabertura_29dc86e5:

    # co_solicitante "Voltou Em atendimento, e a solução anterior ficou guardada. Agora a central tem o motivo para investigar."
    co_solicitante "It’s back to In progress, and the previous solution is still there. Now the help desk has a reason to investigate."

# game/scripts/mechanics/oficina_farol.rpy:330
translate english co_oficina_reabertura_3b336c46:

    # co_supervisora "Era disso que eu precisava, saber como foi quando você tentou usar. A gente anotou o que aconteceu, mas ainda precisa conferir com você se a VPN foi corrigida."
    co_supervisora "That’s what I needed to know. What happened when you tried to use it? We’ve written it down, but we still need to check with you that the VPN is working again."

# game/scripts/mechanics/oficina_farol.rpy:332
translate english co_oficina_reabertura_c4e3b5ed:

    # co_supervisora "Dessa vez nenhum chamado foi reaberto. O que o [NOME_CO_SOLICITANTE] contou fica no roteiro, e no anexo a gente vê o que falta testar."
    co_supervisora "We didn’t reopen any tickets this time. What [NOME_CO_SOLICITANTE] told us stays in the test plan. We can check the attachment for what’s left to test."

translate english strings:

    # game/scripts/mechanics/oficina_farol.rpy:7
    old "Gestão interna"
    new "Internal view"

    # game/scripts/mechanics/oficina_farol.rpy:7
    old "Consulta do solicitante"
    new "Requester view"

    # game/scripts/mechanics/oficina_farol.rpy:10
    old "Estado: [estado_visivel]"
    new "Status: [estado_visivel]"

    # game/scripts/mechanics/oficina_farol.rpy:11
    old "Atendente: [registro['atendente']]"
    new "Agent: [registro['atendente']]"

    # game/scripts/mechanics/oficina_farol.rpy:12
    old "Solução: [registro['solucao']!q]"
    new "Resolution: [registro['solucao']!q]"

    # game/scripts/mechanics/oficina_farol.rpy:14
    old "Nota restrita: [registro['nota_interna']!q]"
    new "Restricted note: [registro['nota_interna']!q]"

    # game/scripts/mechanics/oficina_farol.rpy:16
    old "A nota interna não faz parte da consulta pública."
    new "Internal notes stay out of the public view."

    # game/scripts/mechanics/oficina_farol.rpy:21
    old "Nada entrou no histórico nesta tentativa."
    new "Nothing added to the history this time."

    # game/scripts/mechanics/oficina_farol.rpy:23
    old "[antes] → [depois] entradas"
    new "[antes] → [depois] entries"

    # game/scripts/mechanics/oficina_farol.rpy:27
    old "O histórico foi de {antes} para {depois} entradas."
    new "History went from {antes} to {depois} entries."

    # game/scripts/mechanics/oficina_farol.rpy:38
    old "Nova nesta tentativa"
    new "New this attempt"

    # game/scripts/mechanics/oficina_farol.rpy:44
    old "Motivo: [motivo_literal!q]"
    new "Reason: [motivo_literal!q]"

    # game/scripts/mechanics/oficina_farol.rpy:47
    old "Solução registrada: [solucao_literal!q]"
    new "Recorded resolution: [solucao_literal!q]"

    # game/scripts/mechanics/oficina_farol.rpy:50
    old "Solução anterior: [anterior_literal!q]"
    new "Previous resolution: [anterior_literal!q]"

    # game/scripts/mechanics/oficina_farol.rpy:80
    old "Compasso · bancada do Grupo Vértice"
    new "Compasso · Grupo Vértice workbench"

    # game/scripts/mechanics/oficina_farol.rpy:81
    old "Amostra fictícia do SGC"
    new "Fictional SGC sample"

    # game/scripts/mechanics/oficina_farol.rpy:93
    old "Retorno de uso"
    new "User feedback"

    # game/scripts/mechanics/oficina_farol.rpy:93
    old "Operações do ensaio"
    new "Test operations"

    # game/scripts/mechanics/oficina_farol.rpy:115
    old "Mudança em ensaio"
    new "Change under test"

    # game/scripts/mechanics/oficina_farol.rpy:127
    old "Chamadas diretas: a operação deve negar o acesso mesmo com o botão oculto."
    new "Direct calls: the operation must deny access even when the button is hidden."

    # game/scripts/mechanics/oficina_farol.rpy:129
    old "Casos da versão atual"
    new "Cases for this version"

    # game/scripts/mechanics/oficina_farol.rpy:140
    old "Testar perto das 72 h"
    new "Test near 72 h"

    # game/scripts/mechanics/oficina_farol.rpy:147
    old "Edson / solicitante · #48213"
    new "Edson / requester · #48213"

    # game/scripts/mechanics/oficina_farol.rpy:148
    old "Descreva o que continua impedindo o uso. O motivo não comprova reparo."
    new "Describe what’s still blocking you. A reason doesn’t prove a fix."

    # game/scripts/mechanics/oficina_farol.rpy:156
    old "Editar motivo: "
    new "Edit reason: "

    # game/scripts/mechanics/oficina_farol.rpy:157
    old "Motivo da reabertura · #48213"
    new "Reason for reopening · #48213"

    # game/scripts/mechanics/oficina_farol.rpy:158
    old "Toque aqui para escrever o motivo."
    new "Tap here to enter the reason."

    # game/scripts/mechanics/oficina_farol.rpy:171
    old "Reabrir com este motivo"
    new "Reopen with this reason"

    # game/scripts/mechanics/oficina_farol.rpy:177
    old "Limpar motivo"
    new "Clear reason"

    # game/scripts/mechanics/oficina_farol.rpy:201
    old "SGC / Compasso · chamados"
    new "SGC / Compasso · tickets"

    # game/scripts/mechanics/oficina_farol.rpy:202
    old "Escolha um chamado e compare as visões."
    new "Pick a ticket and compare views."

    # game/scripts/mechanics/oficina_farol.rpy:243
    old "Tentativas na trilha de ensaio"
    new "Attempts in the test audit trail"

    # game/scripts/mechanics/oficina_farol.rpy:251
    old "Guardar ensaio e voltar ao roteiro"
    new "Save test and return to script"

    # game/scripts/mechanics/oficina_farol.rpy:251
    old "Voltar ao documento"
    new "Back to document"

    # game/scripts/mechanics/oficina_farol.rpy:256
    old "Material de apoio"
    new "Reference material"

    # game/scripts/mechanics/oficina_farol.rpy:265
    old "Explica uma solução possível sem mudar seu ensaio."
    new "Explains one possible solution without changing your test."

    # game/scripts/mechanics/oficina_farol.rpy:267
    old "Revisar entrega"
    new "Review delivery"
