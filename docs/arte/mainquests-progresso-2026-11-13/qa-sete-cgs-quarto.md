# Sete CGs e mural — integração de 13/11

Estado parcial: sete consumidores integrados; 49 casos e 251 asserções passaram no SDK 8.5.3. Isso não aprova as sete composições: Celina, Pingo e Sérgio precisam elevar os objetos/gestos acima da caixa ampliada. O coordenador recebeu os caminhos das capturas e encaminhou as correções ao produtor. Não há freeze.

## Escopo da rodada

Entrada pelos labels reais, com estados de entrada controlados. Preparo de cineclube, portfolio, academia, voluntariado e animais: 11h, 16h e 19h, fonte normal e ampliada; aceite, folha inicial, CG, saída antes da escolha e cancelamento sem conclusão. Recusa dos cinco não mostra CG. Mostra executou mesa/seta/dupla: somente dupla mostra Helena, saindo antes do visitante. Catálogo executou retorno em três períodos e duas fontes, preservando escolha de detalhe pendente. Bento também executou plantão dia/noite, save/load e rollback. O ramo Janela está nos testes gerais de preparo. As horas exercitam renderização do consumidor; não comprovam que todas as rotas oferecem visita em cada uma dessas horas.

Nenhum hook muda custo, recompensa, relógio, gate ou ordem narrativa. A regressão do despachante será registrada separadamente. Não é campanha inteira nem audição: SDL dummy.

## Inspeção e continuidade

Comparações abertas visualmente: sete CGs, sprites e referências de cenário do manifesto. Os materiais, figurinos e objetos identitários correspondem às referências. Noites Pontes Janela/Plantão e foyer foram inspecionadas; iluminação localizada das luminárias, mural, cestos e teto mantêm a identidade sem exterior diurno na CG. Corredor e balcão mantêm azulejos/vitrine/estante; academia mantém banco, recepção e mural, sem janela externa na composição. Isso sustenta reuso do enquadramento, não comprova execução universal.

| CG | Parecer de composição em ampliada | Pendência |
|---|---|---|
| Mostra | Cartão na mão, rosto e gesto visíveis; só dupla | Recaptura final sem aviso transitório para apresentação editorial |
| Cineclube | Rosto visível, envelope abaixo da faixa | Correção localizada em produção |
| Portfolio | Janela e gesto reconhecíveis, parte inferior do zine encoberta | Nenhuma correção de arte exigida nesta inspeção |
| Catálogo | Livro, caixa e ponta do dedo sob a caixa de diálogo | Correção localizada encaminhada |
| Academia | Mural e gesto superior legíveis; banco inferior parcialmente coberto | Nenhuma correção de arte exigida nesta inspeção |
| Voluntariado | Retirada da fita e cartão vazio reconhecíveis | Nenhuma correção de arte exigida nesta inspeção |
| Animais | Rosto de Pingo parcial e pata escondida em ampliada | Correção localizada em produção |

Faixa segura observada: aproximadamente y560 na fonte 1672×941. A recomendação anterior y650 não bastou. Não diminuir texto acessível para acomodar arte.

## Histórico da verificação

- Primeiro ensaio: interrompido após timeout na Mostra; ação `Return` da fixture não selecionava opção pela UI. Substituída por cliques nos controles reais. Notebook flutuante veio da restauração do overlay da abertura depois de `Hide`; corrigida ordem do setup. Não eram defeitos do consumidor real.
- Segunda rodada: 49/251 passou. Capturas `capturas2/sete` são as referências desta revisão. Avisos transitórios de favor/conquista ainda podem aparecer; não ocultam os gestos centrais aprovados e não são conteúdo pintado.
- Mural: implementação usa registro real da rota e revisão demonstrada; semana 8 sozinha deixa vazio. Duas lembranças foram reduzidas e reposicionadas no quadro, sem mudar índices salvos, posse ou destino; slot direito afastado do porta-lápis. QA do quarto em andamento.

## Marco técnico encerrado às 02h21

Janela 02h10–02h21: sete CGs **49/251**, quarto **8/48**, regressão de favores **31/107**, fachadas **7/38**. Lint 02h20m59 sem diagnósticos. [Snapshot de hashes](snapshot-qa-sete-quarto.json), [logs e capturas atuais](evidencias-sete-quarto/). SDK liberado.

O quarto foi inspecionado com o mural e as duas lembranças visíveis; coleta/hover normal e ampliada preservam notebook/celular, e mover o mouse sobre o despertador não foca o celular. Saves das três rotas preservam marcos e objetos; semana isolada não preenche o mural. Primeira fixture esquecia aceitar os favores antes de entregar lembranças: corrigida sem afrouxar regra de posse. Segunda fixture usava scene expression sem os atributos esperados pelo overlay: corrigida para os mesmos aliases explícitos usados pelo quarto. As primeiras capturas do mural sem render e com avisos são históricas, não evidência final.

República e Aceleradora: quatro arquivos entregues e comparados aos sprites do mapa. Base diurna reutilizada em 9h/15h, noite em 19h; República mantém céu azul/sol diurno, Aceleradora luz difusa. Chegada já vista não repete; retorno para casa usa a fachada, sem minutos adicionais. A abertura permanece dentro do quarto com o mesmo alarme. Demais seis famílias aguardam entrega do artista.

O catálogo confirma execução amostrada de quatro CGs; as três com oclusão continuam sem promoção visual. Fontes anteriores de Joice ficam com evidência superada quando o hash do registro compartilhado muda; não atualizamos hash histórico para fingir reexecução.

## Verificação documental desta rodada

Gerador atualizado: 776 arquivos, 649 referências estáticas, 110 reservas, sete arquivados e dez imagens com execução amostrada confirmada (quatro CGs, quatro fachadas e duas bases do quarto). Esses números não contam fichas aprovadas. Verificador passou para os 776 arquivos/hashes/fontes, 2.869 links HTML, 83 movimentos preservados e três regressões de classificação.

Lightbox e seção Ocorrências inspecionados em 1440×1000 e 390×844, sem transbordamento horizontal; Galeria localiza corretamente a CG do portfólio, com links de script/teste/captura e alcance explícito. Evidências: [desktop](evidencias-sete-quarto/catalogo-desktop.png) e [mobile](evidencias-sete-quarto/catalogo-mobile.png). As capturas documentais ficam separadas das 98 capturas de motor do snapshot. Servidor local encerrado após a revisão. Ainda não há congelamento ou determinismo final: produtores continuam entregando arquivos.
