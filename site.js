"use strict";
/* Plomberie Duval : script commun à toutes les pages.
   JavaScript natif, sans bibliothèque. Chaque fonction fait une seule chose et se lance en bas du fichier.
   Le contenu reste visible et utilisable sans JavaScript : ce script ne fait qu'ajouter du confort. */

/* ---------- Données du site ----------
   Un seul objet SITE. outils/build.py lit le bloc entre SITE-DEBUT et SITE-FIN pour générer toutes les pages :
   modifiez ici (téléphone, horaires, prix, communes…), puis relancez « python3 outils/build.py ».
   Format : JSON strict, plus des lignes de commentaire qui commencent par //. */
const SITE = /*SITE-DEBUT*/{
  "nom": "Plomberie Duval",
  "telephone": "03 87 00 00 00",
  "telephoneLien": "+33387000000",
  "email": "contact@plomberie-duval.example",
  "whatsapp": "33639980057",
  "adresse": { "rue": "12 rue de l'Exemple", "cp": "57000", "ville": "Metz", "region": "Grand Est" },
  "geo": { "lat": 49.1193, "lng": 6.1757, "rayonKm": 30 },
  // Adresse publique du site, sans barre finale (ex. « https://www.plomberie-duval.fr »).
  // Tant qu'elle est vide, les balises canonical sont commentées et le sitemap utilise une adresse d'exemple.
  "siteWeb": "",
  "creation": 2009,
  "siret": "123 456 789 00012 (fictif)",
  "horaires": [
    { "jours": [1, 2, 3, 4, 5], "libelle": "Lundi au vendredi", "ouverture": "07:30", "fermeture": "18:30" },
    { "jours": [6], "libelle": "Samedi", "ouverture": "08:00", "fermeture": "16:00" }
  ],
  "urgences": "Urgences 24h/24, 7j/7 par téléphone",
  "deplacement": { "metz": 39, "zone": 55 },
  // Majoration de la main-d'œuvre la nuit, le week-end et les jours fériés, en pourcentage.
  "majoration": 50,
  "services": [
    { "id": "fuite", "page": "depannage-fuite-metz.html", "nom": "Dépannage fuite et canalisation", "court": "Joint, raccord, tuyau percé, chasse d'eau qui coule. On coupe, on répare, on remet en eau.", "prix": 90, "etiquette": "24h/24", "photo": "photo-1637939157381-fe0d03755314", "alt": "Goutte d'eau tombant d'un robinet" },
    { "id": "chaudiere", "page": "chaudiere-metz.html", "nom": "Installation et remplacement de chaudière", "court": "Dépose de l'ancienne, pose, mise en service et réglages. Comptez une journée sans chauffage.", "prix": 3400, "etiquette": "Devis gratuit", "photo": "photo-1751486289950-5c4898a4c773", "alt": "Tuyaux isolés et manomètre dans une chaufferie" },
    { "id": "entretien", "page": "entretien-chaudiere-metz.html", "nom": "Entretien annuel de chaudière", "court": "Nettoyage du brûleur, contrôle des fumées, attestation remise pour votre assurance ou votre bailleur.", "prix": 125, "etiquette": "Attestation remise", "photo": "photo-1650551182991-b07558247564", "alt": "Vannes et tuyaux d'une chaufferie" },
    { "id": "salle-de-bain", "page": "salle-de-bain-metz.html", "nom": "Salle de bain", "court": "Douche à la place de la baignoire, WC, lavabo, robinetterie. Deux à huit jours selon le chantier.", "prix": null, "etiquette": "Sur devis", "photo": "photo-1771681278369-e2a5480b8c29", "alt": "Salle de bain claire avec miroir rond et plante" },
    { "id": "debouchage", "page": "debouchage-metz.html", "nom": "Débouchage", "court": "Évier, douche, WC ou évacuation principale, au furet ou à la haute pression.", "prix": 110, "etiquette": "Le jour même", "photo": "photo-1676210133055-eab6ef033ce3", "alt": "Plombier démontant un siphon sous un évier" },
    { "id": "recherche-de-fuite", "page": "recherche-de-fuite-metz.html", "nom": "Recherche de fuite", "court": "Caméra thermique et gaz traceur, sans casser au hasard. Rapport fourni pour l'assurance.", "prix": 190, "etiquette": "Sans casse", "photo": "photo-1761758674188-2b8e4c89c5e2", "alt": "Vanne rouge et manomètre en gros plan" }
  ],
  "communes": [
    { "nom": "Montigny-lès-Metz", "page": "plombier-montigny-les-metz.html", "cp": "57950", "delai": "30 min à 1 h" },
    { "nom": "Woippy", "page": "plombier-woippy.html", "cp": "57140", "delai": "30 min à 1 h" },
    { "nom": "Longeville-lès-Metz", "page": "plombier-longeville-les-metz.html", "cp": "57050", "delai": "30 min à 1 h" },
    { "nom": "Marly", "page": "plombier-marly.html", "cp": "57155", "delai": "45 min à 1 h" },
    { "nom": "Ars-sur-Moselle", "page": "plombier-ars-sur-moselle.html", "cp": "57130", "delai": "45 min à 1 h 15" },
    { "nom": "Maizières-lès-Metz", "page": "plombier-maizieres-les-metz.html", "cp": "57280", "delai": "45 min à 1 h 15" },
    { "nom": "Hagondange", "page": "plombier-hagondange.html", "cp": "57300", "delai": "1 h à 1 h 30" },
    { "nom": "Thionville", "page": "plombier-thionville.html", "cp": "57100", "delai": "1 h à 1 h 30" }
  ],
  "confiance": {
    // Valeurs de démonstration : à remplacer par les vraies avant toute mise en ligne.
    "note": "4,8",
    "noteSur": "5",
    // Mettre true seulement quand la note vient de vrais avis vérifiables : elle sera alors déclarée à Google (démo : false).
    "noteDansSchema": false,
    "nombreAvis": 0,
    "delaiMetz": "1 h",
    "garantie": "10 ans"
  },
  "formulaire": {
    // Adresse d'un service de formulaire (Formspree, Web3Forms…) à brancher plus tard. Vide : rien n'est envoyé.
    // Ne jamais mettre de clé secrète ici : ce fichier est public.
    "endpoint": "",
    "delaiMinimumMs": 3000
  }
}/*SITE-FIN*/;

