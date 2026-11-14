# Correções dos achados finais — 14/11/2026

Os dois P2 de `review-final.md` e a errata baixa de `review-visual-final.md` foram tratados no mesmo lote. Não executei SDK/lint, não fiz stage/commit e não alterei imagens.

## Presença no celular

- `game/logic/convivencia.rpy`: novo helper `convivencia_compromissos_no_local(poi, semana)` consulta os retornos disponíveis e os participantes do passo real da mentoria, quando o mentor está agendado no POI. Reutiliza `CONVIVENCIA_MENTORIAS` e os dados semanais existentes; não mantém outro mapa factual.
- `game/logic/chat_roteiro.rpy`: a atualização das flags ao chegar inclui esses compromissos. A consulta dinâmica também os verifica, protegendo saves carregados durante a conversa com uma flag antiga de disponibilidade.
- `tools/test_chat_roteiro.py`: regressões carregam os dados reais das duas rotas e os helpers reais de mentoria/retorno. Cobrem Ivo no ambulatório, os participantes dos passos de Saúde e Startup, pessoa ausente, outro POI e callbacks reais de after-load. O histórico permanece vazio diante de uma tentativa bloqueada.

## Celina no foyer

- `game/logic/intermissao.rpy`: só a renderização de Celina passou a consultar `convivencia_agenda`; o conteúdo do foyer continua sendo mostrado. Quando Celina está na praça, não é desenhada também no foyer.
- `tools/test_convivencia.py`: executa `im_mostrar_local` real, simulando as operações de renderização. Verifica a praça antes e depois da conversa concluída, o foyer normal e a prioridade da missão sobre a presença memorizada.

## Errata de c2

- `docs/arte/convivencia-2026-11-14/cgs-revisao-presenca.json`: pessoa ao centro-esquerda corrigida para Kauã (`co_dev`).
- `docs/arte/convivencia-2026-11-14/cgs-tarefas.json`: dependência de identidade corrigida para Ingrid (`co_qualidade`); acrescentado `errata_presenca`. O campo do prompt executado e as referências históricas foram mantidos.
- Ambos os JSONs foram lidos e validados. O SHA256 do PNG ativo permanece igual ao registrado em `procedencia.json`: `935e1e7a5ae50b810644ad2e00d361b1c449af34d53df57e2279605482d18f6f`.

## Verificação

RED: antes das correções de produção, as quatro regressões executadas produziram quatro falhas esperadas: retorno Ivo, mentoria Saúde, mentoria Startup e Celina na praça. O caso de foyer normal já passava. Erros iniciais de montagem das fixtures foram corrigidos antes desta prova RED.

GREEN: as quatro regressões passaram após as correções. Depois, com `PYTHONDONTWRITEBYTECODE=1` e `PYTHONPATH=tools`:

```text
python -B -m unittest tools.test_chat_roteiro tools.test_convivencia tools.test_chat_contextual tools.test_favores_integracao tools.test_world_routine tools.test_ajuda_desafios tools.test_entrega_projeto tools.test_retornos_pessoas
Ran 148 tests in 2.212s
OK
```

`git diff --check -- game/logic/intermissao.rpy` não apontou erros; apenas o aviso já existente de conversão LF/CRLF.

Acrescentei em `game/tests/convivencia.rpy` o testcase `retorno_presencial_continua_indisponivel_apos_load_no_meio_da_cena`. Ele abre o retorno real de Ivo, salva com sprite e menu presentes, sai do POI e carrega o save; a consulta do celular deve continuar bloqueada. Esse testcase ainda precisa da rodada SDK serial da coordenação. Nenhum motor/lint foi executado por este worker.

## Preservação e recursos

Somente os oito arquivos do ownership acima e este relatório foram editados. Não criei worktrees, branches, recursos Docker, bytecode ou diretórios temporários próprios. Nenhuma limpeza foi necessária neste lote; os pareceres e este relatório permanecem na pasta da execução da coordenação. Não removi arquivos de outras frentes. TodoWrite não está disponível no catálogo da sessão.
