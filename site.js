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
  matchMedia("(min-width: 75rem)").addEventListener("change", (m) => { if (m.matches && bouton.getAttribute("aria-expanded") === "true") refermer(false); });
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

/* ---------- enteteCompact ----------
   L'en-tête passe de 80 à 64 px dès que la page a défilé de plus de 40 px. */
function enteteCompact() {
  const entete = document.querySelector(".entete");
  if (!entete) return;
  let attente = false;
  const maj = () => { attente = false; entete.classList.toggle("compact", scrollY > 40); };
  addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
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
    const entete = document.querySelector(".entete");
    const decalage = (entete ? entete.getBoundingClientRect().height : 0) + 12;
    scrollTo({ top: cible.getBoundingClientRect().top + scrollY - decalage, behavior: reduit ? "auto" : "smooth" });
    history.pushState(null, "", lien.getAttribute("href"));
    if (!cible.hasAttribute("tabindex")) cible.setAttribute("tabindex", "-1");
    cible.focus({ preventScroll: true });
  });
}

/* ---------- titreHero ----------
   Le titre du hero apparaît ligne par ligne, puis les boutons arrivent en dernier (CSS).
   Les lignes sont mesurées dans le navigateur ; une fois l'animation jouée, le texte d'origine est remis. */
function titreHero() {
  const titre = document.querySelector(".hero h1");
  if (!titre || !document.documentElement.classList.contains("js-anime")) return;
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
    setTimeout(() => { titre.innerHTML = origine; titre.removeAttribute("aria-label"); titre.classList.remove("decoupe"); titre.classList.add("joue"); }, 1500);
  };
  const polices = document.fonts ? Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 500))]) : Promise.resolve();
  polices.then(decouper);
}

/* ---------- apparitions ----------
   Les blocs apparaissent une seule fois quand ils entrent à l'écran (fondu et 16 px vers le haut).
   La classe qui les cache est posée ici : sans JavaScript, tout est visible. */
function apparitions() {
  if (!document.documentElement.classList.contains("js-anime") || !("IntersectionObserver" in window)) return;
  const elements = document.querySelectorAll(".revele");
  const voir = new IntersectionObserver((entrees) => entrees.forEach((e) => {
    if (!e.isIntersecting) return;
    e.target.classList.remove("attend");
    voir.unobserve(e.target);
  }), { rootMargin: "0px 0px -6% 0px" });
  elements.forEach((el) => {
    const freres = el.parentElement ? [...el.parentElement.children].filter((x) => x.classList.contains("revele")) : [];
    el.style.setProperty("--rang", Math.min(Math.max(freres.indexOf(el), 0), 6));
    el.classList.add("attend");
    voir.observe(el);
  });
  // tout en bas de la page, plus rien n'attend
  addEventListener("scroll", () => {
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) document.querySelectorAll(".revele.attend").forEach((el) => el.classList.remove("attend"));
  }, { passive: true });
}

/* ---------- compteurs ----------
   Les grands chiffres montent de 0 à leur valeur en 1,2 s. La valeur finale est déjà écrite dans le HTML. */
function compteurs() {
  if (!document.documentElement.classList.contains("js-anime") || !("IntersectionObserver" in window)) return;
  const lancer = (n) => {
    const final = n.textContent, m = final.match(/\d[\d\s  ]*/);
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

/* ---------- defilementPhotos ----------
   Carrousel des réalisations : défilement au doigt (scroll-snap), boutons Précédent / Suivant,
   et avance lente toutes les 5 s, mise en pause au survol, au toucher et au focus.
   Pas d'avance automatique si le visiteur demande moins de mouvement. */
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
    if (reduit) return;
    let pause = false, visible = false;
    const stop = () => { pause = true; }, reprise = () => { pause = false; };
    bloc.addEventListener("mouseenter", stop); bloc.addEventListener("mouseleave", reprise);
    bloc.addEventListener("focusin", stop); bloc.addEventListener("focusout", (e) => { if (!bloc.contains(e.relatedTarget)) reprise(); });
    bloc.addEventListener("touchstart", stop, { passive: true });
    new IntersectionObserver((e) => { visible = e[0].isIntersecting; }).observe(bloc);
    setInterval(() => { if (!pause && visible && !document.hidden) aller(1); }, 5000);
  });
}

/* ---------- retourHaut ----------
   Petit bouton texte « Haut de page », visible après 600 px de défilement. */
function retourHaut() {
  const b = document.querySelector(".retour-haut");
  if (!b) return;
  let attente = false;
  const maj = () => { attente = false; b.classList.toggle("visible", scrollY > 600); };
  addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
  b.addEventListener("click", () => {
    scrollTo({ top: 0, behavior: reduit ? "auto" : "smooth" });
    const contenu = document.getElementById("contenu");
    if (contenu) contenu.focus({ preventScroll: true });
  });
  maj();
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
   Anti-spam : un champ piège invisible, et refus d'un envoi fait moins de 3 s après l'ouverture de la page. */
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
      email: (c) => !c.value.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c.value.trim()) ? "" : "Cette adresse semble incomplète, par exemple prenom@exemple.fr. Vous pouvez aussi laisser ce champ vide.",
      intervention: (c) => c.value ? "" : "Choisissez le type d'intervention dans la liste.",
      cp: (c) => /^\d{5}$/.test(c.value.trim()) ? "" : "Indiquez un code postal à 5 chiffres, par exemple 57000.",
      consentement: (c) => c.checked ? "" : "Cochez cette case pour qu'on ait le droit de vous recontacter."
    };
    const message = form.querySelector(".form-message");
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
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      message.hidden = true;
      const erreurs = Object.keys(regles).filter((n) => !verifier(n));
      if (erreurs.length) { champ(erreurs[0]).focus(); return; }
      if (Date.now() - ouverture < SITE.formulaire.delaiMinimumMs) {
        message.textContent = "Envoi trop rapide. Relisez votre demande, puis renvoyez-la dans quelques secondes.";
        message.hidden = false; return;
      }
      const confirmation = form.parentElement.querySelector(".confirmation");
      const v = (n) => champ(n).value.trim();
      const demande = { nom: v("nom"), telephone: v("telephone"), email: v("email"), intervention: v("intervention"), codePostal: v("cp"), message: v("message"), consentement: true, page: location.pathname, date: new Date().toISOString() };
      const bouton = form.querySelector('button[type="submit"]');
      bouton.disabled = true; bouton.textContent = "Envoi en cours…";
      try {
        // champ piège rempli : c'est un robot, on fait comme si de rien n'était, sans rien envoyer
        if (!v("site_web")) await notifyArtisan(demande);
      } catch (err) {
        console.warn(err);
        message.textContent = "La demande n'est pas partie. Réessayez, ou appelez le " + SITE.telephone + ".";
        message.hidden = false; bouton.disabled = false; bouton.textContent = "Envoyer ma demande";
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
enteteCompact();
defilementDoux();
titreHero();
apparitions();
compteurs();
defilementPhotos();
retourHaut();
statutOuvert();
formulaire();
