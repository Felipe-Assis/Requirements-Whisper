# 1J, hora do céu

**Atualização de 30/12, 15:45.** A 1C fez quase tudo no commit `1fc704de`. Esta frente não abre mais. Restam: chuva pintada em `st_08`, `st_12`, `co_08` e `co_12`, que espera o fundo seco da 1A; `st_16b:196` às 15h50 e o fundo de duas imagens de fim de semana, com a 1C. A segunda conferência de consistência verifica o resto deste pedido.

Começa depois que a 1C entrar na main. Implementa GPT-6.3-Astra High (quem fez a conferência); revisa Claude Opus 5.6 High.

**Regra.** Janeiro e fevereiro no Rio: dia até 17h30, tarde dourada até 18h45, anoitecer até 19h05, noite depois disso. Muda a hora do relógio, não a arte. O relógio nunca anda para trás no mesmo dia.

**Trabalho.** Todas as linhas do anexo de `X:\dev-tmp\requirements-whisper\evolucao\relatorios\consistencia-1.md`, mais:

- `st_03_casa_sem1`: sinal de que o tempo passou entre a fachada às 17h15 e o quarto.
- `co_18_implantacao_avaliacao`: relógio em 3h52 antes das duas variantes do passo seis.
- `intermissoes/startup/s06`, linha 10: a Aceleradora Maré fica no Cais da Maré, não no Centro.
- `st_16b_duas_noites`, linha 188: conversa às 15h50, para a luz da manhã valer.
- `state_time.rpy` e a escolha automática de fundos: noite depois das 19h05, com iluminação interna e expediente separados.
- Voltas das semanas 2 e 3 (`st_08`, `st_12`, `co_08`, `co_12`): sem chuva pintada em sexta seca, com a versão seca que a 1A entregar.

**Cuidados.**

- Falas que citam a hora, mensagens com horário, agenda, custo das visitas, fechamento de lugares e duração dos blocos precisam acompanhar. Nenhum bloco livre fica menor.
- Os horários da transferência de reserva (18h30 e 19h de quinta) ficam.
- Fala nova segue a régua da 1C: humana, na voz da personagem.
- Prova: `tools/consistencia/confere.py` sem achado de hora, chuva ou bairro; as três rotas até o epílogo; antes e depois de cada cena do anexo.
