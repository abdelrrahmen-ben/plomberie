#!/usr/bin/env python3
"""Génère toutes les pages du site Plomberie Duval.

Usage : python3 outils/build.py   (depuis n'importe quel dossier)

Les données (téléphone, horaires, services, prix, communes…) viennent de l'objet SITE dans site.js :
c'est la seule source. Les textes longs (pages services, communes, blog…) sont dans outils/contenu.py.
Les fichiers HTML générés sont écrits à la racine du dépôt et conservés dans git.
"""
import datetime
import html
import json
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils"))
import contenu as C  # noqa: E402


# ---------- Lecture de SITE dans site.js ----------
def lire_site():
    js = (RACINE / "site.js").read_text(encoding="utf-8")
    bloc = re.search(r"/\*SITE-DEBUT\*/(.*?)/\*SITE-FIN\*/", js, re.S).group(1)
    sans_commentaires = "\n".join(l for l in bloc.splitlines() if not l.strip().startswith("//"))
    return json.loads(sans_commentaires)


SITE = lire_site()
ANNEE = datetime.date.today().year
ANS = ANNEE - SITE["creation"]
TEL = SITE["telephone"]
TEL_LIEN = "tel:" + SITE["telephoneLien"]
ADRESSE_EXEMPLE = "https://plomberie-duval.example"   # utilisée tant que SITE.siteWeb est vide
BASE = SITE["siteWeb"].rstrip("/") or ADRESSE_EXEMPLE
E = lambda s: html.escape(str(s), quote=True)          # échappement HTML
PAGES = {}                                             # fichier -> {title, description, h1}


def prix_txt(p):
    return "Sur devis" if p is None else f"{p:,}".replace(",", " ") + " €"


def apartir(p):
    return "Sur devis" if p is None else "À partir de " + prix_txt(p)


def unsplash(pid, w):
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&q=70&w={w}"


def image(pid, alt, sizes="100vw", lazy=True, prioritaire=False):
    """Image Unsplash responsive : srcset, dimensions réservées, chargement différé sauf pour le hero."""
    srcset = ", ".join(f"{unsplash(pid, w)} {w}w" for w in (480, 800, 1200, 1600))
    attrs = ' loading="lazy"' if lazy else ""
    if prioritaire:
        attrs += ' fetchpriority="high"'
    return (f'<img src="{unsplash(pid, 1200)}" srcset="{srcset}" sizes="{sizes}" alt="{E(alt)}" '
            f'width="1600" height="1067" decoding="async"{attrs}>')


def bouton_appel(texte=None, classe="", pulse=False):
    t = texte or f"Appeler le {TEL}"
    return f'<a class="bouton bouton-appel{" pulse" if pulse else ""} {classe}" href="{TEL_LIEN}">{E(t)}</a>'


def service(id_):
    return next(s for s in SITE["services"] if s["id"] == id_)


LOGO_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect width="32" height="32" rx="8" fill="#0B4F8A"/>'
            '<path d="M16 5.5c4.6 6 7.4 9.4 7.4 13.1a7.4 7.4 0 0 1-14.8 0c0-3.7 2.8-7.1 7.4-13.1z" fill="#fff"/>'
            '<path d="M12.2 19.4a3.9 3.9 0 0 0 3.8 3.4" stroke="#19A7CE" stroke-width="2" fill="none" stroke-linecap="round"/></svg>')


def logo(classe=""):
    return f'<a class="logo {classe}" href="index.html">{LOGO_SVG}<span>{E(SITE["nom"])}</span></a>'


