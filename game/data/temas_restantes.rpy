# temas_restantes.rpy
# Poses e textos das cenas "Catorze resumos" (scene_17b) e "Programei em duas noites" (st_16b),
# do cartaz da sopa e dos cinco momentos curtos.

image developer_ai serious = "images/characters/developer_ai/serious.png"
image developer_ai mesa serious = "images/characters/developer_ai/mesa_serious.png"
image st_ceo notebook = "images/characters/st_ceo/notebook.png"
image st_ceo notebook_serio = "images/characters/st_ceo/notebook_serio.png"
image npc_roommate portrait = "images/characters/amigo/portrait.png"
image favor_guto portrait = "images/characters/favor_guto/portrait.png"
image npc_roommate celular = "images/characters/amigo/celular.png"

# Tela "Antes de escolher". Só aqui aparecem nomes de produto: se um mudar, troca-se esta linha.
# Sem logotipo, preço, versão nem comparação de qualidade. Revisado em 23/12/2026 nas páginas das
# próprias empresas (OpenAI, Anthropic e Google, sobre uso de dados) e na definição de IA de código
# aberto da OSI. Conferir de novo antes de cada versão publicada do jogo.
define IA_SERVICOS = _("ChatGPT (OpenAI), Claude (Anthropic) e Gemini (Google)")
define IA_ABERTOS = _("Modelo aberto, numa máquina sua")
define IA_PERGUNTAS = [
    (_("Para onde vai o texto?"),
     _("Para a empresa. O que ela pode fazer com ele depende da conta e do contrato. Conta pessoal e conta contratada podem ter regras diferentes."),
     _("Fica na sua máquina, se ela estiver bem cuidada.")),
    (_("Quem mantém funcionando?"),
     _("A empresa. Ela também pode mudar ou desligar o modelo."),
     _("Você: máquina, acesso e atualização.")),
    (_("Quem paga, e pelo quê?"),
     _("Você paga assinatura ou uso. De graça ou paga, leia o que ela faz com o texto."),
     _("Você paga máquina, energia e o tempo de quem cuida.")),
    (_("Posso usar para isto?"),
     _("Leia os termos de uso."),
     _("Leia a licença. “Aberto” não quer dizer sempre a mesma coisa.")),
    (_("Quem confere a resposta?"),
     _("Você."),
     _("Você."))]
