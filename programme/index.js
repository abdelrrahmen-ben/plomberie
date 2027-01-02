/* Démo personnalisée : quand l'adresse contient ?prospect=CODE, la page d'accueil est servie avec les
   informations du prospect. Sans ce code, la démo Plomberie Duval est servie telle quelle.
   Les informations viennent du programme « prospection » (binding PROSPECTION), qui seul accède à la base.
   Rien n'est inventé : avis, notes, prix, ancienneté, garanties et délais de la démo sont retirés. */
const TEL_DEMO = "03 87 00 00 00";
const esc = (t) => String(t).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const lisible = (t) => (/^\+33\d{9}$/.test(t) ? ("0" + t.slice(3)).replace(/(\d\d)(?=\d)/g, "$1 ") : t);
/* Photo à la bonne taille pour chaque écran. Les fichiers existent en 480, 800, 1200 et 1600 px. */
const photo = (id, alt, tailles, plus = 'loading="lazy"') => `<picture><img src="images/photo-${id}-800.webp" srcset="${[480, 800, 1200, 1600].map((l) => `images/photo-${id}-${l}.webp ${l}w`).join(", ")}" sizes="${tailles}" alt="${alt}" decoding="async" ${plus}></picture>`;
const METIERS = { fuite: "fuite", chaudiere: "chaudière", entretien: "entretien", "salle-de-bain": "salle de bain", debouchage: "débouchage", "recherche-de-fuite": "recherche de fuite" };
const ORDRE = ["fuite", "chaudiere", "entretien", "salle-de-bain", "debouchage", "recherche-de-fuite"]; // ordre des cartes dans index.html

export default {
  async fetch(requete, env) {
    const url = new URL(requete.url);
    if (url.pathname === "/api/suivi") return suivre(requete, env, url);
    const code = url.searchParams.get("prospect");
    if (!code || requete.method !== "GET") return env.ASSETS.fetch(requete);
    let p = null;
    const apercu = url.searchParams.has("apercu");
    try { p = await env.PROSPECTION.ouvrir(code, apercu); } catch (e) { console.error(e); }
    if (!p) return Response.redirect(url.origin + "/", 302); // lien inconnu ou désactivé : démo normale
    return personnaliser(await env.ASSETS.fetch(new Request(url.origin + "/")), p, code, apercu);
  },
};

async function suivre(requete, env, url) {
  const vide = (statut) => new Response(null, { status: statut, headers: { "Cache-Control": "no-store" } });
  if (requete.method !== "POST") return vide(405);
  if (requete.headers.get("Origin") !== url.origin) return vide(403);
  const brut = await requete.text();
  if (brut.length > 200) return vide(413);
  let d;
  try { d = JSON.parse(brut); } catch { return vide(400); }
  try {
    if (d?.type === "visite") await env.PROSPECTION.visiter(d.code);
    else if (d?.type === "refus") await env.PROSPECTION.refuser(d.code);
    else return vide(400);
  } catch (e) { console.error(e); return vide(503); }
  return vide(204);
}

