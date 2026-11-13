# Arte final — A tabela também joga

Run run_b68375908c15 · task_afbfca8870ff · produção exclusivamente pelo builtin image_gen.

Entregues 18 sprites esportivos e duas CGs. Os 20 arquivos nos caminhos de jogo são os atuais, com A esportiva casual e B uniforme de treino; nenhum candidato civil permanece nesses caminhos. O rosto aprovado de Renato em msg_068e9d4c7c68 foi preservado nas duas roupas e nas CGs. Não houve edição de runtime, catálogo, mapa, telas, áudio, outros personagens, SDK, HTML ou commit.

## Arquivos atuais

| Pasta | Poses A | Poses B |
|---|---|---|
| game/images/characters/copa_tomas/ | a_prancheta, a_comparando, a_aberto | b_reserva, b_banco, b_cartao |
| game/images/characters/copa_danilo/ | a_papel, a_pendencia, a_escuta | b_diferencas, b_escuta, b_copia |
| game/images/characters/copa_renato/ | a_notebook, a_anotando, a_narrando | b_celular, b_conversa, b_seta |

Todos terminam em .png, RGBA 1024×1536. As duas CGs são RGB opacas 1672×941: game/images/cgs/copa_aterro_revisao.png e copa_aterro_revisao_noite.png. O motor deve fazer o encaixe conforme padrão existente, sem sobrescrever bytes.

O [manifesto-final.json](manifesto-final.json) informa SHA256, dimensões, pose/roupa, bbox alfa bruto e alpha≥128, perfil dos dois pés, referências com hash, fonte nativa e arquivo nativo no X: de cada asset. Os 20 hashes atuais foram conferidos depois dos previews e coincidem com seus nativos, sem recorte, resize, limpeza de alfa ou pintura por código. [esportivo-registro-completo.json](esportivo-registro-completo.json) preserva prompts e sequência de geração; arquivos prompt-esportivo-* contêm os prompts integrais.

## Conferência visual e alfa

Cada retorno image_gen foi inspecionado. Sprites de corpo inteiro, pés completos, silhuetas distintas e três gestos reais por roupa. Danilo conserva a bolsa nos seis; Tomás b_banco está em pé sem apoio invisível; o cartão fica em sua mão antes do aceite; Renato usa a mesma face, óculos e cabelo preso. Props de consulta não têm dados de jogo legíveis. Não há mesa ou banco pintado nos sprites.

Prévia nativa usou PictureBox com PNG original e os fundos reais aterro_abrigo.png / aterro_abrigo_noite.png, em seis colunas por personagem. As três páginas foram capturadas da interface com WinForms DrawToBitmap e inspecionadas com view_image; nenhum asset foi alterado. Capturas via Orca inicialmente mostraram o papel de parede, por oclusão da janela, e foram descartadas como evidência. Evidência válida no X:/dev-tmp/requirements-whisper/campeonato-13nov/arte/:

- qa-esportivo-real-copa_tomas.png
- qa-esportivo-real-copa_danilo.png
- qa-esportivo-real-copa_renato.png

Não foi percebido halo nessa escala sobre os fundos reais. Os PNGs têm alfa real de 0–254; o RGB oculto fora da silhueta não é fundo opaco. Resíduos de alfa baixo ampliam o bbox bruto, por isso o manifesto também registra o limiar 128.

| Personagem | Topo da silhueta alpha≥128 nas seis poses | Linha inferior dos pés | Variação da linha dos pés |
|---|---|---|---|
| Tomás | y24–28 | y1501–1502 | 1 px |
| Danilo | y9–13 | y1517–1521 | 4 px |
| Renato | y6–8 | y1508–1515 | 7 px |

Canvas e eixo de composição constantes, com pequenas diferenças de contorno gerado. A prévia mostrou altura e grounding estáveis entre as seis poses; não se afirma igualdade pixel a pixel. Crops sugeridos para o motor, em x/y/largura/altura nativos: Tomás B (350,20,270,280), Danilo B (365,8,255,290), Renato B (325,0,285,300). São sugestões com margem, sem gerar retratos independentes; conferir no recorte real do mapa.

CGs: roupas B atuais, Tomás com duas reservas, Danilo aponta entre as folhas e Renato confirma no celular. Gestos relevantes e rostos ficam na faixa superior; aproximadamente 36% inferior é mesa. Abrigo reconhecível em ângulo diferente, exposição fora do enquadramento, sem mudar seu estado. Variante noturna tem iluminação própria e chão seco. Sem resultado esportivo, placar, troféu, vencedor ou informação de versão pintada.

## Histórico e limites

Os 20 candidatos civis anteriores estão no X:/dev-tmp/requirements-whisper/campeonato-13nov/arte/civis-supersedidos/. [civis-supersedidos.json](civis-supersedidos.json) guarda seus hashes e 26 gerações anteriores. ancoras.md, ancoras-qa.json, geracoes.json e prompts sem prefixo esportivo são históricos, não indicam o lote atual.

Os nativos das gerações permanecem arquivados no X: com seus nomes exec-*.png, por autorização expressa de arquivo e limitação de C:. O manifesto liga final/nativo/hash. Capturas válidas de QA também ficam no X: sob responsabilidade desta produção; scripts descartáveis de preview e capturas inválidas foram removidos. Não foram removidas fontes de outras frentes.

A entrega desta frente é de arte: integração dos 18 consumidores, seleção do período, recortes reais do mapa, caixa normal/ampliada no motor, limpeza de cena e testes narrativos ficam com o integrador. Ícone e cartão como objeto de UI foram alinhados com ele para code/SVG; não foram gerados aqui. Sem alegação de validação de motor, save/load/rollback, áudio ou percurso de campanha.
