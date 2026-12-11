"use strict";
/* ENVOI DE LA DEMANDE À L'ARTISAN : À BRANCHER.
   "demande" = { nom, telephone, ville, besoin, message, consentement, date }.
   Exemple : fetch("https://votre-service/…", { method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(demande) })
   Si la fonction lève une erreur, le visiteur est invité à appeler. Aucune clé secrète ici : ce code est public. */
async function notifyArtisan(demande) {
  // À compléter.
}

/* Formulaire de contact */
(function () {
  const form = document.getElementById("formulaire");
  if (!form) return;
  const $ = (id) => document.getElementById(id);
  const regles = {
    nom: (c) => c.value.trim().length >= 2 ? "" : "Indiquez votre nom.",
    telephone: (c) => {
      const n = c.value.replace(/\(0\)/g, "").replace(/[\s.\-()/]/g, "").replace(/^00/, "+");
      if (!n) return "Indiquez un numéro pour qu'on puisse vous rappeler.";
      const ok = n.startsWith("+33") ? /^\+33[1-9]\d{8}$/.test(n) : /^(0[1-9]\d{8}|\+[1-9]\d{7,14})$/.test(n);
      return ok ? "" : "Ce numéro semble incomplet. Il faut 10 chiffres, par exemple 06 39 98 12 34.";
    },
    ville: (c) => c.value.trim().length >= 2 ? "" : "Indiquez la ville de l'intervention.",
    besoin: (c) => c.value ? "" : "Choisissez un type de besoin dans la liste.",
    consentement: (c) => c.checked ? "" : "Cochez cette case pour qu'on ait le droit de vous recontacter."
  };
  function verifier(nom) {
    const champ = form.elements[nom], message = regles[nom](champ), zone = $(nom + "-erreur");
    zone.textContent = message; zone.hidden = !message;
    if (message) champ.setAttribute("aria-invalid", "true"); else champ.removeAttribute("aria-invalid");
    return !message;
  }
  for (const nom of Object.keys(regles)) {
    form.elements[nom].addEventListener(nom === "consentement" || nom === "besoin" ? "change" : "input", () => {
      if (form.elements[nom].hasAttribute("aria-invalid")) verifier(nom);
    });
  }
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const erreurs = Object.keys(regles).filter((n) => !verifier(n));
    if (erreurs.length) { form.elements[erreurs[0]].focus(); return; }
    const v = (n) => form.elements[n].value.trim();
    const demande = { nom: v("nom"), telephone: v("telephone"), ville: v("ville"), besoin: v("besoin"), message: v("message"), consentement: true, date: new Date().toISOString() };
    const bouton = form.querySelector("button[type=submit]");
    bouton.disabled = true; $("envoi-erreur").hidden = true;
    try { await notifyArtisan(demande); }
    catch (err) {
      console.error(err);
      $("envoi-erreur").textContent = "La demande n'est pas partie. Réessayez, ou appelez le 03 87 00 00 00.";
      $("envoi-erreur").hidden = false; return;
    } finally { bouton.disabled = false; }
    const c = $("confirmation");
    const titre = document.createElement("h2"); titre.textContent = "Demande envoyée";
    const p1 = document.createElement("p"); p1.textContent = "Merci " + demande.nom + ". On vous rappelle au " + demande.telephone + " dans les deux heures pendant nos horaires d'ouverture.";
    const p2 = document.createElement("p"); p2.textContent = "Si l'eau coule ou si vous n'avez plus de chauffage, n'attendez pas :";
    const a = document.createElement("a"); a.className = "bouton bouton-appel"; a.href = "tel:+33387000000"; a.textContent = "Appeler le 03 87 00 00 00"; a.style.marginTop = "1rem";
    c.replaceChildren(titre, p1, p2, a);
    form.reset(); form.hidden = true; c.hidden = false; c.focus({ preventScroll: true });
  });
})();