const reduit = matchMedia("(prefers-reduced-motion: reduce)").matches;
const anime = document.documentElement.classList.contains("js-anime");
const souris = matchMedia("(hover: hover) and (pointer: fine)");
const telephone = matchMedia("(max-width: 39.99rem)");
const ordinateur = matchMedia("(min-width: 75rem)");

/* Petite aide : une seule mise à jour par image pendant le défilement. */
function surDefilement(fn) {
  let attente = false;
  addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(() => { attente = false; fn(); }); } }, { passive: true });
  fn();
}

/* ---------- menuMobile ----------
   Bouton « Menu » du téléphone : ouvre un panneau plein écran.
   Fermeture par « Fermer », la touche Échap ou un clic sur un lien. La page ne défile pas derrière,
   et le focus reste dans le panneau tant qu'il est ouvert. */
function menuMobile() {
  const bouton = document.querySelector(".bouton-menu");
  const panneau = document.getElementById("panneau");
  if (!bouton || !panneau) return;
  const fermer = panneau.querySelector(".bouton-fermer");
  const focusables = () => [...panneau.querySelectorAll("a[href], button:not([disabled])")].filter((el) => el.offsetParent !== null && getComputedStyle(el).visibility !== "hidden");

  function ouvrir() {
    panneau.hidden = false;
    requestAnimationFrame(() => requestAnimationFrame(() => panneau.classList.add("ouvert")));
    bouton.setAttribute("aria-expanded", "true");
    document.documentElement.classList.add("menu-ouvert");
    fermer.focus();
  }
  function refermer(rendreFocus) {
    panneau.classList.remove("ouvert");
    bouton.setAttribute("aria-expanded", "false");
    document.documentElement.classList.remove("menu-ouvert");
    // on masque vraiment le panneau une fois sa sortie jouée
    setTimeout(() => { if (!panneau.classList.contains("ouvert")) panneau.hidden = true; }, reduit ? 0 : 320);
    if (rendreFocus) bouton.focus();
  }
  bouton.addEventListener("click", ouvrir);
  fermer.addEventListener("click", () => refermer(true));
  panneau.addEventListener("click", (e) => { if (e.target.closest("a")) refermer(false); });
  document.addEventListener("keydown", (e) => {
    if (bouton.getAttribute("aria-expanded") !== "true") return;
    if (e.key === "Escape") { refermer(true); return; }
    if (e.key !== "Tab") return;
    // piège à focus simple : du dernier élément on revient au premier, et inversement
    const liste = focusables(), premier = liste[0], dernier = liste[liste.length - 1];
    if (e.shiftKey && document.activeElement === premier) { e.preventDefault(); dernier.focus(); }
    else if (!e.shiftKey && document.activeElement === dernier) { e.preventDefault(); premier.focus(); }
  });
  // si l'écran s'élargit (rotation, fenêtre), le panneau n'a plus lieu d'être
  ordinateur.addEventListener("change", (m) => { if (m.matches && bouton.getAttribute("aria-expanded") === "true") refermer(false); });
}

/* ---------- sousMenus ----------
   Téléphone : « Services » et « Zones » s'ouvrent en accordéon dans le panneau (hauteur animée en CSS).
   Ordinateur : les sous-menus s'ouvrent au survol et au clavier (CSS) ; Échap les referme. */
