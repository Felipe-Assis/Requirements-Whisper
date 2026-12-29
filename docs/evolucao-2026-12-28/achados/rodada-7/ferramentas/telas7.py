# Seção das telas e respostas do começo da página; executado por pagina7.py
TELAS=prop("telas","As telas acesas","Não vou redesenhar nenhum fundo. As telas entram por cima dos aparelhos que já estão na arte.",
 "<p>Sua impressão tinha motivo. O desenho da sala era o mesmo, mas a versão que você viu estava escurecida e a luz pintava até a parede. Agora a arte não é escurecida: fora das telas e da luz, nenhum ponto da imagem muda. Usei salas vazias, para as telas aparecerem bem; no jogo quase sempre há gente nelas. O botão “Ver a arte do jogo, sem nada por cima” deixa comparar.</p>"
 +viva("saude7","O escritório da Saúde","Emily no documento, César na planilha, Daiana na conferência, uma tela bloqueada de quem saiu para o café. Troque o momento e veja o cadastro travar na semana 8.")
 +viva("startup7","O casarão do GranaGo","O teste fica vermelho, a função nasce, o teste passa. No dia de teste, cada celular da mesa está em um ponto do envio.")
 +viva("central7","A central de atendimento","A TV da parede mostra as filas de que a cena fala. Na sexta da VPN, fica vermelha.")
 +viva("compasso7","A sala do Compasso","O SGC e o Compasso lado a lado, e a madrugada em que a carga do histórico para em um registro quebrado.")
 +"<h3>A direção da luz</h3><p>Dá para controlar, sim. Antes ela se espalhava em volta da tela, até atrás dela. Agora sai pela frente: teclado, mesa, cadeira e um pouco do chão. A parede atrás dos monitores deixou de receber luz. A força continua parecida, e a barra vai de 0 a 200% se quiser testar.</p><h3>O que muda de um lugar para o outro</h3><p>São 24 tipos de tela, em quatro momentos por lugar. Seguem a semana, a hora e o trabalho da equipe. Algumas ficam paradas, e tudo para quando aparece uma escolha.</p><p>No jogo, 53 fundos têm tela virada para você. Eu começaria pelos 27 mais usados. O trabalho maior é transformar o conteúdo das telas em imagens para o Ren’Py e marcar quem está sentado na frente. <b>Ainda não testei isso dentro do jogo.</b> O <a href='achados/rodada-7/telas-vivas.md'>relatório das telas</a> tem a lista.</p>",
 voto("telas","As telas acesas","A luz e a variedade estão boas?"))
PERG=[("Vai precisar redesenhar os fundos?","Não. <a href='#telas'>As telas entram por cima</a> dos aparelhos que já existem."),
("Dá para ter mais telas, com sentido?","São 24 tipos, em quatro lugares e quatro momentos da história."),
("Dá para controlar a direção do brilho?","Dá. Agora ele sai só para a frente da tela."),
("O teste animado entra no jogo?","Entra, e você também mexe sozinho. <a href='#teste'>Dois por rota</a>."),
("Dá para mudar a ordem dos aplicativos?","Dá, e também <a href='#celular'>guardar, trocar a barra e o papel de parede</a>."),
("São só aqueles aplicativos?","Não. Aqueles são os da história. Ao todo são 13 ou 14, conforme a rota."),
("Por que a foto da avó é um mamão?","Era uma piada que não funcionou. <a href='#vo'>São três fotos novas</a> para escolher."),
("Por que algumas vozes ficaram lentas?","Eu pedia pausa demais, e o texto tinha frases cortadas. <a href='#voz'>Refiz os dois</a>."),
("As falas do jogo ficam estranhas faladas?","Muitas, sim. <a href='#falas'>Reescrevi três cenas inteiras</a> e mais vinte falas.")]
