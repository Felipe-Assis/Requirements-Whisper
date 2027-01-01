# Inglês: uma religação só, no fim

Entra depois da última junção de texto (3B, 3E, gente-historia, crianças, gente da Saúde, curtir) e antes do guia e da versão 2.0.0.

- **Partida:** `evo/traducao-2a` (`c7fd9aec`), que já contém `evo/trad`. Junte sobre a `main` daquele momento. Conflitos conhecidos: `traducao_abertura.rpy` e as traduções de `scene_6`, `scene_14` e `scene_20`.
- **Falas que mudaram em português:** renomeie o bloco em `game/tl/english` para o identificador atual. **Não ponha `id <antigo>` no roteiro:** o identificador também é o nome do arquivo de voz, e a gravação ficaria órfã. Os pares de texto antigo e novo estão nos commits `7c555217`, `f9447a79`, `aabf0411` e `30137a8d`.
- **Mensagens do Papo:** 1.001 mudaram. Troque o `old` pelo texto novo, com `ids-papo.tsv` de apoio, e revise o inglês onde o tom ficou mais informal.
- **Textos novos:** cenas da Startup, Claire, miúdos (seis textos no `entrega.md`), curtir, robô (85 entradas de `adiados-j17.txt`) e troca de falante da gente da Saúde.
- **Sem voz em inglês.** A tela em inglês toca sem voz.
- **Prova:** `prova.py` sem bloco órfão, lint limpo, `localizacao` e os casos de idioma.
- **Formatos que não traduzem:** 118 textos usam `_()` seguido de `.format()`. Trocar por `__()` no texto e nos valores traduzíveis. Lista em `entregas/costura/textos-sem-traducao.md`; os 18 da agenda, do mapa e da Copa já foram trocados e só precisam da entrada em inglês.
