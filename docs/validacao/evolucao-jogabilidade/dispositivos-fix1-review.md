# Re-revisão Sonnet — checkpoint a244687

**SPEC: APROVADO no escopo das correções e interfaces dos dispositivos.**  
**QUALIDADE: APROVADA no mesmo escopo; sem novos achados Critical, Important ou Minor no diff examinado.**  
Recomendação: integrar o checkpoint a24468728813680fc9ab592a8c453f62a111c6d9, seguido dos testes de integração na main pela coordenação. Este parecer não aprova o trabalho posterior de Sônia nem declara a campanha ou o catálogo global concluídos.

## Achados anteriores

- **I1 — ADDRESSED.** game/scripts/mechanics/chat_screen.rpy: a disponibilidade vem de chat_roteiro_acessivel também no transporte remoto; a interface impede entrada e envio se indisponível. Os seis casos de 02-chat_presenca.txt cobrem indisponibilidade, envio permitido, mudança durante pedido, troca de contato e carregamento de pedido pendente (21 asserções). Backend substituído por falso, sem rede. A guarda é da interface: chamada direta ao helper de envio não constitui o cenário testado.
- **I2 — ADDRESSED.** game/story/act1_descoberta/scene_1_quarto.rpy e game/tl/english/story/act1_descoberta/scene_1_quarto.rpy: IDs foram reconciliados entre caminho normal e fallback sem duplicação; os seis blocos legados substituídos foram preservados como comentários. 03-traducao_abertura.txt registra quatro casos e sete asserções nos dois caminhos com idioma English. O lint anterior preservado registra nove órfãos; o novo não apresenta seção de órfãos. Os blocos são esqueletos em português: vínculo de IDs verificado não significa tradução inglesa concluída.
- **M1 — ADDRESSED.** game/scripts/mechanics/inventory_screen.rpy e hud_faixa.rpy: a dica e a coluna de avisos recebem espaço separado; 04-mochila_dica.txt registra dois casos, 14 asserções, tamanhos normal e maior. O foco por teclado não foi observável no runner; permanece verificação manual de acessibilidade, sem alegar aprovação visual humana.
- **M2 — ADDRESSED.** game/scripts/mechanics/arte_objetos.rpy: o transform preservado escolhe âncoras para quarto, escritório e cozinha. 05-notebook_na_mesa_contexto.txt registra um caso e quatro asserções de âncoras e limite vertical. O autor relata composição sobre fundos reais, não passagem integral da cena 17 nem aprovação humana.

## Evidências e limites

Examinei o diff indicado, o código e testes no commit imutável, o relatório sonnet-fix1-report.md e os logs de sonnet-evidencias-a244687. 00-identidade.txt registra HEAD exato, checkout limpo e saídas zero; os hashes das nove fontes correspondem aos blobs do commit com finais de linha CRLF do checkout Windows. O lint do checkpoint não contém Orphan Translations e registra 547 blocos English. 06-dispositivos_mute_emotes.txt registra dois casos e cinco asserções com a API integrada. Não repeti as suítes nem usei os logs antigos sobrescritos como prova do checkpoint; seus resultados amplos não fundamentam este parecer.

Sem escuta humana de áudio, observação de foco real por teclado, aprovação visual humana ou campanha integral. Os testes direcionados não demonstram que toda a suíte está verde; o próprio autor relata falhas adicionais e logs amplos sobrescritos. Permanecem acompanhamento dessas falhas pelos responsáveis, validação de acessibilidade e testes pós-merge; a alteração posterior e3f013b está fora deste parecer.
