"""Atualiza somente os índices de fonte delimitados nas fichas de roteiro.

Uso: python tools/build_story_docs.py [--check]
A prosa e os quadros editoriais permanecem intactos. O índice é estático:
referência na fonte não prova execução de cada ramo ou recurso no motor.
"""

import argparse
import ast
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DOUBLE_QUOTED = r'"(?:[^"\\]|\\.)*"'


def normalize_percent_escapes(literal):
    # Read backslash escapes as pairs so a quoted backslash stays literal.
    return re.sub(r'\\.|%%', lambda m: '%' if m[0] in (r'\%', '%%') else m[0], literal)


def parse_text_literal(literal):
    return ast.literal_eval(normalize_percent_escapes(literal))


def read(path):return (ROOT/path).read_text(encoding='utf-8-sig')

def cell(s):return s.replace('|','\\|').replace('\n',' ').replace('`','&#96;')

def code(s):return '`'+s.replace('|','\\|').replace('`','')+'`'

def lines(path):return read(path).splitlines()

def menus(path):
    ls = lines(path)
    result = []
    label = ""
    conditions = []
    for i, line in enumerate(ls):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        match_label = re.match(r"label (\w+)", line)
        if match_label:
            label = match_label[1]
            conditions = []
        conditions = [(depth, text) for depth, text in conditions if depth < indent]
        if re.match(r"\s*(?:if |elif |else:|while |for )", line):
            conditions.append((indent, line.strip().rstrip(":")))
        option = re.match(rf'^(\s*)({DOUBLE_QUOTED})(?:\s*\(.*?\))?(?: if (.+))?:\s*$', line)
        if not option:
            continue
        try:
            title = parse_text_literal(option[2])
        except (ValueError, SyntaxError):
            title = option[2]
        context = "; ".join(text for _, text in conditions)
        if option[3]:
            context += ("; " if context else "") + "visível se " + option[3]
        block = []
        for following in ls[i + 1:]:
            if following.strip() and len(following) - len(following.lstrip()) <= indent:
                break
            block.append(following)
        effects = []
        for following in block:
            if re.match(r"\s*\$ ", following) and not re.search(
                r"cg_(?:mostrar|retirar)|rw_audio_|favor_historia_pessoa|renpy\.(?:show|hide|dynamic)|set_time\(|advance_minutes\(",
                following,
            ):
                effects.append(following.strip().removeprefix("$ "))
            elif re.match(r"\s*(call|jump|return)\b", following):
                effects.append(following.strip())
        if not effects:
            dialogue = next((x.strip() for x in block if re.match(r'\s*(?:\w+ )?"', x) and not x.rstrip().endswith(":")), None)
            if dialogue:
                dialogue = re.sub(DOUBLE_QUOTED, lambda m: normalize_percent_escapes(m[0]), dialogue, count=1)
            effects = [("Resposta: " + dialogue) if dialogue else "Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco."]
        result.append((i + 1, label, context, title, list(dict.fromkeys(effects))))
    return result


def menu_section(path,depth):
 rows=menus(path)
 if not rows:return ''
 r=['\n<details>','<summary>Escolhas de conversa e efeitos no roteiro</summary>','',
 'Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.','',
 '| Contexto | Opção | Efeito / continuação |','|---|---|---|']
 for no,label,stage,opt,effects in rows:
  ctx=code(label)+((' · '+code(stage)) if stage else '')+' · linha '+str(no)
  r.append('| '+ctx+' | '+cell(opt)+' | '+'; '.join(code(e) if not e.startswith(('Resposta:','Varia')) else cell(e) for e in effects)+' |')
 r+=['','</details>','']
 # Folhas declaram alternativas em dados, fora da sintaxe de menu do Ren'Py.
 choices=[]
 for i,ln in enumerate(lines(path)):
  if 'call screen favor_folha' not in ln:continue
  pairs=re.findall(r'\("([^"\n]+)", _\("([^"\n]+)"\), _\("([^"\n]+)"\)\)',ln)
  for val,title,preview in pairs:choices.append((i+1,val,title,preview))
 if choices:
  r+=['<details>','<summary>Opções confirmáveis nas folhas interativas</summary>','','A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.','','| Linha | Valor | Escolha | Prévia / consequência descrita |','|---|---|---|---|']
  r += ['| '+str(no)+' | '+code(val)+' | '+cell(title)+' | '+cell(preview)+' |' for no,val,title,preview in choices]
  r+=['','</details>','']
 return '\n'.join(r)

