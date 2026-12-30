# telas_vivas.rpy
# -------------------------------
# O QUE OS MONITORES DOS ESCRITÓRIOS MOSTRAM
# -------------------------------
# Quem desenha é RwTelas (ui/styles/telas_vivas.rpy). As medidas das artes e os quadros de cada conteúdo ficam em
# telas_vivas.json e images/movimento/telas, feitos por tools/movimento/telas.py e telas_quadros.cjs.
# Depois de mudar um conteúdo aqui, rode o telas_quadros.cjs: ele lê esta tabela.
#
# Cada chave de uma cena é uma etapa da história, e não uma semana: quem muda a etapa é a cena, com
# $ telas_etapa = "nome". Nada pode aparecer aqui antes de a história contar.
#
# "tipo:assunto@segundos|tipo:assunto@segundos". "-" é aparelho desligado, sem luz. "!" no fim: o caso que falha
# (número) ou o que para no meio. A tabela só pode ter texto entre aspas duplas, para o Node também a ler.

# A etapa em que a equipe está. Vazia até a primeira cena que muda o trabalho nas telas.
default telas_etapa = ""

define RW_TELAS_MOMENTOS = {
    "saude7": {
        "papel": {"m0": "texto:Requisitos@15|conversa@9", "m1": "planilha:Cronograma", "m2": "texto:Requisitos", "m3": "registro@13|texto:Requisitos@14", "m4": "registro", "m5": "quadro:s", "m6": "planilha:Cronograma", "m7": "conversa@12|texto:Requisitos@14", "m8": "texto:Requisitos@17|quadro:s@12"},
        "codigo": {"m0": "texto:UC1 Cadastro@15|conversa@9", "m1": "planilha:Casos de teste", "m2": "texto:Ficha de Fagerström", "m3": "bloqueio", "m4": "registro", "m5": "codigo:cadastro", "m6": "planilha:Cronograma", "m7": "codigo:had", "m8": "codigo:cadastro@17|revisao:saude@12"},
        "teste_falha": {"m0": "ficha:x", "m1": "testes:semana7!2", "m2": "planilha:Casos de teste", "m3": "testes:semana7!2@13|revisao:saude@10", "m4": "registro", "m5": "codigo:cadastro", "m6": "quadro:s", "m7": "codigo:had", "m8": "ficha:x"},
        "teste": {"m0": "ficha:x", "m1": "testes:semana7", "m2": "planilha:Casos de teste", "m3": "testes:semana7@13|revisao:saude@10", "m4": "progresso:Cópia de segurança@36|registro@9", "m5": "codigo:cadastro", "m6": "quadro:s", "m7": "codigo:had", "m8": "ficha:x@15|quadro:s@12"},
        "decisao": {"m0": "conversa", "m1": "testes:semana7", "m2": "roteiro:deploy:4!", "m3": "registro", "m4": "progresso:Cópia de segurança@36|registro@9", "m5": "codigo:cadastro", "m6": "planilha:Cronograma", "m7": "conversa", "m8": "quadro:s"},
        "falha": {"m0": "conversa", "m1": "testes:carga1000!4@11|pacientes:trava@16", "m2": "roteiro:deploy:4!", "m3": "registro", "m4": "grafico:servidor", "m5": "codigo:cadastro", "m6": "conversa", "m7": "grafico:carga", "m8": "pacientes:trava"},
        "corrigido": {"m0": "conversa", "m1": "testes:carga1000ok", "m2": "roteiro:deploy:6!", "m3": "registro", "m4": "registro", "m5": "codigo:lista", "m6": "planilha:Cronograma", "m7": "codigo:lista@14|conversa@11", "m8": "pacientes:todos"},
        "noite": {"m0": "-", "m1": "protetor", "m2": "-", "m3": "bloqueio", "m4": "progresso:Cópia de segurança", "m5": "protetor", "m6": "-", "m7": "-", "m8": "bloqueio"}
    },
    "startup7": {
        "papel": {"a": "desenho", "b": "texto:Plano da semana@15|conversa@11", "c1": "granago:lista", "c2": "granago:carga", "c3": "escura", "h": "quadro:g", "w": "conversa"},
        "codigo": {"a": "desenho", "b": "codigo:exclusao@16|testes:exclusao@8", "c1": "granago:lista", "c2": "granago:pergunta", "c3": "granago:novo", "h": "revisao:granago", "w": "quadro:g"},
        "plano": {"a": "planilha:Casos de teste", "b": "codigo:envio", "c1": "granago:novo", "c2": "granago:pergunta", "c3": "granago:lista", "h": "revisao:granago", "w": "quadro:g"},
        "teste": {"a": "planilha:Casos de teste", "b": "testes:tunel@14|codigo:envio@12", "c1": "granago:tunel", "c2": "granago:tunel", "c3": "granago:novo@13|granago:tunel@17", "h": "registro", "w": "conversa"},
        "lancamento": {"a": "grafico:cadastros", "b": "registro@14|codigo:envio@9", "c1": "granago:novo", "c2": "granago:pergunta", "c3": "granago:lista", "h": "registro", "w": "conversa@12|quadro:g@12"},
        "noite": {"a": "bloqueio", "b": "escura", "c1": "granago:carga", "c2": "granago:carga", "c3": "escura", "h": "bloqueio", "w": "video:T,O,D,L"}
    },
    "compasso7": {
        "papel": {"g": "sgc:fila@18|texto:Requisitos@13", "a": "quadro:c@17|texto:Requisitos@13", "b": "sgc:fila@16|conversa@11"},
        "arquitetura": {"g": "arquitetura:c", "a": "texto:Camada de tradução", "b": "sgc:fila@16|conversa@11"},
        "codigo": {"g": "codigo:camada", "a": "planilha:Casos de teste", "b": "sgc:fila"},
        "teste": {"g": "testes:regra72@14|codigo:camada@13", "a": "planilha:Casos de teste", "b": "sgc:fila@16|consulta:resolvido@13"},
        "reaberto": {"g": "consulta:reaberto@16|quadro:c@12", "a": "registro", "b": "sgc:reaberto"},
        "janela_inicio": {"g": "quadro:c", "a": "roteiro:cab:0!", "b": "registro@17|sgc:fila@14"},
        "janela_copia": {"g": "quadro:c", "a": "roteiro:cab:1!", "b": "registro@17|sgc:fila@14"},
        "janela_carga": {"g": "progresso:Carga do histórico!", "a": "roteiro:cab:3!", "b": "registro@17|sgc:fila@14"},
        "janela_volta": {"g": "registro", "a": "roteiro:cab:3!", "b": "registro@17|sgc:fila@14"},
        "janela_ligado": {"g": "consulta:resolvido@16|quadro:c@12", "a": "registro", "b": "sgc:fila"},
        "noite": {"g": "protetor", "a": "bloqueio", "b": "-"}
    },
    "central7": {
        "papel": {"tv": "filas:calma", "1": "sgc:fila", "2": "telefone:sim@22|telefone:livre@9"},
        "almoco": {"tv": "filas:almoco", "1": "sgc:fila", "2": "telefone:sim"},
        "vpn": {"tv": "filas:vpn", "1": "sgc:vpn", "2": "telefone:sim"},
        "reaberto": {"tv": "filas:calma", "1": "consulta:reaberto@15|sgc:reaberto@14", "2": "telefone:sim@22|telefone:livre@9"}
    }
}

# O que se lê de longe nestas telas (painel da central e monitor da frente) é escrito pelo jogo, para ter tradução.
# O telas_quadros.cjs diz onde fica cada frase. O resto é textura: riscos no lugar das palavras.
define RW_TELAS_TEXTOS = [
    _("Filas agora"), _("Geral"), _("Senha"), _("E-mail"), _("14 de 14 posições"), _("7 de 14 posições"), _("VPN em todas"),
    _("Chamado 48213"), _("Carga do histórico"), _("6 passaram"),
]

init python:
    def rw_telas_momento(cena, noite=False):
        """A etapa da história nesta sala. "noite" é a arte da sala à noite, com a equipe já fora."""
        etapas = RW_TELAS_MOMENTOS[cena]
        if noite and cena != "central7" and not telas_etapa.startswith("janela"):
            return "noite"
        return telas_etapa if telas_etapa in etapas else "papel"