# ---------- Éléments communs ----------
def entete(courant):
    def lien(href, texte, cle):
        cur = ' aria-current="page"' if cle == courant else ""
        return f'<a href="{href}"{cur}>{E(texte)}</a>'
    sous_services = "".join(f'<li><a href="{s["page"]}">{E(s["nom"])}</a></li>' for s in SITE["services"])
    sous_zones = "".join(f'<li><a href="{c["page"]}">Plombier à {E(c["nom"])}</a></li>' for c in SITE["communes"])
    menu = f"""<nav class="menu" aria-label="Navigation principale"><ul>
  <li>{lien("index.html", "Accueil", "accueil")}</li>
  <li class="a-sous">{lien("services.html", "Services", "services")}<ul class="sous">{sous_services}<li><a class="sous-tout" href="services.html">Tous les services</a></li></ul></li>
  <li class="a-sous">{lien("zones.html", "Zones", "zones")}<ul class="sous">{sous_zones}<li><a class="sous-tout" href="zones.html">Toutes les zones</a></li></ul></li>
  <li>{lien("tarifs.html", "Tarifs", "tarifs")}</li>
  <li>{lien("realisations.html", "Réalisations", "realisations")}</li>
  <li>{lien("a-propos.html", "À propos", "a-propos")}</li>
  <li>{lien("contact.html", "Contact", "contact")}</li>
</ul></nav>"""
    acc_s = "".join(f'<li><a href="{s["page"]}">{E(s["nom"])}</a></li>' for s in SITE["services"])
    acc_z = "".join(f'<li><a href="{c["page"]}">{E(c["nom"])}</a></li>' for c in SITE["communes"])
    def plien(href, texte, cle):
        cur = ' aria-current="page"' if cle == courant else ""
        return f'<li><a href="{href}"{cur}>{E(texte)}</a></li>'
    panneau = f"""<div class="panneau" id="panneau" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="panneau-haut">{logo()}<button class="bouton-fermer" type="button">Fermer</button></div>
  <ul class="panneau-liens">
    {plien("index.html", "Accueil", "accueil")}
    <li><button class="accordeon-bouton" type="button" aria-expanded="false" aria-controls="acc-services">Services</button>
      <div class="accordeon" id="acc-services"><ul>{acc_s}<li><a href="services.html">Tous les services</a></li></ul></div></li>
    <li><button class="accordeon-bouton" type="button" aria-expanded="false" aria-controls="acc-zones">Zones</button>
      <div class="accordeon" id="acc-zones"><ul>{acc_z}<li><a href="zones.html">Toutes les zones</a></li></ul></div></li>
    {plien("tarifs.html", "Tarifs", "tarifs")}
    {plien("realisations.html", "Réalisations", "realisations")}
    {plien("a-propos.html", "À propos", "a-propos")}
    {plien("blog.html", "Conseils", "blog")}
    {plien("contact.html", "Contact", "contact")}
  </ul>
  <div class="panneau-pied">{bouton_appel()}<p>{E(SITE["urgences"])}.</p></div>
</div>"""
    bandeau = f"""<div class="bandeau-haut"><div class="conteneur">
  <p><span class="urgence-txt">Urgence 24h/24 · 7j/7</span> · <a class="tel" href="{TEL_LIEN}">{TEL}</a></p>
  <p><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
  <p class="a-droite"><span class="statut" data-statut hidden></span><span>Metz et {SITE["geo"]["rayonKm"]} km autour</span></p>
</div></div>"""
    return f"""{bandeau}
<header class="entete">
  <div class="conteneur entete-ligne">
    {logo()}
    {menu}
    <a class="bouton bouton-appel entete-urgence" href="{TEL_LIEN}"><span class="mot-urgence">Appel d'urgence</span> {TEL}</a>
    <a class="bouton bouton-appel entete-appeler" href="{TEL_LIEN}">Appeler</a>
    <button class="bouton-menu" type="button" aria-expanded="false" aria-controls="panneau">Menu</button>
  </div>
</header>
{panneau}"""