def state_section(path):
 matches=[];label=''
 for i,ln in enumerate(lines(path)):
  lm=re.match(r'label (\w+)',ln)
  if lm:label=lm[1]
  if re.match(r'\s*(?:if |elif |else:|while |for )',ln):
   matches.append((i+1,label,ln.strip().rstrip(':')))
 if not matches:return ''
 return '\n'.join(['\n<details>','<summary>Condições que abrem variantes</summary>','','Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.','','| Linha | Label | Condição da fonte |','|---|---|---|']+['| '+str(n)+' | '+code(l)+' | '+code(c)+' |' for n,l,c in matches]+['','</details>',''])

def source_resource_section(path,depth=2):
 rows=[]
 pat=r'^\s*(?:scene |show (?!screen)|play (?:music|sound|audio|voice) |\$ (?:cg_mostrar|cenario_chegada|localidades_conteudo_|rw_audio_direct)|call cenario_chegada)'
 for n,ln in enumerate(lines(path),1):
  if re.search(pat,ln):rows.append((n,ln.strip()))
 if not rows:return ''
 return '\n'.join(['\n<details>','<summary>Recursos e composição declarados nesta cena</summary>','','Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.','','| Linha | Recurso ou chamada |','|---|---|']+['| '+str(n)+' | '+code(c)+' |' for n,c in rows]+['','</details>',''])

def helper_section(path):
 rows=[];label=''
 for n,ln in enumerate(lines(path),1):
  m=re.match(r'label (\w+)',ln)
  if m:label=m[1]
  if re.match(r'\s*call ',ln):rows.append((n,label,ln.strip()))
 if not rows:return ''
 return '\n'.join(['\n<details>','<summary>Interfaces e cenas auxiliares chamadas</summary>','','Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.','','| Linha | Label de origem | Chamada |','|---|---|---|']+['| '+str(n)+' | '+code(l)+' | '+code(c)+' |' for n,l,c in rows]+['','</details>',''])


def render_source(path):
    return "\n".join((menu_section(path, 0), state_section(path), source_resource_section(path), helper_section(path))).strip() + "\n"


def update_document(path, check=False):
    original = path.read_text(encoding="utf-8")
    marker = re.compile(r"(<!-- story-docs:begin ([^\n]+) -->\n)(.*?)(<!-- story-docs:end -->)", re.S)
    def replace(match):
        source = match[2]
        resolved = (ROOT / source).resolve()
        if not resolved.is_relative_to(ROOT / "game") or not resolved.is_file():
            raise ValueError("Fonte de roteiro inválida: " + source)
        return match[1] + "\n" + render_source(source) + "\n" + match[4]
    changed = marker.sub(replace, original)
    if changed != original:
        if not check:
            path.write_text(changed, encoding="utf-8")
        return True
    return False


def uncovered_sources(root):
    candidates = [root / "game/script.rpy", *sorted((root / "game/story").rglob("*.rpy"))]
    expected = {p.relative_to(root).as_posix() for p in candidates
                if p.is_file() and re.search(r"^label\s+", p.read_text(encoding="utf-8-sig"), re.M)}
    covered = set()
    for document in (root / "docs/roteiros").rglob("*.md"):
        covered.update(re.findall(r"<!-- story-docs:begin ([^\n]+) -->", document.read_text(encoding="utf-8-sig")))
    return sorted(expected - covered)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Falha se um índice precisa ser atualizado, sem escrever arquivos.")
    args = parser.parse_args()
    changed = [p for p in sorted((ROOT / "docs/roteiros").rglob("*.md")) if update_document(p, args.check)]
    for path in changed:
        print(("Desatualizado: " if args.check else "Atualizado: ") + path.relative_to(ROOT).as_posix())
    missing = uncovered_sources(ROOT)
    for path in missing:
        print("Roteiro sem índice documental: " + path)
    if missing or (args.check and changed):
        return 1
    print("Índices de roteiro conferidos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
