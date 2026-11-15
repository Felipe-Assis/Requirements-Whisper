# i18n fix1 — evidência do detector de placeholder ativo

Revisão de `18ac124`: o detector aceitava linha ativa defasada com comentário correto. Logs desta correção:

- `red.txt`: `py -3 -m unittest -v tools.test_localizacao` com os testes novos sobre o detector anterior (2 falhas).
- `green.txt`: o mesmo comando depois da correção (11 OK).
- `mutacao-tl-real.txt`: mutação **em memória** de um bloco real (`scene_3_reuniao_inicial_32918e0b`), alterando só a linha ativa; o arquivo TL no disco não muda (hash conferido antes e depois).

| Arquivo | sha256 |
|---|---|
| `red.txt` | `3bbfc654bb2d680eaa41ae1be9e11b06092e494c99e7bb2da7cc9e10c5a32ce8` |
| `green.txt` | `356b69f9850f00c330788df50143cbe52d8e6a92a54f3845e6a5dd77eedf0c5c` |
| `mutacao-tl-real.txt` | `09a823e74b23e16f6e1cef228c89d315c467bce4f4a3b1e0fc66e24d4a0e2f44` |