function sousMenus() {
  document.querySelectorAll(".accordeon-bouton").forEach((b) => {
    b.addEventListener("click", () => {
      const ouvert = b.getAttribute("aria-expanded") === "true";
      b.setAttribute("aria-expanded", String(!ouvert));
      document.getElementById(b.getAttribute("aria-controls")).classList.toggle("deplie", !ouvert);
    });
  });
  document.querySelectorAll(".menu .a-sous").forEach((li) => {
    li.addEventListener("keydown", (e) => {
      if (e.key !== "Escape") return;
      li.classList.add("replie");
      li.querySelector("a").focus();
    });
    li.addEventListener("mouseleave", () => li.classList.remove("replie"));
    li.addEventListener("focusout", (e) => { if (!li.contains(e.relatedTarget)) li.classList.remove("replie"); });
  });
}

/* ---------- entete ----------
   Ordinateur : l'en-tête passe de 80 à 64 px dès que la page a défilé de plus de 40 px.
   Téléphone : l'en-tête se masque quand on descend et revient dès qu'on remonte. */
function entete() {
  const e = document.querySelector(".entete");
  if (!e) return;
  let avant = scrollY;
  surDefilement(() => {
    const y = scrollY, ecart = y - avant;
    e.classList.toggle("compact", y > 40);
    if (y < 80 || ecart < -6 || document.documentElement.classList.contains("menu-ouvert")) e.classList.remove("cache");
    else if (ecart > 6) e.classList.add("cache");
    if (Math.abs(ecart) > 6 || y < 80) avant = y;
  });
  // au clavier, l'en-tête revient dès qu'il reçoit le focus
  e.addEventListener("focusin", () => e.classList.remove("cache"));
}

/* ---------- barreBas ----------
   Les deux boutons du bas (téléphone) glissent depuis le bas une fois le haut de page passé,
   et se rangent pendant la saisie dans le formulaire (le clavier prend la place). */
function barreBas() {
  const barre = document.querySelector(".barre-bas");
  if (!barre) return;
  const haut = document.querySelector(".hero, .tete-page");
  let hautVisible = false, saisie = false;
  const maj = () => {
    const cacher = hautVisible || saisie;
    barre.classList.toggle("cachee", cacher);
    barre.inert = cacher;
  };
  if (haut && "IntersectionObserver" in window) {
    new IntersectionObserver((e) => { hautVisible = e[0].isIntersecting; maj(); }, { rootMargin: "0px 0px -35% 0px" }).observe(haut);
  }
  document.addEventListener("focusin", (e) => { if (e.target.closest("form") && e.target.matches("input, select, textarea")) { saisie = true; maj(); } });
  document.addEventListener("focusout", (e) => { if (e.target.closest("form")) { setTimeout(() => { saisie = !!(document.activeElement && document.activeElement.closest("form") && document.activeElement.matches("input, select, textarea")); maj(); }, 50); } });
  // clavier ouvert sans focus détecté (certains navigateurs) : la zone visible rétrécit fortement
  if (window.visualViewport) visualViewport.addEventListener("resize", () => {
    const clavier = visualViewport.height < innerHeight * 0.75;
    if (clavier !== saisie && document.activeElement && document.activeElement.matches("input, select, textarea")) { saisie = clavier; maj(); }
  });
  maj();
}

/* ---------- defilementDoux ----------
   Liens d'ancre de la page : défilement doux, en laissant la place de l'en-tête collé en haut. */
function defilementDoux() {
  document.addEventListener("click", (e) => {
    const lien = e.target.closest('a[href^="#"]');
    if (!lien || lien.getAttribute("href").length < 2) return;
    const cible = document.getElementById(decodeURIComponent(lien.getAttribute("href").slice(1)));
    if (!cible) return;
    e.preventDefault();
    const en = document.querySelector(".entete");
    const decalage = (en ? en.getBoundingClientRect().height : 0) + 12;
    scrollTo({ top: cible.getBoundingClientRect().top + scrollY - decalage, behavior: reduit ? "auto" : "smooth" });
    history.pushState(null, "", lien.getAttribute("href"));
    if (!cible.hasAttribute("tabindex")) cible.setAttribute("tabindex", "-1");
    cible.focus({ preventScroll: true });
  });
}

/* ---------- titreHero ----------
   Le titre du hero apparaît ligne par ligne dans un masque (le reste du hero est réglé en CSS).
   Les lignes sont mesurées dans le navigateur ; une fois l'animation jouée, le texte d'origine est remis. */
