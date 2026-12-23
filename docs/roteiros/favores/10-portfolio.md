# Uma vitrine, duas histórias

**História opcional implementada nas três rotas.** Identificador: `portfolio`.

Nara revê como apresentar suas gravuras e o zine As casas acordadas. O objetivo é permitir que cada trabalho tenha sua história sem prometer o que não está mostrado.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Montar a abertura com Nara | 3–7 | `galeria` | 45 min | -1 |
| `retorno` · Rever a placa da exposição | 4–8 | `galeria` | 15 min | +0 |
| `continuidade` · Uma dobra na mesa de artistas | 5–8 | `galeria` | 30 min | -1 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher abertura; comparar duas amostras e legenda; Nara aprova a revisão. No retorno, ouvir ou não a sequência da história; a visita à mesa de artistas permite dobrar um papel ou conversar sobre uma cópia do projeto.

A revisão recebida por Nara conclui o favor. O zine é presente recusável; oficina e conversa não validam automaticamente a interface do estágio.

## Elenco, encenação e recursos

**Pessoas e animais:** Nara.

**Salas:** favor_galeria_corredor; favor_galeria_mesa. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_portfolio`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** galeria / criação. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `nara_zine` | As casas acordadas · exemplar de Nara | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/10_portfolio.rpy](../../../game/story/favores/10_portfolio.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/10_portfolio.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_portfolio` · `if etapa == "preparar"` · linha 51 | Amostra com capa e uma página | `favor_escolher("portfolio", "amostra", 1)` |
| `favor_historia_portfolio` · `if etapa == "preparar"` · linha 54 | Amostra com capa e duas páginas | `favor_escolher("portfolio", "amostra", 2)` |
| `favor_historia_portfolio` · `if etapa == "preparar"` · linha 58 | Legenda autorizada: Às seis, a sombra recolhe a roupa | `favor_escolher("portfolio", "legenda", "sombra")` |
| `favor_historia_portfolio` · `if etapa == "preparar"` · linha 61 | Legenda: Janela às seis — do zine As casas acordadas | `favor_escolher("portfolio", "legenda", "zine")` |
| `favor_historia_portfolio` · `if etapa == "preparar"` · linha 81 | Rever com Nara e entregar esta versão | `cam25_foco(0.52, 0.75, 1.14, t=2.4, desfoque=4)`; `favor_escolher("portfolio", "aprovado", True)`; `favor_retornar("portfolio", "preparar")`; `favor_concluir("portfolio", "revisao_recebida_por_nara")` |
| `favor_historia_portfolio` · `if etapa == "preparar"` · linha 88 | Guardar só o rascunho por enquanto | `g3_fecha(fh_cena_antes)`; `return False` |
| `favor_historia_portfolio` · `elif etapa == "retorno"` · linha 117 | Acrescentar História em sequência à apresentação | `favor_escolher("portfolio", "historia_sequencia", True)` |
| `favor_historia_portfolio` · `elif etapa == "retorno"` · linha 120 | Manter a legenda aprovada | `favor_escolher("portfolio", "historia_sequencia", False)` |
| `favor_historia_portfolio` · `elif etapa == "continuidade"` · linha 137 | Experimentar uma dobra e comparar as páginas | `cam25_foco(0.45, 0.4, 1.08, t=2.0)`; `favor_escolher("portfolio", "oficina", "dobra")` |
| `favor_historia_portfolio` · `elif etapa == "continuidade"` · linha 141 | Perguntar se pode mostrar uma interface já disponível | `fh_previa = joice_previa_disponivel()`; `favor_escolher("portfolio", "oficina", "dobra")`; `cam25_sai()`; `call screen favor_folha(_("Conversa na mesa de artistas"), [(_("Cópia disponível"), _("Demonstração com dados fictícios ou omitidos. Nara participa por escolha própria.")), (_("Primeiro olhar"), _("Ela procura a ação principal antes dos detalhes e pergunta o que acontece depois."))], origem=_("Observação desta conversa; não aprova o projeto"), interface=fh_previa)`; `favor_escolher("portfolio", "oficina", "conversa_previa")`; `favor_escolher("portfolio", "observacao", "acao_principal_e_depois")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 10 | `favor_historia_portfolio` | `if etapa == "preparar"` |
| 27 | `favor_historia_portfolio` | `if not _return` |
| 40 | `favor_historia_portfolio` | `if _return is False` |
| 46 | `favor_historia_portfolio` | `if _return == "tema"` |
| 48 | `favor_historia_portfolio` | `else` |
| 67 | `favor_historia_portfolio` | `if favor_historia_valor("portfolio", "abertura") == "tema"` |
| 69 | `favor_historia_portfolio` | `else` |
| 71 | `favor_historia_portfolio` | `if favor_historia_valor("portfolio", "amostra") == 1` |
| 73 | `favor_historia_portfolio` | `else` |
| 75 | `favor_historia_portfolio` | `if favor_historia_valor("portfolio", "legenda") == "sombra"` |
| 77 | `favor_historia_portfolio` | `else` |
| 92 | `favor_historia_portfolio` | `elif etapa == "retorno"` |
| 97 | `favor_historia_portfolio` | `if favor_historia_valor("portfolio", "abertura") == "tema"` |
| 100 | `favor_historia_portfolio` | `else` |
| 103 | `favor_historia_portfolio` | `if favor_historia_valor("portfolio", "amostra") == 1` |
| 105 | `favor_historia_portfolio` | `else` |
| 108 | `favor_historia_portfolio` | `if favor_historia_valor("portfolio", "legenda") == "sombra"` |
| 110 | `favor_historia_portfolio` | `elif favor_historia_valor("portfolio", "legenda") == "zine"` |
| 129 | `favor_historia_portfolio` | `elif etapa == "continuidade"` |
| 144 | `favor_historia_portfolio` | `if fh_previa is None` |
| 147 | `favor_historia_portfolio` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 34 | `$ cg_mostrar("favor_portfolio")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 17 | `favor_historia_portfolio` | `call convivencia_trocar_contato("favor_nara")` |
| 26 | `favor_historia_portfolio` | `call favor_historia_convite("portfolio")` |
| 31 | `favor_historia_portfolio` | `call screen favor_folha(_("Três trabalhos autorizados"), [(_("Arara"), _("Encomenda com reprodução autorizada. Diagonal larga, cores fortes.")), (_("Janela às seis"), _("Do zine As casas acordadas. A vizinha recolhia a roupa quando a sombra chegava ao chão.")), (_("Duas tentativas"), _("Uma impressão desalinhada e outra mais precisa. Nara gosta de conservar as duas.")), (_("Limite da amostra"), _("Capa e uma ou duas páginas. A última página fica no caderno completo apresentado por Nara."))], origem=_("Ilustrações e texto: Nara"), imagem=favor_historia_asset("nara_obras", "artefatos"))` |
| 39 | `favor_historia_portfolio` | `call screen nara_vitrines(_("Abertura da vitrine"), [(_("O que a primeira imagem promete"), _("A próxima página precisa continuar a mesma conversa. A arara permanece na apresentação."))], [("tema", _("Abrir pela janela e organizar por tema"), _("Janela às seis → histórias pequenas → arara em Encomendas. A amostra fica identificada antes do limite.")), ("processo", _("Abrir pelas impressões e organizar por processo"), _("Duas tentativas → janela → outro uso da técnica na arara. Não chamar de antes/depois: as duas têm valor para Nara."))], origem=_("Ainda não foi publicado"))` |
| 79 | `favor_historia_portfolio` | `call screen favor_folha(_("Placa para Nara aprovar"), [(_("O que a revisão mudou"), fh_mudou), (_("Amostra"), fh_amostra_nota), (_("Legenda"), fh_legenda_nota), (_("Crédito"), _("Ilustrações e texto: Nara; revisão feita com você."))], origem=_("Prévia local · só vale depois da aprovação de Nara · nada publicado"), imagem=favor_historia_asset("nara_obras", "artefatos"))` |
| 99 | `favor_historia_portfolio` | `call convivencia_trocar_contato("favor_nara")` |
| 126 | `favor_historia_portfolio` | `call favor_historia_presente("portfolio", "nara_zine", _("Nara assina um exemplar físico de As casas acordadas. A oferta não muda o limite da amostra pública."))` |
| 127 | `favor_historia_portfolio` | `call favor_historia_acesso("portfolio", _("Ela oferece uma oficina de dobra na mesa de artistas: trinta minutos, com reserva e presença dela."))` |
| 135 | `favor_historia_portfolio` | `call convivencia_trocar_contato("favor_nara")` |
| 150 | `favor_historia_portfolio` | `call screen favor_folha(_("Conversa na mesa de artistas"), [(_("Cópia disponível"), _("Demonstração com dados fictícios ou omitidos. Nara participa por escolha própria.")), (_("Primeiro olhar"), _("Ela procura a ação principal antes dos detalhes e pergunta o que acontece depois."))], origem=_("Observação desta conversa; não aprova o projeto"), interface=fh_previa)` |

</details>

<!-- story-docs:end -->
