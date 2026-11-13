# Fachadas e correções de composição — 13/11

Registro histórico da janela 02h38–03h03. As pendências de CGs/abrigo abaixo foram supersedidas pela [janela final 03h20–03h33](qa-cgs-favores-final.md); capturas e hashes deste relatório permanecem os da respectiva versão.

Janela encerrada às 02h51, SDK liberado, sem freeze. O relatório anterior `qa-sete-cgs-quarto.md` permanece como histórico de versões; as capturas antigas não comprovam os hashes novos. [Snapshot parcial](snapshot-qa-revisao-parcial.json) e [157 evidências: 152 capturas e cinco logs](evidencias-revisao-fachadas/). A renomeação para Antônio, conduzida pelo coordenador, exige captura textual posterior da Academia.

## Fachadas

Conferidos os 16 hashes de `fachadas-lacunas.json`. Oito famílias integradas: República, Aceleradora, Bandejão, Café da esquina, Mercado, Cineclube, Galeria e Academia. As seis últimas passaram pela comparação visual com seus sprites do mapa antes da integração. Dia é compartilhado entre manhã e tarde; noite tem imagem própria. Não houve alteração de agenda, custo, desbloqueio ou ordem da abertura.

`fachadas_progresso`: **55 casos/392 asserções**, cobrindo 9h/15h/19h, normal/ampliada, primeira chegada, repetição, consulta forçada e retorno para casa. `fachadas_transporte`: **16/160**, passando pelo transporte real até os oito destinos, com transições ligadas/desligadas, Escape/Enter, save/load, rollback e retorno ao interior. Relógio, energia e cobrança permanecem consistentes; canal de viagem termina após o fade.

Corrigida identidade do cenário na chegada: o displayable agora recebe o tag `bg` com o nome do arquivo. Dezesseis bindings em `audio_local.json` reutilizam cidade/cidade_noite. O arquivo estava sem diferenças antes desta edição; nenhum asset, voz ou mix foi alterado. A identidade e resolução sonora foram verificadas, sem audição artística (SDL dummy).

Capturas diurnas/noturnas das oito famílias foram abertas. O recorte central 16:9 conserva a identidade, mas corta parte da calçada/base das portas em algumas vistas. Não há ator ou hotspot sobre essa tela de chegada. Não se trata de vista arquitetônica integral. Os quadros do Cineclube permanecem neutros, sem anunciar sessão inexistente. As outras quatro famílias antigas e dois exteriores reutilizados não foram revalidados nesta amostra. A renderização às 19h não autoriza ingresso em local fechado pela agenda.

## CGs

Revisões inspecionadas em arquivo e nas capturas ampliadas: envelope de Celina, pata/focinho de Pingo e livro/caixa/dedo de Sérgio agora ficam acima da caixa de diálogo. As versões anteriores foram preservadas pelo produtor em `_deprecated/cgs-antes-texto-ampliado`. Retornos e estados continuam no mesmo consumidor, sem alterar escolhas.

A CG da prova chegou durante a janela e foi comparada ao sprite `helena/retorno_neutral.png`: mesma roupa, cabelo e acessórios; folhas não antecipam nota ou revisão. Integrada no retorno, entre a fala sobre o enunciado e a folha devolvida. Teste inicial encontrou texto de clique corrompido na fixture; não era defeito do consumidor. Fixture corrigida: rodada completa passou **55 casos/269 asserções**, oito CGs incluindo Prova. Gestos e folhas foram inspecionados na caixa ampliada; a nota revisada não aparece antes da escolha.

Quarto passou **14/84**, incluindo normal/ampliada, coleta e progresso das três rotas. Mural e lembranças ficam no quadro, fora do porta-lápis; alarme não ativa o hotspot do celular e a coleta continua preservando inventário. Transporte repetido com Skip explícito passou **17/163**, supersedendo o 16/160 inicial. O modal interrompe Skip ao receber Escape; a fixture retoma Skip após a chegada, como o usuário faria. Lint 02h51m18 limpo; 26 testes Python de áudio, catálogo e documentos passaram. Primeira invocação Python estava sem `tools` no caminho de importação, corrigida sem alteração de produto.

## Limites e próximas entregas

Recebimento posterior: `favor_feira_noite.png` (`5ba95f72d34a2e88b9f6bec84fb2a90a6d67b8f116b7895d39136e6a15923a7c`) e `favor_varal_chuva_noite.png` (`92bcfc8815d6ebf887b55cc66ab037d092ca12aba665eb9be8552d1fd1f49f30`) tiveram hashes conferidos e imagens abertas pelo integrador. Na Feira, mesa e gesto estão visíveis sob iluminação das fachadas; no Varal, envelope, etiqueta e painéis vazios estão visíveis, com iluminação dos spots e postes, sem chuva caindo ou exposição montada. Isso registra inspeção dos arquivos, não aprovação da transição no motor. O fundo vazio noturno do abrigo e o manifesto consolidado ainda aguardam entrega.

Atualização 03h03: a pendência textual da Academia foi resolvida. O pipeline PowerShell/Python havia gravado `Ant?nio`; a substituição por escape Unicode corrigiu os 11 arquivos afetados, sem renomear IDs. Varredura posterior não encontrou esse literal. O recorte dos cinco preparos passou **30 casos/210 asserções**, com 60 capturas, e o lint às 03h03m23 ficou limpo. A captura ampliada da Academia foi aberta e mostra **Antônio** corretamente. [Snapshot desta versão](snapshot-qa-antonio.json), [captura ampliada](evidencias-antonio-corrigido/academia_h16_maior.png) e [log](evidencias-antonio-corrigido/test.txt). Os quatro PNGs de objetos/artefatos da Academia continuam neutros, sem nome impresso. As evidências anteriores permanecem históricas; esta repetição não revalida Mostra, Catálogo ou Prova após a mudança da fonte compartilhada. SDK novamente liberado.

Campus já tem âncora recebida; o lote consolidado e as variantes noturnas ainda aguardam entrega. Foi confirmada uma lacuna de continuidade no Varal: o abrigo noturno atual é uma coloração da base diurna. A coordenação autorizou uma base noturna própria ao artista existente, preservando geometria, corda e apoios, sem chuva caindo ou exposição antecipada. Integração e teste de entrada/CG/saída aguardam o arquivo estável; nenhum gate foi alterado.

Feira e Varal precisam variantes noturnas: os gates restringem semanas/blocos, não eliminam a noite alcançada no bloco principal; produtor recebeu os nomes exatos. Âncoras de Feira/Jantar/Varal recebidas, Campus e manifesto consolidado aguardados. Não promover arquivo recebido a execução confirmada antes dos testes e hashes correspondentes. Não houve campanha integral, teste web ou audição artística.
