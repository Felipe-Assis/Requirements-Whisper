"""pow() com base negativa não é definida em GLSL: aqui desenha certo, em outra placa ou no navegador pode virar mancha."""
import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1] / "game"
# A base que já nasce positiva. Para o quadrado de um número com sinal, use x * x.
SEGURA = re.compile(r"(max|clamp|abs|length)\(|(1\.0? - [uy]|a|vec3\(k\))$")


def bases(texto):
    for m in re.finditer(r"(?<![\w.])pow\(", texto):
        nivel, i = 0, m.end()
        while nivel or texto[i] != ",":
            nivel += (texto[i] == "(") - (texto[i] == ")")
            i += 1
        yield texto[:m.start()].count("\n") + 1, texto[m.end():i].strip()


class Sombreadores(unittest.TestCase):
    def test_base_da_potencia_nunca_e_negativa(self):
        vistas, ruins = 0, []
        for arquivo in sorted(RAIZ.rglob("*.rpy")):
            texto = arquivo.read_text(encoding="utf-8")
            if "register_shader" not in texto and "gl_FragColor" not in texto or "tests" in arquivo.parts:
                continue
            for linha, base in bases(texto):
                vistas += 1
                fora = base
                while "(" in fora and re.search(r"\([^()]*\)", fora):
                    fora = re.sub(r"\([^()]*\)", "", fora)
                if not SEGURA.match(base) or "-" in fora and not base.startswith("1."):
                    ruins.append(f"{arquivo.relative_to(RAIZ)}:{linha}: pow({base}, ...)")
        self.assertGreater(vistas, 5)
        self.assertEqual(ruins, [])


if __name__ == "__main__":
    unittest.main()