def pied():
    serv = "".join(f'<li><a href="{s["page"]}">{E(s["nom"])}</a></li>' for s in SITE["services"])
    zon = "".join(f'<li><a href="{c["page"]}">Plombier à {E(c["nom"])}</a></li>' for c in SITE["communes"])
    hor = "".join(f'<dt>{E(h["libelle"])}</dt><dd>{h["ouverture"].replace(":", "h")} – {h["fermeture"].replace(":", "h")}</dd>' for h in SITE["horaires"])
    a = SITE["adresse"]
    return f"""<footer class="pied">
  <div class="conteneur">
    <div class="pied-grille">
      <div>{logo()}<p>Plombier chauffagiste installé à Metz depuis {SITE["creation"]}. Dépannage, chauffage et salles de bain, à Metz et {SITE["geo"]["rayonKm"]} km autour.</p>
        <p style="margin-top:1rem"><a class="numero-pied tel" href="{TEL_LIEN}">{TEL}</a><br><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
        <p style="margin-top:.75rem">{E(a["rue"])}, {a["cp"]} {E(a["ville"])}</p></div>
      <nav aria-label="Services"><h2>Services</h2><ul>{serv}</ul></nav>
      <nav aria-label="Zones d'intervention"><h2>Zones</h2><ul>{zon}</ul></nav>
      <div><h2>Contact et horaires</h2><dl class="horaires">{hor}</dl><p style="margin-top:.5rem">{E(SITE["urgences"])}.</p>
        <ul class="liens" style="margin-top:1rem"><li><a href="contact.html">Contact et devis</a></li><li><a href="tarifs.html">Tarifs</a></li><li><a href="blog.html">Conseils</a></li></ul></div>
    </div>
    <div class="pied-bas"><a href="mentions-legales.html">Mentions légales</a><a href="mentions-legales.html#confidentialite">Confidentialité</a><a href="cgv.html">CGV</a><span>SIRET {E(SITE["siret"])}</span><span>Site de démonstration – entreprise fictive. Photos d'illustration Unsplash.</span></div>
  </div>
</footer>"""


def fil_ariane(fil):
    if not fil:
        return ""
    items = []
    for i, (nom, href) in enumerate(fil):
        if i == len(fil) - 1:
            items.append(f'<li aria-current="page">{E(nom)}</li>')
        else:
            items.append(f'<li><a href="{href}">{E(nom)}</a></li>')
    return f'<nav class="fil" aria-label="Fil d\'Ariane"><ol>{"".join(items)}</ol></nav>'


def formulaire(titre="Demande de devis gratuit", choix=None):
    options = ['<option value="">Choisir dans la liste</option>', '<option>Urgence : fuite ou panne</option>']
    for s in SITE["services"]:
        sel = " selected" if choix == s["id"] else ""
        options.append(f'<option{sel}>{E(s["nom"])}</option>')
    options.append("<option>Autre demande</option>")
    def champ(nom, label, typ, auto, extra="", large=False, facult=False):
        f = ' <span class="facultatif">(facultatif)</span>' if facult else ""
        req = "" if facult else " required"
        return (f'<div class="champ{" large" if large else ""}"><label for="f-{nom}">{label}{f}</label>'
                f'<input id="f-{nom}" name="{nom}" type="{typ}" autocomplete="{auto}"{req}{extra} aria-describedby="e-{nom}">'
                f'<p class="erreur" id="e-{nom}" data-erreur="{nom}" hidden></p></div>')
    return f"""<div class="panneau-devis" id="devis">
  <h3>{E(titre)}</h3>
  <p style="margin-top:.4rem;color:var(--doux)">Réponse sous 2 h ouvrées. Pour une urgence, appelez le <a class="tel" href="{TEL_LIEN}">{TEL}</a>.</p>
  <form class="devis" novalidate>
    <div class="champs">
      {champ("nom", "Nom", "text", "name")}
      {champ("telephone", "Téléphone", "tel", "tel", ' inputmode="tel"')}
      {champ("email", "E-mail", "email", "email", facult=True)}
      {champ("cp", "Code postal", "text", "postal-code", ' inputmode="numeric" maxlength="10"')}
      <div class="champ large"><label for="f-intervention">Type d'intervention</label><select id="f-intervention" name="intervention" required aria-describedby="e-intervention">{"".join(options)}</select><p class="erreur" id="e-intervention" data-erreur="intervention" hidden></p></div>
      <div class="champ large"><label for="f-message">Votre demande <span class="facultatif">(facultatif)</span></label><textarea id="f-message" name="message" rows="3" maxlength="1500"></textarea></div>
      <div class="piege" aria-hidden="true"><label for="f-site_web">Ne pas remplir ce champ</label><input id="f-site_web" name="site_web" type="text" tabindex="-1" autocomplete="off"></div>
      <div class="champ large"><label class="accord" for="f-consentement"><input id="f-consentement" name="consentement" type="checkbox" required aria-describedby="e-consentement"><span>J'accepte que ces informations servent à me recontacter pour ma demande. <a href="mentions-legales.html#confidentialite">Politique de confidentialité</a></span></label><p class="erreur" id="e-consentement" data-erreur="consentement" hidden></p></div>
    </div>
    <button class="bouton bouton-bleu" type="submit">Envoyer ma demande</button>
    <p class="form-message" role="alert" hidden></p>
  </form>
  <div class="confirmation" role="status" tabindex="-1" hidden>
    <h3>Demande envoyée</h3>
    <p>Merci <span class="confirmation-nom"></span>. On vous rappelle au <span class="confirmation-tel"></span> dans les deux heures pendant nos horaires d'ouverture.</p>
    <p>L'eau coule ou vous n'avez plus de chauffage ? N'attendez pas : {bouton_appel()}</p>
  </div>
</div>"""


