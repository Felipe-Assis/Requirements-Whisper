# Fotos, segunda parte: mostrar a quem não estava e "Uma foto só minha"

Parte da **C14** ampliada pelo dono em 30/12. A primeira parte (câmera, filtros, álbum) já está na `main`.

- **Mostrar a quem não estava.** Hoje a foto só pode ser mostrada a quem aparece nela. Agora também a quem não estava na cena, e cada pessoa repara numa coisa diferente, coerente com quem ela é e com o que ela sabe naquele ponto. Leia `docs/personagens.md`. Ninguém comenta lugar ou pessoa que não conhece como se conhecesse. Uma reação por pessoa e foto, sem ponto nem contador.
- **Quem joga responde.** Toda cena opcional tem escolha de resposta.
- **Câmera de verdade em "Uma foto só minha"** (`09_foto_joice.rpy`): quem joga enquadra e tira. A foto é a que a cena usa depois. Preserve `_foto_mar_joice`. Sem câmera usada, a cena segue inteira.
- **Falas do muro e do pijama** nunca aparecem hoje: descubra a condição e faça valer, ou proponha a retirada se a cena não existir mais.
- Álbum continua valendo só na partida em que as fotos foram tiradas; até 24.

**Seus arquivos:** `logic/fotos.rpy`, `scripts/mechanics/camera.rpy`, `story/fotos_retorno.rpy`, `09_foto_joice.rpy` e as suítes de foto. **Não mexa** em `chat_screen.rpy` nem no notebook (2B) e nas mensagens das equipes (2C: `enviada_a`). Se precisar de um gancho nesses, descreva no relatório.

Prove: mostrar a quem estava e a quem não estava, nas três rotas; recusar e voltar; salvar no meio, carregar e voltar a fala; álbum cheio; sem foto nenhuma; teclado, leitura em voz, Texto maior, Só o texto e movimento desligado. Capturas em X:.
