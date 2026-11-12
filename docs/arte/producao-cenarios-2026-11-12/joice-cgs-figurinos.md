# Joice — produção das cinco lacunas de figurino

Cinco CGs novas, geradas via image_gen built-in e copiadas como bytes nativos, todas **1672×941**. Roteiro e matriz completos em `docs/design/joice-cgs-por-figurino.md`. Modelo de roteiro confirmado pelo coordenador: `codex/gpt-6-astra`, evidência externa no JSON.

| CG | Figurino | Consumidor proposto | QA visual |
|---|---|---|---|
| j6_campus | campus | Semana 1, caderno | Riso inclinado, lápis próprio, jaqueta e gola corretas; desenhos sem texto gerado. |
| j7_casual_preto | casual_preto | Semana 2, pausa no café | Top assimétrico/faixa preta/saia, celular para baixo, café; cabelo preto e riso. |
| j8_chuva | chuva | Semana 5, pausa em casa | Corta-vento, gesto para nuvem, interior seco, guarda-chuva à porta; luz fria. |
| j9_casa | casa | Semana 6, ouvir em casa | Cardigã verde e calça terracota; conserva estudo antigo, segura novo; fim de tarde. |
| j10_praia | praia | Semana 7, praça | Camisa/short/óculos/colares corretos; sombra na palma e caminhada, sem praia inventada. |

Cada original de referência foi aberto antes de gerar e cada saída foi inspecionada visualmente. Anatomia das mãos, correspondência do cabelo preto/rosto/acessórios e coerência dos cenários foram conferidas. Não houve tentativa rejeitada neste lote. J6/J7/J9 têm detalhes sob a faixa inferior da caixa de diálogo: apresentar primeiro sem caixa, avanço por clique, e restaurar janela para falas. Rostos permanecem legíveis acima da faixa. Nenhuma pessoa adicional.

Reusar J2/J3 para passeio e J5 para celebração. J1 mostra só o jardim e não conta. Gestos não aumentam a contagem de roupas. Resultado: sete looks mapeados, dois cobertos por arte anterior e cinco novas CGs.

Preservação: nenhum arquivo anterior substituído; sprites/BGs/CGs existentes continuam nos seus caminhos. JSON registra hashes de referências, prompts integrais, fontes nativas e hashes de saída. Não foram criados temporários ou backups redundantes de binários intactos.

Limites: não testado no SDK. O integrador recebeu imagens e roteiro para verificar acesso real, horários, condições, restauração, UI/transições e custos nas três rotas. Uma CG diurna não entra à noite; J9 exige16–18h. Nenhuma cobrança/recompensa nova. Nenhuma alteração de runtime, áudio, HTML ou commit nesta frente.
