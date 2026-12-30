/* O guia já vem completo no HTML. Aqui ficam os quadros, a escolha da história, o mapa e as ampliações. */
(() => {
  "use strict";
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];

  /* Quadros de cada cena */
  function mostrar(palco, link) {
    const links = $$(".tira a", palco), tela = $(".tela", palco), img = $("img", tela);
    links.forEach(a => a.toggleAttribute("aria-current", false));
    link.setAttribute("aria-current", "true");
    tela.href = img.src = link.href;
    img.alt = link.dataset.alt;
    $(".legenda", palco).textContent = link.dataset.legenda;
    $(".contador", palco).textContent = `${links.indexOf(link) + 1}/${links.length}`;
  }
  $$(".palco").forEach(palco => {
    palco.addEventListener("click", ev => {
      const link = ev.target.closest("a");
      if (!link || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
      ev.preventDefault();
      if (link.classList.contains("tela")) ampliar(link.href, $("img", link).alt, $(".legenda", palco).textContent, link);
      else mostrar(palco, link);
    });
    palco.addEventListener("keydown", ev => {
      const passo = { ArrowRight: 1, ArrowLeft: -1 }[ev.key], links = $$(".tira a", palco);
      if (!passo || !links.length) return;
      const atual = links.findIndex(a => a.hasAttribute("aria-current"));
      const link = links[(atual + passo + links.length) % links.length];
      ev.preventDefault();
      mostrar(palco, link);
      if (!ev.target.classList.contains("tela")) link.focus();
    });
  });

  /* Clipes: o vídeo só é buscado quando a pessoa pede. Sem JavaScript, o link abre o arquivo. */
  $$(".clipe").forEach(link => link.addEventListener("click", ev => {
    if (ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    ev.preventDefault();
    const video = document.createElement("video");
    Object.assign(video, { src: link.href, poster: $("img", link).src, controls: true, muted: true, playsInline: true });
    video.setAttribute("aria-label", $("img", link).alt);
    video.addEventListener("play", () => $$(".clipes video").forEach(v => { if (v !== video) v.pause(); }));
    link.replaceWith(video);
    video.focus();
    video.play().catch(() => { /* fica parado, com os controles à mão */ });
  }));

  /* Imagem ampliada e ficha do personagem */
  const ampliada = $("dialog.ampliada"), ficha = $("dialog.ficha");
  function ampliar(src, alt, legenda) {
    const img = $("img", ampliada);
    img.src = src;
    img.alt = alt;
    $("p", ampliada).textContent = legenda;
    ampliada.showModal();
  }
  [ampliada, ficha].forEach(d => {
    $(".fechar", d).addEventListener("click", () => d.close());
    d.addEventListener("click", ev => { if (ev.target === d) d.close(); });
  });
  document.addEventListener("click", ev => {
    if (ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    const arte = ev.target.closest("a[data-ampliar]"), pessoa = ev.target.closest("a[data-poses]");
    if (arte) {
      ev.preventDefault();
      ampliar(arte.href, $("img", arte).alt, arte.dataset.legenda);
    } else if (pessoa) {
      ev.preventDefault();
      abrirFicha(pessoa);
    }
  });
  function abrirFicha(link) {
    const poses = JSON.parse(link.dataset.poses), nome = $("strong", link).textContent;
    const grande = $(".ficha-corpo > img", ficha), roupas = $(".ficha-roupas", ficha);
    $("#ficha-nome").textContent = nome;
    $(".ficha-desc", ficha).textContent = $("span", link).textContent;
    roupas.replaceChildren();
    const usar = (pose, botao) => {
      grande.src = pose.src;
      grande.alt = `${nome}, ${pose.roupa.toLowerCase()}`;
      $$("button", roupas).forEach(b => b.setAttribute("aria-pressed", String(b === botao)));
    };
    let grupo, ultima;
    poses.forEach((pose, i) => {
      if (pose.roupa !== ultima) {
        ultima = pose.roupa;
        const titulo = document.createElement("h3");
        titulo.textContent = ultima;
        grupo = document.createElement("div");
        roupas.append(titulo, grupo);
      }
      const botao = document.createElement("button"), mini = new Image();
      botao.type = "button";
      botao.setAttribute("aria-label", `${pose.roupa}, expressão ${grupo.children.length + 1}`);
      mini.src = pose.src;
      mini.alt = "";
      botao.append(mini);
      botao.addEventListener("click", () => usar(pose, botao));
      grupo.append(botao);
      if (!i) usar(pose, botao);
    });
    ficha.showModal();
  }

  /* Uma história por vez, como numa partida */
  const rotas = $$(".rota"), guardada = () => { try { return localStorage.getItem("guia-rota"); } catch { return null; } };
  function escolherRota(id) {
    if (!rotas.some(r => r.dataset.rota === id)) return;
    rotas.forEach(r => { r.hidden = r.dataset.rota !== id; });
    $$(".abas li").forEach(li => $("a", li).toggleAttribute("aria-current", li.dataset.rota === id));
    try { localStorage.setItem("guia-rota", id); } catch { /* arquivo local sem armazenamento */ }
  }

  /* Um lugar por vez, ligado ao mapa */
  const lugares = $$(".lugar"), mapa = $(".mapa");
  function escolherLugar(id) {
    lugares.forEach(l => { l.hidden = l.id !== id; });
    $$("li a", mapa).forEach(a => a.toggleAttribute("aria-current", a.hash === "#" + id));
  }
  $$(".horas input").forEach(i => i.addEventListener("change", () => { mapa.dataset.hora = i.value; }));

  /* Âncoras para partes que estavam recolhidas */
  function irPara(hash, rolar) {
    const alvo = hash.length > 1 && document.getElementById(decodeURIComponent(hash.slice(1)));
    if (!alvo) return;
    const rota = alvo.closest(".rota");
    if (rota) escolherRota(rota.dataset.rota);
    if (alvo.matches(".lugar")) escolherLugar(alvo.id);
    const caixa = alvo.closest("details");
    if (caixa) caixa.open = true;
    if (rolar) alvo.scrollIntoView();
  }
  document.addEventListener("click", ev => {
    const link = ev.target.closest('a[href^="#"]');
    if (!link || ev.defaultPrevented) return;
    const noMapa = link.closest(".mapa");
    irPara(link.hash, false);
    if (noMapa) {
      ev.preventDefault();
      history.replaceState(null, "", link.hash);
      $(".lugares").scrollIntoView({ block: "nearest" });
    }
  });
  addEventListener("hashchange", () => irPara(location.hash, true));
  escolherRota(guardada() || "saude");
  escolherLugar("lugar-casarao");
  irPara(location.hash, true);

  $$(".cartaz").forEach(c => c.addEventListener("toggle", () => { if (c.open) c.scrollIntoView({ block: "start" }); }));

  /* Onde estou: capítulo na barra e semana na faixa */
  const marcar = (links, id) => links.forEach(a => {
    const atual = a.hash === "#" + id, mudou = atual !== a.hasAttribute("aria-current");
    a.toggleAttribute("aria-current", atual);
    if (atual && mudou) a.closest("ul, ol").parentElement.scrollTo({ left: a.offsetLeft - 80 });
  });
  const menu = $$(".barra li a"), semanas = $$(".semanas li a");
  const olho = new IntersectionObserver(itens => itens.forEach(i => {
    if (!i.isIntersecting) return;
    if (i.target.matches(".semana")) marcar(semanas, i.target.id);
    else marcar(menu, i.target.id === "vagas" ? "abertura" : i.target.id);
  }), { rootMargin: "-45% 0px -54% 0px" });
  $$("main > section[id], .semana").forEach(s => olho.observe(s));
})();
