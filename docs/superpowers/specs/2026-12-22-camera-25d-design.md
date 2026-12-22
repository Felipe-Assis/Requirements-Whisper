# Teste de câmera 2.5D (nível 1)

Aprovado em 22/12/2026: testar, iterar, documentar, criar skills reutilizáveis e comparar em HTML.

## Objetivo
Descobrir se profundidade com a arte 2D atual melhora as cenas, e quais ajustes funcionam. Sem custo novo.

## Fora do escopo
Mudar cenas da história, recortar ou gerar arte, camadas de cenário, modelos 3D, push e publicação.

## Abordagens consideradas
1. Só transforms 2D (o `cam_foco` atual): simples, sem paralaxe.
2. **3D Stage (`perspective` + `zpos`)**: paralaxe entre fundo e personagens só com código. Escolhida para o teste.
3. Fundos em camadas: paralaxe melhor, exige trabalho de arte por cenário. Fica para depois.

## Entrega
- `game/ui/styles/camera25d.rpy`: transforms e funções reutilizáveis, sem efeito até serem chamadas.
- Cena de demonstração em `game/tests/` (fora do build), no escritório, com 2 ou 3 personagens e a mesma sequência:
  geral, aproxima em quem fala, desliza para o outro, volta.
- Variantes: A estático (referência); B zoom 2D atual; C 3D Stage sutil; D 3D Stage forte;
  E o melhor ajuste depois de olhar as capturas, com desfoque do fundo se ficar bom.
- Capturas e animações de cada variante em `docs/camera25d/`, mais `comparacao.html` autocontido.
- `docs/camera25d/processo.md`: o que foi tentado, o que funcionou, o que não funcionou e como repetir.
- Skills em `.claude/skills/`: aplicar a câmera numa cena; capturar variantes e montar a comparação.

## Critérios
- Sem bordas vazias em nenhum quadro; personagens sem corte de cabeça; nitidez aceitável a 1920x1080.
- Respeita "Movimento dos personagens: não" e "Transições: desligadas".
- A câmera volta ao neutro e `perspective` não vaza para as cenas seguintes nem para a tela de artefatos.
- Lint limpo. Cenas existentes sem mudança.
