# Três produtos com identidades próprias

O aplicativo financeiro passa a se chamar **GranaGo**, combinando linguagem cotidiana e movimento. O módulo de chamados passa a se chamar **Compasso**. **ByeByeFumo** mantém seu nome e o azul clínico. A identidade pertence ao produto dentro do notebook; navegação, saída, foco e rolagem continuam nos componentes compartilhados.

## Direção aplicada às interfaces

| Produto | Paleta principal | Tipografia e composição | Símbolo |
| --- | --- | --- | --- |
| GranaGo | Violeta `#5b3bc4`, seleção lima `#c9f27a`, papel quase branco `#f7f5ff`, tinta `#241b3d` | Marca em caixa mista; total destacado, lista vertical e cartões claros. A ordem continua sendo a escolhida pelo jogador. Lima indica seleção, sem representar dinheiro ganho. | Carteira violeta com aba lima e seta horizontal |
| Compasso | Ameixa `#42283f`, papel `#f4f1f4`, tinta `#29232c`, cobre `#a85532` | Marca em maiúsculas; identificação, estado, solução e histórico. Marcas de cobre acompanham eventos que já existem no registro. | Trajeto angular com três nós e ponta aberta |
| ByeByeFumo | Azul `#2563eb`, título `#173b74`, papel frio `#f3f6fa`, tinta `#203044` | Marca em caixa mista; campos e seções clínicas alinhados. A bancada preserva sequência, ficha e rastro em áreas distintas. | Coração azul e sinal sem fumo |

As marcas são texto nativo com `gui.interface_text_font`, hoje DejaVu Sans. O símbolo transparente é exibido em 48 × 48 px sobre uma pequena superfície branca. Não há wordmark gravado na imagem ou fonte nova. `game/ui/styles/produtos.rpy` é o dono dos estilos de produto e do cabeçalho `produto_assinatura`.

Os botões de produto têm cores explícitas para repouso, foco, seleção, seleção com foco e indisponibilidade. A seleção e os resultados continuam acompanhados por texto. A lista de chamados usa foco claro, porque seu conteúdo é formado por textos próprios e não pelo texto automático do botão.

## Componentes e alcance

- `st_interface_previa`: mesma identidade na organização do aplicativo, cópia demonstrada, artefato vivo e prévia compartilhada com Joice. A bancada de exclusão usa os mesmos estilos violeta e lima.
- `co_farol_chamado`: mesmo portal Compasso na bancada e nas comparações antes/depois. A versão resumida de Joice usa o cabeçalho e os estilos Compasso, preservando a omissão de notas e valores pessoais.
- Cadastro: bancada, fichas antes/depois e cópia de Joice usam o papel frio e os títulos azuis do ByeByeFumo.
- `av_kanban`: mantém cartões no ciclo, adiados e evidências separados. Escolher um cartão não passa a significar trabalho entregue.

Os nomes internos `st_*`, `co_farol_*`, `miudo_*`, labels, IDs de controles e chaves de estado foram preservados. O prefixo `miudo_*` é apenas o nome interno dos estilos usados pelo GranaGo. Esta alteração de apresentação não executa casos, muda critérios, aprova produtos nem preenche evidência ausente. A reabertura e a divergência entre estado interno e público permanecem visíveis.

## Artes

Os ícones ficam em `game/images/brands/{granago,compasso,byebyefumo}_icon.png`. A procedência e a revisão das imagens são registradas separadamente em `docs/arte/identidades-produtos.json`. O símbolo do GranaGo já está disponível e a interface aponta para seu caminho novo. As ilustrações de artefatos precisam usar a mesma identidade; números e estados de consultas interativas continuam vindo da partida.

## Verificação

`tools/test_identidades_ui.py` calcula contraste a partir dos estilos usados pelo produto. Verifica texto, títulos e metadados sobre o documento; marcas sobre o cabeçalho; e botões em repouso, foco, seleção, seleção com foco e indisponibilidade. O alvo é contraste mínimo 4,5:1, inclusive no texto dos controles desabilitados. O teste não certifica dimensões, recorte de imagem ou legibilidade no motor.

As suítes de artefatos vivos, prévia de Joice, entrega e desfecho da Saúde verificam os estados e consequências existentes. A rodada no SDK é coordenada antes de usar o motor: conferir três oficinas e três prévias, fonte normal/maior, foco e saída pelo teclado, antes/depois com evidência e sem evidência, divergência de chamados e ícones legíveis. Capturas do catálogo não substituem essa rodada.

Os 33 testes direcionados passaram após a mudança para GranaGo. Os textos dos controles desabilitados dos três produtos foram escurecidos para atender ao mesmo alvo de contraste. A nova rodada no Ren’Py passou nas cinco suítes focais, além dos casos de captura. Nome, símbolo e paleta do GranaGo foram inspecionados com fonte normal e maior. O [relatório atual](../validacao/identidades-produtos.md) separa as oito capturas novas do aplicativo e as referências atuais dos outros produtos das oito imagens históricas Miúdo.
