# Revisão independente — reconciliação parcial do catálogo df61411

**SPEC: APROVADO para as seis fontes e os outros 15 PNGs; PENDENTE para o figurino de retorno da supervisora. QUALIDADE: PENDENTE para o lote**, por um aceite de arte ainda sem a observação dirigida exigida pela própria revisão anterior. A pendência é localizada e não condiciona a reconciliação independente das seis fontes a R28.

## Important — aceite do figurino com região conhecida não observada

docs/catalogo/preservation-contract.json:1723 registra como revisado game/images/evolucao/figurinos/co_supervisora_retorno.png, SHA-256 5bfbf20415b203bf15f7577e612c9b253b7b0f4f47c4388fb70e97ea5e0ca0b1. O parecer arte-protegida-review.md já havia apontado pequeno fragmento cinza entre as pernas e condicionado a recomendação à verificação em cena. O PNG individual mantém esse fragmento, e a própria documentação do novo ensaio, catalogo-arte-ensaio/README.md:9, reconhece que a caixa de fala encobre a região nas duas capturas. Examinei a folha: não é possível determinar seu impacto no enquadramento utilizável a partir dela.

O hash prova a identidade dos bytes e o ensaio comprova a parte visível; eles não resolvem a ressalva conhecida de qualidade. Antes de aceitar esse par como revisado, obter captura dirigida no motor com a região visível e em contexto pertinente, inclusive caixa de fala oculta quando possível, e decidir se o fragmento precisa de correção. Até então, manter esse aceite pendente. Não afirmo que o fragmento esteja visível durante o diálogo normal.

## Fontes e histórico

As seis fontes têm reviewed_sha256 físico compatível com os blobs de df61411 após conversão LF para CRLF. Friends, mapa e mentoria Startup correspondem aos hashes físicos do parecer fontes-protegidas; Saúde corresponde ao conteúdo Git aprovado em c34ef0c, intermissão ao conteúdo de cd51560 e items ao de a244687. A distinção de bytes físicos e blobs LF é necessária; não usei normalização para alegar identidade com um hash físico diferente.

Comparei os contratos antes/depois: os originais e históricos existentes foram mantidos, e cada revisão anterior substituída foi anexada com suas evidências em previous_reviews; isso inclui os três pares anteriores de co_supervisora e a intermissão, sem atribuir um blob histórico não encontrado. Os demais campos e índices estão fora do diff.

## Arte e provas

Os 16 PNGs coincidem com os hashes por arquivo do parecer arte-protegida-review.md e com os originais protegidos nos commits indicados. As quatro folhas versionadas e 40 capturas originais localizadas no diretório exclusivo conferem com o manifesto. Examinei as folhas: as poses preparadas preservam fundos e transforms declarados; os quatro figurinos aparecem nos encontros instrumentados, e os quatro retratos são identificáveis nas telas de grade e chat em normal e maior. Os cabeçalhos dos encontros pertencem à preparação e não comprovam deslocamento real. A frase com caracteres substituídos pertence à instrumentação de captura, como documentado.

Os logs preservados registram figurinos 8 casos/10 asserções, retratos 8/88 e sprites 16/16, todos PASSED, após correções no setup isolado descritas pelo autor. Os relatórios do checker mostram REVIEW 47 ocorrências/0 erros/549 checks antes e REVIEW 16/0/562 depois; as 16 restantes são R28, deliberadamente fora deste aceite. Os 29 testes unitários são relato do autor; não repeti suíte, motor nem fixtures de caminho fixo.

SHA-256 do blob Git de docs/catalogo/preservation-contract.json em df61411: f1f182b9182202bce2252cc2ff1c068e59261ce608985c97248094da45c49ee4. Não houve aprovação humana, audição ou campanha integral nesta revisão. Snapshot e arquivo tar em X permanecem após rejeição automática de limpeza, para coordenação, sem contorno da política.
