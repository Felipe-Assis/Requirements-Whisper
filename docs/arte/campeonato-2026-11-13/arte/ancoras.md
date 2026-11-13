# Âncoras para avaliação

Geradas exclusivamente pelo builtin image_gen. Uma chamada por asset; Tomás recebeu uma segunda chamada para aproximar o acabamento do elenco. Os arquivos A são propostas de âncora aguardando avaliação antes da expansão.

| Personagem | Final candidato | Nativo builtin |
|---|---|---|
| Tomás Azevedo | game/images/characters/copa_tomas/a_prancheta.png | exec-ed96f48b-8e6c-4a75-ac30-3a3f376af781.png |
| Danilo Moura | game/images/characters/copa_danilo/a_papel.png | exec-fe7f5a33-2043-4c6c-b0bc-4df86ae68ab7.png |
| Renato Nakamura | game/images/characters/copa_renato/a_notebook.png | exec-d4cbe1c6-799f-4be9-840b-b4b13c0cf692.png |

Origem builtin: C:/Users/Felipe/.codex/generated_images/01a1d559-ebec-70a0-bae7-e0b11faa50fe/. Nativos arquivados sem edição em X:/dev-tmp/requirements-whisper/campeonato-13nov/arte/ com os mesmos nomes. Tomás v1 (exec-9f897ae8-d35b-43c9-ad77-deb281b481cd.png) está rejeitado pelo acabamento mais naturalista. Seu snapshot adicional tomas-anchor-v1.png também está no X:.

Prompts integrais: prompt-tomas-v1.txt, prompt-tomas-v2.txt, prompt-danilo-a.txt, prompt-renato-a.txt. A chamada Tomás v2 usou Tomás v1 como alvo e developer_test/confident.png como referência explícita de estilo. As gerações iniciais usaram descrição derivada das oito referências inspecionadas; não foram enviadas referências de arquivo nessas chamadas.

QA visual do retorno image_gen: três homens de corpo inteiro, sapatos completos, roupas A aprovadas e mãos sustentando props sem mesa ou banco. Identidades distintas; Tomás largo e ruivo com sardas, Danilo negro de rosto longo e cabelo crespo curto, Renato de rosto arredondado, cabelo preso e óculos ovais. Tomás v2 tem olhos maiores e contorno mais simples que v1. Danilo e Renato ainda precisam de avaliação comparativa de acabamento antes de virar matrizes de variação.

QA técnico somente leitura via Pillow, sem edição: ancoras-qa.json contém dimensões, SHA256 e bbox alfa exato e limiar 128. Todos RGBA 1024x1536, alfa 0–254 e mais de um milhão de pixels totalmente transparentes cada. O preview retornado mostra cor difusa em RGB fora do recorte, mas pontos de verificação nessa região têm alfa zero; não confundir RGB oculto com fundo opaco. Existem resíduos de alfa baixo fora do corpo (diferença entre bbox bruto e limiar 128), precisam avaliação sobre fundo do motor. Baselines efetivas diferem poucos pixels (1515–1522) e cabelo começa em 8–32; aprovação de alinhamento ainda pendente. Nenhum pixel foi reescalado, recortado ou limpo programaticamente.

O view_image do Tomás v2 foi chamado e retornou visual praticamente vazio nesta ferramenta, apesar de alpha central 253 e retorno image_gen exibir personagem; limitação do preview registrada, sem alegar teste do motor. Sem SDK, composição HTML ou validação em runtime.

Próxima etapa: avaliação das três âncoras pelo coordenador; depois 15 variações e CG dia/noite. Nomes contextuais do contrato substituem a convenção genérica inicial, conforme mensagem msg_9a71ee1118a5. Para b_banco, propor conversa em pé com antebraço junto ao quadril, sem apoio invisível, caso o runtime não forneça banco alinhado.
