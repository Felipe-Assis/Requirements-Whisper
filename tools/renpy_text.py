"""Leitura estática dos literais de diálogo usados no guia, no áudio e nos emotes."""

import ast
import re

DOUBLE_QUOTED = r'"(?:[^"\\]|\\.)*"'
SAY_SUFFIX = r'(?:\s+id\s+[\w.]+)?(?:\s+with\s+(?:\w+|\(.*\)))?\s*(?:#.*)?$'
AUDIO_SAY = re.compile(rf'^\s*(?:(\w+)\s+|({DOUBLE_QUOTED})\s+)?({DOUBLE_QUOTED})' + SAY_SUFFIX)
EMOTE_SAY = re.compile(rf'^\s*(?:(\w+)\s+)?({DOUBLE_QUOTED})' + SAY_SUFFIX)


def normalize_percent_escapes(literal):
    # Leia escapes aos pares para preservar uma barra literal antes do percentual.
    return re.sub(r'\\.|%%', lambda m: '%' if m[0] in (r'\%', '%%') else m[0], literal)


def parse_text_literal(literal):
    return ast.literal_eval(normalize_percent_escapes(literal))


def cue_text(literal):
    """A busca de deixas no jogo ignora as tags de formatação."""
    return re.sub(r"\{[^}]*\}", "", parse_text_literal(literal)).strip()
