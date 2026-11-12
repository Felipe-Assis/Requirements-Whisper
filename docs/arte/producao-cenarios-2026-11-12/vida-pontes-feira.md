# Vida em Pontes comum e praça da feira

Entrega de 12/11/2026, restrita às famílias 64/65. Seis caminhos PNG, cinco imagens distintas, produzidas com `image_gen` built-in e inspecionadas individualmente. Prompts integrais, fontes, descartes, originais, dimensões e SHA-256 estão em `vida-pontes-feira.json`. Não houve SDK, runtime, HTML, áudio, CG ou commit nesta frente.

## Arquivos e consumidores

| Caminho em `game/images/favores/bg/` | Uso e estado |
|---|---|
| `pontes_sala_manha.png` | Base diurna da sala comum, estado janela; substituição com backup. |
| `pontes_sala_tarde.png` | Mesma sala no plantão, luz de fim de tarde; substituição com backup. |
| `pontes_sala_manha_noite.png` | Nova noite real para estado janela. |
| `pontes_sala_tarde_noite.png` | Nova noite real para plantão; cópia intencional da mesma imagem noturna. |
| `praca_feira_ocupada.png` | Nova feira aberta diurna, com mercadorias e figurantes. |
| `praca_feira_ocupada_noite.png` | Mesma feira aberta noturna, com luzes locais. |

Todos medem 1536×1024. As duas noites Pontes compartilham os mesmos bytes porque câmera, sala e conteúdo fixo são iguais; janela/plantão são estados de uso selecionados pelo roteiro. A atividade específica continua em camadas. Não são duas gerações independentes nem uma noite por tint.

`game/logic/favores_mundo.rpy:195` seleciona feira nas semanas 7/8; `:197` escolhe janela ou plantão conforme etapa do voluntariado. `game/data/favores_historias.rpy:52`–`:53` situa passeio/retorno à feira nas semanas 7/8. Voluntariado e animais usam a sala comum; continuidade de caderno usa sala de fazer, fora desta produção.

Integrador confirmou em `msg_d39b52582128`: consumo noturno real no principal Corporativo s8, 18h–21h, e Pontes também no principal Startup s6; FAVORES_BLOCOS permite principal/legado sem corte horário adicional. Confirmou caminhos de feira e noites Pontes e assumiu aliases/seletores. Entrega dos seis caminhos comunicada em `msg_eb0114ee5c5c`.

## Conteúdo fixo e camadas

Pontes: três desenhos de acervo comunitário no mural (casas, folhas, colagem), aviso legível “CUIDE DO ESPAÇO / GUARDE OS MATERIAIS”, copo de lápis e pasta azul no extremo esquerdo da mesa. As seis cestas da estante foram mantidas após duas correções localizadas; não há livros substituindo cestas no final. Plantas, cadeiras, portas e varal permanecem. Centro/direita do tampo, chão e portas continuam livres.

Não foram pintados calendário, confirmação de Davi, oficina realizada, faixa sobreposta, caderno amarelo, tigela, Pingo, Aline ou Bento. O mural representa acervo anterior e normas permanentes, não resultado de ação do jogador. A sala continua sem pessoas pintadas para permitir plantão, conversa e acesso reservado sem duplicar personagens.

Feira: três vendedores anônimos distintos e uma visitante nas mesas laterais; livros, cerâmica, tecidos dobrados e cestas. Nair não está pintada. A mesa grande dianteira direita permanece vazia para luminária, caixa, rádio, porta-retrato e caderno de receitas, cujos estados já dependem de aceite/posse. O bebedouro foi restaurado na versão final: a primeira tentativa o usava como bancada; essa tentativa está descartada.

`praca_feira.png` permanece byte a byte igual ao backup para montagem/fechamento. Não usar as novas ocupadas como substituição global da praça nem como prova de evento fora das semanas/horários reais. O novo noturno aberto não autoriza acesso; os gates continuam no runtime. Não foi produzida noite vazia adicional porque o contrato pediu noite ocupada e preservação da base existente.

## Apoios, identificação e luz

Coordenadas estimadas no PNG nativo; cover1920×1080 corresponde a escala1,25 e recorte vertical100px. Confirmar no motor antes de aceitar encaixe.

- Pontes: faixa livre do mural aproximadamente x215–310/y410–503, quadrilátero sujeito à perspectiva; usar agenda/aviso contextual real, sem inventar data. Tampo livre principal x550–955/y493–516. Porta dos fundos preservada; hotspot existente da sala de fazer `(900,270,300,280)` no canvas não foi alterado. Tigela runtime `(700,930)` permanece no chão livre, não há tigela pintada.
- Feira: faixa suspensa aproximadamente TL(1048,274), TR(1261,247), BR(1260,331), BL(1047,347). Texto de identificação legível deve ser camada real em perspectiva, combinado com integrador; o PNG a deixa vazia. Nenhum horário ou preço foi inventado.
- Mesa de Nair: tampo dianteiro aproximadamente x1085–1497/y589–653. Os apoios atuais dos props estão em `game/logic/favores_mundo.rpy:307`–`:320`; precisam recaptura para contato e oclusão. Não se certifica que coordenadas anteriores já encaixam só por preservar a câmera.

Pontes noite remove sol e sombras de folhagem, usa pendentes/arandela e iluminação do cômodo posterior. Um poste aceso aparece na rua; não era distinguível na base diurna. Feira noite usa arandelas, lanternas nas mesas secundárias e cordão de luz ao fundo, com céu escuro e sem sol. São luzes de funcionamento noturno; a mesa de Nair continua livre, sem luminária narrativa pintada.

## QA e limites

Referências originais abertas antes da produção; âncora diurna Pontes corrigida e inspecionada antes das derivações, feira corrigida antes da noite. Cada resultado final foi visto, inclusive as correções. Conferidos presença/identidade de figurantes, cestas, bebedouro, mesa livre, avisos, portas e noite sem tint. As cinco imagens distintas foram decodificadas para conferir dimensão; seis hashes ativos iguais às fontes do gerador. O compartilhamento noturno Pontes foi verificado por igualdade de hash.

Há pequenas variações de textura, sombras, ornamentos e alinhamentos secundários próprias da geração; não prometer igualdade pixel a pixel. A tarde gerada tem reflexos quentes mais fortes que o original. A mesa dianteira da feira exige teste com props efetivos e diálogo; rostos e mãos dos figurantes são detalhes ilustrativos distantes, não sprites interativos. Não houve captura no motor, save/load, rollback, teste das portas ou validação do recorte com HUD. Aviso fixo legível no PNG não substitui texto acessível/localizável.

Originais imediatos em `vida-pontes-feira-originais/`; fontes finais e tentativas permanecem no diretório gerenciado do image_gen, com nomes no JSON. O temporário local descartável foi removido após a cópia final. A sala de fazer não foi editada. Nenhuma CG foi regenerada; cenas com Aline/Bento/Nair e transições devem ser conferidas pelo integrador, sem alegar continuidade já testada.

## Correção documental

`revisao-fechamento-conteudo.md/json` tinham acentos substituídos por `?` em frases geradas pelo pipe PowerShell/Python. Os trechos foram restaurados e os arquivos salvos em UTF-8 com BOM, preservando pareceres e hashes históricos. A revisão é um snapshot anterior: as pendências de arte das famílias64/65 são agora supersedidas por esta entrega; o QA runtime continua pendente. Nenhuma outra proposta P1 foi assumida nesta produção.

Rastreio concluído: leitura/contrato, backups, produção/correções, inspeção, cópia e hashes; próxima etapa é integração/QA pelo dono. TodoWrite não está disponível nesta sessão.
