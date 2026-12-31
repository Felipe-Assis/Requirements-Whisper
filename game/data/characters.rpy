# characters.rpy
# -------------------------------
# DEFINIÇÃO DOS PERSONAGENS + MAPEAMENTO DAS IMAGENS
# -------------------------------
# NOME_*/COR_* defines live in data/character_names.rpy.
# Sprite-position transforms live in ui/styles/sprite_transforms.rpy.
# image="<id>" liga o personagem à tag do sprite: o destaque de quem fala
# (ui/styles/fala_destaque.rpy) usa renpy.get_say_image_tag(). Não existe
# imagem "side <id>", então a tela say continua sem side image.

define developer_test = Character(NOME_DEVELOPER_TEST, color=COR_DEVELOPER_TEST, image="developer_test")
define developer_coding = Character(NOME_DEVELOPER_CODING, color=COR_DEVELOPER_CODING, image="developer_coding")
define developer_management = Character(NOME_DEVELOPER_MANAGEMENT, color=COR_DEVELOPER_MANAGEMENT, image="developer_management")
define developer_requirements = Character(NOME_DEVELOPER_REQUIREMENTS, color=COR_DEVELOPER_REQUIREMENTS, image="developer_requirements")

define developer_ai = Character(NOME_DEVELOPER_AI, color=COR_DEVELOPER_AI, image="developer_ai")
define developer_quality = Character(NOME_DEVELOPER_QUALITY, color=COR_DEVELOPER_QUALITY, image="developer_quality")
define developer_project = Character(NOME_DEVELOPER_PROJECT, color=COR_DEVELOPER_PROJECT, image="developer_project")
define developer_security = Character(NOME_DEVELOPER_SECURITY, color=COR_DEVELOPER_SECURITY, image="developer_security")


define npc_roommate = Character("NOME_NPC_ROOMMATE", dynamic=True, color="#8EC07C", image="npc_roommate")

define doutora_1 = Character(NOME_DOUTORA_1, color="#B45F06", image="doutora_1")
define doutora_2 = Character(NOME_DOUTORA_2, color="#4CAF50", image="doutora_2")

# -------------------------------
# MAPEAMENTO DAS IMAGENS
# -------------------------------

image npc_roommate neutral = "images/characters/amigo/neutral.png"

# --- doutora ---
image doutora_1 portrait = "images/characters/doutora_1/portrait.png"
image doutora_1 neutral = "images/characters/doutora_1/neutral.png"
image doutora_1 serious = "images/characters/doutora_1/serious.png"
image doutora_1 thinking = "images/characters/doutora_1/thinking.png"
image doutora_1 positive = "images/characters/doutora_1/positive.png"

# --- doutora_2 ---
image doutora_2 portrait = "images/characters/doutora_2/portrait.png"
image doutora_2 neutral = "images/characters/doutora_2/neutral.png"
image doutora_2 serious = "images/characters/doutora_2/serious.png"
image doutora_2 thinking = "images/characters/doutora_2/thinking.png"
image doutora_2 positive = "images/characters/doutora_2/positive.png"



# --- developer_ai ---
image developer_ai portrait = "images/characters/developer_ai/portrait.png"
image developer_ai concentrated = "images/characters/developer_ai/concentrated.png"
image developer_ai positive = "images/characters/developer_ai/positive.png"
image developer_ai thinking = "images/characters/developer_ai/thinking.png"
# alias (atributo sem arte própria)
image developer_ai enthusiastic = "images/characters/developer_ai/positive.png"

# --- developer_coding---
image developer_coding portrait = "images/characters/developer_coding/portrait.png"
image developer_coding neutral = "images/characters/developer_coding/neutral.png"
image developer_coding positive = "images/characters/developer_coding/neutral.png"
image developer_coding serious = "images/characters/developer_coding/serious.png"
image developer_coding thinking = "images/characters/developer_coding/thinking.png"

# --- developer_management---
image developer_management portrait = "images/characters/developer_management/portrait.png"
image developer_management serious = "images/characters/developer_management/serious.png"
image developer_management thinking = "images/characters/developer_management/thinking.png"
# alias (atributo sem arte própria)
image developer_management positive = "images/evolucao/figurinos/developer_management_base_positive.png"
image developer_management enthusiastic = "images/evolucao/figurinos/developer_management_base_positive.png"

