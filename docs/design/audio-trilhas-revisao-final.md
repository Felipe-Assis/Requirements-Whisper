# Revisão final da direção musical

Atualização do coordenador: a atribuição duplicada de ganho no menu apontada nesta revisão foi retirada. O SDK confirmou a sobreposição real e o encerramento da cauda após corrigir a barreira `synchro_start`; os resultados estão na entrega integrada. Esta revisão independente descreve seus próprios testes CPU e não afirma ter realizado audição.

11/11/2026. Revisão independente de código e roteiro, sem SDK, modelos ou GPU.

TodoWrite indisponível nesta sessão. Checklist:

- [x] Ler os seis roteiros alterados e os caminhos de escolhas/convergência.
- [x] Conferir resolvedor, callbacks, helpers e documento de gatilhos.
- [x] Executar os testes AST de direção musical em CPU.
- [x] Rever o hook de SFX após sua integração pelo coordenador.
- [x] Rever a ampliação para atividades, seis cenas social/foco/social, crossfade e oito transições.

## Resultado

Nenhum defeito concreto confirmado na direção musical revisada. A inspeção cobriu `audio_local.rpy`, `test_audio_music_direction.py`, o documento de gatilhos e os roteiros de comemoração/lançamento da Startup, homenagem/implantação corporativa, deploy da Saúde e cineclube.

Os momentos pertencem à cena que os emite. Labels locais, oficinas e os helpers comuns de convite/presente/acesso preservam o contexto; os arquivos de intermissão recebem contexto próprio. O presente do cineclube continua sob `etapa="evento"`, sem música nem projetor. A mudança de fundo sozinha não liga o projetor: a folha da exibição exige `projecao`.

A tensão da Startup ocorre somente no ramo de lentidão; a corporativa começa na detecção dos registros corrompidos. Ambas saem da tensão depois da recuperação narrada. A celebração do deploy começa na mensagem de sucesso. O debriefing da Startup e a avaliação corporativa usam reflexão em todos os resultados da bancada. O silêncio da aposentadoria retira música e vozes de reunião até o bolo. A conversa tardia no terraço reduz o ganho da mesma faixa.

O ganho musical continua no canal, combinado com a preferência do mixer. O ducking multiplica o ganho atual; carregar save invalida a cache da mixagem, e o menu restaura o ganho base. Os guardas existentes impedem novos efeitos/vozes durante skip e rollback; os marcadores usam variáveis `default`.

## Hook de efeitos narrados

Nenhum defeito concreto confirmado no hook final. `rw_audio_scene_sfx` recebe o personagem original antes que uma voz narrada altere seu dono. Isso permite que `character: null` represente corretamente as 28 narrações. Arquivo e texto completo são exigidos; a substituição dos nomes usa `renpy.substitute`. O efeito passa pelo guarda de skip/rollback e pela deduplicação da callback de personagem.

Os dois efeitos e os três risos antes codificados diretamente foram retirados da callback e constam dos dados. Não foi encontrado `play sound` nem chamada explícita a `rw_audio_sfx` nas quatro linhas anteriores/posteriores de nenhuma das 28 âncoras. Essa busca é uma conferência local de duplicação, sem substituir a audição do percurso completo.

## Evidência e limites

`python -m unittest discover -s tools -p test_audio_music_direction.py -v`: 10 testes passaram em CPU. A execução extrai funções por AST e não carrega áudio.

`test_audio_sfx_runtime.py`: 3 testes passaram. `test_audio_npc_direction.py`: 5 testes passaram, incluindo texto/dono das âncoras, células de voz e arquivos instalados. Nenhum SDK ou modelo foi executado nesta revisão.

Essa evidência não comprova mix percebido, duração dos fades, continuidade real do canal com `if_changed`, restauração de áudio pelo motor em rollback/load ou qualidade dos loops. Essas verificações continuam sob responsabilidade da audição no SDK. O teste permite caminhos substitutos para variantes ausentes e, portanto, não é verificação de instalação dos oito arquivos.

## Ampliação: atividades, crossfade e sinais de transição

Segunda revisão, após integração dessas frentes. Nenhum bug funcional concreto confirmado na inspeção ampliada. Os helpers de escrita, planejamento, ambiguidade, rastreabilidade e oficinas são chamados com `call`; `renpy.dynamic("rw_audio_activity")` restaura o valor do chamador ao retornar, inclusive quando ele já estava ativo. Os helpers com feedback narrado restauram explicitamente esse valor antes do feedback, sem impor `False`. Os saltos locais de revisão permanecem dentro da mesma chamada. Os seis roteiros de classificação/inspeção têm limites social → foco → social; uma nova atividade chamada após o último limite social ainda pode receber foco.

Na precedência do resolvedor, silêncio de aposentadoria e tensão de problema vêm antes de atividade. O foco de atividade vem antes do momento social. Prova e sessão do cineclube ainda retiram a música depois da seleção de família. Agenda e menus sem atividade não ligam foco por getter ou redraw.

O crossfade mantém a faixa de destino no canal `music` e a cauda temporária em `rw_music_tail`, ambos no mixer musical e sob o mesmo ganho/ducking. A cauda exige posição/duração válidas, fonte simples, reprodução sem pausa e ausência de skip/rollback. Fontes parciais, posição indisponível, fim de arquivo e trocas rápidas usam a transição sequencial. A inspeção conferiu `synchro_start=False`, `pump()` antes do `stop` com fade, limpeza no menu/load/rollback/skip e preservação da cauda quando o destino não mudou. Não encontrei escrita nas preferências do mixer.

As oito transições exigem fonte, texto completo substituído e personagem original. Os seis encerramentos param música e leitos; as duas chegadas só emitem o sinal breve. A deduplicação da callback ocorre antes do hook, e skip/rollback são barrados. O som de conclusão de favor continua saindo do mutador idempotente, sem duplicação pelo observador. A revisão não fez audição dos dois novos earcons.

Verificação CPU desta rodada: 15 testes de crossfade, 4 de limites de atividade, 3 de transição, 10 de direção musical e 5 de âncoras NPC passaram (37 testes). Os testes de atividade conferem código e limites de roteiro; não executam a pilha dinâmica do Ren'Py. Os testes de crossfade usam um mixer simulado e não comprovam sobreposição audível. A evidência SDK comunicada pelo coordenador e os percursos reais continuam sob responsabilidade dele; esta revisão não iniciou SDK, modelos ou GPU.
