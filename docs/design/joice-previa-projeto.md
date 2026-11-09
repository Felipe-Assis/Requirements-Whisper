# Mostrar uma prévia do projeto a Joice

Implementação pequena de 9 de novembro de 2026. A conversa pode mostrar uma cópia do instrumento existente; Joice comenta a leitura do recorte. Ela não executa testes, confirma comportamento nem aprova a entrega. A integração de roteiro, notebook e telefone é feita no ponto comum `joice_compartilhar_projeto`.

## Fonte e recorte

`joice_previa_disponivel(rota=None)` é uma leitura sem mutação. Usa `projeto_candidato()` quando a oficina já oferece uma cópia disponível; senão, usa `projeto_entrega()`. Sem ambos, retorna `None`. Não inicializa oficinas. Uma operação pendente da Trocado não vira candidato: a entrega anterior pode aparecer com a origem identificada. O helper não busca dados de outra rota quando ela não é a rota atual.

A cópia tem `versao`, `rota`, `origem` (`bancada` ou `entrega`), `revisao` e `dados`. A prévia não inclui `store`, respostas de exercícios ou dados de participante.

| Rota | Dados visíveis permitidos | Limite |
| --- | --- | --- |
| Trocado | Ordem real dos três módulos; IDs de demonstração e valores atuais dos lançamentos | A mesma `st_interface_previa` recebe uma cópia opcional. Não mostra nomes de gastos nem oferece ações. |
| Saúde | Sequência configurada, acordo provisório e presença dos campos de um caso já registrado e compatível | Não copia nomes, datas ou documento. Sem caso correspondente, mostra somente a configuração, sem criar ficha ou rodar ensaio. Saúde não tem editor visual de campos. |
| Farol | IDs fictícios, estado público, presença de solução e quantidade de eventos | Textos de solução, título, atendente, solicitante, notas internas e motivos livres são omitidos. Não mostra a visão de gestão. |

As strings livres não são filtradas por palavras: elas ficam fora do formato permitido. Uma alteração do formato de uma oficina exige revisar esse recorte; dados desconhecidos não são transformados em uma amostra nova. Evidência antiga da Saúde sem os campos registrados não fabrica uma ficha.

`joice_previa_comentario(previa)` usa somente a cópia recebida. Comenta, por exemplo, o módulo que aparece primeiro ou um estado Resolvido sem descrição. Não consulta a bancada atual e não produz nota, diagnóstico clínico ou certificação. Uma mudança posterior não altera o comentário da conversa anterior.

## Mostrar, cancelar e lembrar

`call screen joice_previa_projeto(previa)` recebe a cópia já obtida. A screen guarda seu próprio recorte, utiliza papel e protótipos existentes e não oferece controles de oficina. O botão **Mostrar a Joice** grava a memória e devolve `True`; **Voltar sem mostrar** ou Esc devolvem `False`. Abrir, rolar, salvar ou cancelar não compartilha a prévia. A fala de Joice acontece no roteiro depois do retorno verdadeiro, evitando comentário duplicado na interface.

O parâmetro opcional `copia` de `st_interface_previa` conserva as chamadas anteriores. Quando fornecido, a ordem e as linhas vêm dessa cópia, inclusive quando a lista está vazia. Não há fallback para uma fixture nesse caso.

`joice_previa_confirmar(previa, semana=None)` é a única escrita dessa funcionalidade: exige Joice conhecida, rota atual, semana válida e recorte permitido. Guarda em `joice_previas[rota][semana]`, separado dos encontros já existentes. Repetir a mesma confirmação é idempotente; mostrar explicitamente outra cópia na mesma semana substitui somente essa lembrança. Nenhuma leitura atualiza a memória automaticamente.

`joice_previa_memoria(rota=None, semana=None)` devolve uma cópia independente da semana solicitada ou da última semana registrada. Suas chaves são:

```text
semana, rota, origem, revisao, recorte, comentario
```

`recorte` conserva o objeto completo que foi mostrado; `comentario` conserva o texto calculado daquela versão. `joice_previa_documentos(rota=None)` entrega documentos no formato já usado pelo notebook. O telefone retoma revisão e comentário da memória, filtrando a rota, em vez de ler a bancada depois da conversa.

## Preservação e verificação

Tempo, energia, amizade, primeira tentativa, aprendizagem, registros, resultados, publicação e estado das oficinas não são alterados por olhar ou mostrar. A conversa também não compartilha outro marco automaticamente. A memória é composta de dicionários, listas e valores simples, compatíveis com save e rollback.

`python -B -m unittest tools.test_joice_previa tools.test_entrega_projeto tools.test_joice tools.test_chat_contextual`: 53 testes aprovados, 11 deles da prévia. Cobrem ausência inicial, cópia profunda, origem, operação pendente, contexto, textos omitidos, comentários sobre a versão vista, registro antigo sem campos, memória e telefone após alteração da bancada, isolamento por rota e ausência de efeitos técnicos.

`game/tests/joice_previa.rpy` contém casos de ausência, clique explícito nas três rotas, fonte ampliada, cancelamento por Esc, confirmação por teclado e save/load com a cópia aberta. A execução e a inspeção visual no SDK são seriais pelo coordenador; esta etapa não as declara concluídas. A validação Python não comprova legibilidade ou foco no motor.
