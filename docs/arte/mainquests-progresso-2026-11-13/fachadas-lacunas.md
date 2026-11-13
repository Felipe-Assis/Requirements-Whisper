# Fachadas faltantes: produção

Autorização msg_7112eeb7a735: oito famílias, com prioridade República e aceleradora; variantes somente após confirmação dos consumidores. A matriz completa permanece em `matriz-fachadas-visitaveis.md`.

## Âncoras entregues

| Arquivo em game/images/bg | Inspeção visual | Entrada na fonte 1536×1024 |
|---|---|---|
| republica_exterior_manha.png | Três pavimentos, verde/creme, varanda, roupa secando, porta direita compatível com hall; luz matinal e paisagem residencial | (850,615)–(942,805) |
| aceleradora_exterior_noite.png | Galpão de tijolo e teto curvo, três respiros, portas teal, mural lateral e guindaste ao fundo; luz prática localizada, pátio seco | (292,440)–(604,738) |

Ambas foram abertas visualmente no resultado do image_gen antes de instalar. Sem pessoas, cartazes de evento, dados de sucesso ou objetos de quest. Arquivos novos: nenhum original ativo substituído. Nativos, prompts exatos, referências vistas e SHA256 no JSON. Cópias de referências e hashes preservadas em `_deprecated/refs/fachadas-lacunas`.

Os retângulos são indicações visuais para integração, não hotspots implementados. Inserção deve ocorrer na chegada pertinente e consulta por localidade, sem repetir a fachada em toda troca de sala. Não há validação no SDK; integrador verifica recorte, atores e consumidores. Fachadas das quatro famílias completas e dois exteriores reutilizáveis permanecem intactos.

## Checklist de produção

- [x] Inventário dos 14 prédios e plano enviados.
- [x] Referências das duas prioridades abertas e continuidade conferida.
- [x] Âncoras República manhã e aceleradora noite produzidas e inspecionadas.
- [x] Confirmação de labels/períodos das oito famílias pelo integrador: contrato-fachadas.md e msg_929f76af32a0.
- [x] Demais âncoras e variantes necessárias, com QA e manifesto por arquivo.
- [ ] QA de chegada/consulta/recorte pelo integrador.

## Entrega completa de arte

16 PNGs nativos 1536×1024, com dimensões e SHA256 conferidos. Todos os prompts, referências vistas, caminhos nativos e inspeções individuais estão consolidados em `fachadas-lacunas.json`. Cada âncora foi inspecionada antes de gerar sua variante. Não houve pintura por script, recoloração por filtro ou alteração de runtime.

| Família | Arquivos relativos a game/images/bg | Continuidade e região de entrada aproximada na fonte |
|---|---|---|
| República | republica_exterior_manha.png / republica_exterior_noite.png | Três pisos, porta direita; x850–942/y615–805 |
| Aceleradora | aceleradora_exterior_dia.png / aceleradora_exterior_noite.png | Galpão, mural e cais; x292–604/y440–738 |
| Bandejão | bandejao_exterior_dia.png / bandejao_exterior_noite.png | Pavilhão, mosaico e interior de concreto; entrada sob pilotis x560–970/y480–670 |
| Café | cafe_esquina_exterior_dia.png / cafe_esquina_exterior_noite.png | Toldo, porta e vitrine; x780–955/y400–840 |
| Mercado | mercado_exterior_dia.png / mercado_exterior_noite.png | Estrutura verde, telhas e bancas; x420–865/y400–735 |
| Cineclube | cineclube_exterior_dia.png / cineclube_exterior_noite.png | Entrada verde compatível com foyer; x550–910/y575–890 |
| Galeria | galeria_exterior_dia.png / galeria_exterior_noite.png | Portal e corredor; x590–890/y570–905 |
| Academia | academia_exterior_dia.png / academia_exterior_noite.png | Quatro pisos e recepção; x680–850/y720–920 |

### Cobertura de luz e limites

Inspeção explícita de uso diurno compartilhado: as vistas têm céu claro ou difuso, materiais em luz neutra e nenhuma hora/agenda pintada. Cineclube e aceleradora são mais difusos; República, galeria e academia mantêm sol e sombras de árvores, mas sem horizonte de pôr do sol ou direção cardinal fixada no jogo. São adequadas como chegada diurna genérica de manhã/tarde; não comprovam a posição solar de uma hora específica. O nome `republica_exterior_manha` permanece por ser a âncora inicial, podendo ser reutilizado pelo resolvedor diurno. Não foi criada terceira cópia de arquivo para simular cobertura.

Nas noites a geometria foi preservada e a iluminação vem de pendentes, downlights, vitrines e janelas pontuais; o fundo da galeria e do estúdio da academia também escurece. Não há novos participantes ou anúncio de sucesso. Luminárias de vitrine da galeria são mercadoria genérica: não representam o objeto retirado no favor do catálogo. O café não fixa um atendente no exterior.

Marquise do cineclube e quadros laterais ficam vazios para conteúdo em camada, caso a integração precise. Nenhuma nova ação/hotspot é obrigatória para estas vistas. O motor deve usar o fluxo existente e respeitar os gates, inclusive o bandejão fechado na semana 6. Consulta da fachada não conta presença nem cobra custo adicional.

Não foram feitas variantes de chuva: o contrato só as exige se uma chegada real exigir; a matriz de clima por consumidor fica para o integrador. Pontes e jardim de Joice continuam reutilizáveis diurnos, sem promover seus tints a novas noites aprovadas. QA visual não substitui QA no motor: revisar enquadramento 16:9, atores, diálogo e consulta por localidade.
