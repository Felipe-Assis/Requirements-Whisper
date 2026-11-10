# Joice · dois looks propostos e uma expressão

Artes de conceito geradas em 10/11/2026, por pedido do usuário. **Não implementadas no jogo.** Nenhum sprite ou arquivo de runtime foi substituído.

| Arquivo | Proposta | Referência |
| --- | --- | --- |
| [praia.png](praia.png) | Camisa azul listrada solta e aberta, top preto, shorts claros, chinelos de dedo com tiras azuis e óculos no cabelo. | Foto `joice 8.png`, encontrada e inspecionada em Downloads/Joice. A foto corta a parte inferior: os shorts completam a proposta; os chinelos atendem à descrição explícita do usuário. |
| [casual-preto.png](casual-preto.png) | Vestido preto casual com decote assimétrico e faixa no pescoço, saia com pregas e sandálias de tira. | Foto `joice 5.png`, com identidade e proporções dos sprites atuais. |
| [casual-preto-chiclete.png](casual-preto-chiclete.png) | O mesmo look casual, com uma pequena bolha rosa na boca. É uma expressão adicional, não um terceiro look. | Edição da arte casual acima, usando `joice 4.png` para o gesto com chiclete. |

As três imagens atuais são PNG RGBA de 1024 × 1536, com personagem de corpo inteiro. A revisão removeu o halo das primeiras versões e deixou o cabelo preto, com reflexos frios. Mantém Joice adulta, pele morena, cachos longos, argolas, curvas, roupas e expressões. A bolha é uma imagem estática, sem animação de mastigação. São conceitos documentais; não passaram a integrar os sprites do jogo.

O primeiro estudo de praia usava sandálias rasteiras e continua preservado como histórico em [praia-estudo-sandalias.png](revisao-anterior/praia-estudo-sandalias.png). As três versões imediatamente anteriores, ainda com halo, e sua documentação estão em [revisao-anterior](revisao-anterior/manifesto.json), com hashes. Não representam looks adicionais.

## Verificação do recorte

As três artes foram renderizadas no Edge sobre fundo claro `#faf8f2` e escuro `#18232f`. A inspeção visual confirmou a retirada da mancha difusa ao redor da figura e a continuidade do cabelo preto. Conferir apenas a existência de alpha havia deixado passar o defeito nas versões anteriores.

- [Praia sobre os dois fundos](verificacao/praia-fundos.png): camisa listrada, shorts e chinelos de dedo preservados.
- [Vestido preto sobre os dois fundos](verificacao/casual-preto-fundos.png): decote, pregas, pose e sandálias preservados.
- [Chiclete sobre os dois fundos](verificacao/casual-preto-chiclete-fundos.png): mesma roupa e pequena bolha preservadas.

As capturas são composições de QA, não cenas do jogo. Os PNGs finais foram copiados diretamente das saídas da ferramenta, sem redimensionamento, recorte ou edição de pixels por script.

## Continuidade

Os looks atuais revisados foram `campus`, `casa`, `passeio`, `chuva` e `celebracao`, em `game/images/characters/joice/`. O vestido preto e a roupa de praia ampliam esse conjunto; não são renomes dos looks atuais. Não alteram a agenda, a presença, o convite da casa ou qualquer condição narrativa.

As fotos originais ficaram em `C:/Users/Felipe/Downloads/Joice/`, sem remoção ou edição. Elas foram usadas como referência de criação e não foram copiadas para o catálogo público. Os arquivos originais produzidos pela ferramenta também foram preservados na pasta padrão indicada em [proveniencia.json](proveniencia.json).

## Geração e instruções usadas

Ferramenta: `image_gen.imagegen` integrada, com `transparent_background: true`, referências locais e geração/edição orientada por imagem. Não foi usada API paga por script nem pós-processamento gráfico por Python.

**Revisão atual — direção dos três prompts:** editar cada arte anterior; usar o sprite do campus somente como referência da identidade adulta. Corrigir o cabelo para preto com reflexos frios e remover o fundo inteiro, inclusive halo preto, branco e alaranjado. Pedir alpha transparente fora da silhueta, sem gradiente, vinheta, sombra ou matte pintado. Preservar rosto, tom de pele, curvas, cabelo cacheado, roupa, pose, mãos, calçado e expressão de cada alvo. Na praia, manter os chinelos de dedo; na variante de chiclete, manter a bolha pequena. Os três prompts finais completos estão em [proveniencia.json](proveniencia.json).

Os parágrafos abaixo registram a direção dos estudos anteriores; os arquivos atuais foram corrigidos pela revisão descrita acima.

**Praia — direção do primeiro estudo:** criar uma única figura de corpo inteiro para visual novel, preservando a identidade adulta, rosto, tom de pele, cachos e proporções de Joice dos sprites atuais. Usar a foto 8 para camisa azul e branca listrada, folgada e aberta, top preto, óculos no cabelo e acessórios azuis. Completar a parte inferior não visível com shorts claros simples e sandálias baixas. Pose relaxada, anatomia adulta, mãos e pés visíveis, mesma linguagem de linhas limpas e sombras suaves, sem telefone, texto, cenário ou marca d'água; fundo transparente. Esse resultado ficou apenas como histórico.

**Praia — correção pontual do calçado:** editar o estudo preservado e trocar somente as duas sandálias por chinelos de dedo casuais, solado baixo bege e tiras azuis em Y, sem fechos nem tiras no calcanhar. Preservar identidade adulta, rosto, pele, cachos, óculos, acessórios, roupa inteira, mãos, pose, posição das pernas e pés, enquadramento, estilo e transparência. O prompt completo da edição está em `proveniencia.json`. A prévia foi inspecionada para confirmar os chinelos e a continuidade do conjunto.

**Vestido preto — direção do prompt:** preservar a identidade adulta dos sprites atuais e transformar a roupa da foto 5 em look adicional de visual novel. Vestido preto casual sem mangas, decote assimétrico/cruzado com faixa estreita no pescoço, saia curta com pregas e sandálias pretas de tira com salto baixo. Corpo inteiro, postura natural com uma mão na cintura, rosto amigável, cachos soltos, argolas, sem telefone ou objetos novos. Linhas e sombreamento compatíveis com os sprites, fundo transparente, sem texto ou cenário.

**Chiclete — edição:** usar a imagem casual recém-gerada e a foto 4; alterar apenas boca e região imediata da bochecha para uma pequena bolha translúcida rosa-clara, aproximadamente 1,1 vez a largura da boca e abaixo do nariz. Preservar rosto adulto, cabelo, vestido preto, faixa no pescoço, pregas, pose, mãos, sandálias, corpo inteiro, enquadramento, estilo e transparência. A variante resultante foi inspecionada visualmente junto à base.
