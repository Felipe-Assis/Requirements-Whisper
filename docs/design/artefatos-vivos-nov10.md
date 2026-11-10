# Artefatos que acompanham a partida

O jogador gostou dos instrumentos ilustrados, mas quer perceber o trabalho mudar conforme as escolhas. A mudança usa screens Ren’Py e os dados já salvos. As imagens iniciais continuam como apresentação do mundo; números, estados e cartões posteriores são texto e componentes do jogo.

## Decisão de escopo

Foram consideradas novas imagens para cada combinação, substituir todas as imagens de cena e oferecer uma consulta visual no notebook. A consulta reaproveita os instrumentos reais, evita uma explosão de combinações e funciona também em partidas já salvas. O coordenador aprovou este escopo antes da implementação.

- Trocado: quadro após a primeira conferência do plano, com duas vagas, cartões escolhidos e adiados. Resultados aparecem em uma área separada e somente quando há casos executados na bancada. Cartão planejado não vira cartão entregue por ter sido escolhido.
- ByeByeFumo: fluxo configurado e comparação das fichas antes/depois do último caso efetivamente ensaiado, incluindo gravação indevida. Mudar a ordem ou o acordo sobre CPF retira a evidência anterior da consulta.
- Farol: antes/depois de um caso cuja evidência corresponde à revisão, mudança, descrição e amostra atuais, usando `co_farol_chamado`. Casos diferentes podem produzir a mesma amostra; o rótulo identifica uma evidência correspondente, sem inferir a ordem cronológica das execuções. O estado interno pode divergir do público; a consulta conserva essa diferença em vez de corrigir ou aprovar o sistema ao abrir. A cópia de retorno de uso aparece separada quando já foi preparada pela história.

As três consultas abrem em Documentos, com a mesma ação “Ver artefato”. Não iniciam oficinas, executam casos, consomem tempo, publicam entregas ou compartilham informações. A rota atual controla o acesso. Não criam defaults novos. A Trocado também mostra o quadro no trecho em que a história descreve os cartões atualizados.

## Direção visual

O assunto é o material de trabalho do estágio: cartões de escopo, fichas e portal de chamados. O público é quem está acompanhando a história em português brasileiro. A assinatura é a comparação entre o que foi escolhido e o efeito observado, com identidades próprias dos três produtos.

Paleta: tinta `#202d33`, papel `#f4f0e6`, produto Trocado `#235949`, suporte `#dce8e1`, cartões `#fffdf7`, foco herdado de `gui.accent_color`. Cabeçalhos e corpo usam as fontes já estabelecidas nos estilos `nb_*`; não há dependência de fonte nova. Títulos 38–44 px, corpo 28 px ou 34 px na opção fonte maior. Não usar cor como única indicação de resultado.

```
Trocado: [capacidade ocupada] [plano ≠ ensaio]
         [no ciclo] [fora do ciclo] [casos observados]
Saúde:   [fluxo escolhido / acordo sobre CPF]
         [antes da tentativa] [depois ou sem evidência]
Farol:   [antes do ensaio] [depois / consulta pública]
         [estado e histórico reais da bancada]
```

O plano foi revisto para evitar um dashboard genérico de indicadores: cartões representam trabalho real da rota, não métricas decorativas. O quadro não possui uma coluna “Concluído” que inferiria implementação a partir da seleção de escopo.

## Donos canônicos e verificação

`notebook_registros` mantém a navegação de documentos. A consulta herda `nb_painel`, `nb_documento*`, `nb_botao*` e `nb_vscrollbar`. `co_farol_chamado` continua dono da consulta pública; `st_interface_previa` continua dono da composição do app Trocado. A comparação de fichas apenas apresenta amostras fictícias já produzidas por `sa_cadastro_ensaiar`. Não cria um segundo motor de regras.

A lista de trabalho substitui TodoWrite, ausente nesta sessão:

- concluído: auditar estado, instrumentos e contratos; aprovar escopo;
- concluído: implementar projeções somente de leitura e consultas;
- concluído: executar testes Python, lint e suíte Ren’Py com capturas em fonte normal/maior;
- concluído: revisar resultados e comunicar arquivos ao coordenador para integração.

Testar plano com extras e plano revisado; ausência de ensaios; gravação prematura e ordem corrigida; evidência invalidada; divergência do Farol e publicação atômica; leitura sem efeitos colaterais; acesso pela rota correta; retorno pelo teclado e persistência após save/load. O auditor HTML da skill não substitui as verificações de Ren’Py, como registrado em `DESIGN.md`.

Os 32 testes Python de artefatos, identificação do notebook, entrega e prévia de Joice passaram. A auditoria premium em modo strict apontou 55 ocorrências nos catálogos HTML já existentes (`docs/catalogo`, `tools/arte/galeria`), fora das screens alteradas. O relatório temporário está no diretório de QA em X:. Não foi usado como prova de acessibilidade do jogo.

Lint com compilação passou sem erros/avisos. A suíte `artefatos_vivos` passou em seis casos, 46 asserções e 13 hooks. Foram conferidas capturas normais e com fonte maior. Os resultados e seis imagens representativas estão em `docs/validacao/artefatos-vivos-nov10.md`.