function titreHero() {
  const titre = document.querySelector(".hero h1");
  if (!titre || !anime) return;
  const decouper = () => {
    const origine = titre.innerHTML, mots = titre.textContent.trim().split(/\s+/);
    titre.textContent = "";
    const spans = mots.map((m, i) => { const s = document.createElement("span"); s.textContent = m; titre.append(s); if (i < mots.length - 1) titre.append(" "); return s; });
    const lignes = [];
    spans.forEach((s) => { const l = lignes[lignes.length - 1]; if (l && Math.abs(l.top - s.offsetTop) < 6) l.mots.push(s.textContent); else lignes.push({ top: s.offsetTop, mots: [s.textContent] }); });
    titre.textContent = "";
    lignes.forEach((l, i) => {
      const masque = document.createElement("span"), dedans = document.createElement("span");
      masque.className = "ligne"; dedans.textContent = l.mots.join(" "); dedans.style.setProperty("--l", i);
      masque.append(dedans); titre.append(masque);
    });
    titre.setAttribute("aria-label", mots.join(" "));
    titre.classList.add("decoupe");
    setTimeout(() => { titre.innerHTML = origine; titre.removeAttribute("aria-label"); titre.classList.remove("decoupe"); titre.classList.add("joue"); }, 1200);
  };
  const polices = document.fonts ? Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 400))]) : Promise.resolve();
  polices.then(decouper);
}

/* ---------- apparitions ----------
   Au défilement, chaque type de contenu a son mouvement : titres de section (masque et trait turquoise),
   cartes et blocs (montée de 20 px en cascade de 70 ms), lignes de prix et délais (glissent),
   étapes (le tuyau se trace d'une étape à l'autre), photos (dévoilement), étoiles (une à une).
   Les classes sont posées ici : sans JavaScript, tout est visible.
   Une liste (cartes, lignes, communes…) compte pour un seul effet : jamais plus de 3 effets en même temps. */
function apparitions() {
  if (!anime || !("IntersectionObserver" in window)) return;
  // [classe, sélecteur, enfants ?, durée de base en ms]
  const groupes = [
    ["anim-titre", ".tete-section", false, 600],
    ["anim-monte", ".cartes, .avis, .galerie, .piste, .chiffres, .communes, .engagements, .confiance ul", true, 500],
    ["anim-monte", ".urgence-bloc, .apropos-texte, .encadre, .panneau-devis", false, 500],
    ["anim-glisse", ".tableau-prix tbody, .delais", true, 450],
    ["anim-trace", ".parcours, .etapes", true, 650],
    ["anim-devoile", ".apropos-photo", false, 700],
    ["etoiles", ".avis .etoiles", false, 750]
  ];
  const duree = new Map(), file = [];
  let actives = 0, dernier = 0;
  function lancer(el) {
    actives++; dernier = performance.now();
    el.classList.remove("attend");
    setTimeout(() => { actives--; pompe(); }, duree.get(el));
  }
  function pompe() {
    while (file.length && actives < 3) {
      const attendre = 70 - (performance.now() - dernier);
      if (attendre > 0) { setTimeout(pompe, attendre); return; }
      lancer(file.shift());
    }
  }
  const voir = new IntersectionObserver((entrees) => {
    entrees.filter((e) => e.isIntersecting).forEach((e) => { voir.unobserve(e.target); file.push(e.target); });
    pompe();
  }, { rootMargin: "0px 0px -8% 0px" });
  const pris = new Set();
  groupes.forEach(([classe, selecteur, enfants, ms]) => {
    document.querySelectorAll(selecteur).forEach((el) => {
      if (pris.has(el) || el.closest(".hero")) return;
      pris.add(el);
      let fin = ms;
      if (classe === "etoiles") {
        // chaque étoile dans son élément, pour qu'elles arrivent une à une
        const n = el.textContent.trim().length;
        el.textContent = "";
        for (let i = 0; i < n; i++) { const s = document.createElement("span"); s.className = "etoile"; s.textContent = "★"; s.style.setProperty("--i", i); el.append(s); }
      } else if (enfants) {
        const liste = [...el.children];
        liste.forEach((c, i) => { c.classList.add(classe); c.style.setProperty("--rang", Math.min(i, 8)); });
        fin = ms + Math.min(liste.length - 1, 8) * 70;
      } else el.classList.add(classe);
      el.classList.add("attend");
      duree.set(el, fin);
      voir.observe(el);
    });
  });
  // tout en bas de la page, plus rien n'attend
  surDefilement(() => {
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) document.querySelectorAll(".attend").forEach((el) => el.classList.remove("attend"));
  });
}

/* ---------- compteurs ----------
   Les grands chiffres montent de 0 à leur valeur en 1,2 s. La valeur finale est déjà écrite dans le HTML. */
