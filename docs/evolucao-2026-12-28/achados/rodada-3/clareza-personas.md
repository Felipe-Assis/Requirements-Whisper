# Leitura da página por quatro personas e o que mudou

**Simulação.** Quatro personas de `docs/PERSONAS.md` leram as imagens da página em 28/12/2026, cada uma num agente Claude Sonnet 5.6, esforço médio. Nenhuma jogou nem usou o navegador. Os votos são hipóteses de reação, não aprovação.

| Persona | O que leu | O que mais atrapalhou |
|---|---|---|
| Ivo | plantão, celular, chegada, números, perguntas | Faltava a tela em que o gasto some; a correção da noite não respondia ao defeito da versão A |
| Ravi | sábado, três empresas, Bia, curta, favores, nota | Não sabia quem era a Bia nem quem tinha sido chamado; a resposta certa vinha marcada |
| Lúcia | voz, mesma cara, Carregar, palavras, defeitos, compactar | A correção do D3 encolhia a letra e tirava a ajuda de teclado; faltava ver o Texto maior |
| Talita | balcão, números, plantão, defeitos | O papel no monitor aparecia para quem não anotou; botões pareciam ativos com as vagas cheias |

## Mudanças feitas

- “Próxima tela” passou a manter as escolhas da pessoa. Antes voltava ao exemplo.
- Entraram telas para o momento do defeito no plantão, no celular e na chegada, e a régua com os três testes.
- O plantão começa sem versão marcada, só aceita repetir o que a Bia fez e responde ao defeito certo.
- O balcão muda o terceiro ponto conforme a saída escolhida.
- O D3 mantém o tamanho da letra e a ajuda de teclado. D6 e D7 ficaram em telas separadas.
- A proposta “mesma cara” ganhou a tela com Texto maior, para comparar. O padrão continua sendo o normal.
- Falas apontadas como artificiais foram reescritas.

## Mudanças vindas da revisão de fatos

[Relatório completo](revisao-fatos.md), GPT-6.2-Sol, esforço médio, só leitura.

- Plantão: a escolha é na semana 6 e a loja aprova na 8. A liberação de hoje (metade na terça, todos na quarta) precisaria mudar.
- Celular: usa a versão escolhida na bancada de terça e pede uma cena nova na quarta. O rateio mostra os R$ 12 devidos ao Rafa.
- Sábado: é um dia novo. A Copa já conta depois o que houve sem o jogador.
- Balcão: a semana 2 já fala de papéis perdidos; a ficha digital some só na semana 3.
- Três empresas: o caso é da clínica e da GranaGo, com ajuda do Grupo Vértice.
- Voz: são 204 falas candidatas, 9 com trecho que muda na partida.
- Defeitos: dez confirmados no código, D3 visto só em captura e D7 resolvido em parte.
- Seis perguntas: enunciados ajustados para sobrar uma única resposta aceitável.

## O que ficou como limite do desenho

Teclado, Esc, salvamento, voz automática, falta de energia e prazo vencido estão descritos, mas não funcionam no protótipo. A página avisa isso no começo.
