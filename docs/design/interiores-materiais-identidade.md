# Identidade dos interiores: materiais e cor

## Diretriz confirmada pelo usuário

Preservar a estrutura dos cenários e das cenas. Diferenciar materiais, cor e pequenos detalhes. Não redesenhar plantas, mudar portas, câmera, mobiliário ou posições dos objetos interativos como consequência desta revisão.

## Comparação visual inicial

Foram examinados startup_coworking_manha, central_atendimento_manha, galeria_bancada, pontes_sala_manha e academia_estudio. Há repetição de luz dourada, madeira, plantas e esquadrias verdes. O corporativo já se distingue pelo carpete e pelas divisórias; a startup tem arquitetura reconhecível. O objetivo é reforçar essas diferenças, não apagar a identidade dos lugares.

| Família | Direção proposta de acabamento | Preservar |
| --- | --- | --- |
| Saúde | Branco quebrado, verde-água, laminado claro, metal e piso lavável; luz diurna neutra | Planta e equipamentos, superfícies de trabalho e objetos usados pelo roteiro |
| Corporativo | Cinza, azul-petróleo, vidro, metal e laminado fosco; menos reflexos amarelados | Divisórias, carpete, mesas, terminais e circulação |
| Startup | Tijolo claro existente, turquesa, detalhes jovens e tampos menos alaranjados | Janelas históricas, coworking, planta e distribuição dos móveis |
| Academia | Piso funcional preservado no estúdio; paredes mais claras, equipamentos com cores próprias e metal | Área de movimento, barras, banco e posições de interação |
| Galeria/oficina | Bancada de trabalho com marcas de uso e madeira localizada, parede clara e peças metálicas | Azulejos, ferramentas e posição da bancada |
| Centro Pontes e residências | Manter madeira e acolhimento como contraste dos espaços profissionais; luz coerente com o horário | Arquitetura comunitária/doméstica e objetos narrativos |

Esta tabela contém propostas da direção de arte, não alterações já aplicadas. A primeira passagem deve priorizar ambientes profissionais mais confundíveis; não regenerar todos por sistema.

## Execução e verificação

1. Registrar arquivo, variantes de horário/clima, referências, pontos clicáveis e CGs relacionadas antes de editar.
2. Editar com image_gen usando o cenário existente como referência explícita. Alterar somente acabamento, cor e pequenos detalhes autorizados; preservar o arquivo anterior e a proveniência.
3. Comparar antes/depois: portas, quinas, mesas e objetos interativos devem permanecer no mesmo lugar. Se a geração deslocar elementos, rejeitar a versão; não deslocar hotspots para encobrir a regressão.
4. Atualizar manhã/tarde/noite da mesma sala com os mesmos materiais. A iluminação muda com o tempo, a arquitetura não.
5. Conferir sprites sobrepostos, navegação interna, objetos, caixa de diálogo e HUD. Verificar correspondência com as CGs; mudanças de câmera das CGs continuam independentes desta revisão de acabamentos dos fundos.
6. Apresentar comparações no HTML e distinguir proposta, arte gerada, integração e teste. Não declarar esta revisão concluída junto com os testes anteriores de gestos.

Estado: escopo confirmado; seleção final de arquivos e produção pendentes. A rodada de CGs e os três sprites extras de Joice continuam em andamento e têm prioridade antes de expandir a produção de fundos.

## Preferência e seleção confirmadas depois da primeira comparação

O usuário confirmou: “Eu particularmente gostei dos mais recentes”. Usar esses cenários como referência de acabamento, texturas e riqueza ambiental. Elevar os antigos seletivamente; não simplificar os recentes para igualar. O quarto vazio é uma base de composição, não falta de inventário pintado: sinais pessoais/universitários mutáveis continuam em objetos e camadas, sem duplicar notebook, celular, materiais ou presentes.

Seleção e dependências estão em [interiores-cgs-dependencias.md](interiores-cgs-dependencias.md). Ordem confirmada: fundos e variantes primeiro, CGs afetadas depois, QA final por último. Piloto autorizado: somente consultório Saúde dia/noite como candidatos em `docs/arte/interiores-piloto/`, sem substituir `game/` antes da revisão. Quarto fica para o lote seguinte; escritório compartilhado exige cuidado porque atende Saúde e Corporativo. Nenhuma câmera, porta, móvel ou hotspot pode ser movido por esta revisão.
