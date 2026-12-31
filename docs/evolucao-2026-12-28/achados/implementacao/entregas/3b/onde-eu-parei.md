# "Onde eu parei": as frases da Saúde

Para `game/logic/retomada.rpy` (T05, esboço `parei7`). A semana é a que está aberta na partida salva.

| Semana | O que aconteceu | O que ficou no meio | O que vem |
|---|---|---|---|
| 1 | Você chegou à sala do projeto no primeiro dia. | A recepção ligou: “Perdi tudo de novo!” | Conhecer a equipe na reunião. |
| 2 | Você terminou a primeira semana, e a equipe já sabe o seu nome. | O roteiro da entrevista ainda está em branco. | Ouvir as duas doutoras. |
| 3 | A Dra. Nathalia contou que perdeu um histórico inteiro no meio do plantão. | Salvar sozinho está nas suas anotações. Ainda não está em nenhum documento. | Escrever os casos de uso do cadastro. |
| 4 | Você terminou a semana 3. O documento de requisitos ficou pronto. | Salvar a ficha durante a consulta está no documento. Ainda ninguém fez. | Conversar sobre a arquitetura do sistema. |
| 5 | A equipe escolheu a arquitetura e fez a festa do Mateus. | O que entra primeiro ainda não foi combinado. | Planejar a primeira entrega. |
| 6 | Vocês fecharam o plano da primeira entrega. | O cadastro está no plano. Ainda não tem código. | Programar o cadastro de pacientes. |
| 7 | O cadastro de pacientes já tem código. | A ficha que volta sozinha ainda não passou pela mão de nenhuma médica. | Testar o sistema e revisar a segurança. |
| 8 | A Dra. Nathalia testou a ficha com a rede caindo. Só o fim da última resposta não voltou. | O sistema ainda não está no ar. | Publicar e mostrar ao Instituto. |

Cuidados para quem ligar:

- Semana 1: a frase do meio só vale com `saude_telefone_ponto` preenchido. Antes da ligação, deixar o meio vazio.
- A semana só muda depois do "Fim da Semana", então a frase da semana 8 nunca aparece antes do teste da semana 7. Conferir com uma partida salva no próprio cartão.
- Os nomes entram por `[NOME_DOUTORA_2]` e `[NOME_DEVELOPER_SECURITY]`.