function compteurs() {
  if (!anime || !("IntersectionObserver" in window)) return;
  const lancer = (n) => {
    const final = n.textContent, m = final.match(/\d[\d\s  ]*/);
    if (!m) return;
    const cible = Number(m[0].replace(/\D/g, ""));
    if (!cible) return;
    const avant = final.slice(0, m.index), espace = /\s$/.test(m[0]) ? " " : "", apres = final.slice(m.index + m[0].length).replace(/^\s+/, "");
    const debut = performance.now();
    (function pas(t) {
      const k = Math.min(1, (t - debut) / 1200), v = Math.round(cible * (1 - Math.pow(1 - k, 3)));
      n.textContent = k < 1 ? avant + v + espace + apres : final;
      if (k < 1) requestAnimationFrame(pas);
    })(debut);
  };
  const voir = new IntersectionObserver((entrees) => entrees.forEach((e) => {
    if (!e.isIntersecting) return;
    voir.unobserve(e.target);
    lancer(e.target);
  }), { threshold: 0.6 });
  document.querySelectorAll(".compteur").forEach((n) => voir.observe(n));
}

/* ---------- defileurs ----------
   Listes qui défilent au doigt (réalisations ; sur téléphone : services, avis, galerie) :
   un indicateur « 2 / 6 » avec une barre turquoise montre où l'on en est. */
function defileurs() {
  document.querySelectorAll(".piste, .cartes, .avis, .galerie").forEach((liste) => {
    const items = liste.children.length;
    if (items < 2) return;
    const ind = document.createElement("p");
    ind.className = "indicateur";
    ind.setAttribute("aria-hidden", "true");
    ind.innerHTML = '<span class="indic-texte"></span><span class="indic-barre"><span></span></span>';
    liste.after(ind);
    const texte = ind.querySelector(".indic-texte"), barre = ind.querySelector(".indic-barre span");
    let attente = false;
    const maj = () => {
      attente = false;
      const max = liste.scrollWidth - liste.clientWidth;
      const k = max > 0 ? liste.scrollLeft / max : 0;
      const n = Math.min(items, Math.round(k * (items - 1)) + 1);
      texte.textContent = n + " / " + items;
      barre.style.setProperty("--part", n / items);
    };
    liste.addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
    maj();
  });
}

/* ---------- defilementPhotos ----------
   Carrousel des réalisations : défilement au doigt (scroll-snap) et boutons Précédent / Suivant.
   Avance lente toutes les 5 s seulement à la souris (jamais sur téléphone : rien ne bouge pendant la lecture),
   mise en pause au survol et au focus. */
function defilementPhotos() {
  document.querySelectorAll(".carrousel").forEach((bloc) => {
    const piste = bloc.querySelector(".piste");
    if (!piste) return;
    const pas = () => { const c = piste.querySelector("li"); return c ? c.getBoundingClientRect().width + (parseFloat(getComputedStyle(piste).columnGap) || 0) : piste.clientWidth; };
    const aller = (sens) => {
      const fin = piste.scrollLeft + piste.clientWidth >= piste.scrollWidth - 4;
      if (sens > 0 && fin) piste.scrollTo({ left: 0, behavior: reduit ? "auto" : "smooth" });
      else piste.scrollBy({ left: sens * pas(), behavior: reduit ? "auto" : "smooth" });
    };
    bloc.querySelector(".carrousel-prec").addEventListener("click", () => aller(-1));
    bloc.querySelector(".carrousel-suiv").addEventListener("click", () => aller(1));
    if (reduit || !souris.matches) return;
    let pause = false, visible = false;
    const stop = () => { pause = true; }, reprise = () => { pause = false; };
    bloc.addEventListener("mouseenter", stop); bloc.addEventListener("mouseleave", reprise);
    bloc.addEventListener("focusin", stop); bloc.addEventListener("focusout", (e) => { if (!bloc.contains(e.relatedTarget)) reprise(); });
    new IntersectionObserver((e) => { visible = e[0].isIntersecting; }).observe(bloc);
    setInterval(() => { if (!pause && visible && !document.hidden) aller(1); }, 5000);
  });
}

/* ---------- effetsBoutons ----------
   Sur tous les boutons : une onde discrète part du point touché (doigt ou souris).
   Boutons orange : un reflet traverse le bouton au survol (CSS). Boutons principaux, à la souris :
   léger effet magnétique, 6 px au plus vers le curseur dans un rayon de 80 px, retour avec un ressort. */
