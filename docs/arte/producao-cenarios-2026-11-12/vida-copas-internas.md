# Vida nas copas internas

- [x] Conferir consumidores, manifestos anteriores e hashes; abrir originais.
- [x] Editar os dois fundos via image_gen e inspecionar cada saída.
- [x] Preservar originais, instalar bytes nativos e conferir dimensões/hashes.

Os hashes anteriores coincidem com `refeitorios.json` (Casarão) e `cafes.json` (Torre): estas imagens ainda não tinham recebido o refinamento. Prompts integrais, hashes antes/depois, fontes e cópias anteriores estão no JSON deste lote.

| Fundo | Consumidor | Adição e superfície |
|---|---|---|
| `copa_casarao_tarde.png`, 1672×941 | `st_10_almoco`, 12h30–13h30 | Escorredor com pratos e canecas, utensílios e pano à direita da pia; região aproximada x330–470/y415–485 na fonte. |
| `copa_torre_tarde.png`, 1536×1024 | `co_07_cafe`, 15h30–16h15 | Bandeja de xícaras junto à máquina (x880–995/y445–480); escorredor e pano à direita da pia (x1140–1330/y390–485). |

QA visual: mesas inteiramente livres, portas e circulação desobstruídas, móveis e eletrodomésticos preservados sem duplicação; sem pessoas ou atendente. Louça apoiada na bancada, reflexos discretos e escala coerente. Luz, paleta e arquitetura mantidas visualmente. Dimensões iguais às anteriores, compatíveis com os registros existentes de `bg_cobrir`; bytes das saídas nativas copiados sem redimensionamento.

O integrador deve conferir props sobre as pequenas áreas de bancada ocupadas. Mesa coletiva continua livre para marmitas, travessas e bolo mencionados no roteiro; mesa da Torre permanece disponível e celular narrativo não foi pintado. Essas camadas não fazem parte deste lote.

Limites: inspeção visual estática, sem SDK ou revisão em execução; edição generativa não assegura igualdade pixel a pixel fora das adições. Nenhum runtime, HTML, áudio ou CG alterado. Originais preservados em `vida-copas-internas-originais/`; fontes nativas mantidas no diretório gerenciado do image_gen. Nenhum temporário extra criado. TodoWrite indisponível; checklist acima registra as etapas.

