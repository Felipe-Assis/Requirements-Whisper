# Separação dos escritórios — preparação de runtime

Segunda onda solicitada pela coordenação em 12/11/2026, durante o QA da primeira. Ainda não aplicada: aguardando os nomes finais e o manifesto da frente `ctx_cee44bc06817`. Não apontar um alias Compasso para a imagem Saúde como substituto temporário.

## Consumidores

- Saúde: conservar `escritorio_interior_{manha,tarde,noite,vazio,festa}` enquanto a frente refina os próprios caminhos e sua geometria. Os atos 1–5 e a observação Saúde semana 4 consomem esses aliases.
- Corporativo/Compasso: separar os `scene bg escritorio_interior_*` em `game/story/rota_corporativo/`, além da baia em `game/data/intermissoes_corporativo.rpy`. São consumidores diretos; não alterar o relógio, os labels, as escolhas ou custos.
- `MAPA_MEIOS.elevador.fundo` ainda menciona `escritorio_interior_vazio`. O novo seletor de viagens já resolve `transicao_elevador*.png`; não trocar esse campo por Compasso sem conferir os consumidores antigos.
- A central do Farol usa `farol_central_{dia,noite}` e não é a baia Compasso. A sala de reunião Saúde/S6 também é distinta (`escritorio_medica` / `saude_consultorio_dia`).

## CGs e geometria

A troca de fundo não atualiza uma CG. S1/S4 conservam escritório Saúde; C1/C2/C3 têm escritório/festa da rota Corporativo. Revisar a continuidade dessas cinco imagens depois de aprovar a nova arquitetura, sem editar seus PNGs neste worker. Em C1, o monitor composto tem retângulo próprio em `data/cgs.rpy`; qualquer alteração da CG exige medir novamente esse retângulo. S6 mantém a sala das médicas e não deve migrar por associação de nome.

Na integração, medir a faixa de piso e a mesa para sprites, sem aplicar o transform de campus aos escritórios. Produzir capturas de chegada, trabalho, festa e saída com fonte normal/ampliada, passando novamente lint e os testes afetados numa janela SDK exclusiva.

## Ocorrências corporativas a remapear após a entrega

```text
game/data/intermissoes_corporativo.rpy:25:             "bg": "escritorio_interior_tarde",
game/data/intermissoes_corporativo.rpy:26:             "bg_semana": {8: "escritorio_interior_noite"}, "abre": 1, "acoes": [], "icone": "programando"},
game/story/rota_corporativo\co_04_preparacao.rpy:11:    scene bg escritorio_interior_manha
game/story/rota_corporativo\co_01_chegada.rpy:32:    scene bg escritorio_interior_manha
game/story/rota_corporativo\co_09_historias.rpy:11:    scene bg escritorio_interior_manha
game/story/rota_corporativo\co_09_historias.rpy:128:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_06_avaliacao.rpy:12:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_06_avaliacao.rpy:141:    scene bg escritorio_interior_noite
game/story/rota_corporativo\co_14_comemoracao.rpy:11:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_14_comemoracao.rpy:51:    scene bg escritorio_interior_festa
game/story/rota_corporativo\co_13_arquitetura.rpy:148:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_11_inspecao.rpy:12:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_11_inspecao.rpy:161:    scene bg escritorio_interior_noite
game/story/rota_corporativo\co_18_implantacao_avaliacao.rpy:14:    scene bg escritorio_interior_noite
game/story/rota_corporativo\co_18_implantacao_avaliacao.rpy:46:    scene bg escritorio_interior_noite
game/story/rota_corporativo\co_10_almoco.rpy:87:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_17_testes_seguranca.rpy:12:    scene bg escritorio_interior_manha
game/story/rota_corporativo\co_17_testes_seguranca.rpy:240:    scene bg escritorio_interior_manha
game/story/rota_corporativo\co_15_gestao.rpy:152:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_15_gestao.rpy:169:    scene bg escritorio_interior_noite
game/story/rota_corporativo\co_16_codificacao.rpy:11:    scene bg escritorio_interior_manha
game/story/rota_corporativo\co_16_codificacao.rpy:123:    scene bg escritorio_interior_tarde
game/story/rota_corporativo\co_16_codificacao.rpy:207:    scene bg escritorio_interior_tarde
```

