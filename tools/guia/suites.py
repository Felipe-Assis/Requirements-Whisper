"""Tira os prints avulsos do guia ("suites/nome.png") rodando as suítes de teste do jogo.

    python tools/guia/suites.py --capturas X:/dev-tmp/requirements-whisper/guia/capturas --vez <vez.sh>

Copia game/ para uma pasta descartável, roda uma suíte por vez (ou duas, com --paralelos 2) e põe
cada print em <capturas>/suites/ com o nome que a curadoria usa. Suíte já completa não roda de novo.
--lista mostra de onde vem cada print, sem abrir o jogo.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import re
import shutil
import subprocess

AQUI = Path(__file__).parent
RAIZ = AQUI.parents[1]
SDK = Path(r"C:\Program Files (x86)\renpy-8.5.3-sdk")
BASH = r"C:\Program Files\Git\bin\bash.exe"  # o bash do PATH pode ser o do WSL

# suíte ou suíte::caso: prints que ela grava. "nome" quando é igual no guia; "guia=arquivo" quando muda.
SUITES = {
    "guia_titulo": "titulo titulo_foco titulo_album",
    "guia_celular": "celular_pe celular_texto",
    "celular_pe::preferencia": "prefs_celular=pe_preferencias",
    "guia_fotos": "quarto_contraplano sair_confirmar ladeira_largo favor_robo_vista idioma_ingles equipe_tira equipe_junta equipe_escolhida equipe_mural",
    "temas_restantes": "cartaz_2_inicio cartaz_3_montado cartaz_5_cozinha celular_2_vinicius celular_3_davi_ve_tudo celular_5_pronto "
                       "fio_3_tapada fio_6_ligado fio_8_resumo momento_1_mangas momento_2_rafa momento_3_pudim_b momento_5_aviso",
    "temas_ataque": "porta_1_ordem=porta_2_inicio",
    "pagina_joice": "pagina_bilhetes pagina_olhos pagina_sombra",
    "abertura_joice": "joice_abertura=joice_mensagem_abertura",
    "namoro::convite_pelo_celular": "nm_chat_marcado nm_chat_pode nm_convite",
    "namoro::celular_de_quem_namora": "nm_contatos",
    "namoro::momentos_de_casal": "nm_casal_saude_bom_dia nm_casal_saude_rafa",
    "namoro_lugares::do_lugar_ao_sim": "nm_atividade_orla nm_onibus_orla nm_deixa_orla nm_ligacao_menu_orla nm_onibus=nm_onibus_praca nm_beijo=nm_beijo_praca",
    "joice_tintas::mistura_com_o_mouse_e_responde": "ti_cor_maior ti_mensagem ti_tigela ti_tigela_maior",
    "looks_do_encontro::da_chegada_ao_beijo": "lk_lembranca_amarelo lk_lembranca_azul lk_lembranca_marrom lk_lembranca_preto lk_lembranca_rosa lk_lembranca_vermelho",
    "finais_telas::desfecho_e_quadros": "fin_saude_cheio_1 fin_saude_cheio_2 fin_saude_cheio_3 fin_saude_cheio_4 fin_saude_cheio_6 fin_saude_cheio_album fin_saude_cheio_cena",
    "jogos_convivencia": "joice-1-convite-True joice-3-apagao joice-4-vela joice-5-desenho lanterna-1-comeco-False lanterna-3-fosforos-False "
                         "tapa-1-comeco-False tapa-3-bilhete-False tapa-7-fim-False",
    "jogos_ludicos": "lampada_2_testa lampada_3_achou lampada_7_fim sombra_10_ademar sombra_1_abre sombra_8_banca_pronta",
    "dispositivos_capturas::abertura": "portal_lista vagas_comparar=portal_comparar",
    "evo_notebook::paginas_nas_tres_rotas_com_texto_maior": "notebook_registros=startup_registros",
    "inspecao_integracao::objetos_do_quarto": "quarto_notebook quarto_celular",
    "catalogo_interacoes_capturas::agenda_reserva_sem_presenca": "agenda_disponivel=catalogo_agenda_disponivel",
    "catalogo_extras_capturas::universidade_aula_saude": "universidade_interacao_saude",
    "catalogo_extras_capturas::campeonato_formulario": "campeonato_formulario_entrada",
    "catalogo_extras_capturas::cinema_sessao_completa": "cinema_quadro_primeiro",
    "catalogo_extras_capturas::prova_questoes": "prova_questao_1_entrada",
    "evo_final::joice_no_banco_da_praca": "final_joice_2=final_joice_namoro",
    "evo_final::j04_caso_inteiro": "final_bia=j04_saude_5regra",
    "evo_final.noite::h05_do_filme_ao_coracao": "final_curta=h05_saude_2filme final_mural=h05_saude_6parede",
    "evo_final.noite::h08_caneca_e_bilhete": "final_bilhete=h08_saude_bilhete",
    "evo_final.noite::j14_dias_depois": "final_mesa=j14_saude_1conversa",
    "evo_partidas": "salvos_automaticos=carregar_auto partida_parei=parei partida_carregar=carregar partida_salvar=salvar partida_tres_dias=parei_72h_st_mentora",
    "evo_preferencias::paginas_cabem_sem_rolagem": "prefs_texto prefs_som prefs_imagem",
    "evo_telas::palavra_abre_guarda_e_nao_avanca": "palavra_fala=termo_fala palavra_aberta=termo_aberto",
    "evo_caixa": "so_texto=caixa_so_texto",
    "evo_celular::inicio_capturas": "celular_inicio=celular_inicio_startup celular_arrumar=celular_arrumar_startup celular_avisos=celular_avisos_startup",
    "evo_celular::papel_de_parede_e_save": "celular_papel",
    "evo_celular::papo_e_contatos": "celular_papo=papo_lista_startup",
    "evo_celular::primeira_conversa": "celular_assunto=primeira_developer_requirements_antes",
    "evo_celular::agenda_e_notas": "celular_agenda=agenda_startup celular_notas=notas_startup",
    "evo_celular::mapa_no_trabalho": "celular_mapa=mapa_celular_startup",
    "evo_curtir::teclado_e_dois_aparelhos": "celular_curtir=davi_depois",
    "evo_mensagens::foto_da_camera_no_papo": "celular_foto=foto_no_papo",
    "evo_mensagens::ler_agora": "recado_aviso recado_conversa",
    "evo_ligacoes::vo_no_papo": "recado_vo=papo_vo_s2_startup0",
    "evo_ligacoes::atender_em_todas": "ligacao_toca=toca_lorena_s4_startup ligacao_faixa=faixa_lorena_s4_startup",
    "evo_ligacoes::recentes_e_ligar_de_volta": "ligacao_recentes=recentes_vo",
    "evo_ligacoes::cozinha_granago": "vaga_granago=rafa_app_saude",
    "evo_ligacoes::cozinha_startup": "vaga_byebyefumo vaga_compasso",
    "evo_notebook::mesa_abre_primeiro_e_reabre_onde_estava": "notebook_mesa=mesa",
    "evo_notebook::frases_guardadas_com_nota": "notebook_palavras=frases",
    "evo_notebook::excecao_so_aparece_depois_de_encontrada": "notebook_excecao=excecao_depois",
    "evo_camera::salvar_voltar_e_recomecar": "camera_visor=2-visor camera_legenda=3-legenda",
    "evo_camera::limite": "camera_album=4-album",
    "evo_camera::app": "camera_mostrar=5-mostrar",
    "evo_aplicativos::copa_no_celular": "app_copa=copa_celular_s3",
    "evo_aplicativos::contas_no_celular_lanca_valor": "app_contas=contas_celular_s4",
    "evo_aplicativos::portal_do_aluno": "app_portal=portal_aulas_celular",
    "evo_aplicativos::joice_nas_quatro_fases": "app_joice=joice_s8_celular",
    "evo_aplicativos::tocador_por_musica": "app_tocador=tocador_lista",
    "evo_aplicativos::wiki_cresce_com_a_historia": "app_wiki=wiki_historico_notebook",
    "evo_produtos_capturas::doze": "produto_granago=startup1 produto_byebyefumo=saude1 produto_compasso=corporativo1",
    "evo_produtos_capturas::outras": "produto_sgc=sgc_semana2",
    "evo_jogos_capturas_frescobol": "jogo_app=app jogo_frescobol=frescobol-sol jogo_bola=frescobol-9s jogo_recordes=frescobol-recordes",
    "evo_jogos_capturas_pombo": "jogo_pombo=pombo-6s",
    "evo_jogos_capturas_louca": "jogo_louca=louca-7",
    "evo_robo::capturas": "robo_sala=sala_abre robo_escolhe=sala_escolhe robo_largo=largo_amarelinha robo_fim=largo_fim",
    "evo_voltas::brincadeiras": "ladeira_tres=volta_1 ladeira_placar=placar ladeira_pombo=pombo",
    "evo_ladeira::capturas": "favor_robo_sala=cena_sala favor_robo_largo=cena_escada favor_robo_janela=cena_janela "
                            "favor_robo_laje=cena_laje favor_robo_pingo=cena_chao favor_robo_mural=cena_mural",
    "evo_gente::encontro_novo": "encontro_ademar=evo_gente_ademar_padaria_2 encontro_rafa=evo_gente_rafa_padaria_2",
    "evo_gente::caminho_cena": "encontro_caminho=evo_gente_caminho_dora",
    "evo_gente::pedido": "sabado_pedido=evo_gente_pedido",
    "evo_gente::placar": "sabado_placar=evo_gente_placar_2",
    "evo_gente::jogo_com_movimento": "sabado_bola=evo_gente_mov_passe_1 sabado_cartao=evo_gente_mov_cartao_2",
    "evo_mar::vestido": "areia_menu=menu-amizade areia_onda=vestido-amizade",
    "evo_bancadas.compasso::regua_e_convite": "bancada_limite=limite_2_virou",
    "evo_bancadas.granago::versao_anterior_mostra_a_perda_na_abertura": "bancada_exclusao=granago_3_cancelou",
    "teste_animado": "teste_palpite=ta_1_palpite teste_mostra=ta_2_mostra teste_fazer=ta_4_fazer teste_decide=ta_5_decidiu",
    "voz_cena::opcoes": "voz_som",
    "voz_cena::corte_e_mixagem": "voz_fala",
    "ultima_imagem::cartao": "semana_imagem=ultima_imagem_scene_15_aniversario_surpresa",
}

# Cada suíte grava onde a sua variável manda; aqui todas apontam para a mesma pasta.
PASTAS = "RW_INSPECAO_DIR RW_ROBO_DIR RW_MAR_PROVAS RW_CONVIVIO_DIR RW_JOGOS_DIR".split()
# Nestas, o aviso de conquista ou de amizade ficaria por cima da cena (fotos_guia.rpy tira).
SEM_AVISOS = ("evo_ladeira::capturas", "ultima_imagem::cartao")
LIGAR = "RW_CONVIVIO_CAPTURAS RW_JOGOS_CAPTURAS RW_FINAIS_CAPTURA RW_NAMORO_CAPTURA".split()


def pares(suite):
    """nome no guia -> arquivo que a suíte grava"""
    return {p.split("=")[0]: p.split("=")[-1] for p in SUITES[suite].split()}


def pedidos():
    """Os prints "suites/..." que a curadoria usa hoje."""
    return set(re.findall(r'"suites/([^"]+)\.png"', "".join(f.read_text(encoding="utf-8") for f in (AQUI / "curadoria").glob("*.json"))))


def rodar(suite, projeto, base, destino, vez, limite):
    nomes = pares(suite)
    if all((destino / f"{n}.png").exists() for n in nomes):
        return suite, "já pronta", []
    trabalho = base / suite.replace("::", ".")
    trabalho.mkdir(parents=True, exist_ok=True)
    perfil = trabalho / "perfil"
    perfil.mkdir(exist_ok=True)
    ambiente = dict(os.environ, RENPY_PATH_TO_SAVES=str(perfil), SDL_AUDIODRIVER="dummy", RW_INSPECAO_FASE="atual",
                    **{v: trabalho.as_posix() for v in PASTAS}, **{v: "1" for v in LIGAR})
    if suite in SEM_AVISOS:
        ambiente["RW_GUIA_SEM_AVISOS"] = "1"
    if suite in ("guia_celular", "celular_pe::preferencia"):
        ambiente.update(RW_CELULAR="1", RENPY_VARIANT="phone small touch mobile web")
    comando = [str(SDK / "lib/py3-windows-x86_64/python.exe"), str(SDK / "renpy.py"), str(projeto), "test", suite,
               "--savedir", str(perfil), "--overwrite-screenshots"]
    if vez:
        comando = [BASH, str(vez)] + comando
    with open(trabalho / "saida.txt", "a", encoding="utf-8") as saida:
        codigo = 75  # a fila responde 75 quando a vez não chegou: o mesmo comando volta ao mesmo lugar
        while codigo == 75:
            try:
                codigo = subprocess.run(comando, cwd=projeto, env=ambiente, stdin=subprocess.DEVNULL, stdout=saida,
                                        stderr=subprocess.STDOUT, timeout=limite, creationflags=subprocess.CREATE_NO_WINDOW).returncode
            except subprocess.TimeoutExpired:
                codigo = "tempo esgotado"
    faltam = []
    for nome, arquivo in nomes.items():
        achados = sorted(trabalho.rglob(f"{arquivo}.png"), key=lambda f: f.stat().st_mtime)
        if achados:
            shutil.copy2(achados[-1], destino / f"{nome}.png")
        else:
            faltam.append(nome)
    return suite, codigo, faltam


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--capturas", type=Path)
    p.add_argument("--suites", default=",".join(SUITES))
    p.add_argument("--paralelos", type=int, default=1)
    p.add_argument("--limite", type=int, default=3600, help="segundos por suíte, contando a espera na fila")
    p.add_argument("--vez", type=Path, help="script que espera a vez de abrir o jogo")
    p.add_argument("--lista", action="store_true")
    a = p.parse_args()
    feitos = [n for s in SUITES for n in pares(s)]
    for nome in sorted(pedidos() - set(feitos)):
        print(f"sem suíte: {nome}")
    for nome in sorted(set(feitos) - pedidos()):
        print(f"fora do guia: {nome}")
    if a.lista:
        for suite in SUITES:
            for nome, arquivo in pares(suite).items():
                print(f"{nome}.png\t{suite}\t{arquivo}.png")
        return 1 if pedidos() - set(feitos) else 0
    if not a.capturas or a.capturas.resolve().is_relative_to(RAIZ):
        raise SystemExit("Use --capturas com uma pasta fora do repositório.")
    base, destino = a.capturas / "_suites", a.capturas / "suites"
    projeto = base / "_projeto"
    destino.mkdir(parents=True, exist_ok=True)
    if not projeto.exists():
        shutil.copytree(RAIZ / "game", projeto / "game", ignore=shutil.ignore_patterns("saves", "__pycache__", "_deprecated"))
        # Um arquivo no lugar da pasta: o motor desiste dela, e as suítes em paralelo não disputam as preferências.
        (projeto / "game/saves").touch()
    shutil.copy2(AQUI / "fotos_guia.rpy", projeto / "game/tests/fotos_guia.rpy")
    ruins = 0
    with ThreadPoolExecutor(a.paralelos) as grupo:
        for suite, codigo, faltam in grupo.map(lambda s: rodar(s, projeto, base, destino, a.vez, a.limite), a.suites.split(",")):
            print(f"{suite}: {codigo}" + (f", faltam {', '.join(faltam)}" if faltam else ""), flush=True)
            ruins += bool(faltam)
    return 1 if ruins else 0


if __name__ == "__main__":
    raise SystemExit(main())
