# Consolida??o da rodada de cen?rios ? 12/11/2026

Base can?nica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, branch `main`.

A revis?o seletiva reuniu os manifestos de arte, documenta??o e runtime. Os 63 caminhos preexistentes do autor foram exclu?dos e seus hashes permaneceram iguais. O ?udio de pr?via de outra sess?o ficou fora do stage. Logs da pasta qa-arquivo-runtime foram retidos como evid?ncia dur?vel de testes, inclusive tentativas hist?ricas; n?o s?o a indica??o do resultado final.

As 49 diferen?as do checker hist?rico correspondem a sete fontes revistas e substitui??es de imagens/manifestos anteriores. A revis?o atual est? nos manifestos de produ??o, invent?rio de 747 imagens e QA por vers?o. Os contratos hist?ricos foram preservados; n?o houve atualiza??o autom?tica para esconder diferen?as. As fontes de intermiss?es foram conferidas pelo integrador e cobertas pelos testes localizados de rotas, custos e retornos.

Na prepara??o do ?ndice foi encontrado log UTF-16 incompat?vel com a leitura UTF-8 do cat?logo. O gerador passou a reconhecer BOM UTF-16 e normalizar fins de linha, sem alterar evid?ncias. Teste de regress?o verifica equival?ncia dos hashes de texto e preserva??o dos bytes. A classifica??o da pasta de sprites de Celina e a confer?ncia do manifesto de J2 noturna tamb?m foram ajustadas; 32 testes passaram. Cat?logo regenerado ap?s sele??o dos novos arquivos no Git.

Warnings de whitespace em arquivos .diff s?o conte?do das evid?ncias de patches, preservado com seus hashes; n?o foram aplicados como c?digo. Linhas finais extras em seis relat?rios n?o afetam a execu??o.

Verifica??es de runtime e ?udio: consultar qa-seis-pontos-espaciais.md, integracao-localidades.md e integracao-audio-contextos.md. Revis?o independente n?o encontrou P1 sonoro residual no escopo. Limites permanecem: campanha integral e Web n?o percorridos, cobertura de composi??o localizada/diurna e arte est?tica, sem aceite art?stico por audi??o. Nenhuma nova compila??o distribu?vel foi produzida nesta consolida??o.

Pastas tempor?rias no X: cuja remo??o foi rejeitada pela pol?tica permanecem registradas nos relat?rios respectivos. Nenhuma remo??o foi contornada; evid?ncias finais est?o no reposit?rio. N?o foram criados Docker ou worktree nesta rodada.

## Registro na main

Commit principal `cb9d801` ? Integra cenarios detalhados, navegacao e audio contextual. Consolida??o realizada diretamente na branch principal local. Sem push e sem pacote distribu?vel novo.
