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
    if (erreurs.length) {
      // le champ en erreur tremble 300 ms (s'il est permis de bouger)
      erreurs.forEach((n) => {
        const champ = form.elements[n], cible = n === "consentement" ? champ.closest(".champ") : champ;
        cible.classList.remove("secoue"); void cible.offsetWidth; cible.classList.add("secoue");
        cible.addEventListener("animationend", () => cible.classList.remove("secoue"), { once: true });
      });
      form.elements[erreurs[0]].focus(); return;
    }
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
    // cercle et coche dessinés au trait
    const ns = "http://www.w3.org/2000/svg", coche = document.createElementNS(ns, "svg");
    coche.setAttribute("class", "coche"); coche.setAttribute("viewBox", "0 0 56 56"); coche.setAttribute("aria-hidden", "true");
    const rond = document.createElementNS(ns, "circle"); rond.setAttribute("cx", "28"); rond.setAttribute("cy", "28"); rond.setAttribute("r", "24");
    const trait = document.createElementNS(ns, "path"); trait.setAttribute("d", "M17 29l7.5 7.5L39.5 21");
    coche.append(rond, trait);
    c.replaceChildren(coche, titre, p1, p2, a);
    form.reset(); form.hidden = true; c.hidden = false; c.focus({ preventScroll: true });
  });
})();

/* ---------- Statut ouvert / fermé ----------
   Calculé à l'heure de Paris, quel que soit le fuseau du visiteur.
   Horaires : lundi au vendredi 7h30 – 18h30, samedi 8h – 16h. Le reste du temps : urgences par téléphone. */
(function () {
  const zones = document.querySelectorAll("[data-statut]");
  if (!zones.length) return;
  const horaires = { 1: [450, 1110], 2: [450, 1110], 3: [450, 1110], 4: [450, 1110], 5: [450, 1110], 6: [480, 960] };
  const jours = { Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6, Sun: 0 };
  const format = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
  function ouvert(date) {
    const p = Object.fromEntries(format.formatToParts(date).map((x) => [x.type, x.value]));
    const plage = horaires[jours[p.weekday]], minutes = Number(p.hour) * 60 + Number(p.minute);
    return !!plage && minutes >= plage[0] && minutes < plage[1];
  }
  function afficher() {
    const o = ouvert(new Date());
    zones.forEach((z) => {
      const point = document.createElement("span"); point.className = "point"; point.setAttribute("aria-hidden", "true");
      z.replaceChildren(point, o ? "Ouvert maintenant · répond sous 2 h" : "Fermé · urgences 7j/7 par téléphone");
      z.classList.toggle("ouvert", o); z.hidden = false;
    });
  }
  afficher();
  setInterval(afficher, 60000);
})();

/* ---------- En-tête ----------
   Compact dès qu'on a quitté le haut de page, masqué en descendant, rendu dès qu'on remonte. */
