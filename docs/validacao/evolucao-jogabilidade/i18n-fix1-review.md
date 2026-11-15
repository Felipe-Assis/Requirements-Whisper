# Re-revisão E8 i18n fix1 — fee14bc

**I1: ADDRESSED. SPEC: APROVADO para o escopo. QUALIDADE: APROVADA com uma ressalva Minor**, sem novos achados Critical ou Important. O detector agora rejeita a reprodução anterior, em que só a linha ativa divergia, para o caso de marcação perdida, e reconhece português antigo conhecido mesmo com as tags preservadas. O caso negativo foi acrescentado sem alterar a linha comentada correta.

## Minor — colisão de texto compartilhado entre idiomas

Em tools/test_localizacao.py, a condição ativo in conhecido pode sinalizar como português defasado uma tradução legítima cujo texto coincide com algum original português de outro bloco. Reproduzi em memória com roteiro e comentário contendo o caractere de reticências U+2026, ativo inglês com três pontos e o conjunto conhecido contendo três pontos: a função devolve o ID como defasado, embora os dois sinais possam representar a mesma pausa e não haja marcação perdida. O snapshot real contém a fala de três pontos; o par específico de tradução é um exemplo sintético, não uma falha afirmada dos dados ativos atuais. Antes de aceitar uma futura tradução sinalizada nessa situação, conferir o par no contexto; pode-se acrescentar regressão para pontuação ou textos comuns. Esta ressalva não reabre o I1 nem exige um detector universal de idioma.

## Evidências e limites

O diff 18ac124..fee14bc altera apenas tools/test_localizacao.py e quatro arquivos de evidência; game, snapshot e matriz permanecem intactos. Os logs versionados mostram RED com duas falhas e GREEN com 11 testes OK; a mutação em memória de um bloco real registra detecção de português antigo e perda de tag, aceitação de inglês com tag e arquivo TL inalterado. Conferi os três hashes constantes no README: correspondem aos arquivos com CRLF do checkout Windows; os blobs Git LF têm hashes diferentes, como esperado.

O verificador preserva o esqueleto e o exemplo de inglês legítimo com tags e interpolação; não se pode inferir se português desconhecido com as mesmas tags é tradução válida, limite já declarado pelo autor. Inglês integral e suítes SDK não são exigidos neste fix; não rodei SDK ou fixtures legadas. Os demais aceites do parecer anterior — 19 IDs e 32 comentários sem mudança de linha ativa — permanecem válidos para os blobs inalterados.

SHA-256 do blob Git fee14bc de tools/test_localizacao.py: a23760f05cad18d7084a6d4bc9a3f2f1d2adf9737c4fa6217a1212392060e902. SHA-256 dos blobs Git LF dos logs: red 134f60abb1f6de61a3dd41775e25a62863fb97dd8d3bccae56ff4a5ab9a1c2cc; green fef520e2b09c87c92580323b3c16d51a6ab95fdda8f03d2f11daaa7c2c600336; mutação 917d277eb24d59b8f0e0f62391bfe0dd08c3437c81d286b319761b74731c0dc9.