# --- developer_project---
image developer_project portrait = "images/characters/developer_project/portrait.png"
image developer_project confident = "images/characters/developer_project/confident.png"
image developer_project neutral = "images/characters/developer_project/confident.png"
image developer_project serious = "images/characters/developer_project/serious.png"
image developer_project thinking = "images/characters/developer_project/thinking.png"
# alias (atributo sem arte própria)
image developer_project positive = "images/characters/developer_project/confident.png"

# --- developer_quality ---
image developer_quality portrait = "images/characters/developer_quality/portrait.png"
image developer_quality positive = "images/characters/developer_quality/positive.png"
image developer_quality serious = "images/characters/developer_quality/serious.png"
image developer_quality thinking = "images/characters/developer_quality/thinking.png"
# alias (atributo sem arte própria)
image developer_quality enthusiastic = "images/characters/developer_quality/positive.png"

# --- developer_requirements---
image developer_requirements portrait = "images/characters/developer_requirements/portrait.png"
image developer_requirements enthusiastic = "images/characters/developer_requirements/enthusiastic.png"
image developer_requirements positive = "images/characters/developer_requirements/enthusiastic.png"
image developer_requirements neutral = "images/characters/developer_requirements/neutral.png"
image developer_requirements recepcao = "images/characters/developer_requirements/recepcao.png"
image developer_requirements serious = "images/characters/developer_requirements/serious.png"
image developer_requirements thinking = "images/characters/developer_requirements/thinking.png"

# --- developer_security ---
image developer_security portrait = "images/characters/developer_security/portrait.png"
image developer_security serious = "images/characters/developer_security/serious.png"
image developer_security thinking = "images/characters/developer_security/thinking.png"
# alias (atributo sem arte própria)
image developer_security enthusiastic = "images/evolucao/figurinos/developer_security_base_positive.png"

# --- developer_test --
image developer_test portrait = "images/characters/developer_test/portrait.png"
image developer_test confident = "images/characters/developer_test/confident.png"
image developer_test positive = "images/characters/developer_test/confident.png"
image developer_test enthusiastic = "images/characters/developer_test/enthusiastic.png"
image developer_test serious = "images/characters/developer_test/serious.png"
image developer_test thinking = "images/characters/developer_test/thinking.png"

# -------------------------------
# PERSONAGENS DAS ROTAS STARTUP (st_*) E CORPORATIVO (co_*)
# -------------------------------
# A arte final ainda não chegou: os PNGs atuais são placeholders listados em
# docs/rotas/placeholders.txt. Equipe tem neutral/thinking/serious; stakeholders
# têm neutral/thinking. Os atributos extras são aliases para as cenas poderem
# usar o mesmo vocabulário da rota saúde.

define st_mentora = Character(NOME_ST_MENTORA, color=COR_ST_MENTORA, image="st_mentora")
define st_techlead = Character(NOME_ST_TECHLEAD, color=COR_ST_TECHLEAD, image="st_techlead")
define st_mobile = Character(NOME_ST_MOBILE, color=COR_ST_MOBILE, image="st_mobile")
define st_qualidade = Character(NOME_ST_QUALIDADE, color=COR_ST_QUALIDADE, image="st_qualidade")
define st_ceo = Character(NOME_ST_CEO, color=COR_ST_CEO, image="st_ceo")
define st_estudante = Character(NOME_ST_ESTUDANTE, color=COR_ST_ESTUDANTE, image="st_estudante")
define co_mentora = Character(NOME_CO_MENTORA, color=COR_CO_MENTORA, image="co_mentora")
define co_legado = Character(NOME_CO_LEGADO, color=COR_CO_LEGADO, image="co_legado")
define co_dev = Character(NOME_CO_DEV, color=COR_CO_DEV, image="co_dev")
define co_qualidade = Character(NOME_CO_QUALIDADE, color=COR_CO_QUALIDADE, image="co_qualidade")
define co_supervisora = Character(NOME_CO_SUPERVISORA, color=COR_CO_SUPERVISORA, image="co_supervisora")
define co_solicitante = Character(NOME_CO_SOLICITANTE, color=COR_CO_SOLICITANTE, image="co_solicitante")