## Contrato confirmado pelo produtor e testes preparados

Produtor `ctx_cee44bc06817` confirmou os quatro caminhos `game/images/bg/compasso_escritorio_{manha,tarde,noite,festa}.png` e manifesto `escritorios.json/md`. Saúde mantém seus cinco caminhos atuais. Não há consumidor Compasso vazio que justifique produzir essa variante. Ainda sem remapeamento: aguardar os bytes e manifesto entregues para não quebrar o checkout compartilhado.

A suíte opt-in `game/tests/localidades_cenarios.rpy` está preparada e AINDA NÃO EXECUTADA; as asserções da segunda onda devem falhar sobre o compartilhamento atual. Confere baia/Polo por três horários, reuso legítimo dos endereços públicos entre rotas, quatro cafés distintos e CAB separado do Polo. Não basta `renpy.has_image`: compara também localidade e seletor efetivo. Estender com capturas de CG/composição depois da arte.

## Cafés, cozinhas e reuniões

Aplicar a matriz `auditoria-restantes.md` por consumidor, não trocar `empresa_cafe_*` ou `sala_reunioes_*` globalmente. Copas Polo e Torre são internas; `co_07_cafe` diz café do andar e deve permanecer separado do térreo. `cidade_casarao` e `st_07_social` compartilham legitimamente o café do Casarão. `cidade_torre` e o POI corporativo café são o mesmo térreo. `favor_cafe_esquina`, Joice e POI Startup café são o mesmo estabelecimento da esquina. As duas vistas da cozinha pertencem à mesma República.

Reunião Polo, reunião Casarão, reunião Torre e CAB não se consolidam só por usar a mesma arte antiga. A sala de vidro GranaGo é outro ambiente existente; não reutilizá-la para evitar produzir a reunião sem conferir U2.

Achado adicional no rastreio: `refeitorio_tarde` também está compartilhado entre refeitório Polo, refeitório da Torre e bandejão universitário. Os lugares declarados são diferentes; encaminhado à coordenação para incluir na matriz de produção por localidade. Nenhuma dessas referências foi trocada por um asset provisório.

A correção de luz em `st_18_lancamento` ao meio-dia aguarda a integração da segunda onda: a base manhã foi vista e tem luz diurna mais compatível que o pôr do sol, mas os dashboards ainda precisam da camada prevista. Não mudar horário da história para encaixar o fundo.

Áudio tem seletores por prefixo `escritorio_interior`; o novo prefixo Compasso precisa ser considerado na etapa final da frente de som. Nenhum arquivo de áudio foi modificado.
## Reuniões: contrato confirmado após leitura das cenas

Produtor terminal `term_dda51bfe-d219-44c0-ac23-7aaecc29b875`: `casarao_reuniao_dia.png` atende st02 10h, st05 14h e st15 9h30; `torre_reuniao_dia.png` atende co02 14h, co05 10h e co13/co15 9h; `torre_cab_dia.png` e `torre_cab_noite.png` atendem POI 15º andar, incluindo semana 8 que começa às 18h. Contrato confirmado ao produtor em msg_1f34e760f2eb. Aguardar `reunioes.json/md` e PNGs antes de remapear. Polo permanece na família atual; U2 necessita revisão de continuidade separada.

## Remapeamento aplicado

Após entrega escritorios.json, os nove hashes foram conferidos e as quatro imagens Compasso abertas na integração. Foram declarados quatro aliases e remapeadas somente cenas de rota_corporativo e POI baia; Saúde mantém os caminhos anteriores. Fixture reacoes_visuais acompanha a nova identidade. A suíte escritorios_composicao foi preparada para 16 combinações de família/luz/texto. Ainda falta lint, captura no motor, decisão de posicionamento dos sprites junto da mesa direita e continuidade das CGs; não declarar QA concluído. Áudio preservado.
