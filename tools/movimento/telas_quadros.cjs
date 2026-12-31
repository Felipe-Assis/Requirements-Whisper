// Quadros do que cada monitor mostra (M05): desenha o que está em RW_TELAS_MOMENTOS com os desenhos do esboço aprovado.
//
// Uso: node tools/movimento/telas_quadros.cjs [pasta com o telas.json do telas.py]
// Sem pasta, ficam as medidas das artes que já estão em telas_vivas.json.
// Palavra não vai pintada no quadro: a que se lê sai na lista "textos", para o jogo escrever na língua de quem joga;
// a que é só textura vira risco. Número, sinal e nome próprio ficam no desenho.
// Grava game/images/movimento/telas/q_*.webp e game/data/telas_vivas.json. Precisa do Playwright (RW_PLAYWRIGHT).
const { chromium } = require(process.env.RW_PLAYWRIGHT || 'playwright');
const fs = require('node:fs');
const path = require('node:path');

const RAIZ = path.resolve(__dirname, '../..');
const SAIDA = path.join(RAIZ, 'game/images/movimento/telas');
const fonte = fs.readFileSync(path.join(RAIZ, 'docs/evolucao-2026-12-28/prototipos/vivo7.js'), 'utf8');
const desenhos = 'const T=(...a)=>PALAVRAS(...a);' + fonte.slice(fonte.indexOf("const UI="), fonte.indexOf('/* ---------- O que cada lugar mostra')).replace(/^const T=.*$/m, '');
const tabela = fs.readFileSync(path.join(RAIZ, 'game/data/telas_vivas.rpy'), 'utf8');
const momentos = JSON.parse(tabela.match(/define RW_TELAS_MOMENTOS = (\{[\s\S]*?\n\})/)[1]);

// Largura, proporção e escala do desenho em cada tipo de aparelho.
const FORMATOS = { tv: [560, .47, .6], fone: [170, 2.2, .4], frente: [400, .567, 1], central: [320, .66, .5], comum: [320, .62, .55] };
const formato = (cena, tela) => tela === 'tv' ? 'tv' : cena === 'startup7' && tela[0] === 'c' ? 'fone' : tela === 'g' ? 'frente' : cena === 'central7' ? 'central' : 'comum';
// Quantos passos desenhar, de onde recomeça (sem número, para no último) e de quantos em quantos e, sem texto, em que escala.
const PASSOS = {
  codigo: [18, 0], testes: [10], quadro: [8, 0], planilha: [18, 0], sgc: [6, 0], consulta: [12, 3], telefone: [24, 0], filas: [30, 0],
  'filas:almoco': [36, 24], progresso: [23, , 3], 'progresso:Carga do histórico!': [22, , 4], roteiro: [31], texto: [12, 0], ficha: [14, 0], pacientes: [25, 16],
  grafico: [24], desenho: [6, 0], revisao: [40, 8], conversa: [16, 0], video: [6, 0], arquitetura: [12, 0], registro: [36, 0], protetor: [40, 'vai e volta', 1, .4],
  bloqueio: [1], escura: [1], granago: [14, 0], 'granago:lista': [1], 'granago:tunel': [18, 0], 'granago:carga': [39],
};

const pedidos = {};
for (const [cena, tempos] of Object.entries(momentos)) for (const telas of Object.values(tempos)) for (const [tela, conteudo] of Object.entries(telas)) {
  if (conteudo === '-') continue;
  for (const parte of conteudo.split('|')) pedidos[formato(cena, tela) + '/' + parte.split('@')[0]] = 1;
}

