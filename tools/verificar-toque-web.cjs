// Executar contra um index.html servido por HTTP, com o Playwright instalado.
const { chromium, devices } = require(process.env.RW_PLAYWRIGHT || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

async function verificar(browser, url, perfil, rota, pasta) {
  const retrato = { width: 390, height: 844 };
  const paisagem = { width: 844, height: 390 };
  const contexto = await browser.newContext({
    ...devices[perfil],
    viewport: perfil === 'iPhone 13' ? retrato : paisagem,
    deviceScaleFactor: 1,
    locale: 'pt-BR',
  });
  try {
    const pagina = await contexto.newPage();
    const errosDeGravacao = [];
    pagina.on('console', mensagem => {
      if (mensagem.text().startsWith('Warning: write error:')) errosDeGravacao.push(mensagem.text());
    });
    const moldura = new URL('__verificacao_toque.html', url).href;
    await pagina.route(moldura, route => route.fulfill({
      contentType: 'text/html; charset=utf-8',
      body: '<meta name="viewport" content="width=device-width, initial-scale=1"><body style="margin:0"><iframe title="Jogo" allow="autoplay; fullscreen" style="width:100vw;height:100dvh;border:0;display:block"></iframe></body>',
    }));
    await pagina.goto(moldura);
    const iframe = await pagina.locator('iframe').elementHandle();
    await iframe.evaluate((elemento, src) => { elemento.src = src; }, url);
    const jogo = await iframe.contentFrame();
    const canvas = jogo.locator('canvas').first();
    await jogo.waitForFunction(() => typeof window.renpy_exec === 'function', null, { timeout: 120000 });
    await canvas.waitFor({ state: 'visible', timeout: 90000 });

    // O SDK devolve os controles em coordenadas do jogo. Só o toque atua na interface.
    const ler = codigo => jogo.evaluate(c => window.renpy_exec(c), codigo);
    const visivel = tela => ler('result=bool(renpy.get_screen(' + JSON.stringify(tela) + '))');
    async function toque(x, y) {
      const caixa = await canvas.boundingBox();
      const k = Math.min(caixa.width / 1920, caixa.height / 1080);
      await pagina.touchscreen.tap(
        Math.round(caixa.x + (caixa.width - 1920 * k) / 2 + x * k),
        Math.round(caixa.y + (caixa.height - 1080 * k) / 2 + y * k),
      );
      await pagina.waitForTimeout(250);
    }
    async function centro(area) {
      assert(area, 'Controle sem área de toque');
      await toque(area[0] + area[2] / 2, area[1] + area[3] / 2);
    }
    async function esperar(condicao, mensagem, agir, segundos = 15) {
      const fim = Date.now() + segundos * 1000;
      while (!(await condicao())) {
        if (Date.now() >= fim) throw Error(mensagem);
        if (agir) await agir();
        else await pagina.waitForTimeout(150);
      }
    }
    async function botao(tela, id) {
      let area;
      await esperar(async () => {
        area = await ler([
          'import renpy.test.testfocus as foco_qa',
          'controle_qa=renpy.get_displayable(' + JSON.stringify(tela) + ',' + JSON.stringify(id) + ')',
          'foco=foco_qa.focus_from_displayable(controle_qa) if controle_qa is not None else None',
          'result=[foco.x,foco.y,foco.w,foco.h] if foco is not None and foco.x is not None else None',
        ].join('\n'));
        return area && area[2] && area[3];
      }, 'Botão inacessível em ' + tela + ' / ' + id);
      await centro(area);
    }
    async function digitar(frase) {
      for (const letra of frase) {
        if (letra !== letra.toLowerCase()) await botao('_touch_keyboard', 'teclado_maiusc');
        const id = letra === ' ' ? 'teclado_espaco' : 'teclado_tecla_' + letra.toLowerCase().codePointAt(0);
        await botao('_touch_keyboard', id);
      }
    }
    async function editar(tela, id) {
      await botao(tela, id);
      await esperar(() => visivel('_touch_keyboard'), 'Teclado não abriu');
      assert(await visivel('editor_toque'));
    }
    async function encerrar(acao) {
      await botao('editor_toque', 'editor_toque_' + acao);
      await esperar(async () => !(await visivel('editor_toque')), 'Editor ainda aberto');
      assert.equal(await visivel('_touch_keyboard'), false);
    }
    async function captura(nome) {
      if (pasta) await pagina.screenshot({ path: path.join(pasta, perfil.replace(/ /g, '-') + '-' + rota + '-' + nome + '.png') });
    }

    await toque(950, 520);
    await esperar(() => visivel('main_menu'), 'Menu inicial não abriu', null, 90);
    assert.deepEqual(await ler("result=[renpy.variant('web'),renpy.variant('touch'),renpy.variant('small')]"), [true, true, true]);
    // No toque, a ação do menu fica dentro de TituloToque.
    await centro(await ler("result=next(([f.x,f.y,f.w,f.h] for f in renpy.display.focus.focus_list if f.x is not None and getattr(getattr(f.widget,'action',None),'quem',None)=='nav_comecar'),None)"));
    await esperar(() => visivel('curriculo_inicial'), 'O quarto não chegou ao currículo', async () => {
      if (await visivel('quarto_objetos')) {
        const alvo = await ler("result=renpy.get_screen('quarto_objetos').scope['alvo']");
        await botao('quarto_objetos', 'quarto_obj_' + alvo);
      } else if (await visivel('choice')) await botao('choice', 'choice_opcao_0');
      else await toque(1560, 795);
    }, 90);
    const curriculo = () => ler("result=[bool(renpy.get_screen('_touch_keyboard')),renpy.get_screen('curriculo_inicial').scope['nome'],renpy.get_screen('curriculo_inicial').scope['genero']]");
    for (const tratamento of ['Feminino', 'Masculino', 'Outro']) {
      await botao('curriculo_inicial', 'curriculo_genero_' + tratamento);
      assert.deepEqual(await curriculo(), [false, '', tratamento]);
    }
    await editar('curriculo_inicial', 'curriculo_nome');
    await digitar('João');
    const inicio = pagina.viewportSize();
    await pagina.setViewportSize(inicio.width > inicio.height ? retrato : paisagem);
    await pagina.waitForTimeout(450);
    assert.equal(await ler("result=renpy.get_screen('editor_toque').scope['rascunho']"), 'João');
    await encerrar('concluir');
    await editar('curriculo_inicial', 'curriculo_nome');
    await digitar('x');
    await encerrar('cancelar');
    assert.deepEqual(await curriculo(), [false, 'João', 'Outro']);
    await pagina.setViewportSize(retrato);
    await pagina.waitForTimeout(450);
    await captura('curriculo-retrato');
    await pagina.setViewportSize(paisagem);
    await pagina.waitForTimeout(450);
    await botao('curriculo_inicial', 'curriculo_continuar');
    await esperar(() => visivel('portal_vagas'), 'A história não chegou às vagas', async () => {
      if (await visivel('choice')) await botao('choice', 'choice_opcao_0');
      else await toque(1560, 795);
    }, 90);
    assert.deepEqual(await ler('result=[player_name,player_gender]'), ['João', 'Outro']);
    // O último toque que avança a fala pode cair num cartaz, se o portal abrir nesse instante.
    await pagina.waitForTimeout(600);
    if (await ler("result=renpy.get_screen('portal_vagas').scope['vista']=='detalhe'")) await botao('portal_vagas', 'portal_detalhe_voltar');
    await botao('portal_vagas', 'portal_detalhes_' + rota);
    await botao('portal_vagas', 'portal_candidatar');
    await botao('portal_confirmacao', 'portal_motivo_usar');
    await botao('portal_confirmacao', 'portal_confirmar');
    await esperar(() => visivel('say'), 'A candidatura não retornou à história');
    assert.equal(await ler('result=chosen_job'), rota);

    // Abrir a ementa no notebook não muda tempo, energia nem presença.
    const situacaoCurso = () => ler("result=[game_hour,game_minute,energia_semana,im_minutos,dict(universidade_caderno)]");
    const antesDaLeitura = await situacaoCurso();
    await ler("renpy.show_screen('notebook_registros'); renpy.restart_interaction(); result=True");
    await botao('notebook_registros', 'notebook_aba_documentos');
    await botao('notebook_registros', 'notebook_ementa_curso');
    assert.equal(await ler("result=renpy.get_screen('universidade_ementa_tela').scope['doc']['id']"), 'universidade_ementa_' + rota);
    const ementa = await ler("result=renpy.get_screen('universidade_ementa_tela').scope['doc']['corpo']");
    assert.match(ementa, /Quem é o próximo da fila\?/);
    await botao('universidade_ementa_tela', 'uni_ementa_fechar');
    await botao('notebook_registros', 'notebook_fechar');
    assert.deepEqual(await situacaoCurso(), antesDaLeitura);

    // Cenários dirigidos das duas folhas. As hipóteses e os ensaios vêm dos toques.
    if (rota === 'startup') {
      await ler("universidade_iniciar('fila'); renpy.show_screen('universidade_aula'); renpy.restart_interaction(); result=True");
      await botao('universidade_aula', 'uni_modo_experimentar');
      await botao('universidade_aula', 'uni_fila_hip_p09');
      await botao('universidade_aula', 'uni_fila_rodar_pilha');
      await botao('universidade_aula', 'uni_fila_rodar_chegada');
      assert.deepEqual(await ler("result=[universidade_atividade['rodadas'][r]['ordem'][0] for r in ('pilha','chegada')]"), ['P-12', 'P-09']);
      assert.equal(await ler("result=bool(renpy.get_widget('universidade_aula','uni_resumo_faixa'))"), true);
      await captura('folha-fila-resultado');
      const textoMaior = await ler('result=bool(persistent.texto_maior)');
      await ler("renpy.hide_screen('universidade_aula'); persistent.texto_maior=True; universidade_iniciar('ia'); renpy.show_screen('universidade_aula'); renpy.restart_interaction(); result=True");
      await botao('universidade_aula', 'uni_modo_experimentar');
      await botao('universidade_aula', 'uni_ia_hip_a');
      await botao('universidade_aula', 'uni_ia_abrir_a');
      await botao('universidade_aula', 'uni_ia_abrir_b');
      await botao('universidade_aula', 'uni_ia_usar_a');
      assert.equal(await ler("result=universidade_atividade['uso']"), 'a');
      assert.equal(await ler("result=bool(renpy.get_widget('universidade_aula','uni_resumo_faixa'))"), true);
      await captura('folha-ia-resultado-texto-maior');
      await ler("renpy.hide_screen('universidade_aula'); persistent.texto_maior=" + (textoMaior ? 'True' : 'False') + "; renpy.restart_interaction(); result=True");
    }

    // As oficinas são abertas em estados isolados para testar o texto depois do currículo.
    await ler("renpy.show_screen('escrita_input',prompt='Requisito',pedido='Pedido da equipe.',etapa=1,eid='saude_escrita'); renpy.restart_interaction(); result=True");
    await editar('escrita_input', 'input');
    await digitar('A ação é válida');
    await captura('escrita-paisagem');
    await encerrar('concluir');
    assert.equal(await ler('result=escrita_texto_editor'), 'A ação é válida');
    await ler("renpy.hide_screen('escrita_input'); store.escrita_atual={'req':escrita_texto_editor+' para a estudante.','crit':'Cancelar preserva o total.'}; store.escrita_marcas=[False]*4; renpy.show_screen('escrita_evidencias_tela'); renpy.restart_interaction(); result=True");
    await editar('escrita_evidencias_tela', 'evidencia_trecho');
    await digitar('A ação é válida');
    await encerrar('concluir');
    await botao('escrita_evidencias_tela', 'evidencia_conferir');
    assert.equal(await ler("result=store.escrita_atual.get('evidencias',{}).get(0)"), 'A ação é válida');
    await botao('escrita_evidencias_tela', 'evidencia_voltar');

    await ler("co_farol_escolher_patch('atomico'); co_farol_preparar_reabertura(); store.co_farol_motivo=''; renpy.show_screen('co_oficina_farol',etapa='reabertura'); renpy.restart_interaction(); result=True");
    await editar('co_oficina_farol', 'co_farol_motivo');
    await digitar('A conexão cai');
    await botao('_touch_keyboard', 'teclado_nova_linha');
    await digitar('Na sala');
    await encerrar('concluir');
    assert.equal(await ler('result=co_farol_motivo'), 'A conexão cai\nNa sala');
    await botao('co_oficina_farol', 'co_farol_reabrir');
    assert.equal(await ler("result=co_farol_resumo()['reaberto']"), true);
    await ler("renpy.hide_screen('co_oficina_farol'); store.chosen_job='startup'; agenda_preparar_semana(3); renpy.show_screen('agenda_semanal',semana=3); renpy.restart_interaction(); result=True");
    await botao('agenda_semanal', 'agenda_grupo_terca');
    assert.deepEqual(errosDeGravacao, [], 'Falha ao gravar o marco da agenda no navegador');
    await botao('agenda_semanal', 'agenda_fechar');
    // Entrar pela cena preserva o ponto de retorno ao abrir o menu de salvamento.
    await ler("set_time(18,30); store.persistent.im_pular=False; renpy.invoke_in_main_thread(renpy.call,'agenda_noite',3,'terca',True); result=True");
    await esperar(() => visivel('im_noite_escolha'), 'A sala do campus não abriu', () => toque(1560, 795), 45);
    const noite = () => ler("result=[im_minutos,agenda_estado(3)['reservas'].get('terca'),'terca' in agenda_estado(3)['fechadas']]");
    assert.deepEqual(await noite(), [90, 'grupo', false]);
    await botao('im_noite_escolha', 'noite_menu');
    await esperar(() => visivel('save'), 'Menu de salvar não abriu');
    // O SDK desenha a tela de destino enquanto a transição ainda captura o primeiro toque.
    await esperar(() => visivel('im_noite_escolha'), 'O menu não voltou ao campus', async () => {
      if (await visivel('save')) await botao('save', 'menu_voltar');
    });
    await pagina.waitForTimeout(700);
    await botao('im_noite_escolha', 'noite_encerrar');
    await esperar(() => ler("result=bool(renpy.get_widget('im_noite_escolha','noite_encerrar_confirmar'))"), 'Aviso de falta ausente');
    await captura('campus-aviso-de-falta');
    await botao('im_noite_escolha', 'noite_continuar');
    assert.deepEqual(await noite(), [90, 'grupo', false]);
    // Partida com uma folha da semana anterior, como a de quem revisita o campus.
    await ler("store.energia_semana=8; universidade_caderno.setdefault('startup',{})['hierarquia']={'semana':2,'modo':'debater','ideia':UNIVERSIDADE_TEMAS['hierarquia']['ideias'][0][0],'experimento':{},'aplicacao':None}; renpy.restart_interaction(); result=True");
    await botao('im_noite_escolha', 'noite_consultar');
    await botao('universidade_apoio', 'uni_apoio_hierarquia');
    await botao('universidade_apoio', 'uni_apoio_voltar');
    assert.deepEqual(await noite(), [90, 'grupo', false]);
    assert.deepEqual(await ler("result=[energia_semana,'hierarquia' in universidade_apoios.get('startup',set())]"), [8, true]);
    console.log(perfil + ' · ' + rota + ' passou por currículo, rotação, candidatura, escrita, evidência, chamado e campus.');
  } finally {
    await contexto.close();
  }
}

async function main() {
  const [, , endereco, pasta] = process.argv;
  if (!endereco) throw Error('Uso: node tools/verificar-toque-web.cjs URL_DO_INDEX [PASTA_DE_CAPTURAS]');
  const url = new URL(endereco).href;
  if (pasta) fs.mkdirSync(pasta, { recursive: true });
  const browser = await chromium.launch({
    headless: true,
    executablePath: process.env.RW_CHROMIUM || undefined,
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'],
  });
  try {
    for (const [perfil, rota] of [['Pixel 7', 'startup'], ['iPhone 13', 'saude'], ['Pixel 7', 'corporativo']]) {
      await verificar(browser, url, perfil, rota, pasta);
    }
  } finally {
    await browser.close();
  }
}

main().catch(erro => { console.error(erro); process.exitCode = 1; });
