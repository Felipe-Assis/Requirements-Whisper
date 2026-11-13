# CGs de favores — produção de 13/11

Ownership: arte e proveniência. Runtime, catálogo e SDK pertencem ao integrador `ctx_a82e04be1330`. Autorização do coordenador: sete CGs (Mostra, Cineclube, Portfólio, Catálogo, Academia, Voluntariado e Animais), produzidas depois de ler e receber confirmação de `contrato-consumidores.md` (mensagem `msg_7d7c3149e31a`). Sete âncoras entregues; cobertura em jogo ainda depende da integração.

## Andamento

- [x] Ler skill imagegen e contrato inicial do integrador.
- [x] Abrir referências dos sete personagens e ambientes com view_image.
- [x] Confirmar ganchos, IDs, local, horário e figurino com integrador.
- [x] Gerar, inspecionar e entregar individualmente as sete CGs autorizadas.
- [x] Consolidar prompts, hashes, limites e QA visual.

TodoWrite não disponível; esta lista registra o andamento. Novos caminhos entregues: `game/images/cgs/favor_<id>.png`, conforme padrão CGS existente. Nenhum arquivo preexistente foi sobrescrito. Manifesto: `cgs-favores-manifesto.json`; prompts individuais `prompt-favor-*.txt`, todos nesta pasta. Ferramenta: image_gen built-in; não houve edição por Python. O script de conferência apenas leu assinatura/dimensões/hashes e escreveu JSON.

## Referências vistas e correções da proposta

| CG | Personagem visto | Ambiente visto | Restrição |
|---|---|---|---|
| Mostra | `game/images/characters/helena/neutral.png` | `game/images/bg/mostra_auditorio.png` | Vestido vinho, cabelo grisalho, óculos amarelos, brincos turquesa; gesto de demonstração, não prêmio. |
| Cineclube | `game/images/favores/personagens/celina_preparo_conferir.png` | `game/images/favores/bg/cine_foyer_tarde.png` | Camisa azul acinzentada, óculos verdes; roteiro contém fala presencial de Ademar, mas composição pode enquadrar apenas Celina sem inventar identidade dele. |
| Portfólio | `game/images/characters/nara/neutral.png` | `game/images/favores/bg/galeria_corredor_tarde.png` | **Corredor**, não bancada de reparos: `FAVORES_ETAPA_POI` resolve preparar para `favor_galeria_corredor`. Jaqueta lilás e saia vinho. |
| Catálogo | `game/images/characters/sergio/retorno_neutral.png` | `game/images/favores/bg/galeria_balcao_tarde.png` | Homem ruivo maduro, barba grisalha, camisa mostarda, colete petróleo; luminária já saiu no retorno, não reaparece como mercadoria disponível. |
| Academia | `game/images/characters/malu/neutral.png` | `game/images/favores/bg/academia_recepcao_tarde.png` | Homem jovem, colete verde/bermuda cinza; revisão da folha do mural, sem vaga garantida. |
| Voluntariado | `game/images/characters/aline/neutral.png` | `game/images/favores/bg/pontes_sala_manha.png` | Blusa azul/saia amarela; cartões são disponibilidade, não oficina realizada. |
| Animais | `game/images/characters/bento/neutral.png`, `game/images/favores/animais/pingo_deitado.png` | `game/images/favores/bg/pontes_sala_tarde.png` | Homem de óculos redondos, camisa salmão; Pingo caramelo com peito/patas brancos e coleira verde. Sem adoção nem mudança de tigela. |

Também vistos: galeria_bancada e sala Pontes de manhã/tarde para comparação espacial. Ver consumidor final antes de selecionar horário; não aplicar noite azul sobre sol pintado. Rostos/gestos importantes acima da faixa inferior de diálogo. Referências preservadas no lugar, sem alteração.

## Fila posterior explícita

Prova (Helena) e Campus (Joice) continuam candidatos próprios, sem contar uma CG genérica de Joice como cobertura do Campus. Feira (Nair), Jantar (Lia/Guto) e Varal (Dora/Iara) dependem primeiro de referências canônicas e contrato; não gerar identidades novas nesta rodada. Concurso e Foto já possuem CGs específicas J3/J2/J1: revisar o vínculo ao favor, não duplicar por contagem. Objetivo é um momento pertinente por favor, com reutilização legítima dos já cobertos e produção posterior dos cinco ausentes fora deste lote, após feedback do coordenador.

## Limites

Inspeção visual não é QA de cena executada. Sem teste SDK ou mudança de runtime nesta produção. Os seis artefatos didáticos são implementados pelo integrador a partir de estados reais; não requerem novos PNGs decorativos.

## Revisão das saídas e cobertura

Todas as saídas do image_gen foram abertas visualmente no retorno da ferramenta. Sete finais são PNGs 1672×941, preservados byte a byte no destino; fontes originais e duas tentativas rejeitadas permanecem nos caminhos gerados registrados no manifesto. Referências não foram modificadas. Hashes de cada final, original, referência e prompt constam no JSON. A conferência automática confirmou assinatura PNG, dimensões, existência de referências e igualdade entre fonte aprovada e final.

