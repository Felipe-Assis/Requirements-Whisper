# CIN-2 · Janela da projeção na cabine

Recorte do [piloto CIN-2](../../design/demonstracoes-visuais/cinema-e-projecao.md#piloto-cin-2--janela-da-projeção-na-cabine).

## Intenção

Na visita à cabine, o jogador compara com Celina duas formas defensáveis de mostrar a mesma cópia: imagem inteira, com faixas dos lados, ou preencher a tela e perder topo e base. A escolha vale para Maré logo em seguida e para as três sessões alternativas. A curta de Rita fica sempre inteira.

## Abordagens

| | Forma | Decisão |
| --- | --- | --- |
| A | Terceira opção no menu da cabine abre `screen cinema_janela`: a sala de projeção, a caixa real no telão e o mesmo quadro nas duas janelas. Um tracejado marca sempre a borda da cópia; no modo cheio, o que sai da tela aparece apagado acima e abaixo. Confirmar grava; voltar não grava. | **Escolhida.** Ensaio sem custo, separado da exibição, e quem não escolhe faz o caminho de hoje. |
| B | Alternar “Preencher” dentro de `cinema_quadro` durante a exibição de Maré. | Descartada. Acrescenta controle à sessão, confunde prévia com exibição e alcançaria a curta. |

## Decisões

- Chave `favor_escolher("cineclube", "janela", "inteira" | "cheia")`, gravada só ao tocar em “Usar nas sessões alternativas”. Sem a chave, `cinema_janela_fit()` devolve `"contain"`, como nos saves antigos.
- `cinema_quadro(..., fit="contain")`. “cover” é um recorte explícito de 110 px nativos em cima e embaixo (1672 × 721 → 1010 × 435). `cinema_curta` nunca passa `fit`.
- Prévia e decisão ficam em linhas diferentes: a navegação entre os três quadros fica ao lado da fala de Celina; a última linha só tem confirmar e voltar.
- O estado selecionado tem “●”, a palavra “Selecionada” e borda clara. O foco tem borda âmbar mais grossa e fundo mais claro. Esc volta sem mudar.
- Com movimento, a faixa apagada entra em 0,2 s. Com movimento reduzido ou transições desligadas, a troca é seca.
- Custo zero: não mexe em tempo, energia nem em `mare_estrelas_assistido`.