def coordonnees():
    hor = "".join(f'<dt>{E(h["libelle"])}</dt><dd>{h["ouverture"].replace(":", "h")} – {h["fermeture"].replace(":", "h")}</dd>' for h in SITE["horaires"])
    a = SITE["adresse"]
    return f"""<dl class="coordonnees">
  <dt>Téléphone, 24h/24</dt><dd><a class="gros-numero tel" href="{TEL_LIEN}">{TEL}</a><br><span class="statut" data-statut hidden></span></dd>
  <dt>E-mail</dt><dd><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></dd>
  <dt>Horaires du bureau</dt><dd><dl class="horaires">{hor}</dl>{E(SITE["urgences"])}.</dd>
  <dt>Adresse</dt><dd>{E(a["rue"])}, {a["cp"]} {E(a["ville"])}</dd>
  <dt>WhatsApp</dt><dd><a href="https://wa.me/{SITE["whatsapp"]}?text=Bonjour%2C%20j%27ai%20besoin%20d%27un%20plombier.%20Voici%20mon%20probl%C3%A8me%20%3A%20" rel="noopener">Écrire sur WhatsApp</a></dd>
</dl>"""


def faq_html(questions):
    return '<div class="faq">' + "".join(
        f"<details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in questions) + "</div>"


def jsonld_entreprise():
    a = SITE["adresse"]
    jours = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday", 0: "Sunday"}
    d = {
        "@context": "https://schema.org", "@type": ["Plumber", "LocalBusiness"], "@id": BASE + "/#entreprise",
        "name": SITE["nom"], "description": f"Plombier chauffagiste à Metz et {SITE['geo']['rayonKm']} km autour : dépannage 24h/24, chaudière, salle de bain.",
        "telephone": SITE["telephoneLien"], "email": SITE["email"], "foundingDate": str(SITE["creation"]),
        "url": BASE + "/", "image": unsplash("photo-1676210134188-4c05dd172f89", 1200), "priceRange": "€€",
        "address": {"@type": "PostalAddress", "streetAddress": a["rue"], "postalCode": a["cp"], "addressLocality": a["ville"], "addressRegion": a["region"], "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": SITE["geo"]["lat"], "longitude": SITE["geo"]["lng"]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": [jours[j] for j in h["jours"]], "opens": h["ouverture"], "closes": h["fermeture"]} for h in SITE["horaires"]],
        "areaServed": [{"@type": "City", "name": "Metz"}] + [{"@type": "City", "name": c["nom"]} for c in SITE["communes"]],
    }
    conf = SITE["confiance"]
    if conf.get("noteDansSchema") and conf.get("nombreAvis"):
        # démo : uniquement si SITE.confiance l'autorise, avec de vrais avis
        d["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": conf["note"].replace(",", "."), "bestRating": conf["noteSur"], "reviewCount": conf["nombreAvis"]}
    return d


def jsonld_fil(fil, fichier):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": nom, "item": BASE + "/" + (href if href else fichier)} for i, (nom, href) in enumerate(fil)]}


def jsonld_faq(questions):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in questions]}