(function () {
  const entete = document.getElementById("entete");
  if (!entete) return;
  let dernier = scrollY, attente = false;
  function maj() {
    attente = false;
    const y = Math.max(0, scrollY), bas = y > dernier;
    entete.classList.toggle("compact", y > 8);
    // jamais masqué en haut de page, ni quand le clavier est dans l'en-tête
    if (Math.abs(y - dernier) > 4) entete.classList.toggle("cache", bas && y > 160 && !entete.contains(document.activeElement));
    dernier = y;
  }
  addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
  entete.addEventListener("focusin", () => entete.classList.remove("cache"));
  maj();

  // Trait qui glisse sous le lien survolé (ordinateur), et revient sous la page courante
  const menu = document.getElementById("menu");
  if (!menu || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const trait = document.createElement("span"); trait.className = "trait"; trait.setAttribute("aria-hidden", "true");
  menu.append(trait); menu.classList.add("avec-trait");
  const courant = menu.querySelector("[aria-current=page]");
  function placer(a) {
    if (!a) { trait.style.opacity = "0"; return; }
    trait.style.opacity = "1";
    trait.style.transform = `translateX(${a.offsetLeft + 12.8}px) scaleX(${(a.offsetWidth - 25.6) / 100})`;
  }
  menu.querySelectorAll("a").forEach((a) => { a.addEventListener("mouseenter", () => placer(a)); a.addEventListener("focus", () => placer(a)); });
  menu.addEventListener("mouseleave", () => placer(courant));
  const reposer = () => { trait.style.transition = "none"; placer(courant); requestAnimationFrame(() => { trait.style.transition = ""; }); };
  reposer();
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(reposer);
  addEventListener("resize", reposer);
})();

/* ---------- Motion design ----------
   Rien n'est masqué dans le HTML : ce script pose les classes d'animation (la classe js-anime est posée dans <head>).
   Sans JavaScript, ou si le visiteur demande moins de mouvement, tout reste affiché, immobile.
   Seuls transform, opacity et clip-path bougent. */
(function () {
  if (!document.documentElement.classList.contains("js-anime") || !("IntersectionObserver" in window)) return;
  const racine = document.documentElement;

  // Barre de lecture de 3 px en haut de l'écran
  const lecture = document.createElement("div"); lecture.className = "lecture"; lecture.setAttribute("aria-hidden", "true");
  document.body.append(lecture);

  // Un élément "attend" tant qu'il n'est pas à l'écran ; on retire la classe pour le jouer.
  const jouer = new Map();
  const voir = new IntersectionObserver((entrees) => entrees.forEach((e) => {
    if (!e.isIntersecting) return;
    voir.unobserve(e.target);
    const f = jouer.get(e.target); jouer.delete(e.target); f && f();
  }), { rootMargin: "0px 0px -8% 0px" });
  function guetter(el, f) { jouer.set(el, f); voir.observe(el); }

  // 1. Titres de section : ligne par ligne dans un masque, puis le trait pétrole s'allonge.
  function decouper(titre) {
    const origine = titre.innerHTML, texte = titre.textContent.trim().split(/\s+/);
    titre.textContent = "";
    const mots = texte.map((m, i) => { const s = document.createElement("span"); s.textContent = m; titre.append(s); if (i < texte.length - 1) titre.append(" "); return s; });
    const lignes = [];
    mots.forEach((s) => { const top = s.offsetTop, l = lignes[lignes.length - 1]; if (l && Math.abs(l.top - top) < 4) l.mots.push(s.textContent); else lignes.push({ top, mots: [s.textContent] }); });
    titre.textContent = "";
    lignes.forEach((l, i) => {
      const masque = document.createElement("span"), dedans = document.createElement("span");
      masque.className = "ligne"; dedans.textContent = l.mots.join(" "); dedans.style.setProperty("--l", i);
      masque.append(dedans); titre.append(masque);
    });
    titre.setAttribute("aria-label", texte.join(" "));
    return () => { titre.innerHTML = origine; titre.removeAttribute("aria-label"); };
  }
  function titres() {
    document.querySelectorAll("main .tete h2, main .texte h2, .cta h2, .titre-page h1").forEach((t) => {
      const remettre = decouper(t);
      t.classList.add("titre-anime", "attend");
      const lancer = () => {
        requestAnimationFrame(() => t.classList.remove("attend"));
        // une fois joué, on rend le texte d'origine : il se recoupe librement si l'écran change de largeur
        setTimeout(remettre, 1400);
      };
      if (t.matches(".titre-page h1")) lancer(); else guetter(t, lancer);
    });
  }
  (document.fonts && document.fonts.status !== "loaded" ? Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 600))]) : Promise.resolve()).then(titres);

  // 2. Compteurs : de 0 à la valeur écrite dans le HTML, en 1,2 s. Le texte final est déjà dans la page.
  function compter(n) {
    const final = n.textContent, m = final.match(/\d[\d\s  ]*/);
    if (!m) return;
    const cible = Number(m[0].replace(/\D/g, ""));
    if (!cible) return;
    const avant = final.slice(0, m.index), espace = /\s$/.test(m[0]) ? " " : "", apres = final.slice(m.index + m[0].length).replace(/^\s+/, "");
    const debut = performance.now(), duree = 1200;
    (function pas(t) {
      const k = Math.min(1, (t - debut) / duree), v = Math.round(cible * (1 - Math.pow(1 - k, 3)));
      n.textContent = k < 1 ? avant + v.toLocaleString("fr-FR") + espace + apres : final;
      if (k < 1) requestAnimationFrame(pas);
    })(debut);
  }
  document.querySelectorAll(".chiffre, .confiance b").forEach((n) => guetter(n, () => compter(n)));

  // 3. Liste des prix : les lignes glissent depuis la gauche, 70 ms d'écart, et le prix monte jusqu'à sa valeur.
  document.querySelectorAll(".liste-prix").forEach((ul) => {
    const lignes = [...ul.children];
    lignes.forEach((li, i) => { li.classList.add("ligne-prix", "attend"); li.style.setProperty("--r", i); });
    guetter(ul, () => lignes.forEach((li, i) => {
      li.classList.remove("attend");
      const prix = li.querySelector(".prix");
      if (prix) setTimeout(() => compter(prix), i * 70);
    }));
  });

  // 4. Photos : dévoilées par le bas, puis léger parallaxe (24 px au plus), seulement pour celles à l'écran.
  const visibles = new Set();
  const suivi = new IntersectionObserver((entrees) => entrees.forEach((e) => { if (e.isIntersecting) visibles.add(e.target); else visibles.delete(e.target); }));
  document.querySelectorAll(".service-photo, .galerie .vue").forEach((cadre) => {
    cadre.classList.add("photo-anime", "attend");
    guetter(cadre, () => cadre.classList.remove("attend"));
    const img = cadre.querySelector("img");
    if (img) { img.classList.add("parallaxe"); suivi.observe(cadre); }
  });

  // 5. Avis : les étoiles s'allument une à une.
  document.querySelectorAll(".avis-liste li").forEach((li) => {
    const e = li.querySelector(".etoiles");
    if (!e) return;
    const n = e.textContent.trim().length;
    e.textContent = "";
    for (let i = 0; i < n; i++) { const s = document.createElement("span"); s.textContent = "★"; s.style.setProperty("--e", i); e.append(s); }
    li.classList.add("attend");
    guetter(li, () => li.classList.remove("attend"));
  });

  // 6. Le reste : un fondu court, en cascade dans une même liste.
  const blocs = ".tete p, .service > div:last-child, .galerie figcaption, .communes li, .faq-liste details, .texte p, .coord, .panneau, .cta p, .cta .actions, .avis-liste blockquote, .avis-liste figcaption, .note, .lien-suite, .confiance li, .legal > *";
  document.querySelectorAll(blocs).forEach((el) => {
    if (el.closest(".hero")) return;
    const liste = el.matches(".communes li, .faq-liste details, .confiance li");
    if (liste) el.style.setProperty("--r", Math.min([...el.parentElement.children].indexOf(el), 8));
    el.classList.add("bloc-anime", "attend");
    guetter(el, () => el.classList.remove("attend"));
  });

  // Défilement : barre de lecture et parallaxe, calculés une fois par image
  let attente = false;
  function image() {
    attente = false;
    const h = innerHeight, max = racine.scrollHeight - h;
    lecture.style.transform = `scaleX(${max > 0 ? Math.min(1, scrollY / max) : 0})`;
    visibles.forEach((cadre) => {
      const r = cadre.getBoundingClientRect(), k = (r.top + r.height / 2 - h / 2) / (h / 2 + r.height / 2);
      const ampleur = Math.min(24, r.height * 0.05);
      cadre.firstElementChild.style.translate = `0 ${(-k * ampleur).toFixed(1)}px`;
    });
    // tout en bas de la page, plus rien n'attend
    if (scrollY >= max - 2) jouer.forEach((f, el) => { voir.unobserve(el); jouer.delete(el); f(); });
  }
  addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(image); } }, { passive: true });
  addEventListener("resize", image);
  image();
})();
