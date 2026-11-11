"""Ligações propostas para cenários; este JSON não executa áudio no jogo."""
import json
from pathlib import Path
import re
from build_jobs import MUSIC, AMBIENCE

ROOT = Path(__file__).resolve().parents[2]


def build_bindings():
    bindings = []
    for line in (ROOT / 'docs/design/audio-inventario.md').read_text(encoding='utf-8').splitlines():
        if not line.startswith('| `bg '):
            continue
        cols = [c.strip() for c in line.strip('|').split('|')]
        alias = cols[0].strip('`')
        families = re.findall(r'`([^`]+)`', cols[1])
        music = re.match(r'\w+', families[0])[0] if families else None
        ambience = families[1] if len(families) > 1 else music
        layers = []
        route_music = {}
        if alias.startswith('bg sala_reunioes_'):
            music, ambience = None, 'cab'
            route_music = {route: f'entrega/music/{family}.ogg' for route, family in
                           [('saude', 'saude_escritorio'), ('startup', 'startup'), ('corporativo', 'cab')]}
        if alias.startswith('bg favor_cine_sala_escura'):
            music, ambience = None, 'cineclube'
            layers.append({'path': 'entrega/ambience/projector_loop.ogg',
                           'condition': 'projecao_ativa confirmada pelo roteiro'})
        if alias.startswith('bg startup_sala_vidro'):
            ambience = 'startup_vidro'
        elif alias.startswith('bg startup_coworking_noite'):
            ambience = 'startup_noite'
        elif alias == 'bg central_atendimento_noite':
            ambience = 'corporativo_noite'
        elif alias == 'bg escritorio_interior_noite':
            ambience = 'escritorio_noite'
        elif alias == 'bg joice_casa_noite':
            music, ambience = 'joice_noite', 'casa_noite'
        elif alias == 'bg joice_casa_chuva':
            music = 'joice_chuva'
            layers.append({'path': 'entrega/ambience/chuva_janela.ogg',
                           'condition': 'chuva presente na cena'})
        elif alias == 'bg favor_jardim_joice_chuva':
            layers.append({'path': 'entrega/ambience/chuva_abrigo.ogg',
                           'condition': 'chuva presente no roteiro; luz nublada sozinha não ativa chuva'})
        elif alias == 'bg quarto_noite':
            music, ambience = 'casa_noite', 'casa_noite'
        elif alias == 'bg transito_noite' or alias == 'bg empresa_exterior_noite':
            ambience = 'cidade_noite'
        if music is not None and music not in MUSIC:
            raise ValueError(f'Família musical desconhecida: {alias}: {music}')
        if ambience not in AMBIENCE:
            raise ValueError(f'Ambiente desconhecido: {alias}: {ambience}')
        bindings.append({'alias': alias,
                         'music': f'entrega/music/{music}.ogg' if music else None,
                         'ambience': f'entrega/ambience/{ambience}.ogg',
                         'conditional_layers': layers, 'runtime_integrated': False,
                         'music_by_confirmed_route': route_music,
                         'note': cols[1]})
    return bindings


if __name__ == '__main__':
    path = ROOT / 'docs/design/audio-ligacoes-cenarios.json'
    path.write_text(json.dumps(build_bindings(), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(len(build_bindings()), 'cenários com ligações propostas')
