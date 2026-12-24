"use strict";
/* Démo personnalisée seulement. Signale une visite quand la page est restée visible deux secondes.
   Aucun cookie, rien n'est lu ni gardé sur l'appareil. */
(() => {
  const zone = document.querySelector(".prospect[data-code]");
  if (!zone) return;
  let arrete = navigator.webdriver, minuterie;
  const signaler = (type) => fetch("/api/suivi", { method: "POST", keepalive: true, body: JSON.stringify({ code: zone.dataset.code, type }) });
  function surveiller() {
    clearTimeout(minuterie);
    if (arrete || document.visibilityState !== "visible") return;
    minuterie = setTimeout(() => { arrete = true; signaler("visite").catch(() => {}); }, 2000);
  }
  document.addEventListener("visibilitychange", surveiller);
  surveiller();
  const bouton = zone.querySelector("[data-refus]");
  bouton.addEventListener("click", async () => {
    arrete = true; clearTimeout(minuterie); bouton.disabled = true;
    try {
      if (!(await signaler("refus")).ok) throw new Error();
      bouton.parentElement.textContent = "Suivi refusé : vos visites ne sont pas enregistrées.";
    } catch { bouton.disabled = false; bouton.textContent = "Échec, réessayer"; }
  });
})();
