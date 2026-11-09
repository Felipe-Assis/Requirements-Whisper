"use strict";
document.querySelectorAll("[data-route]").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll("[data-route]").forEach(other => other.setAttribute("aria-pressed", String(other === button)));
    document.querySelectorAll("[data-panel]").forEach(panel => { panel.hidden = panel.dataset.panel !== button.dataset.route; });
  });
});
document.querySelectorAll("[data-light]").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll("[data-light]").forEach(other => other.setAttribute("aria-pressed", String(other === button)));
    const image = document.getElementById("quarto-luz");
    image.src = "../../game/images/evolucao/quarto/quarto_" + button.dataset.light + "_base.png";
    image.alt = button.dataset.light === "manha" ? "Quarto de manhã" : "O mesmo quarto à noite";
  });
});

document.querySelectorAll("[data-interior-light]").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll("[data-interior-light]").forEach(other => other.setAttribute("aria-pressed", String(other === button)));
    document.querySelectorAll("[data-interior]").forEach(image => {
      image.src = "../../game/images/evolucao/interiores/" + image.dataset.interior + "_" + button.dataset.interiorLight + ".png";
      const names = {saude_consultorio: "Consultório Saúde", trocado_entrevista: "Sala de vidro Trocado", farol_central: "Central Farol"};
      image.alt = names[image.dataset.interior] + (button.dataset.interiorLight === "noite" ? " à noite" : " de dia");
    });
  });
});

document.querySelectorAll("[data-pose]").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll("[data-pose]").forEach(other => other.setAttribute("aria-pressed", String(other === button)));
    document.querySelectorAll("[data-figurino]").forEach(image => {
      const names = {emily_campo: "Emily", lorena_pesquisa: "Lorena", jorge_arquivo: "Jorge"};
      image.src = "../../game/images/evolucao/figurinos/" + image.dataset.figurino + "_" + button.dataset.pose + ".png";
      image.alt = names[image.dataset.figurino] + " no figurino adicional, " + (button.dataset.pose === "thinking" ? "pensando" : "em conversa");
    });
  });
});
