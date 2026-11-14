# Revisão de identidades — 14/11/2026

Produção autorizada pelo desenho `docs/superpowers/specs/2026-11-14-convivencia-chat-ajuda-elenco-design.md`. Ferramenta: `image_gen` embutida, através do Codex autenticado e do runner existente `tools/arte/gerar_codex.py`. Não usa a API de imagens nem chave de API.

São 74 sprites/retratos ativos de onze pessoas, nove CGs com presença confirmada visualmente e a fotografia narrativa de Ademar. Caminhos, dimensões, canais, roupas, poses, acessórios e enquadramentos ativos são preservados. Os retratos têm geração própria, respeitando o contrato de crop existente, inclusive os cinco avatares quadrados de 1254 px. Nenhum retrato é compartilhado entre pessoas.

O inventário anterior está em `inventario-antes.json` e `cgs-inventario-antes.json`. Os originais estão preservados no Git; o commit de referência e os hashes de cada entrada estão em `referencias-entradas.json`. Os documentos antigos de produção continuam como registros históricos. Para novas produções, usar as identidades deste lote, apontadas pelos caminhos ativos do manifesto `procedencia.json`.

## Direção e dependências

As onze bases foram geradas e inspecionadas antes das variantes. Cada variante recebe a nova base de identidade, seu próprio alvo original e as referências de estilo da Emily. A roupa e a pose vêm do alvo; a identidade vem da base. CGs recebem o alvo inteiro, Emily e as novas bases das pessoas efetivamente desenhadas.

Nina: pele retinta mais escura que a fotografia, brincos e cabelo crespo preto grande e muito volumoso. A cópia durável da fotografia está em `referencias/nina-cabelo-referencia-usuario.png`; seu hash e origem estão em `referencia-nina.json`. A fotografia serve somente ao cabelo. O original compartilhado em `X:/dev-tmp/_sys/` foi preservado.

Ademar e Nair: idosos, com poucas linhas gráficas grandes de idade. As primeiras tentativas rejuvenesceram os rostos ao simplificar demais e foram rejeitadas. As bases seguintes preservam a velhice sem micro-rugas ou modelagem realista.

## Escopo confirmado

- `u2`: Vinícius à direita.
- `c2`: Ingrid, com Kauã preservado ao centro-esquerda; `c3`: Ingrid. O prompt executado de `c2` chamou Kauã de Rosângela por engano; a errata em `cgs-tarefas.json` conserva esse histórico e corrige a presença sem alterar a imagem aprovada.
- `favor_mostra` e `favor_prova`: Helena.
- `favor_feira` e `favor_feira_noite`: Nair.
- `favor_varal_chuva` e `favor_varal_chuva_noite`: Dora e Iara.
- `cine_foto_ademar`: Ademar na fotografia sépia; conservar o papel envelhecido, a rua e sua pose.

Todas as 40 CGs foram inspecionadas. `t1` mostra um quarto vazio; `j3` mostra somente Joice, `favor_cineclube` somente Celina e `favor_jantar` somente Lia/Guto. Nenhuma delas recebe personagens adicionais. A inspeção completa está em `cgs-revisao-presenca.json`.

## Reprodução e verificação

Prompts completos: `sprites-tarefas.json` e `cgs-tarefas.json`. Mapeamento de saídas: `sprites-saidas.json` e `cgs-saidas.json`. O runner registra a sessão de cada chamada e copia somente o PNG dessa sessão. Dependências de bases entram como primeira imagem. Os caminhos de staging nos prompts são registros da execução; as referências atuais equivalentes estão em `referencias-entradas.json`.

`tools/arte/revisar_convivencia_20261114.py prepare <ids>` prepara cópias para revisão e confere PNGs, transparência, dimensões e canais. `apply <ids>` é usado somente depois da inspeção visual e registra hashes antes/gerado/final e sessões no manifesto. A normalização dos sprites segue `posproc.py`: tela 1024×1536, figura de até 1490 px e pés a 22 px da base. Retratos e CGs preservam as dimensões originais.

O motor e o lint não são executados por esta frente durante a edição paralela de lógica. A integração e o teste no SDK pertencem à coordenação. O fechamento e a limpeza da pasta exclusiva de staging serão registrados em `relatorio-final.md`.

## Fechamento

Os 84 arquivos foram aplicados e passaram por QA visual e estrutural. Os sete módulos de testes somam 32 casos aprovados, sem skips, com `RW_CGS_FINAL=1`. O teste de Ítalo foi atualizado pela coordenação para validar a cadeia de supersessão aprovada, mantendo o manifesto de 10/11 intacto. Os resultados estão em `verificacao-testes-final.json` e `verificacao-testes-final.txt`.

A política da ferramenta bloqueou as exclusões das fontes brutas próprias no C: (135 MB) e do staging exclusivo no X: (244 MB). Nenhuma exclusão iniciou ou foi repetida; não houve contorno. Caminhos e hashes estão nos dois arquivos `limpeza-*.json`, com responsável e motivo. A relação completa de assets, verificações e espaço livre está em `relatorio-final.md`.