| Final | QA visual e uso natural proposto | Limite para integração |
|---|---|---|
| `favor_mostra.png` | Helena madura, figurino canônico, mão encena retirada, cartões sem texto; auditório reconhecível sob spots. Sem exterior/sol, serve visualmente a mais de um período. | Só ramo dupla; ocultar quadro informativo e retirar antes do visitante. Cartão na mão não é presente entregue. |
| `favor_cineclube.png` | Celina preparo, expressão de dúvida, envelope e duas folhas; plafon, bilheteria e portas do foyer em contracampo. Sem janela/sol. | Falas/folha distinguem 12 e 18 minutos. Não há duração pintada. Mão inferior/envelope chegam à faixa de diálogo: conferir sobreposição no SDK e prever breve exposição sem janela de texto se necessário. |
| `favor_portfolio.png` | Nara mostra obra da janela baseada na referência existente, com tinta violeta na unha; corredor, azulejo, ventilador e vitrine preservados, arandela acesa. Sem exterior/sol. | A obra ocupa uma abertura do zine como ilustração, não define ordem/amostra escolhida; final do caderno não revelado. Não confundir mostrar com publicar. |
| `favor_catalogo.png` | Sérgio masculino e roupa de retorno; balcão e prateleiras sob pendente, sem exterior/sol. Caixa e pano, luminária vendida ausente. | Primeira tentativa tinha globo na página e gesto baixo; edit corrigiu para desenho da caixa e elevou gesto. Não pintar descrição escolhida. Livro ainda pode tocar limite superior do textbox; testar. |
| `favor_academia.png` | Antônio masculino canônico no banco, indica mural e passagem; recepção/estúdio sob luminárias azuis, sem janela externa/feixe solar. IDs/pasta `malu` preservados. | Aviso tem linhas neutras, nenhuma vaga/horário confirmado. Gesto inferior pode tocar diálogo; gesto do mural e rosto ficam livres. |
| `favor_voluntariado.png` | Aline retira fita de cartão vazio, ainda rascunho; sala janela com decoração permanente e iluminação dos pendentes. Sem exterior/sol. | Não existe oficina realizada nem escala confirmada. Mural comunitário é decoração preexistente, não resultado do favor. |
| `favor_animais.png` | Bento masculino canônico recua cadeira; Pingo caramelo, coleira verde e patas/peito brancos, pata estendida. Edit elevou rosto/pata acima de y650. | Contracampo usa paredes, móveis e cestos comuns às referências sala janela e plantão, sem exterior/sol: candidato para ambas e todos períodos. Confirmar seletor e limpeza do envelope do favor no jogo; não houve adoção, foto, presente ou tigela movida. |

**Variantes:** nenhuma incompatibilidade temporal explícita apareceu nos sete contracampos finais; não foi aplicado filtro azul nem apagada janela de uma base existente. São câmeras novas voltadas para o interior, mantendo materiais e elementos identificadores. Portanto não proponho sete versões noturnas automáticas. O integrador deve conferir cada período natural válido e, para Bento, sala janela e plantão: se uma diferença concreta exigir variante, registrar caso/captura e pedir autorização ao coordenador. Fallback sem CG é apenas provisório e não fecha cobertura. Arquivo existente/declarado não prova execução.

## Camadas e áreas de atenção

Não há novos hotspots. Manter texto contextual nas screens/folhas já existentes; nenhum quad é necessário para usar as CGs como momentos narrativos. Se a integração optar por projeção de texto, estas medidas são apenas candidatas na fonte 1672×941, a validar em captura: campo direito do catálogo aproximadamente (800,607), (997,607), (1048,685), (839,702); aviso de Antônio aproximadamente (886,190), (996,204), (998,352), (882,343). Não existe texto final aprovado para colar automaticamente nessas superfícies. Evitar sobrepor mãos e não duplicar sprites/NPCs presentes na CG.

Pendente exclusivamente da integração: execução dos sete ramos, todos os horários/fundos naturais, recusa/cancelamento, restauração após CG, textbox, leitura ampliada e salvar/carregar. O manifesto marca `runtime_qa=false` para todos. Avisos individuais com caminho e hash enviados ao integrador durante a produção.


## Supersessao por QA de texto ampliado em 13/11

As observacoes anteriores sobre gestos inferiores de Cineclube, Animais e Catalogo descrevem as primeiras ancoras. As tres foram substituidas apos capturas reais com texto ampliado: envelope, pata de Pingo e gesto sobre caixa/desenho foram reposicionados acima da faixa coberta a partir de aproximadamente y560. O manifesto registra fontes atuais, prompts de revisao e originais em `_deprecated/cgs-antes-texto-ampliado`; novas capturas no motor permanecem responsabilidade do integrador. Para o Catalogo, o quad aproximado antigo listado acima esta supersedido e nao deve orientar novas camadas.
