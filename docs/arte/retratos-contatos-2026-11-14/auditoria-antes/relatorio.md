# Auditoria dos retratos de contatos — 14/11/2026

Auditoria independente, somente leitura das fontes e PNGs ativos. Nenhum SDK, geração de arte, edição de fontes/assets, commit ou limpeza foi executado. As duas folhas são composições de inspeção com Pillow, não imagens destinadas ao jogo.

## Resultado

- 47 IDs em `AMIGOS_DATA`, considerando o dicionário base, `CONTATOS_CIDADE` e Joice.
- Todos os 47 caminhos apontados existem. Não há contato sem imagem carregável no inventário de arquivos.
- 31 contatos apontam um retrato dedicado; os 31 foram vistos na folha e mostram cabeça/busto, com a identidade esperada. Nenhum desses 31 arquivos de retrato contém uma figura de corpo inteiro.
- 16 contatos apontam arquivos de sprites de corpo inteiro, com o mesmo `portrait_crop = (160, 0, 704, 704)`. O recorte declarado conserva bastante torso e produz cabeças menores que as dos retratos dedicados, especialmente Rafa, Ivo, Joana e os participantes da Copa. Um recorte único ignora diferenças de gesto, cabelo, altura e alinhamento.
- Existe retrato dedicado de Rafa em `game/images/characters/amigo/portrait.png`, mas ele conserva cabelo marrom antigo e expressão de bocejo. Foi aberto individualmente e comparado ao sprite atual de cabelo preto. Reapontar o contato para esse retrato sem atualização reintroduziria a identidade anterior.
- Os outros 15 contatos dessa lista não têm retrato dedicado em outra pasta ativa de `game/images/`. Assim, há 32 arquivos de retrato disponíveis para as 47 identidades, mas apenas 31 já são utilizados e estão coerentes com a direção atual.

As folhas aplicam o crop declarado antes de reduzir a imagem. Isso ajuda a avaliar o enquadramento que os dados pretendem produzir, mas **não comprova o resultado do `Transform` do Ren’Py**. A ordem de crop/escala no tile e no cabeçalho do chat precisa da conferência do coordenador no motor.

## Evidências

- `inventario.json`: 47 registros com id, nome, caminho, crop, dimensões, canais, hash, presença e retrato dedicado alternativo encontrado. Não inclui assistant IDs ou metadados externos.
- `resumo.json`: totais e IDs que usam sprite.
- `alvos-producao.json`: os 16 alvos da produção decidida pela coordenação, com `id`, `name`, `source`, `target`, `target_exists_before` e hashes. Caminhos relativos à raiz do repositório, sempre com prefixo `game/`. São 15 arquivos novos e a atualização do retrato antigo de Rafa; nenhum desses alvos foi escrito nesta auditoria. O inventário dos 47 também contém esses campos de mapeamento.
- `todos-recortes-declarados.png`: os 47 caminhos apontados, aplicando somente o crop declarado na inspeção.
- `sprites-apontados-originais.png`: os 16 arquivos originais de corpo inteiro, sem crop.

`CONTATOS_CIDADE` define os 16 apontamentos para sprites e aplica o crop genérico por um loop baseado no sufixo do nome do arquivo. `friends_data.rpy` e a entrada de Joice usam retratos dedicados. A seleção não pode depender apenas de `portrait.png` no nome para certificar conteúdo ou enquadramento; esta auditoria também viu os pixels.

## Encaminhamento

Usar um retrato coerente e um enquadramento de cabeça/busto para cada identidade. Os 15 sem arquivo dedicado e o retrato antigo de Rafa precisam de uma decisão explícita de produção/recorte; não reutilizar um retrato de outra pessoa nem reapontar Rafa para a versão de cabelo marrom. Conferir os 47 no mesmo tamanho de avatar após a correção, incluindo os contatos novos e o cabeçalho do chat. A renderização no motor está fora desta auditoria.

Nenhum arquivo de outro trabalho foi alterado. Os temporários desta frente pertencem exclusivamente a `X:/dev-tmp/requirements-whisper/retratos-contatos-20261114/auditoria/`, ficam para preservação/limpeza centralizada e não tiveram exclusão tentada.

## Apontamentos que ainda usam sprites

| ID / nome | Arquivo apontado | Crop declarado |
|---|---|---|
| `npc_roommate` / Rafa | `game/images/evolucao/figurinos/npc_roommate_base_positive.png` | `(160, 0, 704, 704)` |
| `saude_npc_recepcao` / Sônia | `game/images/characters/saude_npc_recepcao/neutral.png` | `(160, 0, 704, 704)` |
| `saude_npc_ivo` / Seu Ivo | `game/images/characters/saude_npc_ivo/neutral.png` | `(160, 0, 704, 704)` |
| `saude_npc_celia` / Dona Célia | `game/images/characters/saude_npc_celia/neutral.png` | `(160, 0, 704, 704)` |
| `st_npc_joana` / Joana | `game/images/characters/st_npc_joana/neutral.png` | `(160, 0, 704, 704)` |
| `st_npc_rayane` / Rayane | `game/images/characters/st_npc_rayane/neutral.png` | `(160, 0, 704, 704)` |
| `st_npc_italo` / Ítalo | `game/images/characters/st_npc_italo/neutral.png` | `(160, 0, 704, 704)` |
| `favor_helena` / Helena Duarte | `game/images/characters/helena/neutral.png` | `(160, 0, 704, 704)` |
| `favor_nara` / Nara | `game/images/characters/nara/neutral.png` | `(160, 0, 704, 704)` |
| `favor_sergio` / Sérgio | `game/images/characters/sergio/neutral.png` | `(160, 0, 704, 704)` |
| `favor_malu` / Antônio | `game/images/characters/malu/neutral.png` | `(160, 0, 704, 704)` |
| `favor_aline` / Aline | `game/images/characters/aline/neutral.png` | `(160, 0, 704, 704)` |
| `favor_bento` / Bento | `game/images/characters/bento/neutral.png` | `(160, 0, 704, 704)` |
| `copa_tomas` / Tomás Azevedo | `game/images/characters/copa_tomas/a_aberto.png` | `(160, 0, 704, 704)` |
| `copa_danilo` / Danilo Moura | `game/images/characters/copa_danilo/a_escuta.png` | `(160, 0, 704, 704)` |
| `copa_renato` / Renato Nakamura | `game/images/characters/copa_renato/b_conversa.png` | `(160, 0, 704, 704)` |

Commit observado: `8db3507791af6b01c17ff0e0fdc4539fa51e0dae`.
