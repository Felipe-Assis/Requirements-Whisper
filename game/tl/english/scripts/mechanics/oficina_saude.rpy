# game/scripts/mechanics/oficina_saude.rpy:31
translate english sa_oficina_cadastro_fc2c403c:

    # developer_requirements "No fluxo alternativo que discutimos, o CPF pode ficar pendente. Nome, data de nascimento e nome da mãe continuam obrigatórios. Vamos conferir isso na cópia."
    developer_requirements "In the alternate flow we discussed, the CPF can wait. Name, date of birth and mother’s name are still required. Let’s check that in the copy."

# game/scripts/mechanics/oficina_saude.rpy:33
translate english sa_oficina_cadastro_96995786:

    # developer_requirements "Ainda falta confirmar com a clínica se o CPF pode ficar em branco. Anota a dúvida. A gente não vai inventar regra só pro teste ficar verde."
    developer_requirements "We still need to ask the clinic whether the CPF can be left blank. Write down the question. We’re not making up a rule just to get a green test."

# game/scripts/mechanics/oficina_saude.rpy:35
translate english sa_oficina_cadastro_ebeda5d7:

    # developer_requirements "E isso saiu da sua tarde no balcão. Aqui você confere se uma ficha sem CPF entra."
    developer_requirements "That came out of your afternoon at the front desk. Here you can check whether a form goes through without a CPF."

# game/scripts/mechanics/oficina_saude.rpy:37
translate english sa_oficina_cadastro_65c0999a:

    # developer_requirements "Lá no balcão você viu outra coisa, lembra? A gente precisava guardar o que já tinha sido digitado. Esse é o rascunho. Aqui vamos conferir o que acontece depois que a pessoa toca em Salvar."
    developer_requirements "Remember what else you saw at the front desk? We needed to keep what people had already typed. That’s the draft. Here we’ll check what happens after they tap Save."

# game/scripts/mechanics/oficina_saude.rpy:39
translate english sa_oficina_cadastro_1409aacc:

    # developer_requirements "Lembra do que você viu no balcão? A gente precisa mostrar quem ficou com o cadastro por terminar. Se a ficha não entrar aqui, vão ter que anotar o nome no papel de novo."
    developer_requirements "Remember what you saw at the front desk? We need to show whose registration is still incomplete. If the form doesn’t go through here, they’ll have to write the name down on paper again."

# game/scripts/mechanics/oficina_saude.rpy:41
translate english sa_oficina_cadastro_4831af73:

    # developer_coding "Você pode trocar a ordem das três etapas. Veja se a ficha chegou a ser gravada antes de uma recusa. Cada teste parte da mesma cópia."
    developer_coding "You can rearrange the three steps. Check whether the record got saved before the system rejected it. Each test starts from the same copy."

# game/scripts/mechanics/oficina_saude.rpy:53
translate english sa_oficina_cadastro_fd2ed088:

    # developer_test "Conferi o registro. A ficha nova entrou uma vez só, e as recusas não mexeram nas antigas. Mas isso foi na bancada. Os testes do módulo ainda tão na lista."
    developer_test "I checked the log. The new record went in just once, and the rejected ones didn’t touch the old records. That was on the bench, though. The module tests are still on the list."

# game/scripts/mechanics/oficina_saude.rpy:55
translate english sa_oficina_cadastro_96dd88e5:

    # developer_test "O sistema recusou a ficha, mas ela ficou na cópia. Anotei onde foi gravada. Vamos rever a ordem dos passos."
    developer_test "The system rejected the form, but the record stayed in the copy. I noted where it got saved. Let’s go over the order of the steps."

# game/scripts/mechanics/oficina_saude.rpy:57
translate english sa_oficina_cadastro_4ef05875:

    # developer_test "Anotei o que ficou pendente no ensaio. Dá pra continuar revisando o módulo, mas a bancada ainda não passou."
    developer_test "I wrote down what’s still pending from the test run. We can keep reviewing the module, but the bench tests haven’t passed yet."

# game/scripts/mechanics/oficina_saude.rpy:66
translate english sa_cadastro_ajuda_7a9148c5:

    # "{i}Você liga para a equipe clínica e esclarece a dúvida do cadastro provisório antes de ordenar o ensaio.{/i}"
    "{i}You call the clinical team to settle the question about provisional registration before putting the test steps in order.{/i}"

# game/scripts/mechanics/oficina_saude.rpy:67
translate english sa_cadastro_ajuda_5c560b72:

    # doutora_1 "Sim, o paciente pode chegar sem CPF. Para abrir a ficha provisória, estes três dados são obrigatórios: nome, data de nascimento e nome da mãe. O CPF fica pendente até a próxima visita."
    doutora_1 "Yes, patients can come in without a CPF. We need three things to open a provisional record: name, date of birth and mother’s name. The CPF can wait until the next visit."

