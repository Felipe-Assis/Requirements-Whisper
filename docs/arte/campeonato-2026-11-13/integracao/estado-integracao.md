# Integração — Copa do Aterro

13/11/2026 · run_b68375908c15 · task_b3c4c1cafc43

Produção e ID `copa_aterro` aprovados. Trabalho exclusivamente no canônico `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, HEAD inicial `619e2be`. Sem commit: integração seletiva é do coordenador. Nenhuma escrita no clone antigo.

## Produzido

Seis módulos próprios: dados/personagens, lógica por cópia no registro de favor, site de três abas, quatro encontros autorados, testes CPU e testes dirigidos de motor. Formulário com time/tamanho/canal e identificadores inventados; receber, conferir e confirmar são atos distintos. Sorteio de demonstração B/D/A/C/E explicitamente rotulado, nunca resultado esportivo real. Casos rápidos, conflito de campo/reserva, desempates, v1/v2 e ciência de cada time; ajuda preserva autoria. Documento conserva tentativas/correções. Consulta nos Documentos e conversa pública; relato externo só registrado em visita, sem etapa inventada. Retorno decide crédito/cartão; conclusão usa a conquista de favor existente com accent próprio.

18 poses referenciadas em cenas reais; `b_banco` é em pé, conforme produtor. Avatares recortam âncoras com margem, sem geração independente; recortes inspecionados no painel da mesa em fonte normal e ampliada. Ícone `gui/favores/copa_aterro.svg` e cartão `images/favores/objetos/copa_cartao.svg` feitos por código; XML válido, sem datas ou placares pintados.

## Propriedade e deltas

Janela compartilhada concedida e devolvida explicitamente em `msg_efc8fc97e345`/`msg_afb31314d5e2`. Integrador confirmou baseline em `msg_8b569623b4d2`. Nove arquivos em `registros-sha256.txt` e delta em `registros.patch`: snapshots da devolução, anteriores ao trabalho posterior do integrador.

Mudanças concretas adicionais: `logic/intermissao.rpy` permite retomar rascunho Copa na mesma semana mantendo cobrança única; `conteudos_localidades.rpy` preserva o Varal também na mesa. Nenhum edit nos cinco roteiros alheios, `15_epilogo` ou mainquests. Registros/limpeza devolvidos; não tocar sem nova janela.

Fixtures antigas autorizadas e alteradas: `tools/test_favores.py`, `tools/test_favores_integracao.py`, `game/tests/favores.rpy`, `game/tests/favores_integracao.rpy`, `game/tests/favores_historias.rpy`. Contagem explícita de 15 e ID Copa, preservando demais convites. Grid 7×2 era fixture, virou 5×3. Testes novos de sete corpos/avatares/presença continuam do integrador.

## Evidência CPU

Executado: `python -m unittest tools.test_campeonato tools.test_favores tools.test_favores_integracao tools.test_favores_portas tools.test_favores_avisos_sala`.

**82 testes, OK: 18 Copa e 64 anteriores.** Retomada na mesma semana falhou com `im_ja_feita=True` antes da correção estreita e passou depois. Formulário e memória de correção falharam antes das respectivas funções e passaram depois. Suíte antiga inicialmente: 1 falha de contagem e 48 erros de fixture; nomes/loader e catálogo corrigidos sem remover asserções.

Cobertura: limites 5/8 e 4/9, repetição, espera, confirmação idempotente, canal/comprovante, sorteio, colisão/reserva, adversários, desempates, aviso sem ciência, publicação atômica, autoria, rascunho, consulta, janelas/recusa/fase/presença, saldo/energia, custos nativos das três rotas, retomada, item/destino, Varal e relato externo sem etapa inventada. 18/18 poses possuem chamadas no roteiro; ambos SVGs são XML válido.

Custos usam dados das rotas e helpers nativos em contexto controlado com saldo inicial e um ponto de energia, não todas as escolhas anteriores da campanha. Startup s6 termina 18h45 nesse cenário. Serialização CPU não substitui save/load/rollback do motor.

## Motor e limites

Janela exclusiva autorizada em `msg_e98ba41bb47b`, após liberação dos sete corpos. Lote esportivo final: 18 sprites e duas CGs; os 20 SHA-256 do manifesto do produtor foram conferidos antes do SDK, sem divergência. Baseline final do integrador dos sete também conferido, sem divergência nos arquivos relacionados.

Lint Ren’Py 8.5.3 limpo; 28 casos/207 asserções da Copa e 3 checks legados/13 asserções aprovados. Execuções e capturas em `X:/dev-tmp/requirements-whisper/campeonato-13nov/integracao/`; resumo final em `qa-motor.md`. Inspeção inclui gestos em cenas reais, CG diurna/noturna, formulário e recortes no mapa. A abertura de todos os encontros usa entradas de semana preparadas, custos e deslocamentos reais do motor; não é uma campanha completa desde o início. Os 63 autorais e o resolver de áudio não foram alterados.

HTML fica com o coordenador. Áudio usou driver dummy, sem escuta artística. Não houve build executável, Docker, worktree ou commit. Somente as suítes identificadas no relatório foram executadas; não há alegação de regressão global ou cobertura de todas as combinações narrativas.

## Brief de áudio externo

POI `copa_mesa`, lugar Aterro, conversa seca no abrigo: não herdar chuva do Varal. Sem partida encenada, apito, torcida ou bola. Dia/noite pelo relógio; Startup s6 naturalmente noturna. Interface existente nas abas; pendência não toca celebração. v1/v2 publicam uma vez após revisão; consulta não republica nem recompensa. Telefone é ação ficcional narrada, sem chamada externa. Saída devolve ambiente anterior. Sem aceite/escuta confirmados; não alterei resolver nem gerei áudio. Seleção e escuta ficam com sessão externa/coordenador.

## Alteração posterior de figurinos

O usuário substituiu a direção civil pela esportiva: A casual de treino, B uniforme amador nas cores Tomás amarelo/verde, Danilo vermelho/preto listrado e Renato azul/branco/vermelho. O contrato e duas indicações narrativas foram atualizados, sem mudar lógica, poses, biografias ou datas. CGs exigem os novos uniformes B. Proveniência e limite de verificação em `supersessao-figurinos.md`; arquivos civis não comprovam a entrega visual atual.

Os civis anteriores foram arquivados pelo produtor, com hashes em `arte/civis-supersedidos.json`; os arquivos finais atuais são os esportivos do manifesto final.

Entrega funcional encerrada conforme `msg_c3e7fa9d12d2`; fontes congeladas para HTML do coordenador. Exceção de limpeza: 44 saves/persistent (6.758.642 bytes) em `X:/dev-tmp/requirements-whisper/campeonato-13nov/integracao/sdk/saves`, preservados por bloqueio automático “blocked by policy”, sem motivo adicional; root responsável pela triagem sem contornar. Limpeza não concluída. Áudio externo permanece pendente, sem alegação de audição.
