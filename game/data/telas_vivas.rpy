# telas_vivas.rpy
# -------------------------------
# O QUE OS MONITORES DOS ESCRITÓRIOS MOSTRAM
# -------------------------------
# Quem desenha é RwTelas (ui/styles/telas_vivas.rpy). As medidas das artes e os quadros de cada conteúdo ficam em
# telas_vivas.json e images/movimento/telas, feitos por tools/movimento/telas.py e telas_quadros.cjs.
# Depois de mudar um conteúdo aqui, rode o telas_quadros.cjs: ele lê esta tabela.
#
# "tipo:assunto@segundos|tipo:assunto@segundos". "-" é aparelho desligado, sem luz. "!" no fim: o caso que falha
# (número) ou o que para no meio. A tabela só pode ter texto entre aspas duplas, para o Node também a ler.

define RW_TELAS_MOMENTOS = {
    "saude7": {
        "papel": {"m0": "texto:Requisitos@15|conversa@9", "m1": "planilha:Cronograma", "m2": "texto:Requisitos", "m3": "registro@13|texto:Requisitos@14", "m4": "registro", "m5": "quadro:s", "m6": "planilha:Cronograma", "m7": "conversa@12|texto:Requisitos@14", "m8": "texto:Requisitos@17|quadro:s@12"},
        "codigo": {"m0": "texto:UC1 Cadastro@15|conversa@9", "m1": "planilha:Casos de teste", "m2": "roteiro:inspecao:1@34|texto:Ficha de Fagerström@14", "m3": "bloqueio", "m4": "registro@13|grafico:servidor@19", "m5": "codigo:cadastro", "m6": "planilha:Cronograma", "m7": "codigo:had@14|testes:cadastro@11", "m8": "codigo:cadastro@17|revisao:saude@12"},
        "teste": {"m0": "ficha:x", "m1": "testes:semana7@12|testes:cadastro!4@11", "m2": "roteiro:inspecao:0", "m3": "testes:semana7!2@13|revisao:saude@10", "m4": "progresso:Cópia de segurança@36|registro@9", "m5": "codigo:cadastro@12|testes:cadastro@10", "m6": "quadro:s", "m7": "grafico:carga@17|codigo:had@10", "m8": "ficha:x@15|testes:cadastro!4@12"},
        "trava": {"m0": "conversa", "m1": "testes:carga1000!3@11|pacientes:trava@16", "m2": "roteiro:deploy:4!", "m3": "registro", "m4": "grafico:servidor", "m5": "codigo:lista", "m6": "conversa@14|planilha:Cronograma@10", "m7": "grafico:carga@15|codigo:lista@11", "m8": "pacientes:trava@22|testes:carga1000ok@9"},
        "noite": {"m0": "-", "m1": "testes:semana7@14|protetor@16", "m2": "-", "m3": "bloqueio", "m4": "progresso:Cópia de segurança", "m5": "protetor", "m6": "-", "m7": "-", "m8": "bloqueio"}
    },
    "startup7": {
        "papel": {"a": "desenho", "b": "texto:Plano da semana@15|conversa@11", "c1": "granago:lista", "c2": "granago:carga", "c3": "escura", "h": "quadro:g", "w": "conversa"},
        "codigo": {"a": "desenho", "b": "testes:exclusao!0@7|codigo:exclusao@16|testes:exclusao@8", "c1": "granago:lista", "c2": "granago:pergunta", "c3": "granago:novo", "h": "revisao:granago", "w": "quadro:g"},
        "teste": {"a": "planilha:Casos de teste", "b": "testes:tunel@14|codigo:envio@12", "c1": "granago:tunel", "c2": "granago:tunel", "c3": "granago:novo@13|granago:tunel@17", "h": "grafico:carga", "w": "conversa"},
        "lancamento": {"a": "grafico:cadastros", "b": "registro@14|codigo:envio@9", "c1": "granago:novo", "c2": "granago:pergunta", "c3": "granago:lista", "h": "registro", "w": "conversa@12|quadro:g@12"},
        "noite": {"a": "bloqueio", "b": "escura", "c1": "granago:carga", "c2": "granago:carga", "c3": "escura", "h": "codigo:envio", "w": "video:T,O,D,L"}
    },
    "compasso7": {
        "papel": {"g": "sgc:fila@18|texto:Requisitos@13", "a": "quadro:c@17|texto:Requisitos@13", "b": "sgc:fila@16|conversa@11"},
        "arquitetura": {"g": "arquitetura:c", "a": "texto:Camada de tradução", "b": "sgc:fila@16|conversa@11"},
        "codigo": {"g": "codigo:camada@15|testes:regra72!4@11", "a": "consulta:resolvido", "b": "sgc:fila"},
        "teste": {"g": "testes:regra72@14|codigo:camada@13", "a": "planilha:Casos de teste", "b": "sgc:fila@16|consulta:resolvido@13"},
        "no_ar": {"g": "consulta:resolvido@16|quadro:c@12", "a": "registro", "b": "sgc:fila"},
        "janela": {"g": "progresso:Carga do histórico!", "a": "roteiro:cab:3!", "b": "registro@17|sgc:fila@14"},
        "noite": {"g": "protetor", "a": "bloqueio", "b": "-"}
    },
    "central7": {
        "comum": {"tv": "filas:calma", "1": "sgc:fila", "2": "telefone:sim@22|telefone:livre@9"},
        "almoco": {"tv": "filas:almoco", "1": "sgc:fila", "2": "telefone:sim"},
        "vpn": {"tv": "filas:vpn", "1": "sgc:vpn", "2": "telefone:sim"},
        "no_ar": {"tv": "filas:calma", "1": "consulta:resolvido@15|sgc:fila@14", "2": "telefone:sim@22|telefone:livre@9"}
    }
}

init python:
    def rw_telas_momento(cena):
        """O que a equipe está fazendo agora. Nada aparece na tela antes de a história contar."""
        semana, hora = store.agenda_semana_atual, store.game_hour + store.game_minute / 60.0
        noite = time_period() == "noite"
        if cena == "central7":
            return {4: "almoco", 6: "vpn", 8: "no_ar"}.get(semana, "comum")
        if cena == "compasso7" and semana == 8:
            return "janela" if noite else "no_ar"
        if noite:
            return "noite"
        if cena == "compasso7" and semana == 4:
            return "arquitetura"
        if semana == 8 and hora >= (12 if cena == "startup7" else 13.5):
            return "lancamento" if cena == "startup7" else "trava"
        return "papel" if semana < 6 else "codigo" if semana == 6 else "teste"
