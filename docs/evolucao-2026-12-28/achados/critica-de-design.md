# Crítica de design das telas

28/12/2026 · versão 1.8.2 (`23a2d497`), Windows, 1920x1080 · coordenação (Claude Opus 5.6). Capturas reais da suíte do próprio jogo: 67 telas de inspeção, 74 pares normal/texto maior, 26 de interações e as campanhas do piloto automático. Análise de telas paradas: não mede animação, som nem tempo de resposta.

## Impressão geral

O jogo tem ilustração de qualidade, elenco com identidade própria e um Rio convincente. A maior oportunidade é a interface: ela ainda parece feita de três jogos diferentes, e é nas telas de trabalho, as mais importantes para aprender, que o visual fica mais denso e menos acolhedor.

## Usabilidade

| Achado | Gravidade | Recomendação |
|---|---|---|
| No quadro de planejamento de Saúde e Corporativo, "Conferir este plano" sai do painel; com Texto maior, cai sobre o menu rápido (`plano_cheio_maior.png`, tela de teste) | Alta | Fixar os botões no rodapé do painel e rolar só o conteúdo |
| Alguns menus aparecem sem a pergunta (`favores-a/00039.png`: "Aceitar este favor" sem dizer qual) | Alta | Manter a fala ou repetir a pergunta no menu |
| Bancadas com até três colunas, rolagens próprias e muitos botões do mesmo peso (`catalogo_saude_entrada.png`) | Média | Uma ação principal por vez; objetivo e progresso sempre visíveis |
| Opções de resposta passam sobre os rostos na entrevista (`startup/00248.png`) | Média | Alinhar as opções a uma lateral livre ou recuar o elenco no menu |
| Lista do notebook usa perto de metade da altura e corta itens com espaço vazio abaixo | Média | Deixar a lista ocupar a altura do painel |
| "Baixar do Ren'Py Sync" aparece em Carregar sem explicação | Baixa | Traduzir para a linguagem do jogo ou ocultar |

## Hierarquia visual

- **O que chama primeiro:** nas cenas, os rostos. Correto.
- **Nas bancadas:** a faixa azul da marca chama mais que o objetivo. Deveria ser o contrário.
- **Leitura:** o marcador "TRABALHO" ou "CONVERSA" se repete em todas as opções do mesmo menu; repetido três vezes, vira ruído. Bastaria um por menu.
- **Vazio:** a retrospectiva mostra uma foto pequena numa tela quase vazia, justamente no momento de maior emoção.

## Consistência

Três sistemas visuais convivem: painel escuro azulado (HUD, celular, bancadas), papel claro com verde (notebook, plano, escrita) e o padrão do Ren'Py, preto com azul-claro (Preferências, Salvar, Carregar).

Medida no código (`game/screens.rpy`, `game/gui.rpy`, `game/scripts/mechanics`, `game/ui`): **455 cores hexadecimais distintas em 1.212 usos** e **31 tamanhos de fonte diferentes** escritos direto nas telas. Parte dessas cores pertence a minijogos ilustrados, em que a variação é legítima; o número indica dispersão, não 455 erros.

| Elemento | Problema | Recomendação |
|---|---|---|
| Cor | Valores soltos, sem nome de uso | Um conjunto pequeno de nomes: superfície, texto, texto fraco, destaque, sucesso, aviso, foco |
| Letra | 31 tamanhos; os fixos ignoram Texto maior | Cinco níveis (título, subtítulo, corpo, apoio, rótulo), todos passando pela mesma função |
| Botões e foco | Bloco azul nas telas do jogo; só troca de cor nos menus do Ren'Py | Levar o foco com bloco, borda e marca para tudo |
| Menus do sistema | Preferências e Carregar parecem outro produto | Vestir com o caderno do jogo |

## Acessibilidade

- **Contraste:** textos comuns passam. O foco nos menus contra a opção selecionada fica em 1,37:1 (medido no relatório da Lúcia); o mínimo de referência para distinguir componentes é 3:1.
- **Texto pequeno:** mapa com letras de 14 pt; status do celular, rodapés e nomes não crescem com Texto maior.
- **Cor como único sinal:** Preferências e abas dos menus do sistema.

## O que funciona bem

- Composição das cenas, luz e expressões.
- Bloco de foco azul em contatos e mochila: é o padrão a copiar.
- Estados por extenso ("Capacidade preenchida. Retire um cartão para abrir vaga").
- ByeByeFumo, GranaGo e Compasso têm cara de produtos distintos.
- Custo e sobra de tempo escritos no botão antes de confirmar.

## Prioridades

1. **Corrigir o que quebra a leitura:** botão do plano, menus sem pergunta, foco nos menus.
2. **Dar um só rosto à interface:** nomes de cor, cinco tamanhos de letra e menus do sistema vestidos com a identidade do jogo.
3. **Bancada em um passo por vez:** objetivo, ação e resultado, na mesma ordem nas três rotas.
