# Encaixes pedidos · pendências

Estes arquivos estão com `evo/relogio`, `evo/abertos` ou `evo/acabamento`. Nada abaixo entrou na `evo/pendencias`.

**Como aplicar:** na raiz da árvore que já tem `evo/pendencias`, depois das outras, rode
`python X:/dev-tmp/requirements-whisper/evolucao/pendencias/encaixes.py .`
O programa troca pelo texto, não pela linha, e para se algum trecho não aparecer uma única vez. Testado sobre os arquivos de `evo/junta` (`1a5d5d48` e `1e1973ac`), `evo/costura-cena` (`846d8838`) e `evo/relogio` (`d18f89f2`). Rode uma vez só. O `encaixes.patch` mostra as mesmas trocas para ler, e só aplica sobre `1a5d5d48`.

| Arquivo em `game/` | Troca |
|---|---|
| `story/act5_implementacao/bilhete_da_mesa.rpy` | A tela `sa_bastao_bilhete` passa a usar `bilhete_da_mesa`. Mesmos ids e mesmo desenho |
| `story/rota_startup/st_bastao.rpy` | A tela `st_bastao_escolha` passa a usar `bilhete_da_mesa`, com “Sem papel”. Muda o desenho: fica igual ao das outras rotas |
| `scripts/mechanics/epilogo_vivo.rpy` | No painel do notebook, botão “Abrir a Mesa” (`epi_mesa`). A nota da entrega continua. Depende da pergunta 1 |
| `ui/styles/movimento_ambientes.rpy` | Metade das folhas soltas na versão do navegador |
| `story/act1_descoberta/scene_4_retorno_casa.rpy` | “Vocês conversam rapidamente e logo você volta…” → “Vocês conversam mais um pouco, e logo você volta…” (mesmo `id`) |
| `story/act2_levantamento/scene_5_preparacao_entrevista.rpy` | “para revisar rapidamente suas anotações” → “para dar mais uma olhada nas suas anotações” (mesmo `id`) |
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy` | “as médicas — suas stakeholders — chegam, com uma pilha” → “chegam as médicas, as suas stakeholders, com uma pilha” |
| `encontros_semana7`, `favores/03`, `favores/17`, `favores/21`, `joice` (em `story/`) | “de Joice” → “da Joice” em nove linhas. “desenho de Joice” fica |

# Perguntas ao dono

1. **Notebook no epílogo.** Hoje ele abre a nota da entrega, com a demonstração, o resumo e o álbum. A proposta guarda essa página e põe um botão para a Mesa, com os registros e as conversas da partida. Serve, ou o notebook deve abrir direto na Mesa?
2. **Joguinhos.** Ao voltar da pausa, a leitura em voz deve repetir a coluna de regras? (`encaixes.md`, linha 96)