# game/scripts/mechanics/oficina_saude.rpy:68
translate english sa_cadastro_ajuda_995f70b9:

    # developer_requirements "Anotei a confirmação da equipe clínica no fluxo alternativo. Falta de documento não pode ser tratada como documento duplicado."
    developer_requirements "I’ve noted the clinical team’s confirmation in the alternate flow. A missing ID shouldn’t be treated as a duplicate."

# game/scripts/mechanics/oficina_saude.rpy:71
translate english sa_cadastro_ajuda_b1b499f5:

    # developer_test "Primeiro a gente confere os dados, depois vê se já existe uma ficha e só aí grava. Rodei os cinco casos nessa ordem. Viu o rastro na bancada? Em Revisar entrega, você ainda precisa incluir essa revisão na demonstração."
    developer_test "First we check the details, then we look for an existing record, and only then do we save it. I ran all five cases in that order. See the trace on the bench? You still need to go to Review delivery and include this revision in the demo."

translate english strings:

    # game/scripts/mechanics/oficina_saude.rpy:99
    old "Bancada de cadastro"
    new "Registration workbench"

    # game/scripts/mechanics/oficina_saude.rpy:100
    old " / revisão "
    new " / revision "

    # game/scripts/mechanics/oficina_saude.rpy:100
    old " / amostras fictícias · nenhuma ficha de produção"
    new " / fictional samples · no production records"

    # game/scripts/mechanics/oficina_saude.rpy:101
    old "Ver o que a ordem atual grava"
    new "See what the current order saves"

    # game/scripts/mechanics/oficina_saude.rpy:101
    old "Trocar a ordem"
    new "Change order"

    # game/scripts/mechanics/oficina_saude.rpy:101
    old "Repetir os cinco casos"
    new "Repeat all five cases"

    # game/scripts/mechanics/oficina_saude.rpy:123
    old "Sequência do cadastro"
    new "Registration sequence"

    # game/scripts/mechanics/oficina_saude.rpy:124
    old "Selecione um passo; depois, a posição para trocar."
    new "Pick a step, then the position to swap it with."

    # game/scripts/mechanics/oficina_saude.rpy:126
    old " · selecionado"
    new " · selected"

    # game/scripts/mechanics/oficina_saude.rpy:144
    old "Mudar a ordem limpa os testes anteriores. Cada caso começa com as fichas intactas."
    new "Changing the order clears past tests. Each case starts with intact records."

    # game/scripts/mechanics/oficina_saude.rpy:146
    old "Casos de teste"
    new "Test cases"

    # game/scripts/mechanics/oficina_saude.rpy:149
    old " · executado"
    new " · run"

    # game/scripts/mechanics/oficina_saude.rpy:178
    old "Documento de demonstração"
    new "Demo ID"

    # game/scripts/mechanics/oficina_saude.rpy:182
    old "CPF pendente: alternativa confirmada; exige os três dados."
    new "CPF pending: alternative confirmed. All three details required."

    # game/scripts/mechanics/oficina_saude.rpy:182
    old "CPF pendente: requisito ainda não confirmado."
    new "CPF pending: requirement still unconfirmed."

    # game/scripts/mechanics/oficina_saude.rpy:184
    old "Você trouxe do balcão:"
    new "From the front desk:"

    # game/scripts/mechanics/oficina_saude.rpy:187
    old "Antes do teste"
    new "Before test"

    # game/scripts/mechanics/oficina_saude.rpy:190
    old "Identificadores DEMO são fictícios. Ausência de documento não é duplicidade."
    new "DEMO IDs are fictional. A missing ID doesn’t mean a duplicate."

    # game/scripts/mechanics/oficina_saude.rpy:210
    old "Rastro do ensaio"
    new "Test log"

    # game/scripts/mechanics/oficina_saude.rpy:223
    old "Depois do teste"
    new "After test"

    # game/scripts/mechanics/oficina_saude.rpy:225
    old " · tentativa"
    new " · attempt"

    # game/scripts/mechanics/oficina_saude.rpy:225
    old " · preservada"
    new " · preserved"

    # game/scripts/mechanics/oficina_saude.rpy:226
    old "ATENÇÃO: a recusa chegou depois da gravação. A ficha indevida continua na cópia."
    new "WARNING: rejection came after saving. The unwanted record is still in the copy."

    # game/scripts/mechanics/oficina_saude.rpy:226
    old "As fichas anteriores foram preservadas. Confira se a tentativa deveria ter entrado."
    new "Earlier records preserved. Check whether this attempt should’ve gone through."

    # game/scripts/mechanics/oficina_saude.rpy:228
    old "Execute um caso à esquerda. Aqui você confere cada etapa e as fichas que ficaram na cópia."
    new "Run a case on the left. Check each step here and see which records stayed in the copy."

    # game/scripts/mechanics/oficina_saude.rpy:230
    old "O resultado anterior perdeu validade após uma mudança. Execute novamente."
    new "A change invalidated the previous result. Run it again."

    # game/scripts/mechanics/oficina_saude.rpy:236
    old "Guardar e continuar"
    new "Save and continue"