# ---------- Gabarit de page ----------
def page(fichier, title, description, corps, courant="", fil=None, jsonld=(), devis_ici=False, og_image="photo-1676210134188-4c05dd172f89"):
    assert len(title) <= 60, f"title trop long ({len(title)}) : {title}"
    assert len(description) <= 155, f"description trop longue ({len(description)}) : {fichier}"
    url = BASE + "/" + ("" if fichier == "index.html" else fichier)
    canon = f'<link rel="canonical" href="{url}">'
    if not SITE["siteWeb"]:
        canon = f"<!-- Canonical à activer quand SITE.siteWeb sera renseigné : {canon} -->"
    blocs = [jsonld_entreprise()] + list(jsonld)
    if fil:
        blocs.append(jsonld_fil(fil, fichier))
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocs)
    devis_href = "#devis" if devis_ici else "contact.html#devis"
    PAGES[fichier] = {"title": title, "description": description}
    doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
{canon}
<meta name="theme-color" content="#0B4F8A">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="{"article" if fichier.startswith("blog-") else "website"}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{E(SITE["nom"])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{unsplash(og_image, 1200)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(description)}">
<meta name="twitter:image" content="{unsplash(og_image, 1200)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230B4F8A'/%3E%3Cpath d='M16 5.5c4.6 6 7.4 9.4 7.4 13.1a7.4 7.4 0 0 1-14.8 0c0-3.7 2.8-7.1 7.4-13.1z' fill='%23fff'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap">
<link rel="stylesheet" href="style.css">
<script>/* Animations seulement si le visiteur ne demande pas moins de mouvement. Sans JavaScript, tout reste visible. */
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) document.documentElement.classList.add("js-anime");</script>
<script src="site.js" defer></script>
{ld}
</head>
<body>
<a class="evitement" href="#contenu">Aller au contenu</a>
{entete(courant)}
<main id="contenu" tabindex="-1">
{corps}
</main>
{pied()}
<a class="bouton bouton-appel pastille-appel" href="{TEL_LIEN}">Appeler maintenant · {TEL}</a>
<div class="barre-bas"><a class="bouton bouton-appel" href="{TEL_LIEN}">Appeler</a><a class="bouton bouton-bleu" href="{devis_href}">Devis gratuit</a></div>
<button class="retour-haut" type="button">Haut de page</button>
</body>
</html>
"""
    (RACINE / fichier).write_text(doc, encoding="utf-8")


# ---------- Blocs réutilisés ----------
def cartes_services(ids=None):
    out = []
    for s in SITE["services"]:
        if ids and s["id"] not in ids:
            continue
        prix = "Sur devis" if s["prix"] is None else f'À partir de <b>{prix_txt(s["prix"])}</b>'
        out.append(f"""<li class="carte revele">
  <div class="carte-photo">{image(s["photo"], s["alt"], "(min-width:64rem) 30vw, (min-width:40rem) 45vw, 100vw")}<span class="etiquette">{E(s["etiquette"])}</span></div>
  <div class="carte-corps"><h3>{E(s["nom"])}</h3><p>{E(s["court"])}</p><p class="carte-prix">{prix}</p>
  <a class="bouton bouton-bleu" href="{s["page"]}">Voir plus<span class="visuellement-cache"> : {E(s["nom"])}</span></a></div>
</li>""")
    return f'<ul class="cartes">{"".join(out)}</ul>'


def bloc_urgence(titre="Besoin d'une intervention urgente ?"):
    return f"""<div class="urgence-bloc revele">
  <div><span class="trait-jaune" aria-hidden="true"></span><h3>{E(titre)}</h3><p>Fuite, plus d'eau chaude, WC bouché : un plombier décroche jour et nuit, vous donne un prix au téléphone et part avec les pièces. À Metz, il est chez vous en {SITE["confiance"]["delaiMetz"]} environ.</p></div>
  <div><a class="gros-numero tel" href="{TEL_LIEN}">{TEL}</a><div style="margin-top:1rem">{bouton_appel("Appeler maintenant", pulse=True)}</div></div>
</div>"""


def tableau_prix():
    lignes = "".join(f'<tr><th scope="row"><a href="{s["page"]}">{E(s["nom"])}</a></th><td>{"Sur devis" if s["prix"] is None else "dès " + prix_txt(s["prix"])}</td></tr>' for s in SITE["services"])
    d = SITE["deplacement"]
    lignes += f'<tr><th scope="row">Déplacement dépannage à Metz</th><td>{d["metz"]} €</td></tr><tr><th scope="row">Déplacement dépannage jusqu\'à {SITE["geo"]["rayonKm"]} km</th><td>{d["zone"]} €</td></tr><tr><th scope="row">Déplacement pour un devis</th><td>Gratuit</td></tr>'
    return f"""<table class="tableau-prix"><caption>Prix de départ TTC, main-d'œuvre comprise.</caption>
