# Conferência do pacote Windows — campus 1.4

Data: 9 de novembro de 2026. Primeiro pacote construído diretamente na pasta canônica, a partir de `8625fd8`, usando Ren’Py 8.5.3. Lint sem avisos; ZIP conferido pelo script de build. O pacote não contém testes, ferramentas, documentação, saves ou capturas soltas da raiz.

## Percurso observado

O executável foi aberto com perfil e saves de teste separados no X:. A janela mostrou o título **Joice e campus · 1.4** e o ícone novo. A conferência por mouse partiu de **Começar** e observou:

- Quarto iluminado às 7h, com o frame de diálogo.
- Notebook sobre a escrivaninha e celular sobre o criado-mudo; coleta pelo objeto do cenário.
- Ilustrações dos objetos em destaque ao coletar, notificações e entrada no inventário.
- Mochila à esquerda, com notebook, celular, bloco de notas e caneta; abrir e fechar o notebook retornou à fala.
- Notebook aberto sobre a escrivaninha ao preparar o currículo; chegada ao campo opcional de nome às 7h11.

O ícone associado foi extraído do próprio executável pela API `System.Drawing.Icon.ExtractAssociatedIcon` e inspecionado: o desenho de caderno/conversa aparece também no recurso do `.exe`, não apenas na janela. A imagem temporária dessa extração ficou no X:.

Foi encontrado um defeito de continuidade: abrir o notebook antes da escolha da vaga exibia Instituto XX. O ajuste posterior usa a escolha real e conserva saves Saúde antigos com evidência do projeto. Sua revisão e os novos testes estão documentados separadamente.

## Limites da observação

A entrada de letras no campo de nome funcionou, mas a injeção externa de Enter por Orca e WScript não avançou. Não se concluiu o percurso manual para além desse ponto nem se alterou o jogo com base apenas nessa limitação. A suíte de interface usa o input real e verifica Enter, nome vazio e remoção de caracteres especiais; essa prova é diferente de confirmar a automação externa no executável.

A janela foi encerrada pelo diálogo de saída e o processo próprio foi conferido como ausente. O diálogo de confirmação de saída ainda usa o texto inglês padrão do motor; é um detalhe de localização pendente. Não há alegação de tradução inglesa completa nem de sessão de playtest com uma pessoa.

Os hashes e o caminho do pacote definitivo ficam no relatório `entrega-campus-1.4.md`. Este primeiro pacote foi substituído após a correção do notebook; não é uma segunda versão recomendada para jogar.
