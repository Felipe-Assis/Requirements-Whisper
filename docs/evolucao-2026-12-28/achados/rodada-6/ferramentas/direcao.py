# Direção das falas: frases, pausa depois (s), direção curta em inglês, interjeição do jogo antes/depois
R="X:/audio-local/producao/requirements-whisper-20261111/referencias/vozes/"
RT="Ah, certo. Vou conferir isso com você e depois a gente combina como continuar. Se alguma coisa mudar, podemos conversar de novo com calma."
RT2="Ah, tá. Vou conferir isso com você. Depois a gente combina com calma. Se mudar alguma coisa, me avisa."
B="Brazilian Portuguese, Rio de Janeiro accent, natural everyday conversation"
F=[
("01_doutora_2",None,[("Tenho uma bem fresca.",.45,"dry half smile, remembering"),("Semana passada, no meio do plantão, o sistema travou enquanto eu preenchia o histórico de saúde de um paciente.",.3,"telling a story to colleagues, picks up pace")]),
("02_doutora_2","suspiro",[("Perdi tudo.",.55,"flat, tired, low"),("Tive que refazer a entrevista com ele, com a sala de espera cheia.",.35,"irritated, faster"),("E nem dava para saber quais campos eram obrigatórios antes de salvar.",.3,"incredulous complaint")]),
("03_doutora_1",None,[("O meu caso é outro.",.4,"calm and serious"),("Um dado de consumo saiu errado no relatório da diretoria, e ninguém conseguiu descobrir quem tinha mudado o registro,",.3,"measured, worried"),("nem quando.",.3,"slower, lower, weighty")]),
("05_st_ceo",None,[("Eu quero que os estudantes voltem.",.4,"sincere, a bit anxious"),("Que usem no segundo mês,",.25,"thinking aloud, hopeful"),("no terceiro...",.3,"trailing off, softer")]),
("06_st_mentora","percepcao",[("Então os dois querem a mesma coisa:",.3,"warm, connecting the dots, light smile"),("estudante que confia no total e volta a usar.",.3,"clear and settled")]),
("07_st_ceo",None,[("Retenção.",.55,"quiet realization"),("É exatamente o que o fundo vai perguntar.",.3,"low voice, worried")]),
("08_st_estudante",None,[("Égua, eu achei que tinha perdido dinheiro.",.35,"startled, laughing at herself"),("Fui procurar como apagar e não achei.",.3,"faster, annoyed"),("Desinstalei e fiquei três dias sem usar.",.3,"shrugging, resigned")]),
("09_co_supervisora","percepcao",[("Isso é fila.",.35,"flat realization"),("E é retrabalho.",.55,"heavier"),("Eu nunca tinha olhado por esse lado.",.3,"slow, sincere, surprised at herself")]),
("10_co_solicitante",None,[("Então se a pessoa vê o que foi feito, ela não liga.",.35,"friendly, practical"),("E sua fila diminui.",.3,"light smile, slight emphasis")]),
("11_co_supervisora",None,[("Eu aceito descrição obrigatória se for curta.",.4,"firm, negotiating"),("E se tiver modelo pronto para os casos comuns: senha, VPN, notebook.",.3,"listing on her fingers")]),
("12_co_supervisora","suspiro",[("Já conversei com quem estava aqui.",.4,"serious, tired"),("Ninguém sai por causa disso.",.5,"firm, protective"),("A meta era minha, e a regra não existia.",.3,"low, admitting fault")]),
]
def quem(k): return k[3:]
def ref(k): return R+quem(k)+"/base_neutra.wav",(RT2 if quem(k)=="co_supervisora" else RT)
