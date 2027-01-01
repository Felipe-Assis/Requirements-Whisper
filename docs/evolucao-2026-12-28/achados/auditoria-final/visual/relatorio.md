# Auditoria visual independente, 31/12/2026

Conferi o que se vê em `6d78b0a5`; os planos com câmera e o percurso, em `evo/junta` (`a339acee`). Nada do produto foi alterado. Detalhes em `auditoria.tsv` (70 itens), `perdas.tsv` (19) e `planos.tsv` (408 linhas).

**Resultado:** dos 70 itens, 46 certos, 1 evoluiu, 19 parciais, 3 nunca entraram e 1 foi trocado por voto. Nenhum efeito aprovado sumiu por inteiro. As perdas vêm de um sistema que apaga o outro ou de um caminho que não passa pelo efeito.

## O que falta, do que mais aparece para o que menos aparece

1. **Planos parados.** 3.860 das 5.515 falas medidas (70 %) acontecem em fundo sem movimento. Das janelas vistas no percurso, 104 de 145 não mexem. Mais vistos: bandejão à tarde (257 falas), mesa da Dra. Michelle (254), chegada do coworking (242), bancada da Saúde à tarde (188), parede do coworking (153). *Correção:* um movimento pequeno por plano, começando por essa lista. `evo/acabamento`.
2. **Luz na roupa (P01).** Só 16 planos têm luz. À noite, 171 falas com luz e 385 sem. À tarde, 1 com e 953 sem. De dia pode não faltar nada. *Correção:* `data/luz_planos.rpy`, primeiro bancada da Saúde à tarde, laboratório à noite e cozinha da república à noite. `evo/luz-gente`.
3. **Lugares abertos param depois da chegada.** Praça, orla, Aterro, Pontes e as fachadas usadas direto nas cenas. *Causa:* `im_mostrar_local` (`logic/intermissao.rpy:1046`) troca a imagem viva pela parada. Há correção em `evo/abertos` (`293a7fb3`), que não conferi.
4. **Clínica sem nome de fundo.** Em 90 falas as pessoas aparecem sem sombra nos pés. *Correção:* dar o nome em `logic/cenarios_novos.rpy:122` **e** ajustar as condições da recepção em `informacoes_cenarios.rpy`. Só dar o nome apaga a TV e o botão "Ler painel". `evo/nomes-fundo`.
5. **Mesa do quarto à noite** (93 falas) e cabeceira: deslizam na entrada e param em cerca de 3 s.
6. **Quarto sem nome** em `scene_15`, `scene_18` parte 2 e `scene_21`: somem caneca e bilhete. Em `scene_15` também não entra o plano da mesa.
7. **Telas acesas (M05):** 11 das 27 artes do primeiro lote estão sem conteúdo. `telas_vivas.rpy`.
8. **Interiores de M04:** Galeria, Academia e Centro Pontes só mexem por fora. A janela do Compasso só mexe no poente, o Café da Saúde só à tarde, e a coxia do auditório está parada.
9. **Chuva pintada que não cai:** café da esquina, casa e sofá da Joice. No jardim da Joice, a chuva não tem água e a sombra é de sol. `transito_noite` também para, mas numa partida nova só aparece em `scene_18:149`.
10. **Campo do campeonato (J19):** os quatro fundos estão parados; o voto pedia movimento.
11. **Última imagem da semana (P10):** nunca entrou a da semana 5 da Startup (`st_15_gestao.rpy:311`). Há tela preta em Saúde 2, 3, 4 e 6 e em Corporativo 6.
12. **Letra (D14):** DejaVu fora do SGC em `ext_historia`, `pagina_joice`, `cenarios_joice`, `cenarios_corp`, `cenarios_g1`, `coworking_tela`, `informacoes_cenarios`, `jogo_robo`, `mj_cartaz`, `materiais_cenas`, `18_conta_sopa` e `st_16_codificacao`.
13. **Câmera:** saíram 4 aproximações em `529d8b5e`, 4 em `41092d9e` e 2 em `bd2e5bbc`, quando respostas foram reescritas. Perda pequena.
14. **Racks atrás da Neide:** correção em `evo/acabamento` (`7b42ec17`), que não conferi.
15. **Código sem uso:** `tapa_treme`, `jl_pulsa` e `co_porta_chegou` nunca foram ligados. Usar ou retirar.

## O que resistiu

- As três rotas foram até o epílogo, sem erro: 1.881, 2.003 e 1.875 falas anotadas.
- Em cinco planos à noite ou à tarde, a sombra continuou no segundo clique, com câmera, depois da ilustração, na segunda visita e com texto maior. A luz também, nos quatro que têm luz registrada, e o objeto da frente, no único que tem. Um sexto plano (`ponto_noite`) não valeu: usei uma pose que não existe.
- Os 48 planos com câmera não perdem movimento. As 89 falas com sinal ainda existem no roteiro.

## Limites desta auditoria

- **Correções minhas:** mandei à coordenação que o painel da clínica sumia por falta de nome. Era o contrário, e avisei em seguida. Também contei 140 falas sem sombra (a perda visível é em 90) e `transito_noite` em seis cenas (é uma).
- O percurso usou só a primeira opção de cada escolha, com transições desligadas. Prova nomes, pessoas, sombra e luz, não movimento.
- O movimento foi medido só no fundo, por uns 7 s. Efeitos somados pela cena e acontecimentos raros podem escapar.
- **Não medi** os efeitos durante os joguinhos, os objetos na mão nem a suavidade das transições. Itens com prova "código" na tabela não foram vistos na tela. Web e celular ficaram de fora.
- **Independência:** ao ver um diff, li um trecho da lista de janelas de `evo/acabamento`. Para o que a arte mostra, usei quem não tinha esse contexto; 89 fundos sem descrição eu mesmo olhei, em miniatura, e variantes de hora herdaram a descrição do mesmo desenho.

## Sobras

Apaguei a cópia do jogo e os quatro perfis. Ficaram `ver/`, `diario/`, as tabelas e `trab/` (scripts e descrições). Podem sair quando a coordenação quiser: `quadros/` (3 GB de capturas), `folhas/`, `so1.txt`, `socam.txt`, `socam2.txt`, `roda.sh` e `rota.sh`.