function pinta({ desenhos, pedidos, FORMATOS, PASSOS }) {
  let lidas = null, menor = 0;
  const NOMES = /^(SGC|VPN|API|GranaGo|ByeByeFumo|Compasso|R\$|ok|x|[TODL])[.,:]?$/;
  const fica = palavra => NOMES.test(palavra) || !/\p{L}/u.test(palavra);
  const PALAVRAS = (g, s, x, y, cor, fonte, al) => {
    g.fillStyle = cor; g.font = fonte || '600 14px "Segoe UI",system-ui,sans-serif'; g.textAlign = 'left';
    const tam = +g.font.match(/([\d.]+)px/)[1], largura = g.measureText(s).width, partes = String(s).split(/( +)/);
    x -= al === 'center' ? largura / 2 : al === 'right' ? largura : 0;
    if (lidas && tam >= menor && !partes.every(p => fica(p.trim()))) { lidas.push([s, x, y, tam, largura, cor, al || 'left']); return; }
    for (const p of partes) {
      const w = g.measureText(p).width;
      if (fica(p.trim())) g.fillText(p, x, y);
      else { g.globalAlpha = .8; g.beginPath(); g.roundRect(x, y - tam * .48, w * .94, tam * .3, 2); g.fill(); g.globalAlpha = 1; }
      x += w;
    }
  };
  const { F, PASSO } = Function('PALAVRAS', desenhos + ';return {F,PASSO}')(PALAVRAS);
  const M = 4, saida = {};
  for (const chave of pedidos) {
    const [tipoTela, programa] = chave.split(/\/(.*)/), [tipo, assunto = ''] = programa.split(/:(.*)/);
    const [quantos, volta, salto = 1, escala] = PASSOS[programa] || PASSOS[tipo];
    const [W, r, normal] = FORMATOS[tipoTela], e = escala || normal, H = Math.round(W * r), w = Math.ceil(W * e) + 2 * M, h = Math.ceil(H * e) + 2 * M;
    const um = document.createElement('canvas'); um.width = w; um.height = h;
    const g = um.getContext('2d', { willReadFrequently: true });
    const mini = document.createElement('canvas'); mini.width = 8; mini.height = 5;
    const mg = mini.getContext('2d', { willReadFrequently: true });
    const unicos = new Map(), figuras = [], cores = [], textos = []; let ordem = [];
    // Na TV se lê tudo; no monitor da frente, só o que é grande.
    menor = tipoTela === 'tv' ? 0 : 19;
    for (let n = 0; n < quantos; n++) {
      g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, w, h);
      g.save(); g.translate(M, M); g.scale(e, e);
      // A hora do cadeado ficaria diferente da hora do jogo: sai só o cadeado.
      lidas = tipoTela === 'tv' || tipoTela === 'frente' ? [] : null;
      F[tipo](g, W, H, { n: n * salto, a: tipo === 'bloqueio' ? '\u00a0' : assunto, s: 1, h: 1 });
      g.restore();
      const id = um.toDataURL('image/png') + JSON.stringify(lidas);
      if (!unicos.has(id)) {
        unicos.set(id, figuras.length); figuras.push(g.getImageData(0, 0, w, h)); textos.push(lidas || []);
        // A cor da luz é a cor média do que está na tela, como no esboço.
        mg.drawImage(um, M, M, W * e, H * e, 0, 0, 8, 5);
        const q = mg.getImageData(0, 0, 8, 5).data, m = [0, 0, 0];
        for (let k = 0; k < 160; k += 4) for (let j = 0; j < 3; j++) m[j] += q[k + j] / 255 / 40;
        const y = (m[0] + m[1] + m[2]) / 3;
        cores.push(tipo === 'escura' ? [0, 0, 0] : m.map(x => +(Math.max(0, y + (x - y) * 1.5) * 1.12).toFixed(3)));
      }
      ordem.push(unicos.get(id));
    }
    let recomeca = volta;
    if (volta === 'vai e volta') { ordem = ordem.concat(ordem.slice(1, -1).reverse()); recomeca = 0; }
    if (recomeca === undefined) { recomeca = ordem.length - 1; while (recomeca && ordem[recomeca - 1] === ordem[recomeca]) { recomeca--; ordem.pop(); } }
    const colunas = Math.min(figuras.length, Math.floor(2048 / w)), linhas = Math.ceil(figuras.length / colunas);
    const folha = document.createElement('canvas'); folha.width = colunas * w; folha.height = linhas * h;
    const f = folha.getContext('2d');
    figuras.forEach((x, i) => f.putImageData(x, (i % colunas) * w, Math.floor(i / colunas) * h));
    saida[chave] = { folha: folha.toDataURL('image/webp', .9), tamanho: [folha.width, folha.height], celula: [w, h], dentro: [W * e, H * e], margem: M,
      passo: +((PASSO[tipo] || 0) * salto).toFixed(3), ordem, volta: recomeca, cores };
    // Os textos vão em pixels do desenho (pagina); "texto_de" diz qual lista vale em cada figura.
    if (textos.some(t => t.length)) {
      const listas = [...new Set(textos.map(t => JSON.stringify(t)))];
      Object.assign(saida[chave], { pagina: [W, H], texto_de: textos.map(t => listas.indexOf(JSON.stringify(t))),
        textos: listas.map(l => JSON.parse(l).map(([s, x, y, tam, larg, cor, al]) => [s, +x.toFixed(1), +y.toFixed(1), tam, +larg.toFixed(1), cor, al])) });
    }
  }
  return saida;
}

(async () => {
  const navegador = await chromium.launch();
  try {
    const pagina = await navegador.newPage();
    const quadros = await pagina.evaluate(`(${pinta})(${JSON.stringify({ desenhos, pedidos: Object.keys(pedidos).sort(), FORMATOS, PASSOS })})`);
    fs.mkdirSync(SAIDA, { recursive: true });
    for (const velho of fs.readdirSync(SAIDA)) if (velho.startsWith('q_')) fs.unlinkSync(path.join(SAIDA, velho));
    let bytes = 0;
    for (const [chave, q] of Object.entries(quadros)) {
      const dados = Buffer.from(q.folha.split(',')[1], 'base64');
      q.folha = 'q_' + chave.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/!/g, '-x').replace(/[^a-z0-9-]+/g, '_') + '.webp';
      if (fs.existsSync(path.join(SAIDA, q.folha))) throw new Error('nome repetido: ' + q.folha);
      fs.writeFileSync(path.join(SAIDA, q.folha), dados); bytes += dados.length;
      if (q.tamanho[1] > 2048) throw new Error(chave + ' passou de 2048 pixels de altura');
    }
    const artes = process.argv[2] ? JSON.parse(fs.readFileSync(path.join(process.argv[2], 'telas.json'), 'utf8'))
      : JSON.parse(fs.readFileSync(path.join(RAIZ, 'game/data/telas_vivas.json'), 'utf8')).artes;
    const linha = o => Object.entries(o).map(([k, v]) => `  ${JSON.stringify(k)}: ${JSON.stringify(v)}`).join(',\n');
    fs.writeFileSync(path.join(RAIZ, 'game/data/telas_vivas.json'), `{"artes": {\n${linha(artes)}\n}, "quadros": {\n${linha(quadros)}\n}}\n`);
    console.log(Object.keys(quadros).length, 'conteúdos,', Math.round(bytes / 1024), 'KB');
  } finally {
    await navegador.close();
  }
})().catch(erro => { console.error(erro); process.exit(1); });