# --- st_mentora ---
image st_mentora portrait = "images/characters/st_mentora/portrait.png"
image st_mentora neutral = "images/characters/st_mentora/neutral.png"
image st_mentora thinking = "images/characters/st_mentora/thinking.png"
image st_mentora serious = "images/characters/st_mentora/serious.png"
# aliases (atributos sem arte própria)
image st_mentora positive = "images/characters/st_mentora/neutral.png"
image st_mentora enthusiastic = "images/characters/st_mentora/neutral.png"
image st_mentora confident = "images/characters/st_mentora/neutral.png"
image st_mentora concentrated = "images/characters/st_mentora/neutral.png"

# --- st_techlead ---
image st_techlead portrait = "images/characters/st_techlead/portrait.png"
image st_techlead neutral = "images/characters/st_techlead/neutral.png"
image st_techlead thinking = "images/characters/st_techlead/thinking.png"
image st_techlead serious = "images/characters/st_techlead/serious.png"
# aliases (atributos sem arte própria)
image st_techlead positive = "images/characters/st_techlead/neutral.png"
image st_techlead enthusiastic = "images/characters/st_techlead/neutral.png"
image st_techlead confident = "images/characters/st_techlead/neutral.png"
image st_techlead concentrated = "images/characters/st_techlead/neutral.png"

# --- st_mobile ---
image st_mobile portrait = "images/characters/st_mobile/portrait.png"
image st_mobile neutral = "images/characters/st_mobile/neutral.png"
image st_mobile thinking = "images/characters/st_mobile/thinking.png"
image st_mobile serious = "images/characters/st_mobile/serious.png"
# aliases (atributos sem arte própria)
image st_mobile positive = "images/characters/st_mobile/neutral.png"
image st_mobile enthusiastic = "images/characters/st_mobile/neutral.png"
image st_mobile confident = "images/characters/st_mobile/neutral.png"
image st_mobile concentrated = "images/characters/st_mobile/neutral.png"

# --- st_qualidade ---
image st_qualidade portrait = "images/evolucao/harmonizacao/lorena_portrait.png"
image st_qualidade neutral = "images/evolucao/harmonizacao/lorena_original_neutral.png"
image st_qualidade thinking = "images/evolucao/harmonizacao/lorena_original_thinking.png"
image st_qualidade serious = "images/evolucao/harmonizacao/lorena_original_serious.png"
# aliases (atributos sem arte própria)
image st_qualidade positive = "images/evolucao/harmonizacao/lorena_original_positive.png"
image st_qualidade enthusiastic = "images/evolucao/harmonizacao/lorena_original_positive.png"
image st_qualidade confident = "images/evolucao/harmonizacao/lorena_original_neutral.png"
image st_qualidade concentrated = "images/evolucao/harmonizacao/lorena_original_neutral.png"

# --- st_ceo ---
image st_ceo portrait = "images/characters/st_ceo/portrait.png"
image st_ceo neutral = "images/characters/st_ceo/neutral.png"
image st_ceo thinking = "images/characters/st_ceo/thinking.png"
# aliases (atributos sem arte própria)
image st_ceo positive = "images/evolucao/figurinos/st_ceo_base_positive.png"
image st_ceo enthusiastic = "images/characters/st_ceo/neutral.png"
image st_ceo confident = "images/characters/st_ceo/neutral.png"
image st_ceo concentrated = "images/characters/st_ceo/neutral.png"
image st_ceo serious = "images/characters/st_ceo/thinking.png"

# --- st_estudante ---
image st_estudante portrait = "images/evolucao/harmonizacao/bia_portrait.png"
image st_estudante neutral = "images/evolucao/harmonizacao/bia_base_neutral.png"
image st_estudante thinking = "images/evolucao/harmonizacao/bia_base_thinking.png"
# aliases (atributos sem arte própria)
image st_estudante positive = "images/evolucao/harmonizacao/bia_base_positive.png"
image st_estudante enthusiastic = "images/evolucao/harmonizacao/bia_base_positive.png"
image st_estudante confident = "images/evolucao/harmonizacao/bia_base_neutral.png"
image st_estudante concentrated = "images/evolucao/harmonizacao/bia_base_neutral.png"
image st_estudante serious = "images/evolucao/harmonizacao/bia_base_thinking.png"

