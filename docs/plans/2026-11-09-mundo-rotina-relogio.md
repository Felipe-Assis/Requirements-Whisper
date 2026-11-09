# Mundo, rotina e relógio

Direção: preservar os 12 lugares, sete bairros, três rotas e oito semanas. O relógio existente determina manhã (06–11h59), tarde (12–17h59) e noite. Quando a história retoma explicitamente à noite, a cena avança até 18h sem descontar minutos de atividades opcionais nem voltar o relógio.

- [x] Investigar relógio e os dois donors. O mapa usava início fixo do bloco; retornos da Saúde escolhiam noite antes de ajustar horário.
- [x] Testar e corrigir período do mapa e transição narrativa.
- [x] Permitir entrar em salas e escolher outras do mesmo prédio, conservando acessos, ações e lista do mapa. Entrar só cobra o trajeto existente; troca interna não cobra tempo.
- [x] Adaptar cenário e lista de fontes do donor para interiores e copiar mesa do campus de dia/noite. Campus entra nos lugares existentes com aula aberta (60min, −1 energia) e grupo de estudo (45min, −1 energia), ambos opcionais. Sem nota, prova ou moeda nova.
- [x] Exibir agenda do bloco e progresso do notebook sem ocultar mochila/esquerda ou relógio/direita. Usar estilos nb_* e fonte maior com rolagem.
- [x] Verificar regras em Python; entregar suítes Ren'Py de fluxo e save/load ao coordenador para execução única do SDK.

As atividades do campus usam `im_feitas` para conclusão por semana e os mesmos custos/relógio do tempo livre. Colegas: Bia na Startup, César em Saúde e Kauã no Corporativo, contatos existentes. A agenda mostra a janela do bloco, o custo e o que já foi feito; não cria um segundo calendário. Mesas do campus vêm do donor `campanha-completa/worktree`, sem alterar seus arquivos.
