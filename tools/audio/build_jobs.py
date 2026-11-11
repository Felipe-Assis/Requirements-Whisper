"""Converte o plano aprovado em tarefas de produção identificadas."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
OUT = Path("X:/audio-local/producao/requirements-whisper-20261111")
REFERENCE_TEXT = "Ah, certo. Vou conferir isso com você e depois a gente combina como continuar. Se alguma coisa mudar, podemos conversar de novo com calma."

MUSIC = {
    "menu": "Welcoming main theme, warm electric piano and gentle acoustic guitar, intimate Brazilian contemporary visual novel, 82 BPM",
    "casa": "Curious morning at home, electric piano, fingerpicked acoustic guitar, gentle warm bass, 82 BPM",
    "republica": "Friendly shared kitchen, soft rounded bass, restrained organic percussion, acoustic guitar, 88 BPM",
    "cidade": "Light city exploration, airy plucks, warm electric piano, gentle walking pulse, 92 BPM",
    "onibus": "Gentle travel motif, rounded electric piano, soft regular pulse, muted bass, 90 BPM",
    "metro": "Travel motif with light mallet textures and smooth synthesizer, steady restrained rhythm, 92 BPM",
    "campus": "Curious university campus social theme, guitar, warm keys, light percussion, 94 BPM",
    "estudo": "Sparse thoughtful study music, electric piano, delicate plucks, minimal percussion, 74 BPM",
    "refeitorio": "Friendly cafeteria background, acoustic bass, muted guitar, light brushes, 90 BPM",
    "saude_escritorio": "Focused collaborative software team, ByeByeFumo motif, electric piano and restrained organic pulse, 86 BPM",
    "ambulatorio": "Calm respectful clinic conversation, sparse warm piano, soft sustained textures, 72 BPM",
    "startup": "GranaGo team motif, light synthesizer plucks, rounded bass, youthful restrained groove, 102 BPM",
    "terraco": "Airy reflective rooftop variation, light synthesizer and warm keys, relaxed bass, 82 BPM",
    "corporativo": "Compasso team motif, precise soft plucks, dry restrained percussion, regular reassuring groove, 92 BPM",
    "cab": "Quiet decision meeting, sparse plucks and muted keys, mild thoughtful tension, not ominous, 78 BPM",
    "arquivo": "Quiet archive reflection, sparse soft piano, muted wooden plucks, long space between phrases, 70 BPM",
    "servidores": "Very subtle calm electronic drone, warm stable tone, barely audible movement, no alarm, no dramatic suspense",
    "cafe": "Friendly coffee break, warm electric piano, acoustic bass, soft brushes, 88 BPM",
    "orla_parque": "Airy waterfront park theme, fingerpicked guitar, soft synthesizer, relaxed breathing room, 84 BPM",
    "joice": "Warm curious creative character motif, acoustic guitar and electric piano, spaced notes, friendly not romantic, 80 BPM",
    "jardim": "Quiet small garden variation, very sparse guitar harmonics and warm keys, calm intimate mood, 72 BPM",
    "galeria": "Thoughtful small art gallery theme, delicate plucks, mellow electric piano and rounded bass, 84 BPM",
    "feira": "Friendly neighborhood reuse fair, light organic rhythm, warm guitar and bass, 94 BPM",
    "cineclube": "Curious community film club preparation, muted piano and light mallets, small gentle pulse, 84 BPM",
    "varal": "Gentle creative improvisation after rain, delicate electric piano, warm guitar, softly evolving harmony, 78 BPM",
    "academia": "Welcoming accessible movement studio, restrained light pulse, soft bass and warm synth, no aggressive workout sound, 96 BPM",
    "pontes": "Friendly community making workshop, warm wood plucks, guitar and light organic rhythm, respectful everyday mood, 90 BPM",
    "patio_animal": "Calm neighborhood animal courtyard, sparse soft acoustic guitar and warm keys, gentle everyday mood, 76 BPM",
    "casa_noite": "Night home reflection, very sparse electric piano, long warm notes, no percussion, 66 BPM",
    "joice_noite": "Warm creative character motif at night, sparse guitar and electric piano, intimate not romantic, 68 BPM",
    "joice_chuva": "Creative character motif on a rainy afternoon, warm electric piano and soft guitar, quiet space, no rain sound, 74 BPM",
    "campus_noite": "Quiet evening study gathering, warm plucks and soft piano, gentle unhurried pulse, 76 BPM",
}

AMBIENCE = {
    "menu": "Very quiet airy room tone, subtle warm ventilation, no identifiable events",
    "casa": "Quiet bedroom morning, distant urban neighborhood through a closed window, a few distant birds",
    "republica": "Shared residential kitchen room tone, faint distant conversation murmur and soft ventilation, no close clattering",
    "cidade": "Distant daytime city traffic and gentle breeze, steady quiet urban ambience",
    "onibus": "Inside a moving city bus, soft continuous engine rumble and filtered distant traffic, no close voices",
    "metro": "Inside a moving metro train, smooth continuous rail rolling and quiet carriage ventilation, no station announcements",
    "campus": "University courtyard, light wind in trees and distant indistinct students, peaceful daytime ambience",
    "estudo": "Quiet study room with soft ventilation, distant occasional page movement, no clear voices",
    "refeitorio": "University cafeteria distant crowd murmur, subtle distant trays and cutlery, no foreground events",
    "saude_escritorio": "Quiet software office room tone, soft air conditioning and distant subtle keyboard activity",
    "ambulatorio": "Quiet clinic reception room tone, soft ventilation and very distant indistinct movement, no medical alarms",
    "startup": "Small collaborative coworking office, soft room tone, distant indistinct conversation, no phones ringing",
    "terraco": "Rooftop terrace, gentle breeze and distant city below, no strong gusts",
    "corporativo": "Quiet customer support office, steady room ventilation, distant subdued work activity, no ringing phones",
    "cab": "Closed quiet meeting room, gentle ventilation, still room tone, no voices",
    "arquivo": "Quiet paper archive room, soft indoor air tone, very faint distant building ambience",
    "servidores": "Small server room steady soft fans and low electrical hum, no beeps or warning alarms",
    "cafe": "Small cafe distant quiet conversation and faint coffee machine in the background, no close events",
    "orla_parque": "Quiet waterfront park, gentle small waves, wind in leaves, distant city",
    "joice": "Quiet creative home room, distant neighborhood through a window, soft still indoor ambience",
    "jardim": "Small quiet residential garden, leaves moving in light breeze, distant city, no animal calls",
    "galeria": "Small quiet art gallery, subdued room tone and faint distant visitors, no intelligible speech",
    "feira": "Neighborhood outdoor reuse fair, soft distant indistinct voices and footsteps, no shouting or music",
    "cineclube": "Small empty community auditorium room tone, quiet ventilation, no projector yet",
    "varal": "Gentle rain heard from under a covered porch, soft drops outside, steady shelter ambience",
    "academia": "Quiet inclusive exercise studio room tone, distant soft movement, no music or close breathing",
    "pontes": "Residential community courtyard near homes, soft neighborhood life and leaves, no industrial noise",
    "patio_animal": "Calm quiet outdoor animal courtyard, gentle breeze and faint residential ambience, no barking",
    "casa_noite": "Quiet bedroom at night, very distant sparse city traffic, faint night insects outside closed window",
    "campus_noite": "Quiet university courtyard at night, light breeze and very distant people, no daytime birds",
    "cidade_noite": "Sparse distant city traffic at night, gentle urban air tone, no sirens",
    "orla_noite": "Quiet waterfront at night, gentle waves and breeze, no birds or close voices",
    "jardim_noite": "Quiet small residential garden at night, faint insects and leaves, no animal calls",
    "pontes_noite": "Quiet residential courtyard at night, distant homes and soft breeze, no industrial sound",
    "chuva_janela": "Steady gentle rain outside a closed home window, soft filtered raindrops, no thunder",
    "chuva_abrigo": "Steady rain outside a covered exhibition shelter, delicate roof drops and distant wet street",
    "projector_loop": "Quiet continuous small film projector running indoors, smooth mechanical whirr, no clicks or voices",
    "academia_recepcao": "Small exercise studio reception, quiet indoor air and very distant muffled movement behind a closed door",
    "cine_foyer": "Small community cinema entrance foyer, distant street through glass door, subdued indistinct visitors, no film soundtrack",
    "galeria_balcao": "Quiet small art gallery shop counter, muted visitors and filtered street outside, no close handling sounds",
    "galeria_bancada": "Quiet indoor craft workroom, close still room tone, faint ventilation and distant workshop activity",
    "galeria_corredor": "Small gallery entrance corridor, softly reverberant footsteps far away, filtered street through doorway",
    "mercado_atelie": "Small clothing atelier inside a market, quiet interior air, muffled market chatter beyond walls, no sewing machine foreground",
    "mercado_salao": "Covered neighborhood indoor market hall, diffuse soft crowd murmur, gentle spacious indoor reverberation",
    "pontes_sala_fazer": "Small community making workshop indoors, open window to courtyard, faint distant activity, no machinery",
    "pontes_sala_janela": "Quiet community room beside an open window, leaves and distant residential courtyard filtered indoors",
    "pontes_sala_plantao": "Quiet small community volunteer desk room, soft indoor air, indistinct visitors far beyond doorway",
    "republica_porta": "Residential shared house entrance hallway, quiet interior air, distant street beyond a closed front door",
    "praca": "Small neighborhood square, soft wind in nearby trees, occasional distant pedestrians and sparse city traffic",
    "escritorio_noite": "Nearly empty software office at night, quiet air conditioning, very faint distant city, no typing or voices",
    "corporativo_noite": "Quiet customer service office on late shift, low ventilation, extremely distant sparse work activity",
    "startup_vidro": "Small glass meeting room, quiet close air tone, coworking conversation heavily muffled beyond closed glass",
    "startup_noite": "Nearly empty small coworking office at night, soft ventilation and distant sparse street, no conversation",
    "praca_noite": "Quiet neighborhood square at night, gentle trees, sparse distant city traffic, no daytime birds or crowd",
    "feira_noite": "Neighborhood outdoor market at closing time, very distant sparse quiet visitors, soft trees and nighttime city air",
    "republica_noite": "Quiet shared house kitchen late at night, still room tone and faint distant refrigerator hum, no voices or clattering",
    "mercado_noite": "Quiet covered neighborhood market after evening activity, soft spacious indoor air, very distant sparse visitors",
    "cine_foyer_noite": "Quiet community cinema foyer at night, still room air and very distant city through closed doors, no film soundtrack",
}

SFX = {
    "alarm_clock": "A short gentle digital alarm clock beeping, isolated sound, then stops cleanly",
    "cloth_handle": "A soft piece of clothing gently picked up and folded once",
    "zipper": "A small cloth backpack zipper opening once, close dry sound",
    "paper_handle": "One paper sheet picked up and softly placed on a wooden desk",
    "page_turn": "A single page of a paper notebook being turned gently",
    "card_place": "A small paper card placed onto a desk once",
    "paper_clip": "A small metal paper clip fastening a few sheets once",
    "pen_mark": "A pen making a brief mark on paper, close dry recording",
    "pencil": "A pencil writing a short note on paper, close dry sound",
    "laptop_open": "A laptop lid gently opening, small hinge and soft contact sound",
    "laptop_close": "A laptop lid gently closing once onto a desk",
    "mouse_click": "A single soft physical computer mouse button click",
    "typing_short": "A brief few computer keyboard keystrokes, quiet close dry recording",
    "phone_pick": "A smartphone gently picked up from a wooden desk",
    "cell_vibration": "A short smartphone vibration buzzing softly on a wooden desk",
    "water_bottle": "A reusable water bottle cap gently unscrewed once",
    "water_drink": "A brief quiet sip of water from a bottle, subtle natural sound",
    "water_fill": "Water briefly poured into a reusable bottle, then stopping",
    "cup_place": "A ceramic coffee cup gently set on a table once",
    "coffee_pour": "Coffee briefly poured into a ceramic cup, quiet close sound",
    "chair_slide": "A chair sliding a short distance on indoor tile floor once",
    "bench_sit": "A person gently sitting on a wooden bench, brief soft creak",
    "box_open": "A small cardboard box opened gently once",
    "box_close": "A small cardboard box closed gently once",
    "object_place": "A small ceramic household object carefully placed on a wooden counter",
    "sewing_handle": "A short length of thread and fabric handled gently on a desk",
    "scissors": "A small pair of scissors making one clean snip through fabric",
    "pot_lid": "A cooking pot lid gently lifted and placed on a kitchen counter",
    "cutlery": "A spoon and fork softly placed on a table once",
    "plate_place": "A dinner plate gently placed on a table once",
    "camera_shutter": "A single discreet camera shutter click, no voice or other events",
    "photo_frame": "A small wooden photo frame gently placed on a table",
    "zine_open": "A small printed paper zine opened and one page gently turned",
    "clothespin": "A wooden spring clothespin opening and snapping gently once",
    "tape_peel": "A short strip of masking tape slowly peeled off a roll",
    "projector_start": "A small film projector motor starting softly and settling to a whirr",
    "projector_stop": "A small film projector motor winding down and stopping",
    "cable_connect": "A small low voltage cable plug gently connected, no electrical crackle",
    "label_handle": "A paper price tag on a string being gently handled",
    "key_turn": "A small metal key inserted and turned in a door lock once",
    "stamp_soft": "A rubber stamp gently pressed onto paper once",
    "bowl_place": "A small ceramic water bowl gently placed on a floor",
    "water_bowl": "Water briefly poured into a small ceramic bowl",
    "collar": "A small dog collar buckle and tag gently jingling once",
    "paws": "A few soft dog paw steps on a courtyard floor",
    "walk_sidewalk": "A few isolated sneaker footsteps on a dry concrete sidewalk",
    "walk_campus": "A few isolated soft shoe footsteps on an outdoor university paved path",
    "walk_tile": "A few isolated sneaker footsteps on a dry tiled indoor floor",
    "walk_wood": "A few isolated soft shoe footsteps on a wooden floor",
    "walk_stairs": "A few measured footsteps going up solid indoor stairs",
    "bus_door": "A city bus pneumatic passenger door opening briefly, quiet close sound",
    "bus_brake": "A city bus slowing to a stop, subdued brief air brake sound",
    "fare_validate": "A short quiet transit fare validation electronic beep",
    "metro_door": "A metro train passenger door smoothly sliding open",
    "metro_stop": "A metro train gently slowing to a station stop, no screeching",
    "elevator_move": "A quiet elevator cabin moving for a short moment, subtle motor hum",
    "elevator_arrive": "A quiet elevator arriving with a soft chime and doors opening",
    "door_enter": "A normal indoor office door opening gently once",
    "door_exit": "A normal indoor office door closing gently once",
    "crossing_street": "A few footsteps crossing a quiet street with distant passing traffic, no danger or horns",
    "bag_open": "A soft backpack unzipped and opened gently once",
    "bag_close": "A soft backpack gently zipped closed once",
    "notebook_open": "A paper notebook cover softly opening on a desk",
    "notebook_close": "A paper notebook cover softly closing once",
    "document_open": "A single paper folder opened gently, one soft page movement",
    "document_close": "A single paper folder softly closed on a desk",
    "document_move": "A small paper card slid across a desk and gently set down",
    "cat_meow": "A single soft short natural domestic cat meow, quiet dry recording",
    "pingo_bark": "A single short friendly medium sized dog bark, quiet courtyard, no growling",
    "jujuba_bark": "A single gentle short dog vocalization, distinct soft higher timbre, no growling",
}

UI = {
    "ui_focus": (0.055, [660], .08), "ui_confirm": (.12, [523, 784], .15),
    "ui_back": (.10, [392, 523], .12), "ui_unavailable": (.11, [220, 330], .10),
    "ui_tab": (.08, [587], .10), "ui_toggle_on": (.10, [659, 880], .12),
    "ui_toggle_off": (.10, [440, 659], .10), "volume_preview": (.18, [440], .12),
    "dialogue_advance": (.055, [523], .055), "choice_commit": (.14, [523, 659], .12),
    "save_done": (.22, [392, 523, 784], .13), "load_confirm": (.18, [392, 659], .12),
    "clock_commit": (.06, [440], .055), "objective_update": (.28, [523, 659], .13),
    "contact_unlocked": (.35, [587, 880], .14), "message_new": (.28, [659, 988], .12),
    "message_send": (.10, [784], .10), "document_check": (.10, [523], .11),
    "photo_review": (.10, [587], .10), "item_inspect": (.09, [440], .075),
    "item_receive": (.22, [523, 784], .13), "item_lend": (.18, [440, 659], .10),
    "item_return": (.22, [494, 740], .11), "map_open": (.20, [392, 587], .11),
    "map_close": (.15, [330, 494], .09), "map_focus": (.055, [587], .065),
    "map_destination": (.12, [587, 880], .11), "map_zoom": (.06, [740], .06),
    "map_place_unlocked": (.40, [523, 659, 988], .14), "travel_preview": (.10, [523], .10),
    "travel_accept": (.17, [494, 740], .12), "travel_cancel": (.10, [370, 494], .09),
    "travel_unavailable": (.10, [220, 330], .08), "travel_depart": (.30, [392, 587], .11),
    "travel_arrive": (.32, [523, 784], .12), "favor_available": (.30, [440, 659], .11),
    "favor_accept": (.55, [523, 784], .15), "favor_update": (.28, [659], .12),
    "favor_complete": (.78, [523, 659, 784], .16), "favor_return": (.45, [440, 659], .12),
    "favor_renegotiated": (.52, [440, 587, 784], .12), "memory_unlocked": (.85, [392, 587, 880], .15),
    "achievement_unlocked": (.95, [523, 784, 1046], .16), "reward_access": (.32, [494, 740], .12),
    "reward_object": (.24, [523, 659], .11), "minigame_check": (.12, [587], .11),
    "minigame_revise": (.16, [392, 523], .10), "project_delivery": (.85, [392, 523, 784], .16),
    "project_pending": (.48, [392, 523, 698], .11),
}


def seed(key):
    return int(hashlib.sha256(key.encode()).hexdigest()[:7], 16)


def build():
    jobs = []
    voices = []
    female = set("developer_requirements developer_quality doutora_1 doutora_2 saude_npc_recepcao saude_npc_celia st_mentora st_qualidade st_estudante st_npc_joana st_npc_rayane co_mentora co_qualidade co_supervisora joice favor_helena favor_nara favor_aline favor_nina favor_nair favor_lia favor_celina favor_dora favor_iara neusa sabrina tecnica_laboratorio exp_lia ana_solicitante".split())
    neutral = {"paciente_ambulatorio", "pessoa_mostra", "visitante_mostra", "colega_optativa", "pessoa_corredor", "atendente_casarao"}
    brief_column = None
    for line in (ROOT / "docs/design/audio-personagens.md").read_text(encoding="utf-8").splitlines():
        if line.startswith('|') and not line.startswith('| `'):
            headers = [c.strip() for c in line.strip('|').split('|')]
            direction = [i for i, header in enumerate(headers) if header.startswith('Direção')]
            if direction:
                brief_column = direction[0]
        if not line.startswith("| `") or " / " not in line:
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        match = re.match(r"`(\w+)` / (.+)", cols[0])
        if not match or match[1] in {"player", "narrador", "rosa_voluntariado", "davi_voluntariado"}:
            continue
        vid, name = match.groups()
        if "V →" not in line:
            continue
        if brief_column is None:
            raise ValueError(f'Tabela sem coluna de direção vocal: {vid}')
        brief = cols[brief_column].split('; V →')[0].strip()
        gender = "Voz feminina adulta." if vid in female else "Voz adulta de gênero vocal não marcado." if vid in neutral else "Voz masculina adulta."
        prompt = f"{gender} Português brasileiro do Rio de Janeiro, com sotaque carioca natural e discreto, sem caricatura, sem português europeu. Conversa cotidiana brasileira, vogais e cadência brasileiras, próxima e espontânea. Gravação limpa e seca, sem música. Identidade individual: {brief}"
        voices.append({"id": vid, "name": name, "brief": brief, "prompt": prompt})
        for candidate in ("a", "b"):
            jid = f"casting__{vid}__{candidate}"
            jobs.append({"id": jid, "kind": "voice_design", "character": vid, "name": name,
                         "candidate": candidate, "prompt": prompt, "text": REFERENCE_TEXT,
                         "seed": seed(jid), "path": f"audicao/vozes/{vid}/{candidate}.wav"})
    for family, prompt in MUSIC.items():
        jid = f"music__{family}"
        tempo = re.search(r"(\d+) BPM", prompt)
        jobs.append({"id": jid, "kind": "music", "prompt": prompt + ", instrumental background music, sparse arrangement, no vocals, no choir, no spoken words, no dramatic climax",
                     "seconds": 64, "bpm": int(tempo[1]) if tempo else 72, "seed": seed(jid), "loop": True, "path": f"entrega/music/{family}.ogg"})
    for family, prompt in AMBIENCE.items():
        jid = f"ambience__{family}"
        jobs.append({"id": jid, "kind": "ambience", "prompt": prompt + ", continuous quiet ambience, no music, no intelligible speech, no prominent repeating events",
                     "seconds": 32, "seed": seed(jid), "loop": True, "path": f"entrega/ambience/{family}.ogg"})
    for name, prompt in SFX.items():
        variants = 3 if name.startswith("walk_") or name in {"page_turn", "paper_handle", "card_place", "cloth_handle", "camera_shutter", "paws"} else 2
        for variant in range(1, variants + 1):
            jid = f"sfx__{name}__{variant:02}"
            jobs.append({"id": jid, "kind": "sfx", "prompt": prompt + ", isolated close dry recording, quiet background, no music, no speech",
                         "seconds": 5, "seed": seed(jid), "loop": False, "path": f"entrega/sfx/{name}_{variant:02}.wav"})
    for name, (seconds, frequencies, peak) in UI.items():
        jid = f"ui__{name}"
        jobs.append({"id": jid, "kind": "ui", "seconds": seconds, "frequencies": frequencies,
                     "peak": peak, "seed": seed(jid), "loop": False, "path": f"entrega/ui/{name}.wav"})
    retakes = ROOT / 'docs/design/audio-casting-retomadas.json'
    if retakes.exists():
        extra = json.loads(retakes.read_text(encoding='utf-8'))['jobs']
        if any(j['kind'] != 'voice_design' or j['character'] not in {v['id'] for v in voices} for j in extra):
            raise ValueError('Retomada de casting fora do elenco')
        jobs += extra
    assert len({j["id"] for j in jobs}) == len(jobs)
    return {"plan": "docs/design/audio-direcao.md", "output": str(OUT), "voices": voices, "jobs": jobs}


if __name__ == "__main__":
    data = build()
    path = ROOT / "docs/design/audio-producao-jobs.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    from collections import Counter
    print(len(data["voices"]), "vozes; tarefas:", dict(Counter(j["kind"] for j in data["jobs"])))
