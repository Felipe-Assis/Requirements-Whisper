# Simulação: Talita

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** na Saúde, semana 6, descobrir por que o cadastro grava ficha duplicada ou errada, corrigir numa cópia, conferir o gravado e dizer o que refazer quando a regra muda.
**Percurso e evidências:** versão 1.8.2 (23a2d497). Folhas das cenas 6, 18 e 19, `oficina_saude` e `evolucao_saude`; telas `catalogo_saude_*`; código da oficina, das cenas e da entrega. Não joguei. Nas telas de teste, a regra do CPF não está confirmada. Não há folha da cena 21 nem captura da bancada corrigida.

## Conseguiu?
Em parte. Entende que gravar antes de conferir deixa a ficha recusada na cópia, mas hesita em três pontos: onde estão os casos de teste, como confirmar a regra do CPF sem receber a solução pronta e o que precisa repetir depois de mexer na ordem.

## Diário
1. `capturas/saude/01061.png` — "Trocar a ordem e ver se gravou antes da recusa. Entendi a missão."
2. `telas/catalogo_interacoes_capturas/atual/catalogo_saude_entrada.png` — "Diz para executar um caso à esquerda. Que caso? Só vejo passos." É preciso rolar a coluna.
3. Mesma tela — "Os três botões de cima já estão na ordem certa. E os numerados, embaixo, parecem desligados."
4. `.../catalogo_saude_resultado.png` — "Agora ficou claro: recusou, mas a F-DEMO-03 continua lá."
5. `capturas/saude/01068.png` — "Cópia A e cópia B, antes e depois, e minha previsão. Era isso que eu queria."
6. `.../catalogo_saude_ajuda.png` — "Preciso confirmar o CPF com a clínica. Cadê o botão de ligar? Só tem orientação."
7. `capturas/saude/01076.png` — "Cinco casos 'não executado', e o Joseph diz que os testes pegaram duas falhas?"
8. `capturas/saude/01238.png` — "César reexecutou a sequência que 'guardei'. Eu nem mexi nela."

## Achados

| Achado | Evidência | Efeito (hipótese) | Gravidade | Como conferir |
|---|---|---|---|---|
| Sem a pista `saude_p_cpf` (observar o ambulatório na semana 2 e usá-la na semana 3), a única forma de confirmar a regra na bancada é "Aplicar exemplo". Ele confirma, reordena e roda os cinco casos, e marca "com apoio". | `game/scripts/mechanics/oficina_saude.rpy:56-67`; `game/logic/oficina_saude.rpy:144-154`; `scene_10_criacao_casos_uso.rpy:101` | O rodapé pede para confirmar, mas não deixa perguntar. Quem quer testar por conta própria fica sem caminho. | alta | Jogar sem observar o ambulatório e tentar chegar a "Cinco casos conferidos". |
| Mudar a ordem apaga os resultados sem avisar o que foi invalidado. O aviso "O resultado anterior perdeu validade" não aparece nesse caminho, porque o relatório já foi apagado. | `logic/oficina_saude.rpy:105-107`; `scripts/mechanics/oficina_saude.rpy` (`elif relatorio`) | Talita não sabe dizer o que refazer; só some o "executado". O aviso fixo da coluna fica fora da vista. | alta | Rodar um caso, trocar a ordem e ler a tela. |
| Casos de teste fora da vista na abertura; três colunas rolam separadamente. Corrigir a ordem padrão e rodar tudo pede cerca de 9 cliques mais rolagens. A lista "Antes do teste" também fica cortada. | `catalogo_saude_entrada.png`, `..._ordem.png`, `..._resultado.png` | Não acha os testes; compara antes e depois de memória. Texto maior não foi capturado. | alta | Abrir a bancada, com e sem Texto maior, sem rolar. |
| Os passos a escolher aparecem na ordem da solução, e a ficha de demonstração os lista como "Controles de validação" nessa ordem, embora a sequência real grave primeiro. | `sa_cadastro_demonstracao.rpy` (laço fixo); `01054.png` contra `01076.png` | Entrega a resposta e confunde qual é a ordem atual. | média | Comparar as duas telas na mesma partida. |
| Falas não acompanham a bancada: "testes pegaram duas falhas" e "bate os resultados dos testes com as anotações" mesmo com 0 de 5 casos. | `01074.png`, `01148.png`; `scene_18_codificacao_implementacao.rpy:45-60` | Mistura o que a pessoa testou com o que o roteiro contou. | média | Fechar a bancada sem testar e seguir a cena. |
| Fim pouco marcado: a mensagem de sucesso e a fala de César não citam "Revisar entrega", necessário para o resultado valer. A semana 8 reabre o painel, mas permite manter a entrega. | `logic/oficina_saude.rpy:164-165`; `entrega_projeto.rpy` | "Passei nos cinco, acabou." A demonstração pode sair sem o ensaio. | média | Passar nos cinco, não incorporar e ler o fechamento. |
| **Dúvida para revisor de domínio:** a duplicidade só compara documento. Um paciente provisório que volta sem CPF poderia ganhar segunda ficha, e nenhum caso testa isso. A combinação nome, nascimento e mãe também precisa de parecer. | `logic/oficina_saude.rpy:61-63` | Talita, que repete casos, pergunta "e se voltar amanhã?" e não acha resposta. | média (a confirmar) | Revisor decide a regra; depois, testar o retorno do provisório. |

## O que Talita adorou
- A comparação em duas cópias, com previsão antes do resultado (`01068.png`).
- O rastro passo a passo, a ficha "indevida" e o aviso "nenhuma ficha de produção": fica claro que é cópia.
- Emily não inventar regra "só pro teste ficar verde".

## Três oportunidades
1. **Ousada: o balcão de Sônia na semana 8.** A sequência publicada roda na recepção com uma pequena fila, incluindo um dos papéis presos no monitor. Talita escolhe o que dizer a Sônia e ao paciente. Com a ordem errada, surge a ficha em dobro e alguém espera enquanto procuram o histórico certo; com a ordem certa, o papel sai do monitor.
2. **Ligar para a clínica sem receber a solução.** Um botão "Perguntar à Dra. Nathalia" abre duas ou três perguntas à escolha e só confirma a regra; Talita ainda ordena e testa.
3. **Quadro "o que repetir".** Ao mudar ordem ou regra, os cinco casos ficam à vista como "valia na revisão 2, repita", ao lado da contagem antes e depois. Ao confirmar o CPF, destaca os dois casos sem CPF e pede os outros como regressão.