export function personnaliser(page, p, code, apercu) {
  const nom = esc(p.entreprise), ville = esc(p.ville), metier = esc(p.activite), tel = lisible(p.telephone);
  const titre = `${p.entreprise}, ${p.activite.toLowerCase()} à ${p.ville}`;
  const resume = `Démonstration de site préparée par Abdel Ben pour ${p.entreprise}.`;
  const adresse = esc([p.adresse, [p.cp, p.ville].filter(Boolean).join(" ")].filter(Boolean).join(", "));
  const html = { html: true };
  const texte = (t) => ({ element(e) { e.setInnerContent(t); } });
  const interieur = (t) => ({ element(e) { e.setInnerContent(t, html); } });
  const attribut = (n, v) => ({ element(e) { e.setAttribute(n, v); } });
  const retirer = { element(e) { e.remove(); } };
  const lienTel = p.telephone ? "tel:" + p.telephone : "#devis";

  // Remplace un texte même si la page arrive découpée en morceaux.
  let tampon = "";
  const remplacer = {
    text(t) {
      tampon += t.text;
      if (!t.lastInTextNode) return t.remove();
      t.replace(tampon.replaceAll("Appeler le " + TEL_DEMO, tel ? "Appeler le " + esc(tel) : "Demander un devis").replaceAll(TEL_DEMO, esc(tel || "votre numéro")).replaceAll("Plomberie Duval", nom), html);
      tampon = "";
    },
  };

  const plait = "https://wa.me/33771046189?text=" + encodeURIComponent(`Bonjour Abdel, j'ai vu la démo de site pour ${p.entreprise}. Elle me plaît, on peut en parler ?`);
  const suivi = apercu ? "<span>Aperçu : visite non comptée.</span>"
    : p.refuse ? "<span>Suivi refusé : vos visites ne sont pas enregistrées.</span>"
      : `<span>Il voit vos visites. <button type="button" data-refus>Refuser</button></span>`;
  const bandeau = `<aside class="prospect" aria-label="À propos de cette démonstration"${apercu || p.refuse ? "" : ` data-code="${esc(code)}"`}>
<p><b>Démo non officielle d'Abdel Ben,</b> contenus d'exemple.</p><p class="prospect-suivi">${suivi}</p>
<details><summary>Vos données</summary><p>Abdel Ben (<a href="https://abdelben.fr/">abdelben.fr</a>), créateur de sites internet, utilise vos coordonnées professionnelles pour vous proposer cette démonstration, au titre de son intérêt légitime. Origine : ${esc(p.source.toLowerCase())}. Si le suivi n'est pas refusé, la date de vos visites est enregistrée, sans cookie. Ces données sont hébergées chez Cloudflare, ne sont pas vendues et sont supprimées après 36 mois sans échange, au plus tard. Pour les consulter, les corriger, les faire effacer ou ne plus être contacté, répondez au message reçu. Vous pouvez aussi saisir la <a href="https://www.cnil.fr/">CNIL</a>.</p></details>
<div class="prospect-contact"><p>Cette démo vous plaît ?<a href="tel:+33771046189">07 71 04 61 89</a></p><a class="prospect-plait" href="${esc(plait)}" target="_blank" rel="noopener noreferrer">Ce site me plaît</a></div></aside>`;

  const besoins = ORDRE.filter((id) => p.services.includes(id)).slice(0, 4).map((id) => METIERS[id]).join(", ") || "dépannage, installation";

  const r = new HTMLRewriter()
    // En-tête du document et aperçu dans les messageries
    .on("title", texte(titre))
    .on('meta[name="description"], meta[property="og:description"], meta[name="twitter:description"]', attribut("content", resume))
    .on('meta[property="og:title"], meta[name="twitter:title"]', attribut("content", titre))
    .on('meta[property="og:site_name"]', attribut("content", p.entreprise))
    .on('link[rel="canonical"], meta[property="og:url"], script[type="application/ld+json"]', retirer)
    .on('meta[name="theme-color"]', attribut("content", "#0F2B38"))
    .on('link[href*="zilla"]', retirer) // police absente de cette version
    .on("head", { element(e) { e.append('<meta name="robots" content="noindex, nofollow"><link rel="stylesheet" href="prospect.css"><script src="prospect.js" defer></script>', html); } })
    .on(".barre-appel", retirer) // remplacée par la barre de contact du bandeau
    // Marque et menus : une seule page, les liens mènent à ses sections
    .on(".evitement", { element(e) { e.after(bandeau, html); } })
    .on(".logo", { element(e) { e.setAttribute("href", "#contenu"); e.setAttribute("aria-label", p.entreprise); e.setInnerContent(`<svg class="prospect-goutte" viewBox="0 0 16 22" aria-hidden="true"><path d="M8 0C8 0 0 9 0 14a8 8 0 0 0 16 0C16 9 8 0 8 0Z"/></svg><span class="prospect-nom">${nom}</span>`, html); } })
    .on(".nav", interieur('<a href="#services">Services</a><a href="#realisations">Réalisations</a><a href="#devis">Contact</a>'))
    .on(".panneau-liens", interieur('<li><a href="#services">Services</a></li><li><a href="#realisations">Réalisations</a></li><li><a href="#devis">Contact</a></li>'))
    .on(".panneau-pied p, .lien-fort, .hero .mentions, .hero .goutte, .confiance, .surtitre, #tarifs, #faq, #avis, .carte .etiquette, .carte-pied", retirer)
    .on('a[href^="tel:"]', attribut("href", lienTel))
    // Accueil
    .on(".hero-photo", interieur(photo("1676210134050-6f12c6898395", "Plombier posant une plaque de commande sur un mur carrelé", "(min-width:64rem) 50vw, 100vw", 'fetchpriority="high"')))
    .on(".hero h1", texte(`${p.activite} à\u00a0${p.ville}`))
    .on(".hero .sous-titre", texte(`${besoins[0].toUpperCase()}${besoins.slice(1)} : décrivez-nous votre besoin. ${p.entreprise} vous répond et prépare votre devis.`))
    .on(".bouton-double span:first-child", texte("Appeler"))
    // Services
    .on("#services h2", texte("Nos services"))
    .on("#services .tete-section > p", texte("Du robinet qui goutte à la pièce entière : le devis est établi avant de commencer."))
    .on(".cartes > .carte:nth-of-type(1) .carte-photo", interieur(photo("1620653713380-7a34b773fef8", "Main serrant un raccord au-dessus d'un chauffe-eau", "(min-width:40rem) 45vw, 30vw")))
    .on(".cartes > .carte:nth-of-type(2) .carte-corps > p", texte("Dépose de l'ancienne, pose, mise en service et réglages."))
    .on(".cartes > .carte:nth-of-type(4) .carte-corps > p", texte("Douche à la place de la baignoire, WC, lavabo, robinetterie."))
    .on(".cartes > .carte:nth-of-type(6) .carte-corps > p", texte("Nous localisons la fuite avant d'ouvrir un mur ou un sol."))
    .on("#depannage .tete-section > p", texte("À chaque étape, vous savez ce qui est fait et ce que cela coûte."))
    .on("#urgence .urgence-texte > p", texte("Fuite, plus d'eau chaude, WC bouché : appelez, nous vous disons quand nous pouvons passer."))
    // Photos : clairement des exemples. Le chauffe-eau et le plombier servent déjà plus haut.
    .on("#realisations h2", texte("Nos réalisations"))
    .on("#realisations .tete-section > p", texte("Photos d'exemple, à remplacer par celles de vos chantiers."))
    .on(".piste > li:nth-of-type(2), .piste > li:nth-of-type(6)", retirer)
    .on(".piste > li:nth-of-type(1) figcaption", texte("Douche de plain-pied"))
    .on(".piste > li:nth-of-type(3) figcaption", texte("Radiateur remplacé"))
    .on(".piste > li:nth-of-type(4) figcaption", texte("Salle de bain refaite"))
    .on(".piste > li:nth-of-type(5) figcaption", texte("Réseau d'eau refait"))
    // Coordonnées et devis
    .on("#zones h2", texte("Parlons de votre besoin"))
    .on("#zones .tete-section > p", texte(`Nous intervenons à ${p.ville} et dans les communes autour.`))
    .on("#zones .delais", interieur([
      tel && `<li><span>Téléphone</span><a class="tel" href="${lienTel}">${esc(tel)}</a></li>`, p.email && `<li><span>E-mail</span><b>${esc(p.email)}</b></li>`,
      `<li><span>Adresse</span><b>${adresse}</b></li>`,
    ].filter(Boolean).join("")))
    .on(".devis-intro", texte("Formulaire de démonstration : rien n'est envoyé ni enregistré."))
    .on(".mention-form.large", retirer)
    .on("form.devis noscript", retirer)
    .on(".confirmation h3", texte("Voilà ce que verra votre client"))
    .on(".confirmation > p:first-of-type", interieur('Démonstration : rien n\'a été envoyé. Sur votre vrai site, vous recevriez la demande de <span class="confirmation-nom"></span> (<span class="confirmation-tel"></span>).'))
    .on(".confirmation > p:nth-of-type(2)", retirer)
    // Pied de page
    .on(".pied-marque svg", { element(e) { e.replace(`<span class="prospect-nom">${nom}</span>`, html); } })
    .on(".pied-marque p", texte(`${p.activite} à ${p.ville}.`))
    .on(".pied-grille > div:nth-of-type(2) ul", interieur([
      tel && `<li><a class="tel" href="${lienTel}">${esc(tel)}</a></li>`, p.email && `<li>${esc(p.email)}</li>`,
      `<li>${adresse}</li>`,
    ].filter(Boolean).join("")))
    .on(".pied-grille > div:nth-of-type(3)", retirer)
    .on(".pied-grille nav ul", interieur('<li><a href="#services">Services</a></li><li><a href="#realisations">Réalisations</a></li><li><a href="#devis">Contact</a></li>'))
    .on(".pied-bas", interieur(`<span>Démonstration, site non officiel de ${nom}.</span><a href="${esc(plait)}" target="_blank" rel="noopener noreferrer">Ce site me plaît, écrire à Abdel Ben</a><a href="https://abdelben.fr/">Démo réalisée par Abdel Ben</a>`))
    .on("body", remplacer);

  if (!tel) r.on(".hero .bouton-double", retirer).on(".num-long", texte("Demander un devis")).on(".num-court", texte("Devis")); // pas de numéro : aucun bouton « Appeler »

  ORDRE.forEach((id, i) => {
    if (p.services.includes(id)) return;
    r.on(`.cartes > .carte:nth-of-type(${i + 1})`, retirer);
    r.on(`#f-intervention option:nth-of-type(${i + 3})`, retirer); // après « Choisir » et « Urgence »
  });

  const reponse = r.transform(page);
  reponse.headers.set("Cache-Control", "private, no-store");
  reponse.headers.set("X-Robots-Tag", "noindex, nofollow");
  reponse.headers.set("Referrer-Policy", "same-origin"); // le code du lien ne part pas vers les autres sites
  reponse.headers.delete("ETag");
  return reponse;
}
