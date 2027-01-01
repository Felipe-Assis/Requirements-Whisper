"""Ajusta a página do pacote web: retoma o game.zip quando a conexão cai e amplia o smartphone do jogo em pé.

O renpy-pre.js do SDK 8.5.3 desiste na primeira falha de rede, e o arquivo tem mais de 170 MB.
Uso avulso: python tools/web_retoma.py <pacote-web.zip> <pacote-novo.zip>
"""
import hashlib
from pathlib import Path
import sys
import zipfile

CELULAR_PE = Path(__file__).with_name('web_celular_pe.js')
INICIO = '    async function loadGameZip() {\n'
FIM = '    function runLoadGameZip() {\n'
CARREGADOR = '''    async function loadGameZip() {
        const TENTATIVAS = 8;
        const PARADO = 30000;
        let falhas = 0;
        let maior = 0;      // só conta como avanço o que passa do ponto mais longe já alcançado
        let versao = null;  // ETag ou data do arquivo que começou a chegar
        let f;

        // Uma conexão pode parar sem avisar: sem dados por 30 s, conta como queda.
        function comPrazo(promessa) {
            let relogio;
            const prazo = new Promise((_, recusa) => {
                relogio = setTimeout(() => recusa(new Error("sem resposta")), PARADO);
            });
            return Promise.race([promessa, prazo]).finally(() => clearTimeout(relogio));
        }

        // Abrir com 'w' também apaga o que já estava gravado.
        function doComeco() {
            if (f) FS.close(f);
            f = FS.open('/game.zip', 'w');
            gameZipDownloaded = gameZipSize = 0;
            versao = null;
        }

        try {
            doComeco();

            while (!gameZipSize || gameZipDownloaded < gameZipSize) {
                const controle = new AbortController();
                try {
                    const pedido = { signal: controle.signal };
                    // Sem como reconhecer o arquivo ou saber o tamanho, emendar pedaços seria um risco.
                    if (gameZipDownloaded && !(versao && gameZipSize)) doComeco();
                    if (gameZipDownloaded) pedido.headers = { Range: 'bytes=' + gameZipDownloaded + '-' };

                    const response = await comPrazo(fetch(window.gameZipURL, pedido));
                    const veio = response.headers.get('ETag') || response.headers.get('Last-Modified');
                    if (response.status === 206) {
                        const trecho = 'bytes ' + gameZipDownloaded + '-' + (gameZipSize - 1) + '/' + gameZipSize;
                        if (veio !== versao || response.headers.get('Content-Range') !== trecho) {
                            doComeco();
                            throw new Error("o arquivo mudou no servidor");
                        }
                    } else if (response.status === 416) {
                        doComeco();
                        throw new Error("o arquivo mudou no servidor");
                    } else if (!response.ok) {
                        throw new Error(response.status + " " + response.statusText);
                    } else {
                        // Sem 206, o servidor mandou o arquivo desde o começo.
                        doComeco();
                        gameZipSize = parseInt(response.headers.get('Content-Length'), 10) || 0;
                        versao = veio;
                    }

                    const reader = response.body.getReader();
                    while (true) {
                        const { done, value } = await comPrazo(reader.read());
                        if (done) break;
                        FS.write(f, value, 0, value.length, gameZipDownloaded);
                        gameZipDownloaded += value.length;
                        if (gameZipDownloaded > maior) {
                            maior = gameZipDownloaded;
                            falhas = 0;
                        }
                        updateDownloadProgress();
                    }

                    if (gameZipSize && gameZipDownloaded !== gameZipSize) {
                        if (gameZipDownloaded > gameZipSize) doComeco();
                        throw new Error("download incompleto");
                    }
                    break;
                } catch (e) {
                    controle.abort();
                    falhas += 1;
                    console.warn("game.zip, queda " + falhas + " em " + gameZipDownloaded + " bytes: " + e.message);
                    if (falhas >= TENTATIVAS) throw e;
                    if (falhas == 1) printMessage("A conexão caiu. O download continua de onde parou...");
                    await new Promise(r => setTimeout(r, Math.min(1000 * 2 ** (falhas - 1), 15000)));
                }
            }

            FS.close(f);

        } catch (e) {
            reportError("O download do jogo não terminou. Confira a internet e recarregue a página", e);
        }
    }

'''


def troca_carregador(texto):
    texto = texto.replace('\r\n', '\n')
    if texto.count(INICIO) != 1 or texto.count(FIM) != 1:
        raise RuntimeError('O renpy-pre.js mudou: confira o carregador do game.zip antes de publicar.')
    antes, resto = texto.split(INICIO)
    return antes + CARREGADOR + FIM + resto.split(FIM)[1]


def posiciona_menu_web(html):
    # No quadro 16:9 do itch.io a mochila começa atrás do botão original.
    if html.count('</style>') != 1 or 'id="ContextButton"' not in html:
        raise RuntimeError('O index.html mudou: confira o menu do Ren’Py.')
    return html.replace('</style>', '''
    #ContextContainer {
      top: 50%;
      left: env(safe-area-inset-left, 0px);
      transform: translateY(-50%);
    }
    #ContextContainer br { display: none; }
    #ContextButton {
      display: grid;
      place-items: center;
      width: 32px;
      height: 32px;
      padding: 0;
      font-size: 24px;
      background: #111c;
      color: white;
      border-radius: 0 8px 8px 0;
    }
    @media (pointer: coarse) {
      #ContextButton { width: 44px; height: 44px; font-size: 32px; }
    }
    #ContextMenu {
      position: absolute;
      left: 100%;
      top: 50%;
      transform: translateY(-50%);
      max-height: 100vh;
      overflow-y: auto;
    }
  </style>''')


def corrige_pacote(origem, destino):
    with zipfile.ZipFile(origem) as entrada, zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as saida:
        for item in entrada.infolist():
            dados = entrada.read(item)
            if item.filename == 'renpy-pre.js':
                dados = (troca_carregador(dados.decode('utf-8')) + CELULAR_PE.read_text(encoding='utf-8')).encode('utf-8')
            elif item.filename == 'index.html':
                dados = posiciona_menu_web(dados.decode('utf-8')).encode('utf-8')
            saida.writestr(item, dados)


if __name__ == '__main__':
    novo = Path(sys.argv[2])
    corrige_pacote(sys.argv[1], novo)
    sha = hashlib.sha256(novo.read_bytes()).hexdigest()
    novo.with_name(novo.name + '.sha256').write_text(sha + '  ' + novo.name + '\n')
    print(novo, novo.stat().st_size, sha)
