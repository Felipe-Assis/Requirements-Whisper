# Miúdos aprovados que ficaram entre duas frentes

Achados pela conferência de 31/12 (`entregas/conferencia-31-12.md`, seção 1). Um commit por item.

1. **P09, foto da equipe** (`logic/jogos_convivencia.rpy`, `jogo_foto.rpy`; estudo em `achados/rodada-12/som-e-visual.md`, item 5). A tira não toca som a cada troca, o clarão fica só na borda e o resultado diz "Foto 7 escolhida", com o número real.
2. **P09, último objeto da mochila** (`logic/inventory.rpy`, `hud_faixa.rpy`, `logic/audio_local.rpy`). Quando o objeto completa o kit, um aviso e um som só.
3. **C09, lista de compras em Notas.** A abertura (3F, entra na `main` hoje) mostra a lista na geladeira, e o Rafa volta a ela. A mesma lista aparece nas Notas do celular, com os mesmos itens, sem inventar produto. "Escrever em Notas" abre uma lista só de leitura: faça o rótulo dizer o que acontece ou ligue a escrita, o que for menor.
4. **C16, o tempo de hoje embaixo da hora.** `cel_dia` não é escrito nas cenas, e segunda e terça divergem na semana 6. Resolva por tabela em `data/tempo.rpy`, a partir da cena atual, sem editar as cenas das rotas (três frentes mexem nelas agora).
5. **Tutorial antigo de Contatos** (`tutorial_guiado.rpy:23-25`): fale do celular como ele é hoje.
6. **Botão principal dos minijogos** (`jogos_ludicos_base.rpy:52`, `jl_principal_text`): ligado e desligado têm quase a mesma cara, com contraste 1,13. A 2B resolveu o mesmo defeito com `insensitive_color` em `ui/styles/produtos.rpy`.
7. **Rua antiga respeita a pausa** (`ui/styles/cidade_viva.rpy:10`), sem salto na volta.
8. **Artefato do beta** (`images/artifacts/st_app_gastos_beta.png`): as quatro linhas somam R$ 33,80 e não há sinal de que a lista continua. Indique a continuação; não invente gasto.
9. **Salvamento automático:** retire o mapeamento sem uso em `logic/autosave_marcos.rpy:53-62` e confira o argumento em `retomada_resumo.rpy:31-35`.

Comece pelos que não dependem da 3F. Rode as suítes de cada parte e, no fim, `interface` e `dispositivos`.