# --- co_mentora ---
image co_mentora portrait = "images/characters/co_mentora/portrait.png"
image co_mentora neutral = "images/characters/co_mentora/neutral.png"
image co_mentora thinking = "images/characters/co_mentora/thinking.png"
image co_mentora serious = "images/characters/co_mentora/serious.png"
# aliases (atributos sem arte própria)
image co_mentora positive = "images/characters/co_mentora/neutral.png"
image co_mentora enthusiastic = "images/characters/co_mentora/neutral.png"
image co_mentora confident = "images/characters/co_mentora/neutral.png"
image co_mentora concentrated = "images/characters/co_mentora/neutral.png"

# --- co_legado ---
image co_legado portrait = "images/characters/co_legado/portrait.png"
image co_legado neutral = "images/characters/co_legado/neutral.png"
image co_legado thinking = "images/characters/co_legado/thinking.png"
image co_legado serious = "images/characters/co_legado/serious.png"
# aliases (atributos sem arte própria)
image co_legado positive = "images/characters/co_legado/neutral.png"
image co_legado enthusiastic = "images/characters/co_legado/neutral.png"
image co_legado confident = "images/characters/co_legado/neutral.png"
image co_legado concentrated = "images/characters/co_legado/neutral.png"

# --- co_dev ---
image co_dev portrait = "images/characters/co_dev/portrait.png"
image co_dev neutral = "images/characters/co_dev/neutral.png"
image co_dev thinking = "images/characters/co_dev/thinking.png"
image co_dev serious = "images/characters/co_dev/serious.png"
# aliases (atributos sem arte própria)
image co_dev positive = "images/characters/co_dev/neutral.png"
image co_dev enthusiastic = "images/characters/co_dev/neutral.png"
image co_dev confident = "images/characters/co_dev/neutral.png"
image co_dev concentrated = "images/characters/co_dev/neutral.png"

# --- co_qualidade ---
image co_qualidade portrait = "images/characters/co_qualidade/portrait.png"
image co_qualidade neutral = "images/characters/co_qualidade/neutral.png"
image co_qualidade thinking = "images/characters/co_qualidade/thinking.png"
image co_qualidade serious = "images/characters/co_qualidade/serious.png"
# aliases (atributos sem arte própria)
image co_qualidade positive = "images/characters/co_qualidade/neutral.png"
image co_qualidade enthusiastic = "images/characters/co_qualidade/neutral.png"
image co_qualidade confident = "images/characters/co_qualidade/neutral.png"
image co_qualidade concentrated = "images/characters/co_qualidade/neutral.png"

# --- co_supervisora ---
image co_supervisora portrait = "images/characters/co_supervisora/portrait.png"
image co_supervisora neutral = "images/characters/co_supervisora/neutral.png"
image co_supervisora thinking = "images/characters/co_supervisora/thinking.png"
# aliases (atributos sem arte própria)
image co_supervisora positive = "images/characters/co_supervisora/neutral.png"
image co_supervisora enthusiastic = "images/characters/co_supervisora/neutral.png"
image co_supervisora confident = "images/characters/co_supervisora/neutral.png"
image co_supervisora concentrated = "images/characters/co_supervisora/neutral.png"
image co_supervisora serious = "images/characters/co_supervisora/thinking.png"

# --- co_solicitante ---
image co_solicitante portrait = "images/characters/co_solicitante/portrait.png"
image co_solicitante neutral = "images/characters/co_solicitante/neutral.png"
image co_solicitante thinking = "images/characters/co_solicitante/thinking.png"
# aliases (atributos sem arte própria)
image co_solicitante positive = "images/characters/co_solicitante/neutral.png"
image co_solicitante enthusiastic = "images/characters/co_solicitante/neutral.png"
image co_solicitante confident = "images/characters/co_solicitante/neutral.png"
image co_solicitante concentrated = "images/characters/co_solicitante/neutral.png"
image co_solicitante serious = "images/characters/co_solicitante/thinking.png"

