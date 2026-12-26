/* Démo personnalisée : quand l'adresse contient ?prospect=CODE, la page d'accueil est servie avec les
   informations du prospect. Sans ce code, la démo Plomberie Duval est servie telle quelle.
   Les informations viennent du programme « prospection » (binding PROSPECTION), qui seul accède à la base.
   Rien n'est inventé : avis, notes, prix, ancienneté, garanties et délais de la démo sont retirés. */
const TEL_DEMO = "03 87 00 00 00";
const esc = (t) => String(t).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const lisible = (t) => (/^\+33\d{9}$/.test(t) ? ("0" + t.slice(3)).replace(/(\d\d)(?=\d)/g, "$1 ") : t);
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
<p><b>Démo préparée par Abdel Ben,</b> site non officiel.</p><p class="prospect-suivi">${suivi}</p>
<details><summary>Vos données</summary><p>Textes et photos d'exemple. Abdel Ben (<a href="https://abdelben.fr/">abdelben.fr</a>), créateur de sites internet, utilise vos coordonnées professionnelles pour vous proposer cette démonstration, au titre de son intérêt légitime. Origine : ${esc(p.source.toLowerCase())}. Si le suivi n'est pas refusé, la date de vos visites est enregistrée, sans cookie. Ces données sont hébergées chez Cloudflare, ne sont pas vendues et sont supprimées après 36 mois sans échange, au plus tard. Pour les consulter, les corriger, les faire effacer ou ne plus être contacté, répondez au message reçu. Vous pouvez aussi saisir la <a href="https://www.cnil.fr/">CNIL</a>.</p></details>
<div class="prospect-contact"><p>Cette démo vous plaît ?<a href="tel:+33771046189">07 71 04 61 89</a></p><a class="prospect-plait" href="${esc(plait)}" target="_blank" rel="noopener noreferrer">Ce site me plaît</a></div></aside>`;

  const r = new HTMLRewriter()
    // En-tête du document et aperçu dans les messageries
    .on("title", texte(titre))
    .on('meta[name="description"], meta[property="og:description"], meta[name="twitter:description"]', attribut("content", resume))
    .on('meta[property="og:title"], meta[name="twitter:title"]', attribut("content", titre))
    .on('meta[property="og:site_name"]', attribut("content", p.entreprise))
    .on('link[rel="canonical"], meta[property="og:url"], script[type="application/ld+json"]', retirer)
    .on("head", { element(e) { e.append('<meta name="robots" content="noindex, nofollow"><link rel="stylesheet" href="prospect.css"><script src="prospect.js" defer></script>', html); } })
    // Démo calme : sans ce script, les effets d'arrivée et de défilement de site.js ne partent pas
    .on("head script:not([src])", retirer)
    .on(".progression, .barre-appel", retirer)
    // Marque et menus : une seule page, les liens mènent à ses sections
    .on(".evitement", { element(e) { e.after(bandeau, html); } })
    .on(".logo", { element(e) { e.setAttribute("href", "#contenu"); e.setAttribute("aria-label", p.entreprise); e.setInnerContent(`<svg class="prospect-goutte" viewBox="0 0 16 22" aria-hidden="true"><path d="M8 0C8 0 0 9 0 14a8 8 0 0 0 16 0C16 9 8 0 8 0Z"/></svg><span class="prospect-nom">${nom}</span>`, html); } })
    .on(".nav", interieur('<a href="#services">Services</a><a href="#realisations">Réalisations</a><a href="#zones">Zone</a><a href="#devis">Contact</a>'))
    .on(".panneau-liens", interieur('<li><a href="#services">Services</a></li><li><a href="#realisations">Réalisations</a></li><li><a href="#zones">Zone</a></li><li><a href="#devis">Contact</a></li>'))
    .on(".panneau-pied p, .lien-fort, .hero .mentions, .confiance, #tarifs, #faq, .carte .etiquette, .carte .bouton-contour", retirer)
    .on('a[href^="tel:"]', attribut("href", lienTel))
    // Accueil
    .on(".hero h1", texte(`${p.entreprise}, votre ${p.activite.toLowerCase()} à ${p.ville}`))
    .on(".hero .sous-titre", texte("Expliquez-nous votre problème ou votre projet : nous vous répondons et préparons votre devis."))
    .on(".bouton-double span:first-child", texte("Appeler"))
    // Services
    .on("#services h2", texte("Nos services"))
    .on("#services .tete-section > p", texte("Textes d'exemple : chaque service peut être modifié, ajouté ou retiré."))
    .on(".carte-prix", interieur("Tarif<b>Sur devis</b>"))
    .on("#depannage .tete-section > p", texte("Un exemple de déroulé, à adapter à votre façon de travailler."))
    .on("#urgence .urgence-texte > p", texte("Fuite, plus d'eau chaude, WC bouché : appelez, nous vous disons quand nous pouvons passer."))
    // Photos et avis : clairement des exemples
    .on("#realisations h2", texte("Vos chantiers en photos"))
    .on("#realisations .tete-section > p", texte("Photos d'exemple, à remplacer par celles de vos chantiers."))
    .on("#realisations figcaption", texte("Photo d'exemple"))
    .on("#avis h2", texte("Vos avis clients"))
    .on("#avis .avis", retirer)
    .on("#avis .note-demo", texte("Vos vrais avis Google s'afficheront ici, avec votre accord."))
    // Zone et contact
    .on("#zones .tete-section > p", texte(`${p.ville} et les communes autour. La liste peut être complétée.`))
    .on("#zones .delais", interieur(`<li><b>${ville}</b></li>`))
    .on(".devis-intro", texte("Formulaire de démonstration : rien n'est envoyé ni enregistré."))
    .on(".mention-form.large", retirer)
    .on("form.devis noscript", retirer)
    .on(".confirmation h3", texte("Voilà ce que verra votre client"))
    .on(".confirmation > p:first-of-type", interieur('Démonstration : rien n\'a été envoyé. Sur votre vrai site, vous recevriez la demande de <span class="confirmation-nom"></span> (<span class="confirmation-tel"></span>).'))
    .on(".confirmation > p:nth-of-type(2)", retirer)
    // Pied de page
    .on(".pied-marque svg", { element(e) { e.replace(`<span class="prospect-nom">${nom}</span>`, html); } })
    .on(".pied-marque p", texte(`${p.activite} à ${p.ville}.`))
    .on(".pied-grille > div:nth-of-type(2) ul", interieur([
      tel && `<li><a class="tel" href="${lienTel}">${esc(tel)}</a></li>`, p.email && `<li>${esc(p.email)}</li>`,
      `<li>${esc([p.adresse, [p.cp, p.ville].filter(Boolean).join(" ")].filter(Boolean).join(", "))}</li>`,
    ].filter(Boolean).join("")))
    .on(".pied-grille > div:nth-of-type(3)", retirer)
    .on(".pied-grille nav ul", interieur('<li><a href="#services">Services</a></li><li><a href="#realisations">Réalisations</a></li><li><a href="#devis">Contact</a></li>'))
    .on(".pied-bas", interieur(`<span>Démonstration, site non officiel de ${nom}.</span><a href="${esc(plait)}" target="_blank" rel="noopener noreferrer">Ce site me plaît, écrire à Abdel Ben</a><a href="https://abdelben.fr/">Démo réalisée par Abdel Ben</a>`))
    .on("body", remplacer);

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
