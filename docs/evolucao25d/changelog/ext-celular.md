# Changelog de `ext-celular`

Lote 3 do plano de Joice e dos seis colegas: doze contatos dela pelo celular e o registro da arte usada pelos três lotes.
Base: `evolucao25d-final` em `86569965`, com merges até `cfff7a99`. Um commit não contém o próprio SHA.

## Imagens para os lotes 1 e 2

Tudo já está copiado e declarado, com olhos, boca e âncora de emote. Não declare de novo.

| Uso | Nome |
|---|---|
| Favor da sopa (lote 1) | `favor_guto mesa_thinking`, `favor_guto mesa_positive`, no mesmo quadro de `favor_guto mesa`; ilustração `favor_conta_sopa` e `favor_conta_sopa_noite` |
| Favor das camisas (lote 1) | `copa_danilo camisa_maos`, `camisa23_neutral`, `camisa23_positive`; ilustração `favor_camisas` e `favor_camisas_noite` |
| Favor da plaquinha (lote 1) | `bento/guia_neutral` e `bento/telefone`, sem nome próprio: Bento aparece como `favor_pessoa`, pelo arquivo (`g2_bento("guia_neutral")`); ilustração `favor_plaquinha` e `favor_plaquinha_noite` |
| Joice nos três favores | `joice fita_neutral` |
| Lembranças (lote 1) | `images/favores/objetos/guto_conta_lapis.png`, `danilo_etiqueta_a0.png`, `bento_plaquinha_teste.png`: só os arquivos; o registro do objeto é do favor |
| Joseph (lote 2) | `developer_coding bracos_cruzados`, `developer_coding panela`; Joice na cozinha: `joice colher_thinking`; ilustração `joice_visita_joseph` |
| Vinícius (lote 2) | `st_ceo caderno_thinking`, `st_ceo caderno_neutral`; ilustração `st_vinicius_palco` |
| Kauã (lote 2) | ilustração `joice_visita_kaua` |

Ilustração: `$ cg_mostrar("favor_camisas_noite" if time_period() == "noite" else "favor_camisas")` e `$ cg_retirar()`.
O campo `momento` de cada uma em `data/cgs.rpy` usa os labels do plano (`favor_conta_sopa_procurar`,
`favor_camisas_procurar`, `favor_plaquinha_procurar`, `joice_visita_joseph`, `evolucao_vinicius_palco`,
`joice_visita_kaua`). Se o label mudar de nome, acerte ali.

## Ganchos para os lotes 1 e 2

- `joice_celular` guarda os contatos que já aconteceram. Para lembrar um deles: `"sa_s5" in joice_celular`. Em `sa_s5` Joseph
  promete mandar a receita de risoto, que é a deixa do encontro da semana 7.
- `call mensagem_recebida_entrada("joice")` e `show joice portrait at retrato_remoto` bastam para uma mensagem com o rosto vivo
  dela. Quem está na sala pode responder sem esconder o retrato: a caixa de fala só o mostra nas falas de quem está longe.
- Numa ligação, o retrato também pode ficar: falas durante `chamada_recebida_aviso` não tocam o som de mensagem. O aviso ocupa
  o meio da tela (x de 760 a 1160, y de 470 a 580); ponha quem atende fora dali.
- **`co_s5` está aqui, não em `joice_visitas.rpy`.** O label `joice_cel_co_s5` e a linha em `co_15_gestao.rpy` são desta branch.
  O lote 2 não deve criar nenhum dos dois.

## Contatos

| Id | Cena | Quem reage |
|---|---|---|
| `sa_s2` | `scene_7`, fim | ninguém |
| `sa_s3` | `scene_10`, fim | ninguém |
| `sa_s5` (ligação) | `scene_16`, café da tarde | Joseph |
| `sa_s6` | `scene_18_2`, depois de "Módulo entregue" | ninguém |
| `st_s2` | `st_04`, antes de guardar a folha | ninguém |
| `st_s3` (ligação) | `st_09`, meio-dia | Davi |
| `st_s4` | `st_13`, almoço; leva o relógio a 12h20 | Otávio |
| `st_s5` | `st_15`, tarde | ninguém |
| `co_s2` | `co_04`, sala de arquivo | Jorge |
| `co_s3` | `co_09`, depois do protótipo | Kauã |
| `co_s4` | `co_13`, fim da tarde | ninguém |
| `co_s5` | `co_15`, sexta, antes do tempo livre | Jorge |

As falas são as do plano. Entraram a mais duas linhas de narração, para o telefone tocar antes de alguém atender.

## Arquivos compartilhados

- `game/data/characters.rpy`, `cgs.rpy`, `rostos.json`, `emotes_cabecas.json`: só entradas novas.
- `game/data/audio_voice_cues.json`, `emotes_cenas.json`: números de linha, por `tools/linhas_citadas.py --corrige`.
- `game/ui/styles/sprite_transforms.rpy`: quem está na sala não fala mais com o retrato de quem mandou a mensagem.
- `game/scripts/mechanics/mensagens_recebidas.rpy`: sem som de mensagem durante uma ligação.
- Uma linha de `call` em cada uma das doze cenas da tabela.

