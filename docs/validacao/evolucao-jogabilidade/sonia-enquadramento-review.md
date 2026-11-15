# Revisão independente — enquadramento de Sônia

Escopo `f065f4f..6578727891a5975241be6ad94c078ed2c786d103`, branch Terra. Revisão somente leitura da cena, fixture opt-in e evidências; sem execução no SDK compartilhado, alteração de produto ou consulta a saves reais. N3 é assunto de revisão separada.

## Veredictos

- **SPEC: aprovado.** A oferta continua presencial e opcional; a personagem sai pela lateral antes de a tela de escolha aparecer.
- **QUALIDADE: aprovado.** O rosto e as opções ficam legíveis nas capturas normal e maior, com enquadramento coerente com a nova narração. Isso não é aprovação visual humana global.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum.
- **Minor — localização:** `game/story/intermissoes/saude/mentoria_encontros.rpy`, nova narração “Ela sai pela lateral do balcão para conversar com você.”, não tem tradução inglesa adicionada neste lote e usa fallback em português. O restante da cena já não tem tradução narrativa completa; registrar a pendência sem inferir conclusão bilíngue global nem exigir tradução de toda a campanha como parte deste ajuste.

## Evidências

- Examinei as quatro imagens rastreadas em `docs/validacao/evolucao-jogabilidade/sonia-enquadramento/`. Antes, as opções cobriam o rosto no centro; depois, Sônia está à esquerda, diante da lateral da recepção, e o rosto não é encoberto nem em fonte maior. As duas opções permanecem legíveis; o cenário continua sendo a recepção. O cabeçalho “Mesa da equipe” é do POI artificial usado pela captura e não prova o caminho até o ambulatório.
- O único diff da cena adiciona a ação narrada e usa `left_zoom` existente; preserva `call convivencia_trocar_contato`, retorno ao cenário, labels, flags e lógica de custo. O helper continua com escolha de aceitar ou recusar. O teste novo chama a cena real, mede separação estimada entre rosto e menu, testa ambas escolhas, repetição, amizade, relógio e energia; outro caso passa pelo chamador com ambulatório preparado e verifica cobrança única. A geometria é estimativa, apoiada pela inspeção visual e não prova de todas as resoluções.
- Logs retidos em `X:/dev-tmp/Requirements-Whisper/terra-sonia-20261115a/`: `red5.log` mostra dois casos de geometria falhando e dois passando; `sonia-final.log` mostra 6 casos/39 asserções PASS e `mentoria_saude_sonia-final.log` 5/11 PASS, incluindo load. Há também logs `sonia-final-exato.log` e `sonia_enquadramento-final.log` com 6/35 PASS; eles são execuções distintas, não contados como 39 asserções. O snapshot atual contém os mesmos hashes da fonte e da fixture entregues. Lint final relatado sem diagnósticos; não repeti SDK.
- Hash SHA-256 físico da fonte: `914e7965e6fd087948f61ada80695b323dc4808482e3f47c833795deff4f007e`; fixture: `e0951ce692e726e0f0b0b16e6ed744f901ba83ff7ee03eec0e8947b657727392`. As quatro cópias JPEG conferem com o manifesto. A fonte protegida difere do aceite anterior `fb21e5cbc8788ecd1c84a3fd17a0308bcf278521567ba246cecf589dab153def`; o original `94a549bb587e33184a4a7ca8625080e4349d3f511a4050228755cdb06d55487f` e revisões anteriores devem permanecer no histórico ao reconciliar. Não alterei o contrato. Recalcular o hash físico no destino antes do registro.
- `git diff --check f065f4f 6578727` não apontou problemas. A fixture prepara o local e não é campanha integral; não houve audição ou aprovação humana nesta revisão. O snapshot e as junctions de assets permanecem preservados para coordenação, sem limpeza.
