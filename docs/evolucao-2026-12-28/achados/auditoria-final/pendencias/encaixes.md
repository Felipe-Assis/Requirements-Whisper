# Encaixe que falta · pendências

Só um arquivo ficou para a coordenação: `game/ui/styles/movimento_ambientes.rpy`. Os outros 11 já entraram na `evo/pendencias`.

**O que muda:** metade das folhas soltas na versão do navegador. No computador, nada muda.

**Como aplicar:** na raiz da árvore que já tem `evo/pendencias`, rode uma vez
`python X:/dev-tmp/requirements-whisper/evolucao/pendencias/encaixes.py .`
O programa troca pelo texto, não pela linha, e para sem gravar se o trecho não aparecer uma única vez. O `encaixes.patch` mostra a mesma troca para ler.

# Perguntas respondidas em 01/01/2027

1. **Notebook no epílogo.** A página da nota da entrega fica e ganha o botão “Abrir a Mesa”. Feito.
2. **Joguinhos.** Ao voltar da pausa, a leitura em voz não repete as regras. O jogo já fazia assim; `evo_jogos` agora confere.