<thead><tr><th scope="col">Prestation</th><th scope="col">Prix</th></tr></thead><tbody>{lignes}</tbody></table>
<p class="mention-prix">TVA comprise, devis gratuit, paiement après intervention.</p>"""


def galerie_items():
    return C.REALISATIONS


def liste_communes():
    return '<ul class="communes">' + "".join(
        f'<li><a href="{c["page"]}">{E(c["nom"])} <span>{c["cp"]} · {E(c["delai"])}</span></a></li>' for c in SITE["communes"]) + "</ul>"


# ---------- Accueil ----------
def accueil():
    conf = SITE["confiance"]
    real = "".join(f'<li><figure><div class="vue">{image(r["photo"], r["alt"], "(min-width:64rem) 31vw, (min-width:40rem) 46vw, 82vw")}</div><figcaption><b>{E(r["titre"])}</b>{E(r["legende"])}</figcaption></figure></li>' for r in C.REALISATIONS)
    avis = "".join(f'<li class="revele"><figure><div class="etoiles" role="img" aria-label="5 étoiles sur 5">★★★★★</div><blockquote>« {E(a["texte"])} »</blockquote><figcaption>{E(a["auteur"])}</figcaption></figure></li>' for a in C.AVIS)
    corps = f"""<section class="hero">
  <div class="hero-photo">{image("photo-1676210134188-4c05dd172f89", "Plombier resserrant un siphon sous un évier", "100vw", lazy=False, prioritaire=True)}</div>
  <div class="conteneur">
    <h1>Plombier chauffagiste à Metz, dépannage 24h/24 · 7j/7</h1>
    <p class="sous-titre">Intervention en 1 h environ à Metz, devis gratuit avant chaque travail, artisan assuré en décennale. Un plombier décroche, vous donne un prix et vient avec les pièces.</p>
    <div class="actions"><a class="bouton bouton-appel bouton-double pulse" href="{TEL_LIEN}"><span>Appel d'urgence</span><span class="tel">{TEL}</span></a><a class="bouton bouton-blanc" href="#devis">Devis gratuit</a></div>
    <ul class="mentions"><li>Devis écrit et gratuit</li><li>Paiement après intervention</li><li>Garantie décennale</li></ul>
  </div>
</section>

<section class="confiance fond-bleu" aria-label="En bref">
  <div class="conteneur">
    <ul>
      <li><b>{conf["note"]}/{conf["noteSur"]}</b><span>note moyenne des clients</span></li>
      <li><b>{ANS} ans</b><span>d'expérience à Metz</span></li>
      <li><b>{conf["delaiMetz"]}</b><span>délai moyen à Metz</span></li>
      <li><b>{conf["garantie"]}</b><span>garantie décennale</span></li>
    </ul>
    <p class="note-demo">Valeurs de démonstration, à remplacer par les vôtres.</p>
  </div>
</section>

<section class="section" id="services">
  <div class="conteneur">
    <div class="tete-section"><h2>Nos services de plomberie et de chauffage</h2><p>Six métiers, un seul interlocuteur. Les prix affichés sont des prix de départ TTC : le montant exact figure sur le devis, que vous signez avant qu'on commence.</p></div>
    {cartes_services()}
    {bloc_urgence()}
  </div>
</section>

<section class="section fond-clair" id="a-propos">
  <div class="conteneur apropos">
    <div class="apropos-photo revele">{image("photo-1676210134050-6f12c6898395", "Plombier posant une plaque de commande de WC suspendu", "(min-width:64rem) 45vw, 100vw")}</div>
    <div class="apropos-texte revele">
      <h2>Un artisan de Metz, depuis {SITE["creation"]}</h2>
      <p>{E(C.HISTOIRE)}</p>
      <ul class="engagements">
        <li><h3>Rapidité</h3><p>À Metz, un plombier est chez vous en une heure environ pour une urgence, de jour comme de nuit.</p></li>
        <li><h3>Devis écrit</h3><p>Pièces, heures, déplacement et TVA sur chaque ligne. Le prix ne change pas sans votre accord.</p></li>
        <li><h3>Travaux garantis</h3><p>Garantie décennale sur les installations, deux ans sur les équipements posés.</p></li>
      </ul>
      <a class="lien-fort" href="a-propos.html">Découvrir l'entreprise</a>
    </div>
  </div>
