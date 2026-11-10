# Direção visual da Joice

## Revisão de 10 de novembro

Os 17 sprites de corpo inteiro foram editados pelo gerador integrado, mantendo rosto, cinco roupas, acessórios, expressões e gestos. A cintura ficou menos estreita, com quadril e busto discretamente mais cheios. O retrato foi preservado, pois o ajuste solicitado é de proporções corporais.

Os 18 arquivos anteriores continuam em `referencias-2026-11-10/joice/sprites/`, acompanhados de uma cópia do manifesto original. O atlas oferece comparação por roupa e expressão. `joice-proveniencia.json` descreve agora os arquivos ativos e aponta os anteriores com seus hashes. Nenhum PNG foi esticado, recortado ou reencodificado por script.

O registro de 9 de novembro abaixo descreve a criação original; as capturas daquela data são históricas. A revisão atual tem comparação no motor com Emily, além da inspeção individual dos sprites. Joice conserva maior detalhamento de cabelo e tecidos; isso não implica acabamento idêntico ao de todo o elenco antigo.

## Registro original

Data: 2026-11-09. Foram preservados a base de campus aprovada e seus traços de identidade: rosto, pele, sobrancelhas, olhos, sorriso e cachos escuros abundantes. As referências pessoais foram fornecidas pelo usuário para orientar a semelhança; fotos e caminhos de fotos não foram copiados para o repositório. Os figurinos são escolhas artísticas para as ocasiões da personagem.

## Conjunto entregue

São 18 PNGs: a base aprovada e 17 novas gerações pelo `image_gen` integrado. Cada variação teve uma chamada própria. As quatro bases de figurino foram inspecionadas antes de gerar as respectivas expressões, usando a própria roupa como referência para conservar sua construção.

| Conjunto | Direção visual | Estados |
| --- | --- | --- |
| Campus | Malha castanha, jaqueta curta carvão, jeans, tênis creme, caderno sage | neutral, thinking, positive, caring, laugh |
| Casa | Cardigã sage, camiseta marfim, calça confortável terracota, chinelos, cachos meio presos | neutral, thinking, positive |
| Passeio | Vestido midi ocre de gola halter, cinto fino, sandália baixa, cachos soltos | neutral, thinking, positive |
| Chuva | Jaqueta azul-petróleo, blusa creme, jeans escuro, botinhas e guarda-chuva fechado | neutral, thinking, positive |
| Celebração | Vestido plum/fúcsia com flor no ombro, sapatos baixos e coque cacheado | neutral, thinking, positive |
| Retrato | Rosto e ombros com roupa de campus, para contato e atlas | portrait |

Todos estão em `game/images/characters/joice/`. Os sprites de corpo inteiro têm 1024×1536 pixels; o retrato é quadrado, 1254×1254. Os arquivos preservam a transparência gerada, sem recorte ou edição posterior por script.

## Revisão e limites

Foram inspecionados rosto, cachos, roupa, acessórios, mãos, pés e diferenças entre as expressões. O guarda-chuva permanece fechado nas três poses de chuva. O gesto de cuidado e o riso do campus são imagens distintas das três expressões regulares.

`joice-proveniencia.json` registra prompt integral, fonte gerada, referência de arte, destino, atributo do runtime, hashes, dimensões e alpha de cada imagem. A autorização das referências pessoais aparece apenas como “referência pessoal fornecida pelo usuário”.

Os testes de `tools.test_joice_arte` verificam os 18 arquivos, transparência, dimensões, hashes distintos e a correspondência da procedência, incluindo ausência de caminhos das fotos no manifesto. A revisão de composição, foco, fonte maior e save/load no SDK é coordenada separadamente; esta revisão de arte não a substitui.
