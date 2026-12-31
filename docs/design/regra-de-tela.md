# Regra de tela

Quem abre uma tela deve reconhecer onde está, o que pode fazer e como voltar. A referência dos menus é Preferências. No celular é o Papo, no notebook é a Mesa.

## Moldura e saída

- Em menus e consultas, título à esquerda e **Voltar (Esc)** no alto à direita, fora da rolagem. Use **Fechar** na raiz. Diga o destino quando a volta puder gerar dúvida. Esc e o botão fazem a mesma coisa e fecham só a camada da frente.
- No celular, a seta fica à esquerda, ao lado do título ou retrato. Use `celular_moldura` ou `celular_corpo` com a mesma barra. No notebook use `notebook_moldura`. Hora, retrato e ícone vêm do jogo e dos cadastros dos aparelhos. A letra dos dois parte de `gui.aparelho_text_font`. O SGC conserva a letra antiga.
- Uma tela que pede decisão não some com Esc. Em jogo, Esc primeiro solta a peça ou pausa. Na cena, continua disponível o menu de salvar. No mapa, Esc fecha a ficha antes de sair do mapa.

## Leitura e ação

- Use `nb_painel`, `nb_titulo`, `nb_dica` e `nb_documento`. Painel escuro, texto branco, apoio claro e papel com tinta escura. Nas consultas largas, margem de 40 por 28, intervalo de 16 entre blocos e 8 entre itens relacionados. Título 44, texto e botão 28 ou 34 com Texto maior. Em espaços menores siga a escala da própria moldura.
- Em fundo escuro use `painel_botao` e `painel_principal`. Foco tem contorno e seta, seleção tem ✓ ou marca lateral e nome acessível. Reserve espaço para os dois sinais juntos. Desligado continua legível. Acerto, aviso e erro têm também texto ou símbolo.
- Em listas longas, mantenha o título e a saída à vista. Aceite roda, arraste e Page Up/Down. Setas e Enter precisam chegar aos controles. Confira a última linha e o último botão nos dois tamanhos.
- Para começar, mostre o contexto e o que fazer, depois **Começar** e a alternativa, quando houver. **Conferir** verifica, **Pronto** conclui, **Continuar** avança a cena. Mostre o efeito antes de **Voltar à história**. Repetir é secundário. Preserve verbos específicos como salvar a ficha e publicar.

## Cena e identidade

- Uma abertura, um retorno. Mantenha o mesmo véu entre consultas irmãs e o som do objeto na troca de camada. Trocar de aba não reabre o aparelho. Respeite movimento e transições desligados.
- Avisos aguardam a leitura da tela modal. No mapa usam o espaço reservado. A câmera limpa a vista sem alterar o estado salvo. Confira relógio, mochila, fala e ligação juntos.
- Preserve o verde e o roxo do GranaGo, o azul do ByeByeFumo, o vinho e o cobre do Compasso. Papel, quadro, robô e jogos conservam os materiais da cena e os comandos próprios. Compare com os [esboços aprovados](../evolucao-2026-12-28/achados/implementacao/esbocos.md) antes de mexer.