</section>

<section class="section carrousel" id="realisations" aria-label="Réalisations">
  <div class="conteneur">
    <div class="carrousel-tete"><div class="tete-section"><h2>Chantiers récents autour de Metz</h2><p>Douches, chauffe-eau, radiateurs, réseaux refaits : quelques travaux avec leur durée.</p></div>
      <div class="carrousel-boutons"><button class="carrousel-prec" type="button">Précédent</button><button class="carrousel-suiv" type="button">Suivant</button></div></div>
    <ul class="piste" tabindex="0" aria-label="Photos de chantiers, faites défiler horizontalement">{real}</ul>
    <a class="lien-fort" href="realisations.html">Voir toutes les réalisations</a>
  </div>
</section>

<section class="section fond-marine" aria-labelledby="t-chiffres">
  <div class="conteneur">
    <div class="tete-section"><h2 id="t-chiffres">Plomberie Duval en chiffres</h2></div>
    <ul class="chiffres">
      <li class="revele"><b class="compteur">{SITE["creation"]}</b><span>année de création de l'entreprise</span></li>
      <li class="revele"><b class="compteur">{SITE["geo"]["rayonKm"]} km</b><span>autour de Metz, jusqu'à Thionville</span></li>
      <li class="revele"><b class="compteur">{len(SITE["communes"]) + 1} communes</b><span>avec une page et un délai annoncé</span></li>
      <li class="revele"><b class="compteur">{conf["garantie"]}</b><span>de garantie décennale sur les installations</span></li>
    </ul>
  </div>
</section>

<section class="section" id="tarifs">
  <div class="conteneur etroit">
    <div class="tete-section"><h2>Tarifs de départ</h2><p>Les prix les plus demandés. Pour un chantier, le devis détaille tout avant de commencer.</p></div>
    {tableau_prix()}
    <a class="lien-fort" href="tarifs.html">Tous les tarifs et conditions</a>
  </div>
</section>

<section class="section fond-marine" id="avis">
  <div class="conteneur">
    <div class="tete-section"><h2>Ce qu'en disent les clients</h2></div>
    <ul class="avis">{avis}</ul>
    <p class="note-demo">Avis fictifs écrits pour la démonstration, à remplacer par de vrais avis Google avant toute mise en ligne : publier de faux avis est interdit.</p>
  </div>
</section>

<section class="section fond-clair" id="zones">
  <div class="conteneur">
    <div class="tete-section"><h2>Zones d'intervention</h2><p>Metz et {SITE["geo"]["rayonKm"]} km autour. Chaque commune a sa page avec le délai habituel. Votre commune n'y est pas ? Appelez, on vous dit tout de suite si on peut venir.</p></div>
    {liste_communes()}
    <a class="lien-fort" href="zones.html">Toutes les zones d'intervention</a>
  </div>
</section>

<section class="section" id="faq">
  <div class="conteneur">
    <div class="tete-section"><h2>Questions fréquentes</h2></div>
    {faq_html(C.FAQ_ACCUEIL)}
  </div>
</section>

<section class="section fond-clair" id="contact">
  <div class="conteneur devis-zone">
    {formulaire()}
    <div><h2>Nous joindre</h2><div style="margin-top:1.5rem">{coordonnees()}</div></div>
  </div>
</section>"""
    page("index.html", "Plombier chauffagiste à Metz – Dépannage 24h/24 | Duval",
         f"Plombier chauffagiste à Metz : dépannage 24h/24, intervention en 1 h, devis gratuit. Fuite, chaudière, débouchage, salle de bain. {TEL}.",
         corps, courant="accueil", jsonld=[jsonld_faq(C.FAQ_ACCUEIL)], devis_ici=True)


ETAPES = [accueil]

if __name__ == "__main__":
    for f in ETAPES:
        f()
    print(f"{len(PAGES)} page(s) générée(s) : {', '.join(PAGES)}")
