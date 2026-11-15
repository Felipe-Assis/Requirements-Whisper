# Revisão independente — correção I1 de Sônia

Escopo `a244687..c34ef0c` na branch Sonnet: correção `e3f013b` e capturas `c34ef0c`. Revisão do achado I1 de `e8-fontes-protegidas-review-report.md`, sem reabrir currículo ou dispositivos. O checkout estava em `c34ef0c8285b97b0c0e7a733a52932717df53699`; não houve edição ou limpeza.

## Veredictos

- **I1: ADDRESSED.** A narrativa volta explicitamente ao balcão, mostra Sônia e então oferece a troca antes de sair.
- **SPEC: aprovado para a correção.** Aceite e recusa continuam opcionais e o helper existente controla repetição e liberação de contato.
- **QUALIDADE: aprovado com observações menores.** As capturas confirmam Sônia no balcão, mas as opções passam sobre seu rosto; a cobertura de relógio e retorno tem os limites abaixo.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum no diff da correção.
- **Minor — captura `sonia_oferta_presente(_maior).jpg`:** o menu cobre parte do rosto de Sônia nos dois tamanhos. A figura e as escolhas são visíveis e a presença é comprovada, mas seria melhor preservar o rosto se o layout comum do menu permitir; não atribuir essa condição a ausência da personagem.
- **Minor — `game/tests/mentoria_saude_sonia.rpy`:** `rw_sonia_estado` inclui hora/minuto, mas as comparações de repetição e recusa usam `[:3]`; o teste de aceite usa contagem `<= 1`, que não exige por si só associação ao conjunto. A flag de contato é verificada e `add_contact` usa set; a ausência de cobrança extra decorre da leitura do diff e do helper, não de uma asserção específica de relógio do novo teste. O wrapper chama a cena diretamente e escolhe um POI inicial, por isso o cabeçalho de “Mesa da equipe” nas capturas não demonstra navegação real até o ambulatório. Uma verificação integrada de estado completo no chamador pode reforçar o caso.

## Integridade e histórico da fonte protegida

`game/story/intermissoes/saude/mentoria_encontros.rpy`:

- Original preservado no contrato: `94a549bb587e33184a4a7ca8625080e4349d3f511a4050228755cdb06d55487f`.
- Revisão histórica anterior: `e55e21389cbc17851cfe7032220c02ebcbab167269ac2f9451cdb98340b03bd6`.
- Bytes anteriormente examinados e reprovados por I1: `95fd1da9c985ac4bd320a3700fb93cbda25314a25595f9f0e95349103ac4702c`.
- **SHA-256 físico final examinado: `fb21e5cbc8788ecd1c84a3fd17a0308bcf278521567ba246cecf589dab153def`**. O conteúdo Git da fonte é igual entre `e3f013b` e `c34ef0c`, e a fonte está sem alterações locais; recalcular se houver mudança ou checkout com bytes físicos diferentes. Este parecer aceita o arquivo para o tratamento do catálogo, sem editar o contrato nem substituir o original ou a revisão anterior.

## Evidências e limites

- O diff acrescenta retorno narrado à recepção, `show` de Sônia, chamada existente ao helper, `hide` e restauração do cenário do local. Não acrescenta avanço de tempo, amizade, cobrança, decisões nem chamada duplicada. O helper oferece escolha positiva ou recusa e retorna imediatamente se contato já existir; `add_contact` usa conjunto. A rotina normal de intermissão continua responsável por recalcular disponibilidade e recompensas após a cena.
- Examinei as duas imagens rastreadas em `docs/validacao/evolucao-jogabilidade/sonnet-dispositivos/`; mostram Sônia atrás do balcão e as duas opções, com as limitações visuais mencionadas. São capturas de teste, não validação de todas as resoluções nem aprovação humana.
- Os logs imutáveis `sonnet-evidencias-e3f013b/` identificam HEAD limpo `e3f013b`, lint de Ren'Py 8.5.3 sem diagnósticos ou órfãos, 5 casos/11 asserções para a cena, 7/33 para convivência e 5/18 para retornos, todos PASS. A execução vermelha de quatro falhas anteriores foi relatada pelo autor; não localizei seu log nessa pasta e não a repeti. Aceite, recusa, repetição e save/load no menu são cobertos no caso real de cena; a suíte geral de retorno não é prova de fluxo integrado específico de Sônia.
- Em `game/tests/notebook_acoes.rpy` foram adicionadas duas esperas de 0,3 s antes de cliques após load; as verificações do widget, fechamento e igualdade do estado permanecem. Não há remoção ou afrouxamento de asserção funcional no diff; não alego execução independente desse teste.
- `git diff --check a244687 c34ef0c` não apresentou erros. Não executei suítes, não ouvi áudio e não examinei a revisão paralela de currículo/dispositivos; os logs de falhas preexistentes relatados pelo autor permanecem fora desta decisão.