function effetsBoutons() {
  // sur iOS, :active ne s'applique que si la page écoute le toucher
  document.addEventListener("touchstart", () => {}, { passive: true });
  if (!anime) return;
  document.querySelectorAll(".bouton").forEach((b) => {
    const calque = document.createElement("span");
    calque.className = "effets"; calque.setAttribute("aria-hidden", "true");
    b.prepend(calque);
    b.addEventListener("pointerdown", (e) => {
      const r = b.getBoundingClientRect();
      b.style.setProperty("--ox", e.clientX - r.left + "px");
      b.style.setProperty("--oy", e.clientY - r.top + "px");
      b.style.setProperty("--od", Math.max(r.width, r.height) * 2.2 + "px");
      b.classList.remove("onde"); void b.offsetWidth; b.classList.add("onde");
    });
    b.addEventListener("animationend", (e) => { if (e.animationName === "onde") b.classList.remove("onde"); });
  });
  if (!souris.matches) return;
  const aimants = [...document.querySelectorAll(".hero .actions .bouton, .tete-page .actions .bouton, .urgence-bloc .bouton, .pastille-appel, .panneau-devis button[type=submit]")];
  let px = 0, py = 0, attente = false;
  const maj = () => {
    attente = false;
    aimants.forEach((b) => {
      const r = b.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const dx = px - cx, dy = py - cy;
      // distance au bord du bouton (0 si le curseur est dessus)
      const hors = Math.hypot(Math.max(Math.abs(dx) - r.width / 2, 0), Math.max(Math.abs(dy) - r.height / 2, 0));
      if (hors < 80) {
        const f = 1 - hors / 80;
        b.style.setProperty("--mx", (Math.max(-1, Math.min(1, dx / (r.width / 2 + 80))) * 6 * f).toFixed(2) + "px");
        b.style.setProperty("--my", (Math.max(-1, Math.min(1, dy / (r.height / 2 + 80))) * 6 * f).toFixed(2) + "px");
      } else if (b.style.getPropertyValue("--mx")) {
        b.style.removeProperty("--mx"); b.style.removeProperty("--my");
      }
    });
  };
  addEventListener("pointermove", (e) => { if (e.pointerType !== "mouse") return; px = e.clientX; py = e.clientY; if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
}

/* ---------- pulsation ----------
   Le bouton orange « Appeler » de l'en-tête et du hero émet un anneau doux toutes les 5 s,
   jusqu'à ce que le visiteur fasse quoi que ce soit sur la page. */
function pulsation() {
  if (!anime) return;
  const boutons = document.querySelectorAll(".entete-appeler, .entete-urgence, .hero .bouton-appel");
  boutons.forEach((b) => {
    const a = document.createElement("span");
    a.className = "anneau"; a.setAttribute("aria-hidden", "true");
    b.append(a); b.classList.add("pulse");
  });
  const arreter = () => {
    boutons.forEach((b) => b.classList.remove("pulse"));
    ["pointerdown", "keydown", "wheel", "touchmove"].forEach((t) => removeEventListener(t, arreter));
  };
  ["pointerdown", "keydown", "wheel", "touchmove"].forEach((t) => addEventListener(t, arreter, { passive: true }));
}

/* ---------- progression ----------
   Barre turquoise de 3 px en haut de page : la part de la page déjà lue.
   Les navigateurs récents l'animent seuls (CSS, au défilement) ; sinon on la met à jour ici. */
function progression() {
  if (!anime) return;
  const barre = document.createElement("div");
  barre.className = "progression"; barre.setAttribute("aria-hidden", "true");
  document.body.prepend(barre);
  if (window.CSS && CSS.supports("animation-timeline: scroll()")) return;
  surDefilement(() => {
    const max = document.documentElement.scrollHeight - innerHeight;
    barre.style.transform = "scaleX(" + (max > 0 ? Math.min(1, scrollY / max) : 0) + ")";
  });
}

/* ---------- parallaxe ----------
   Sur ordinateur seulement (souris, 60rem et plus) : la photo du hero descend de 20 px au plus. */
function parallaxe() {
  const photo = document.querySelector(".hero-photo");
  if (!photo || !anime) return;
  const permis = matchMedia("(hover: hover) and (pointer: fine) and (min-width: 60rem)");
  surDefilement(() => {
    if (!permis.matches) { photo.style.removeProperty("translate"); return; }
    if (scrollY > innerHeight * 1.2) return;
    photo.style.translate = "0 " + Math.min(20, scrollY / 40).toFixed(1) + "px";
  });
}

/* ---------- replis ----------
   Sur téléphone, les longs paragraphes s'arrêtent à 3 lignes : « Lire la suite » déplie le reste du bloc.
   Le texte complet reste dans la page (lu par les lecteurs d'écran, indexé) ; seul l'affichage change. */
function replis() {
  let n = 0;
  const grouper = (paragraphes) => {
    if (!paragraphes.length) return;
    const total = paragraphes.reduce((t, p) => t + p.textContent.length, 0);
    if (total < 110) return;   // tient en 3 lignes même sur un téléphone de 360 px
    const bloc = document.createElement("div");
    bloc.className = "repli"; bloc.id = "repli-" + (++n);
    paragraphes[0].before(bloc);
    paragraphes.forEach((p) => bloc.append(p));
    const b = document.createElement("button");
    b.type = "button"; b.className = "lire-suite";
    b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-controls", bloc.id);
    b.textContent = "Lire la suite";
    bloc.after(b);
    b.addEventListener("click", () => {
      const ouvert = bloc.classList.toggle("deplie");
      b.setAttribute("aria-expanded", String(ouvert));
      b.textContent = ouvert ? "Réduire" : "Lire la suite";
      if (!ouvert) bloc.scrollIntoView({ block: "nearest", behavior: reduit ? "auto" : "smooth" });
    });
  };
  // paragraphes qui se suivent dans un texte long (ou après un titre)
  document.querySelectorAll(".texte-long, .apropos-texte").forEach((zone) => {
    let suite = [];
    [...zone.children].forEach((el) => {
      if (el.tagName === "P" && !el.className) suite.push(el);
      else { grouper(suite); suite = []; }
    });
    grouper(suite);
  });
  document.querySelectorAll(".tete-section > p, .urgence-bloc > div > p, .tete-page .chapo").forEach((p) => grouper([p]));
  document.querySelectorAll(".encadre").forEach((e) => grouper([...e.children].filter((p) => p.tagName === "P" && !p.className)));
  // un seul paragraphe qui tient finalement en 3 lignes (écran plus large) : pas de bouton
  const ajuster = () => document.querySelectorAll(".repli").forEach((bloc) => {
    const b = bloc.nextElementSibling, p = bloc.firstElementChild;
    if (!b || bloc.classList.contains("deplie") && !bloc.classList.contains("court")) return;
    bloc.classList.remove("deplie", "court"); b.hidden = false;
    if (bloc.children.length === 1 && p.scrollHeight <= p.clientHeight + 2) { bloc.classList.add("deplie", "court"); b.hidden = true; }
  });
  ajuster();
  if (document.fonts) document.fonts.ready.then(ajuster);
  telephone.addEventListener("change", ajuster);
}

/* ---------- liensAnimes ----------
   Liens dans le texte : à la souris, un trait turquoise se dessine de gauche à droite (CSS). */
function liensAnimes() {
  if (!anime) return;
  document.querySelectorAll("main p a:not(.bouton):not(.gros-numero), main li > a.tel").forEach((a) => a.classList.add("lien-anime"));
}

/* ---------- retourHaut ----------
   Ordinateur : petit bouton texte « Haut de page », visible après 600 px de défilement. */
function retourHaut() {
  const b = document.querySelector(".retour-haut");
  if (!b) return;
  surDefilement(() => b.classList.toggle("visible", scrollY > 600));
  b.addEventListener("click", () => {
    scrollTo({ top: 0, behavior: reduit ? "auto" : "smooth" });
    const contenu = document.getElementById("contenu");
    if (contenu) contenu.focus({ preventScroll: true });
  });
}

/* ---------- statutOuvert ----------
   « Ouvert maintenant » ou « Fermé · urgences par téléphone », selon SITE.horaires,
   calculé à l'heure de Paris quel que soit le fuseau du visiteur. Mis à jour chaque minute. */
function statutOuvert() {
  const zones = document.querySelectorAll("[data-statut]");
  if (!zones.length) return;
  const jours = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
  const format = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
  const minutes = (hhmm) => { const [h, m] = hhmm.split(":").map(Number); return h * 60 + m; };
  function ouvert() {
    const p = Object.fromEntries(format.formatToParts(new Date()).map((x) => [x.type, x.value]));
    const jour = jours[p.weekday], maintenant = Number(p.hour) * 60 + Number(p.minute);
    return SITE.horaires.some((h) => h.jours.includes(jour) && maintenant >= minutes(h.ouverture) && maintenant < minutes(h.fermeture));
  }
  function afficher() {
    const o = ouvert();
    zones.forEach((z) => {
      z.textContent = o ? "Ouvert maintenant" : "Fermé · urgences par téléphone";
      z.classList.toggle("ouvert", o);
      z.hidden = false;
    });
  }
  afficher();
  setInterval(afficher, 60000);
}

/* ---------- notifyArtisan ----------
   Envoie la demande de devis. Si SITE.formulaire.endpoint est renseigné, POST en JSON vers ce service ;
   sinon rien ne part (site de démonstration) et la confirmation s'affiche quand même.
   En cas d'échec, la fonction lève une erreur : le visiteur est invité à appeler. */
async function notifyArtisan(demande) {
  const adresse = SITE.formulaire.endpoint;
  if (!adresse) return { envoye: false };
  const reponse = await fetch(adresse, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify(demande)
  });
  if (!reponse.ok) throw new Error("Le service de formulaire a répondu " + reponse.status);
  return { envoye: true };
}

/* ---------- formulaire ----------
   Validation en français, à l'envoi seulement (on ne filtre rien pendant la saisie).
   Anti-spam : un champ piège invisible, et refus d'un envoi fait moins de 3 s après l'ouverture de la page.
   Sur téléphone, le champ touché est replacé pour que le clavier ne cache jamais le bouton d'envoi. */
function formulaire() {
  const ouverture = Date.now();
  document.querySelectorAll("form.devis").forEach((form) => {
    const champ = (n) => form.elements[n];
    const regles = {
      nom: (c) => c.value.trim().length >= 2 ? "" : "Indiquez votre nom.",
      telephone: (c) => {
        const n = c.value.replace(/\(0\)/g, "").replace(/[\s.\-()/]/g, "").replace(/^00/, "+");
        if (!n) return "Indiquez un numéro pour qu'on puisse vous rappeler.";
        const ok = n.startsWith("+33") ? /^\+33[1-9]\d{8}$/.test(n) : /^(0[1-9]\d{8}|\+[1-9]\d{7,14})$/.test(n);
        return ok ? "" : "Ce numéro semble incomplet : 10 chiffres, par exemple 06 39 98 12 34, ou un numéro étranger avec son indicatif (+32…).";
      },
      intervention: (c) => c.value ? "" : "Choisissez le type d'intervention dans la liste.",
      cp: (c) => /^\d{5}$/.test(c.value.trim()) ? "" : "Indiquez un code postal à 5 chiffres, par exemple 57000.",
      email: (c) => !c.value.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c.value.trim()) ? "" : "Cette adresse semble incomplète, par exemple prenom@exemple.fr. Vous pouvez aussi laisser ce champ vide.",
      consentement: (c) => c.checked ? "" : "Cochez cette case pour qu'on ait le droit de vous recontacter."
    };
    const message = form.querySelector(".form-message");
    const envoi = form.querySelector('button[type="submit"]');
    function verifier(nom) {
      const c = champ(nom), texte = regles[nom](c), zone = form.querySelector(`[data-erreur="${nom}"]`);
      zone.textContent = texte; zone.hidden = !texte;
      if (texte) c.setAttribute("aria-invalid", "true"); else c.removeAttribute("aria-invalid");
      return !texte;
    }
    // une fois l'erreur affichée, elle disparaît dès que le champ est corrigé
    Object.keys(regles).forEach((nom) => {
      champ(nom).addEventListener(nom === "consentement" || nom === "intervention" ? "change" : "input", () => {
        if (champ(nom).hasAttribute("aria-invalid")) verifier(nom);
      });
    });
    // clavier du téléphone : on garde le champ et, autant que possible, le bouton d'envoi dans la zone visible
    form.addEventListener("focusin", (e) => {
      if (!e.target.matches("input:not([type=checkbox]), select, textarea") || !window.visualViewport || souris.matches) return;
      setTimeout(() => {
        const vv = visualViewport, r = e.target.getBoundingClientRect(), b = envoi.getBoundingClientRect();
        const haut = 12, basVisible = vv.offsetTop + vv.height - 12;
        let decale = b.bottom - basVisible;                       // ce qu'il faut monter pour voir le bouton
        decale = Math.min(decale, r.top - vv.offsetTop - haut);   // sans faire sortir le champ par le haut
        if (r.bottom > basVisible) decale = Math.max(decale, r.bottom - basVisible);
        if (Math.abs(decale) > 4) scrollBy({ top: decale, behavior: reduit ? "auto" : "smooth" });
      }, 350);
    });
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      message.hidden = true;
      const erreurs = Object.keys(regles).filter((n) => !verifier(n));
      if (erreurs.length) {
        const premier = champ(erreurs[0]), repli = premier.closest("details");
        if (repli) repli.open = true;
        premier.focus(); return;
      }
      if (Date.now() - ouverture < SITE.formulaire.delaiMinimumMs) {
        message.textContent = "Envoi trop rapide. Relisez votre demande, puis renvoyez-la dans quelques secondes.";
        message.hidden = false; return;
      }
      const confirmation = form.parentElement.querySelector(".confirmation");
      const v = (n) => champ(n).value.trim();
      const demande = { nom: v("nom"), telephone: v("telephone"), email: v("email"), intervention: v("intervention"), codePostal: v("cp"), message: v("message"), consentement: true, page: location.pathname, date: new Date().toISOString() };
      envoi.disabled = true; envoi.lastChild.textContent = "Envoi en cours…";
      try {
        // champ piège rempli : c'est un robot, on fait comme si de rien n'était, sans rien envoyer
        if (!v("site_web")) await notifyArtisan(demande);
      } catch (err) {
        console.warn(err);
        message.textContent = "La demande n'est pas partie. Réessayez, ou appelez le " + SITE.telephone + ".";
        message.hidden = false; envoi.disabled = false; envoi.lastChild.textContent = "Envoyer ma demande";
        return;
      }
      confirmation.querySelector(".confirmation-nom").textContent = demande.nom;
      confirmation.querySelector(".confirmation-tel").textContent = demande.telephone;
      form.hidden = true; confirmation.hidden = false;
      confirmation.focus();
    });
  });
}

/* ---------- Lancement ---------- */
menuMobile();
sousMenus();
entete();
barreBas();
defilementDoux();
titreHero();
replis();
apparitions();
compteurs();
defileurs();
defilementPhotos();
effetsBoutons();
pulsation();
progression();
parallaxe();
liensAnimes();
retourHaut();
statutOuvert();
formulaire();