# Pessoas sem contato próprio: a tag permite destacar quem fala.
define saude_npc_recepcao = Character(NOME_SAUDE_NPC_RECEPCAO, color="#8FA3B8", image="saude_npc_recepcao")
define saude_npc_ivo = Character(NOME_SAUDE_NPC_IVO, color="#C49A6C", image="saude_npc_ivo")
define saude_npc_celia = Character(NOME_SAUDE_NPC_CELIA, color="#C58DBF", image="saude_npc_celia")
define st_npc_joana = Character(NOME_ST_NPC_JOANA, color="#C9A0FF", image="st_npc_joana")
define st_npc_rayane = Character(NOME_ST_NPC_RAYANE, color="#FFB870", image="st_npc_rayane")
define st_npc_italo = Character(NOME_ST_NPC_ITALO, color="#9FD3C7", image="st_npc_italo")
# Só voz, num áudio encaminhado pela Bia (st_15): sem retrato nem contato.
define st_claire = Character(_("Claire"), color="#F2B8A0")

init 5 python:
    NPC_SPRITES_NOVOS = ('saude_npc_recepcao', 'saude_npc_ivo', 'saude_npc_celia', 'st_npc_joana', 'st_npc_rayane', 'st_npc_italo')

image saude_npc_recepcao neutral = "images/characters/saude_npc_recepcao/neutral.png"
image saude_npc_recepcao thinking = "images/characters/saude_npc_recepcao/thinking.png"
image saude_npc_recepcao positive = "images/characters/saude_npc_recepcao/positive.png"
image saude_npc_ivo neutral = "images/characters/saude_npc_ivo/neutral.png"
image saude_npc_ivo thinking = "images/characters/saude_npc_ivo/thinking.png"
image saude_npc_ivo positive = "images/characters/saude_npc_ivo/positive.png"
image saude_npc_celia neutral = "images/characters/saude_npc_celia/neutral.png"
image saude_npc_celia thinking = "images/characters/saude_npc_celia/thinking.png"
image saude_npc_celia positive = "images/characters/saude_npc_celia/positive.png"
image st_npc_joana neutral = "images/characters/st_npc_joana/neutral.png"
image st_npc_joana thinking = "images/characters/st_npc_joana/thinking.png"
image st_npc_joana positive = "images/characters/st_npc_joana/positive.png"
image st_npc_rayane neutral = "images/characters/st_npc_rayane/neutral.png"
image st_npc_rayane thinking = "images/characters/st_npc_rayane/thinking.png"
image st_npc_rayane positive = "images/characters/st_npc_rayane/positive.png"
image st_npc_italo neutral = "images/characters/st_npc_italo/neutral.png"
image st_npc_italo thinking = "images/characters/st_npc_italo/thinking.png"
image st_npc_italo positive = "images/characters/st_npc_italo/positive.png"

# --- Poses dos favores e encontros com Joice ---
# As de Bento não têm nome próprio: ele aparece como favor_pessoa, pelo arquivo
# (g2_bento("guia_neutral"), g2_bento("telefone")).
image favor_guto mesa_thinking = "images/characters/favor_guto/mesa_thinking.png"
image favor_guto mesa_positive = "images/characters/favor_guto/mesa_positive.png"
image copa_danilo camisa_maos = "images/characters/copa_danilo/camisa_maos.png"
image copa_danilo camisa23_neutral = "images/characters/copa_danilo/camisa23_neutral.png"
image copa_danilo camisa23_positive = "images/characters/copa_danilo/camisa23_positive.png"
image developer_coding bracos_cruzados = "images/characters/developer_coding/bracos_cruzados.png"
image developer_coding panela = "images/characters/developer_coding/panela.png"
image st_ceo caderno_neutral = "images/characters/st_ceo/caderno_neutral.png"
image st_ceo caderno_thinking = "images/characters/st_ceo/caderno_thinking.png"
image joice fita_neutral = "images/characters/joice/fita_neutral.png"
image joice colher_thinking = "images/characters/joice/colher_thinking.png"
