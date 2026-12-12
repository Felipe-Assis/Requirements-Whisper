# Produção das quatro fachadas — 12/11/2026

Arte produzida pelo worker de fachadas com o **image_gen built-in**, em 12 chamadas, uma imagem por chamada. As quatro âncoras foram vistas e aceitas antes das oito variantes. Todos os resultados foram inspecionados visualmente na saída da ferramenta; referências locais foram abertas com `view_image` antes do uso. Integração e teste no motor não fazem parte desta entrega.

## Entrega

Todos os arquivos estão em `game/images/bg/`, PNG nativo 1536×1024, sem recorte, filtro ou redimensionamento posterior:

| Família | Arquivos | Resultado |
| --- | --- | --- |
| Polo | `empresa_exterior_{manha,tarde,noite}.png` | Manhã/noite reconstruídas; tarde nova |
| Instituto | `fachada_instituto_{manha,tarde,noite}.png` | Tarde reconstruída; manhã/noite novas |
| Torre | `torre_vertice_exterior_{manha,tarde,noite}.png` | Três novas |
| Casarão | `casarao_exterior_{manha,tarde,noite}.png` | Três novas |

São **9 caminhos adicionais + 3 substituições = 12 ativos**. Os três arquivos anteriores estão em [fachadas-originais](_deprecated/fachadas-originais/), com hash registrado. [fachadas.json](fachadas.json) contém prompts completos, referências, caminhos nativos, SHA-256, dimensão e observação de QA de cada imagem. Os hashes dos 12 ativos foram comparados aos nativos e são idênticos. As referências preexistentes têm origem anterior a esta sessão; não se atribui sua criação ao worker.

## Avaliação das bases anteriores

| Base | Decisão e motivo |
| --- | --- |
| Polo manhã | Reconstruir: desenho anterior tinha acabamento aproveitável, mas cortina de vidro genérica, sem brises e circulação vertical lateral do mapa. A nova base conserva função de chegada, via seca e palmeiras; troca a geometria para aproximar o sprite universitário. |
| Polo noite | Reconstruir a partir da nova manhã: seria incoerente preservar a arquitetura anterior só na noite. Salas e escada agora têm iluminação seletiva, com acesso legível. |
| Instituto tarde | Reconstruir: a base anterior tinha portaria frontal, escadaria e grande cortina de vidro, diferentes do sprite compacto de dois pisos e marquise lateral curva. A nova base inclui marquise verde, bancos e rampa; remove ambulância fixa e figurantes que poderiam contradizer a visita. |

## Âncoras e continuidade

- **Polo:** concreto claro, brises, torre de escada à esquerda, acesso central, bicicletas e rampa lateral. Identidade acadêmica distinta do corporativo. Três pisos visíveis seguem a miniatura; a convenção de numeração do “3º andar” deve ser conferida pela integração antes de qualquer placa. Nenhum número foi pintado.
- **Instituto:** dois pisos, cobertura técnica, marquise curva, espera pública visível e vidros laterais difusos. Placa intencionalmente vazia; eventual nome deve vir de camada legível. A iluminação noturna não concede acesso clínico.
- **Torre:** silhueta alta, cerca de quinze faixas de pavimentos acima do acesso, núcleo técnico superior, vidro azul e estrutura clara. Comporta os 12º/15º citados; café e entrada controlada têm acessos visualmente distintos. Materialidade compatível com o saguão aprovado. A vista urbana é estilizada, não reconstrução cartográfica de uma rua real.
- **Casarão:** fachada amarela, três arcos superiores verdes, telhas, terraço, café térreo e escada de madeira visível. Os arcos e caixilhos correspondem à escada/coworking aprovados. Não há texto essencial nem personagens nomeados pintados.

As variantes usam a própria âncora como referência. Câmera, contornos, pisos, portas, vegetação e bancos permanecem visualmente estáveis. Não se afirma igualdade geométrica pixel a pixel: pequenas diferenças de traço e textura são inerentes à geração. Não foram criados hotspots novos; estas vistas destinam-se ao estabelecimento do endereço.

## Luz e inspeção visual

Manhã: céu claro e fonte à esquerda. Polo tarde: luz alta de 13h30 e sombras curtas, sem pôr do sol. Torre/Instituto tarde: luz lateral de 15h30; Casarão tarde: 16h30, coerente com o calor do interior aprovado. Noite: céu escuro, ausência de sol e de sombras solares; luz localizada de entradas, salas, café, escada e terraço. Vidro mostra reflexos/visibilidade interna diferentes por horário, enquanto concreto e asfalto permanecem foscos. Não houve recoloração por filtro.

Foram conferidos: identidade contra os quatro sprites do mapa; volume/escala; continuidade com campus, saguão, escada e coworking; estabilidade das aberturas entre variantes; contraste e origem de luz; ausência de nomes, números ou resultados de produto gerados. As âncoras têm faixa inferior com rua/piso livre, mas a composição com personagens reais e caixas normal/ampliada ainda deve ser validada no motor. A porta do Instituto está à direita e pode ficar sob painel de exploração; usar atalho textual ou avaliar composição antes de criar clique.

## Limites e transferência

Não foram alterados runtime, HTML, transições, interiores, CGs ou áudio. Não foi iniciado SDK, Docker ou outro worker. Não há commit desta frente; o coordenador integra na main após sua validação. Nenhum temporário foi criado no repositório ou em X:; os nativos permanecem no diretório padrão obrigatório do image_gen e suas cópias finais estão no projeto. Os três originais preservados são documentação permanente, não temporários.

TodoWrite não estava disponível nas ferramentas expostas. O JSON registra as três etapas concluídas desta frente. Restam ao coordenador: aliases/seleção de horário, enquadramento 1920×1080 no motor, comparação com sprites/HUD, numeração de andar do Polo, verificação de acesso e commit.
