# Pontas visuais

Orca ctx_7d34e7067d79 · GPT-6.3-Astra High solicitado e configurado · branch evo/pontas-visuais. A relação exata por commit está em arquivos.tsv. Decisões e exceções em achados.tsv. Evidências relativas a esta pasta.

| Item | Alteração e verificação |
|---|---|
| M05b · b819cf77 | 11 artes e a variante de poente da baia. Máscaras, gerador e integração em telas_vivas, movimento_interiores e backgrounds. Em comparacao-monitores.jpg, esboço, base e jogo. Pares base/plano em prova2/planos_m05/atual. Os monitores seguem a etapa, sem girar os móveis. |
| P10 · c84470cd | Seis imagens em ultima_imagem, sete saídas com os mesmos retornos. Índices de áudio e emotes atualizados. Antes em antes/sondagem/atual/fim_0…6, depois em p10b/sondagem/atual, também com Texto maior. Os sete percursos reais passaram nas 42 verificações em real/novos_fins. |
| D14 · 7eb8db16 | ext_historia, jogo_robo, mj_cartaz e 18_conta_sopa. Teste de tamanho em temas_restantes. Em d14/letra_d14, 37 casos e 64 verificações do Robô, além da medição de 12 amostras. Antes em antes/evo_robo, antes/papeis e antes2/sondagem. Comparações em papel-final.jpg e robo-letras.jpg. |
| X1 a X3 · 11574fb1 | jogo_tapa, jogos_ludicos_base e co_porta_luz. Com movimento, os recortes mudam. Sem movimento, coincidem com a base. Ver efeitos-movimento.png e mov3/sondagem. |
| Percurso · dee4c726 | Em jogos_ludicos_base e jogo_robo, o resultado sobreposto entra em 0,20 s. Sem movimento ou transições, continua imediato. Ver passagem.jpg. |

## Verificação

Ren'Py 8.5.3 em cópia isolada. Os nomes das suítes de inspeção designam recortes locais dos testes e sondas de captura. O percurso_visual passou em 14 casos e 68 verificações, com movimento e transições. Pranchas percurso-1.jpg, percurso-2.jpg e comparacao-celular.jpg. O Robô foi exercitado em evo_robo e letra_d14. As mãos em maos.jpg são amostras dirigidas de duas personagens. Não houve medição de FPS.

Juntei main em 65711959, a base 1e1973ac em f87d5a74 e main ecb56d72 em f0aae2e5. Na base conjunta, junta/confirma_junta passou com 24 casos e 68 verificações, incluindo os sete fechamentos e os pares dos monitores. Depois da entrada dos painéis, encerramento/passagem passou com dois casos e quatro verificações. A captura de 55 ms muda com movimento. A de 550 ms e a sem movimento coincidem pixel a pixel com o resultado original nos dois painéis. Lint limpo em encerramento/lint.

Sondas preliminares tiveram argumento incorreto na abertura de tela, codificação de texto, chamada errada de captura e preparo incompleto da semana 6. Corrigi os ensaios e usei os resultados indicados acima. O primeiro lint foi chamado como “l” pelo PowerShell. O recibo válido é o de encerramento.

Python em paralelo, recibo em python-junta.tsv. 79 módulos passaram (758 casos contabilizados, incluindo dois pulados). Faltaram apenas arquivos de docs/arte, docs/catalogo ou docs/validacao em test_catalog_preservation, test_catalogo_extras_manifest, test_harmonizacao, test_interiores_integracao, test_localizacao, test_revisao_rayane_italo e test_varal_serie. A coordenação roda esses sete e test_full_catalog na cópia completa.

## Encaixes e tradução

A ligação das fontes usa gui.interface_text_font e gui.aparelho_text_font. O SGC permanece como estava. A coordenação extrai em lote as chamadas de tradução de game/scripts/mechanics/ultima_imagem.rpy, função _ultima_conteudo. Algumas já têm equivalente no catálogo.

Plantão · Histórico perdido · Salvar automaticamente · Fagerström · Pontuação · Resultado · Recusar · O bolo de aniversário entre os balões e o cartão da equipe. · ByeByeFumo aberto no formulário de cadastro de pacientes. · Downloads · Retenção semanal · Testes do Compasso · Três espaços · Recusado · Perfil errado

Nenhuma fala, regra ou pontuação mudou. Sem outro encaixe de código pedido. A branch, o worktree e as evidências ficam com a coordenação para integração. A política do terminal bloqueou Remove-Item, inclusive com caminho literal. A coordenação precisa remover X:/dev-tmp/requirements-whisper/evolucao/pontas-visuais/projeto. Na mesma raiz, os intermediários descartáveis bloqueados foram m05, mov2, p10, prova, antes/paineis, crop0.jpg a crop10.jpg, exemplos.jpg, obs.jpg, fundos.jpg, antes_depois.jpg, p10parcial.jpg, gestos.png, efeitos.jpg e confere_m05.jpg. Nenhum recurso Docker criado.
