# Luz de alerta na sala dos servidores durante o incidente

## O pedido do dono (01/01/2027)
> A sala de servidores aparece na cena do hack / invasor? poderia ter luzes vermelhas piscando nesse caso para adicionar algum drama. veja se faz sentido.

## Como está
Cena `co_16b_incidente` (Corporativo, semana 6, quinta, 7h10), em `game/story/rota_corporativo/co_16b_incidente.rpy`. A sala (`bg sala_servidores`) só aparece como quadro de 410x302 do lugar "chave" no minijogo `game/scripts/mechanics/co_porta_luz.rpy`, com a mesma cara de um dia comum.

## Decisão da coordenação
Faz sentido, com contenção. Nesta história o alerta tocou às 4h20 só num e-mail que ninguém abre. Por isso nada de sirene nem do prédio inteiro em vermelho: é uma luz acesa numa sala vazia, que ninguém viu. Dois lugares:

1. **Um plano curto da sala na história.** Entre a narração em que Kauã liga para o Jorge e a ilustração `c4`, a sala em tela cheia, vazia, vista pela câmera de segurança que aparece na tela do Kauã (a história continua no ponto de vista de quem joga). Parte dos LEDs dos racks passa a vermelho e uma luz de alerta pulsa devagar, com o vermelho batendo na lateral dos racks e no reflexo do piso. Uma fala de narração, no máximo duas, curtas, no tom da cena. Ideia, não texto final: "No canto da tela, a câmera da sala dos servidores: uma luz vermelha acendendo e apagando, e ninguém lá." Nenhuma fala existente muda nem encurta. Entre `cg_mostrar` e `cg_retirar` não entra nada.
2. **O quadro "chave" do minijogo acompanha o estado.** Enquanto o invasor está dentro (`s["dentro"]`), a sala mostra o alerta; quando a porta fecha, volta ao azul e verde de sempre; com o servidor desligado continua escura e cinza, como hoje. A cor nunca é o único sinal: confira que o texto do lugar e da faixa do alto já dizem o mesmo; se não disserem, me avise antes de mudar regra.

A sala nas outras cenas (co_02, co_18, tempo livre da semana 7, Saúde) não muda.

## Limites
- Sem piscada brusca: pulso suave, um ciclo a cada 2 segundos ou mais devagar, nunca perto de três por segundo, e sem vermelho saturado cobrindo a tela (segurança para quem é sensível a luz). Meça em capturas a cada 50 ms e registre a maior variação.
- Com movimento desligado a luz fica acesa, parada, no mesmo quadro. Mesmo conteúdo.
- Componha com o que existe (`RwVivo`/`rw_vivo`, `vivo_servidores.webp`, `luz_planos`, `cenario_mostrar`); não crie sistema novo. A arte da sala não é repintada: a cor sai por máscara dos próprios LEDs e do piso. Se precisar de imagem nova, registre em todos os cadastros, inclusive `game/data/audio_local.json`.
- Os LEDs que continuam verdes e azuis seguem piscando como hoje. O dono já notou uma vez que eles tinham parado.
- Som: no máximo um aviso baixo e curto da biblioteca local que já existe, se algum servir. Não gere nem baixe som. O silêncio também serve.
- `movimento_ambientes.rpy`, `luz_planos.rpy`, `sombra_planos.rpy` e `luz.tsv` estão em uso por outras frentes: só acrescente linhas, num commit separado.
- Narração nova em português precisa de tradução em `game/tl/english`. Confira `quem-fala`, `tools/palavras_por_cena.py` e o caderno se contarem falas da cena.

## Entrega
Fotos em `EVO/alerta/`: o plano da sala em três instantes do pulso, com movimento desligado, com Texto maior, e o minijogo nos três estados (dentro, porta fechada, servidor desligado), mais uma versão mais contida e uma mais forte do pulso, para eu comparar. Teste que prova os estados do quadro e o pulso. Suítes: as do Corporativo, do minijogo, `evo_luz`, `conferir_fundos`, `evo_lugares` se existir, e um piloto do Corporativo com efeitos. Mande merge_ready com o SHA.
