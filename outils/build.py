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
SORTIES = {}                                           # fichier -> HTML, écrit à la fin


def remplir_jetons():
    """Remplace dans les textes de contenu.py les chiffres repris de SITE ({metz}, {prix_chaudiere}…)."""
    jetons = {"taux": SITE["tauxHoraire"], "metz": SITE["deplacement"]["metz"], "zone": SITE["deplacement"]["zone"], "rayon": SITE["geo"]["rayonKm"],
              "majoration": SITE["majoration"], "creation": SITE["creation"]}
    jetons.update({"prix_" + sv["id"].replace("-", "_"): prix_txt(sv["prix"]) for sv in SITE["services"] if sv["prix"] is not None})
    def r(v):
        if isinstance(v, str):
            for k, x in jetons.items():
                v = v.replace("{" + k + "}", str(x))
            if re.search(r"\{[a-z_]+\}", v):
                raise SystemExit("Jeton inconnu dans contenu.py : " + re.search(r"\{[a-z_]+\}", v).group(0))
            return v
        if isinstance(v, list): return [r(x) for x in v]
        if isinstance(v, tuple): return tuple(r(x) for x in v)
        if isinstance(v, dict): return {k: r(x) for k, x in v.items()}
        return v
    for nom in [n for n in vars(C) if n.isupper()]:
        setattr(C, nom, r(getattr(C, nom)))


def prix_txt(p):
    return "Sur devis" if p is None else f"{p:,}".replace(",", " ") + " €"


def apartir(p):
    return "Sur devis" if p is None else "À partir de " + prix_txt(p)


PHOTOS = set()                                         # (identifiant Unsplash, largeur) utilisés par les pages


def unsplash(pid, w):
    """Photo Unsplash servie par le site lui-même (images/), pour ne transmettre l'adresse IP
    des visiteurs à aucun tiers. Les fichiers manquants sont téléchargés une fois par telecharger_photos()."""
    PHOTOS.add((pid, w))
    return f"images/{pid}-{w}.webp"


def unsplash_absolu(pid, w):
    return f"{BASE}/{unsplash(pid, w)}"


def telecharger_photos():
    import urllib.request
    dossier = RACINE / "images"
    dossier.mkdir(exist_ok=True)
    for pid, w in sorted(PHOTOS):
        f = dossier / f"{pid}-{w}.webp"
        if f.exists():
            continue
        url = f"https://images.unsplash.com/{pid}?fm=webp&fit=crop&q=70&w={w}"
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "build-plomberie"}), timeout=30) as r:
            f.write_bytes(r.read())
        print("photo téléchargée :", f.name)


def image(pid, alt, sizes="100vw", lazy=True, prioritaire=False):
    """Image Unsplash responsive : dimensions réservées, chargement différé sauf pour le hero.
    Sur téléphone (moins de 48rem), 480 ou 800 px de large au plus, même sur un écran très dense."""
    mobile = ", ".join(f"{unsplash(pid, w)} {w}w" for w in (480, 800))
    grand = ", ".join(f"{unsplash(pid, w)} {w}w" for w in (480, 800, 1200, 1600))
    attrs = ' loading="lazy"' if lazy else ""
    if prioritaire:
        attrs += ' fetchpriority="high"'
    return (f'<picture><source media="(max-width: 47.99rem)" srcset="{mobile}" sizes="{sizes}">'
            f'<img src="{unsplash(pid, 800)}" srcset="{grand}" sizes="{sizes}" alt="{E(alt)}" '
            f'width="1600" height="1067" decoding="async"{attrs}></picture>')


def bouton_appel(texte=None, classe=""):
    t = texte or f"Appeler le {TEL}"
    return f'<a class="bouton bouton-appel{" " + classe if classe else ""}" href="{TEL_LIEN}">{E(t)}</a>'


def service(id_):
    return next(s for s in SITE["services"] if s["id"] == id_)


# Couleurs du logo : classes, la palette est dans style.css (:root).
# Seules exceptions, hors CSS par nature : theme-color et l'icône d'onglet, tirées de la même palette.
COULEUR_MARINE, COULEUR_ACCENT = "#14284B", "#FF6F61"
# Logo de la maquette V2 : le mot DUVAL tracé (couleur du texte), une goutte corail dans le U.
# Le SVG coupe ce qui dépasse de son cadre (overflow), d'où les tracés qui sortent en haut et en bas.
LOGO_SVG = ('<svg class="logo-mot" viewBox="0 0 180 40" aria-hidden="true" focusable="false">'
            '<g class="logo-trait" fill="none" stroke-width="8" stroke-linejoin="miter" stroke-miterlimit="10">'
            '<path d="M4 4H14A16 16 0 0 1 14 36H4Z"/><path d="M46 0V26A10 10 0 0 0 66 26V0"/><path d="M80.5 -4L98 36L115.5 -4"/>'
            '<path d="M112.5 44L130 4L147.5 44M120.8 25H139.2"/><path d="M160 0V36H180"/></g>'
            '<path class="logo-eau" d="M50 20H62V26A6 6 0 0 1 50 26Z"/></svg>')
GOUTTE_SVG = ('<svg class="goutte" viewBox="0 0 40 56" aria-hidden="true" focusable="false">'
              '<path d="M20 4c5.5 7.6 8.4 12 8.4 16.4a8.4 8.4 0 0 1-16.8 0C11.6 16 14.5 11.6 20 4z"/>'
              '<ellipse cx="20" cy="50" rx="18" ry="4.5"/><ellipse cx="20" cy="50" rx="11" ry="3"/></svg>')


# ---------- Petits titres au-dessus des titres de section (signature commune aux sites d'Abdel Ben) ----------
SURTITRES = {'Six métiers de la plomberie': 'Services', 'Comment se passe un dépannage': 'Méthode', 'Ce que vous payez': 'Tarifs', 'Une fuite en ce moment': 'Urgence', 'Chantiers récents': 'Réalisations', "Ce qu'en disent les clients": 'Avis clients', 'Où nous intervenons': 'Zones', 'Questions fréquentes': 'Questions', "Comment se passe l'intervention": 'Méthode', 'Nos autres services': 'Services', 'Communes voisines': 'Zones', 'Nous joindre': 'Contact', 'Qui sommes-nous': "L'entreprise", 'Nos engagements': 'Engagements', 'Demande de devis gratuit': 'Devis gratuit', 'Prix de départ': 'Tarifs', 'Les communes autour de Metz': 'Zones', 'À Metz, tous les quartiers': 'Metz', 'Nos services à': 'Services', 'Les prix indicatifs': 'Tarifs'}


def ajouter_surtitres(doc):
    debut, fin = doc.find("<main"), doc.find("</main>")
    if debut < 0 or fin < 0:
        return doc

    def remplacer(m):
        texte = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
        for cle, petit in SURTITRES.items():
            if texte.startswith(cle):
                return f'<div class="titre-bloc"><p class="surtitre" aria-hidden="true">{E(petit)}</p>{m.group(0)}</div>'
        return m.group(0)
    milieu = re.sub(r"<h2([^>]*)>(.*?)</h2>", remplacer, doc[debut:fin], flags=re.S)
    return doc[:debut] + milieu + doc[fin:]


# ---------- Éléments communs ----------
def entete(courant):
    def lien(href, texte, cle):
        cur = ' aria-current="page"' if cle == courant else ""
        return f'<a href="{href}"{cur}>{E(texte)}</a>'
    sous_services = "".join(f'<li><a href="{s["page"]}">{E(s["nom"])}</a></li>' for s in SITE["services"])
    sous_zones = "".join(f'<li><a href="{c["page"]}">Plombier à {E(c["nom"])}</a></li>' for c in SITE["communes"])
    # Menu de la maquette V2 : six liens, sans sous-menu (l'accueil passe par le logo)
    menu = ('<nav class="nav" aria-label="Menu principal">' + lien("services.html", "Services", "services") + lien("tarifs.html", "Tarifs", "tarifs")
            + lien("realisations.html", "Réalisations", "realisations") + lien("zones.html", "Zones", "zones")
            + lien("a-propos.html", "À propos", "a-propos") + lien("contact.html", "Contact", "contact") + "</nav>")
    acc_s = "".join(f'<li><a href="{s["page"]}">{E(s["nom"])}</a></li>' for s in SITE["services"])
    acc_z = "".join(f'<li><a href="{c["page"]}">{E(c["nom"])}</a></li>' for c in SITE["communes"])
    def plien(href, texte, cle):
        cur = ' aria-current="page"' if cle == courant else ""
        return f'<li><a href="{href}"{cur}>{E(texte)}</a></li>'
    panneau = f"""<div class="panneau" id="panneau" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="panneau-haut"><a class="logo" href="index.html" aria-label="{E(SITE["nom"])}, accueil">{LOGO_SVG}</a><button class="bouton-fermer" type="button">Fermer</button></div>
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
    return f"""<header class="entete">
  <a class="logo" href="index.html" aria-label="{E(SITE["nom"])}, accueil">{LOGO_SVG}</a>
  {menu}
  <div class="entete-actions"><a class="bouton bouton-appel" href="{TEL_LIEN}"><span class="num-court">Appeler</span><span class="num-long tel">{TEL}</span></a><button class="bouton bouton-clair bouton-menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="panneau"><span class="burger" aria-hidden="true"><i></i><i></i><i></i></span></button></div>
</header>
{panneau}"""


def pied():
    hor = "".join(f'<li>{E(h["libelle"])}, {h["ouverture"].replace(":", "h")} à {h["fermeture"].replace(":", "h")}</li>' for h in SITE["horaires"])
    a = SITE["adresse"]
    return f"""<footer class="pied">
  <div class="pied-contenu">
    <div class="pied-grille">
      <div class="pied-marque">{LOGO_SVG}<p>Plombier chauffagiste installé à Metz depuis {SITE["creation"]}. Dépannage, chauffage et salles de bain, à Metz et {SITE["geo"]["rayonKm"]} km autour.</p></div>
      <div><h2>Contact</h2><ul><li><a class="tel" href="{TEL_LIEN}">{TEL}</a></li><li>{E(SITE["email"])}</li><li>{E(a["rue"])}, {a["cp"]} {E(a["ville"])}</li></ul></div>
      <div><h2>Horaires du bureau</h2><ul>{hor}<li>{E(SITE["urgences"])}</li></ul></div>
      <nav aria-label="Le site"><h2>Le site</h2><ul><li><a href="services.html">Services</a></li><li><a href="tarifs.html">Tarifs</a></li><li><a href="realisations.html">Réalisations</a></li><li><a href="contact.html">Contact</a></li></ul></nav>
    </div>
    <div class="pied-bas"><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a><a href="cgv.html">CGV</a><span>SIRET {E(SITE["siret"])}</span><span>Site de démonstration, entreprise fictive.</span><a href="https://abdelben.fr/">Site réalisé par Abdel Ben</a></div>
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
  <p class="devis-intro">Réponse sous 2 h ouvrées. Pour une urgence, appelez le <a class="tel" href="{TEL_LIEN}">{TEL}</a>.</p>
  <form class="devis" method="post" novalidate>
    <div class="champs">
      {champ("nom", "Nom", "text", "name")}
      {champ("telephone", "Téléphone", "tel", "tel", ' inputmode="tel"')}
      <div class="champ"><label for="f-intervention">Type d'intervention</label><select id="f-intervention" name="intervention" required aria-describedby="e-intervention">{"".join(options)}</select><p class="erreur" id="e-intervention" data-erreur="intervention" hidden></p></div>
      {champ("cp", "Code postal", "text", "postal-code", ' inputmode="numeric" maxlength="10"')}
      <details class="precisions"><summary>Ajouter des précisions (e-mail, message)</summary><div class="champs">
      {champ("email", "E-mail", "email", "email", ' inputmode="email"', facult=True)}
      <div class="champ large"><label for="f-message">Votre demande <span class="facultatif">(facultatif)</span></label><textarea id="f-message" name="message" rows="3" maxlength="1500" aria-describedby="a-message"></textarea><p class="aide" id="a-message">N\'indiquez pas d\'informations sur votre santé.</p></div>
      </div></details>
      <div class="piege" aria-hidden="true"><label for="f-site_web">Ne pas remplir ce champ</label><input id="f-site_web" name="site_web" type="text" tabindex="-1" autocomplete="off"></div>
      <p class="mention-form large">Vos coordonnées servent seulement à traiter votre demande. Gardées 12 mois au plus, jamais vendues. <a href="confidentialite.html">Vos données et vos droits</a>.</p>
    </div>
    <button class="bouton bouton-bleu" type="submit" disabled>Envoyer ma demande</button>
    <noscript><p class="mention-form">Le formulaire a besoin de JavaScript. Appelez le <a class="tel" href="{TEL_LIEN}">{TEL}</a> ou écrivez à <a href="mailto:{E(SITE["email"])}">{E(SITE["email"])}</a>.</p></noscript>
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
        "url": BASE + "/", "image": unsplash_absolu("photo-1676210134188-4c05dd172f89", 1200), "priceRange": "€€",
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
    PAGES[fichier] = {"title": title, "description": description}
    doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
{canon}
<meta name="theme-color" content="{COULEUR_MARINE}">
<meta name="format-detection" content="telephone=no">{'<meta name="robots" content="noindex">' if fichier == "404.html" else ""}
<meta property="og:type" content="{"article" if fichier.startswith("blog-") else "website"}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{E(SITE["nom"])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{unsplash_absolu(og_image, 1200)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(description)}">
<meta name="twitter:image" content="{unsplash_absolu(og_image, 1200)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23{COULEUR_MARINE[1:]}'/%3E%3Cpath d='M16 5.5c4.6 6 7.4 9.4 7.4 13.1a7.4 7.4 0 0 1-14.8 0c0-3.7 2.8-7.1 7.4-13.1z' fill='%23{COULEUR_ACCENT[1:]}'/%3E%3C/svg%3E">
<link rel="preload" href="polices/public-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="polices/zilla-slab-600.woff2" as="font" type="font/woff2" crossorigin>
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
<div class="barre-appel">{bouton_appel("Appeler")}<a class="bouton bouton-contour" href="contact.html">Devis gratuit</a></div>
</body>
</html>
"""
    # une seule adresse pour l'accueil : « / » (Vercel redirige /index.html vers /)
    doc = doc.replace('href="index.html"', 'href="./"').replace(BASE + "/index.html", BASE + "/")
    SORTIES[fichier] = ajouter_surtitres(doc)                              # écrit seulement si tous les contrôles passent


# ---------- Blocs réutilisés ----------
def cartes_services(ids=None):
    out = []
    for s in SITE["services"]:
        if ids and s["id"] not in ids:
            continue
        prix = "Tarif<b>Sur devis</b>" if s["prix"] is None else f'À partir de<b>{prix_txt(s["prix"])}</b>'
        out.append(f"""<li class="carte">
  <div class="carte-photo">{image(s["photo"], s["alt"], "(min-width:64rem) 30vw, (min-width:40rem) 45vw, 100vw")}<span class="etiquette">{E(s["etiquette"])}</span></div>
  <div class="carte-corps"><h3>{E(s["nom"])}</h3><p>{E(s["court"])}</p><div class="carte-pied"><p class="carte-prix">{prix}</p>
  <a class="bouton bouton-contour" href="{s["page"]}">Voir plus<span class="visuellement-cache"> : {E(s["nom"])}</span></a></div></div>
</li>""")
    return f'<ul class="cartes">{"".join(out)}</ul>'


def bloc_urgence(titre="Besoin d'une intervention urgente ?", niveau="h3"):
    return f"""<div class="urgence-bloc">
  <div class="urgence-texte"><{niveau}>{E(titre)}</{niveau}><p>Fuite, plus d'eau chaude, WC bouché : un plombier décroche jour et nuit, vous donne un prix au téléphone et part avec les pièces. À Metz, il est chez vous en {SITE["confiance"]["delaiMetz"]} environ.</p></div>
  <div class="attente"><p class="attente-titre">En attendant le plombier</p><p>Fermez le robinet d'arrêt général, souvent sous l'évier ou près du compteur, et éloignez ce qui craint l'eau.</p>{bouton_appel()}</div>
</div>"""


def tableau_prix():
    lignes = "".join(f'<tr><th scope="row"><a href="{s["page"]}">{E(s["nom"])}</a></th><td>{"Sur devis" if s["prix"] is None else "dès " + prix_txt(s["prix"])}</td></tr>' for s in SITE["services"])
    d = SITE["deplacement"]
    lignes += f'<tr><th scope="row">Déplacement dépannage à Metz</th><td>{d["metz"]} €</td></tr><tr><th scope="row">Déplacement dépannage jusqu\'à {SITE["geo"]["rayonKm"]} km</th><td>{d["zone"]} €</td></tr><tr><th scope="row">Taux horaire de main-d\'œuvre</th><td>{SITE["tauxHoraire"]} € TTC</td></tr><tr><th scope="row">Déplacement pour un devis</th><td>Gratuit</td></tr><tr><th scope="row">Nuits, week-ends et jours fériés, sur la main-d\'œuvre</th><td>+{SITE["majoration"]} %</td></tr>'
    return f"""<table class="tableau-prix"><caption>Prix de départ TTC, main-d'œuvre comprise.</caption>
<thead><tr><th scope="col">Prestation</th><th scope="col">Prix</th></tr></thead><tbody>{lignes}</tbody></table>
<p class="mention-prix">TVA comprise. Devis écrit, détaillé et gratuit avant toute intervention, même en urgence. Dépannage payé après l'intervention.</p>"""


def galerie(sizes):
    """Chantiers réalisés (accueil et page Réalisations) : même balisage, seule la largeur d'image change."""
    return "".join(f'<li><figure><div class="vue">{image(r["photo"], r["alt"], sizes)}</div><figcaption><b>{E(r["titre"])}</b>{E(r["legende"])}</figcaption></figure></li>' for r in C.REALISATIONS)


def liste_delais():
    lignes = f'<li><b>Metz</b><span>{E(SITE["confiance"]["delaiMetz"])} environ</span></li>' + "".join(
        f'<li><a href="{c["page"]}"><b>{E(c["nom"])}</b><span>{E(c["delai"])}</span></a></li>' for c in SITE["communes"])
    return f'<ul class="delais">{lignes}</ul>'


ETAPES_DEPANNAGE = [
    ("Appel", "Vous décrivez la panne. On vous aide à couper l'eau et on annonce le prix du déplacement."),
    ("Diagnostic", "Sur place, le plombier trouve l'origine et vous remet un devis écrit avant de commencer."),
    ("Réparation", "Pièce remplacée, remise en eau et contrôle. On vous montre la pièce changée."),
    ("Facture", "Détaillée ligne par ligne, réglée sur place une fois le travail fait."),
]


# ---------- Accueil ----------
def accueil():
    conf = SITE["confiance"]
    real = galerie("(min-width:64rem) 31vw, (min-width:40rem) 46vw, 82vw")
    avis = "".join(f'<li><figure><div class="etoiles" role="img" aria-label="5 étoiles sur 5">★★★★★</div><blockquote>« {E(a["texte"])} »</blockquote><figcaption>{E(a["auteur"])}</figcaption></figure></li>' for a in C.AVIS)
    parcours = "".join(f'<li><span class="raccord" aria-hidden="true">{i}</span><div><h3>{E(t)}</h3><p>{E(x)}</p></div></li>' for i, (t, x) in enumerate(ETAPES_DEPANNAGE, 1))
    corps = f"""<section class="hero">
  <div class="hero-photo">{image("photo-1676210134188-4c05dd172f89", "Plombier resserrant un siphon sous un évier", "100vw", lazy=False, prioritaire=True)}</div>
  <div class="conteneur">
    {GOUTTE_SVG}
    <h1>Plombier chauffagiste à Metz, dépannage 24h/24 · 7j/7</h1>
    <p class="sous-titre">Intervention en 1 h environ à Metz, devis gratuit avant chaque travail, artisan assuré en décennale.<span class="suite"> Un plombier décroche, vous donne un prix et vient avec les pièces.</span></p>
    <div class="actions"><a class="bouton bouton-appel bouton-double" href="{TEL_LIEN}"><span>Appel d'urgence</span><span class="tel">{TEL}</span></a><a class="bouton bouton-clair" href="#devis">Devis gratuit</a></div>
    <ul class="mentions"><li>Devis écrit et gratuit</li><li>Dépannage payé après l'intervention</li><li>Garantie décennale</li></ul>
  </div>
</section>

<section class="confiance" aria-label="En bref">
  <div class="conteneur">
    <ul>
      <li><b>{conf["note"]}/{conf["noteSur"]}</b><span>note moyenne des clients</span></li>
      <li><b class="compteur">{ANS} ans</b><span>d'expérience à Metz</span></li>
      <li><b>{conf["delaiMetz"]}</b><span>délai moyen à Metz</span></li>
      <li><b class="compteur">{conf["garantie"]}</b><span>garantie décennale</span></li>
    </ul>
    <p class="note-demo">Valeurs de démonstration, à remplacer par les vôtres.</p>
  </div>
</section>

<section class="section" id="services">
  <div class="conteneur">
    <div class="tete-section deux-colonnes"><h2>Six métiers de la plomberie et du chauffage</h2><p>Les prix affichés sont des prix de départ TTC. Le montant exact figure sur le devis, que vous signez avant le début des travaux.</p></div>
    {cartes_services()}
  </div>
</section>

<section class="section fond-clair" id="depannage">
  <div class="conteneur">
    <div class="tete-section"><h2>Comment se passe un dépannage</h2><p>Quatre étapes. Le prix est annoncé avant chaque intervention.</p></div>
    <ol class="parcours">{parcours}</ol>
  </div>
</section>

<section class="section" id="tarifs">
  <div class="conteneur frais">
    <div class="tete-section"><h2>Ce que vous payez, avant de commencer</h2><p>Les prix de départ comprennent la main-d'œuvre et la TVA. Le déplacement est annoncé au téléphone. Pour un chantier, le devis détaille tout avant de commencer.</p>
      <a class="lien-fort" href="tarifs.html">Tous les tarifs et conditions</a></div>
    <div>{tableau_prix()}</div>
  </div>
</section>

<section class="section fond-marine section-urgence" id="urgence">
  <div class="conteneur">{bloc_urgence("Une fuite en ce moment ?", "h2")}</div>
</section>

<section class="section carrousel" id="realisations" aria-label="Réalisations">
  <div class="conteneur">
    <div class="carrousel-tete"><div class="tete-section deux-colonnes"><h2>Chantiers récents autour de Metz</h2><p>Douches, chauffe-eau, radiateurs et réseaux refaits autour de Metz, avec la durée de chaque chantier.</p></div>
      <div class="carrousel-boutons"><button class="carrousel-prec" type="button">Précédent</button><button class="carrousel-suiv" type="button">Suivant</button></div></div>
    <ul class="piste" tabindex="0" aria-label="Photos de chantiers, faites défiler horizontalement">{real}</ul>
    <a class="lien-fort" href="realisations.html">Voir toutes les réalisations</a>
  </div>
</section>

<section class="section fond-clair" id="avis">
  <div class="conteneur">
    <div class="tete-section"><h2>Ce qu'en disent les clients</h2></div>
    <ul class="avis">{avis}</ul>
    <p class="note-demo">Démo : avis fictifs écrits pour la démonstration, à remplacer par de vrais avis Google avant toute mise en ligne. Publier de faux avis est interdit.</p>
  </div>
</section>

<section class="section" id="zones">
  <div class="conteneur duo">
    <div><div class="tete-section"><h2>Où nous intervenons</h2><p>Metz et {SITE["geo"]["rayonKm"]} km autour, avec le délai moyen pour une urgence. Chaque commune a sa page. Si la vôtre n'y figure pas, appelez : nous vous disons tout de suite si nous pouvons venir.</p></div>
      {liste_delais()}
      <a class="lien-fort" href="zones.html">Toutes les zones d'intervention</a></div>
    {formulaire()}
  </div>
</section>

<section class="section fond-clair" id="faq">
  <div class="conteneur">
    <div class="tete-section"><h2>Questions fréquentes</h2></div>
    {faq_html(C.FAQ_ACCUEIL)}
  </div>
</section>"""
    page("index.html", "Plombier chauffagiste à Metz – Dépannage 24h/24 | Duval",
         f"Plombier chauffagiste à Metz : dépannage 24h/24, intervention en 1 h, devis gratuit. Fuite, chaudière, débouchage, salle de bain. {TEL}.",
         corps, courant="accueil", jsonld=[jsonld_faq(C.FAQ_ACCUEIL)], devis_ici=True)



# ---------- Pages intérieures ----------
def tete_page(fil, h1, chapo="", photo=None, alt="", actions=True, extra=""):
    ph = f'<div class="tete-photo">{image(photo, alt, "100vw", lazy=False, prioritaire=True)}</div>' if photo else ""
    act = (f'<div class="actions">{bouton_appel()}<a class="bouton bouton-clair" href="#devis">Devis gratuit</a></div>' if actions == "devis"
           else f'<div class="actions">{bouton_appel()}</div>' if actions else "")
    return f"""<section class="tete-page{" avec-photo" if photo else ""}">{ph}
  <div class="conteneur">{fil_ariane(fil)}<h1>{E(h1)}</h1>{f'<p class="chapo">{E(chapo)}</p>' if chapo else ""}{extra}{act}</div>
</section>"""


def section_devis(choix=None, titre="Demande de devis gratuit"):
    return f"""<section class="section fond-clair" id="contact">
  <div class="conteneur devis-zone">{formulaire(titre, choix)}<div><h2>Nous joindre</h2>{coordonnees()}</div></div>
</section>"""


def page_services():
    fil = [("Accueil", "index.html"), ("Services", "")]
    corps = tete_page(fil, "Plomberie, chauffage et salles de bain à Metz", "Du dépannage de nuit à la salle de bain neuve, voici ce que nous faisons, et à partir de quel prix. Chaque service a sa page détaillée.") + f"""
<section class="section"><div class="conteneur">{cartes_services()}{bloc_urgence()}</div></section>
<section class="section fond-clair"><div class="conteneur etroit"><div class="tete-section"><h2>Prix de départ</h2><p>Prix TTC, main-d'œuvre comprise. Le montant exact est écrit sur le devis, et vous le signez avant qu'on commence.</p></div>{tableau_prix()}<a class="lien-fort" href="tarifs.html">Conditions et majorations</a></div></section>"""
    page("services.html", "Services de plomberie et chauffage à Metz | Duval",
         "Dépannage de fuite, chaudière, entretien, salle de bain, débouchage et recherche de fuite à Metz : nos services et leurs prix de départ TTC.",
         corps, courant="services", fil=fil)


def page_service(s):
    t = C.SERVICES[s["id"]]
    fil = [("Accueil", "index.html"), ("Services", "services.html"), (s["nom"], "")]
    etapes = "".join(f"<li><b>{E(a)}</b> : {E(b)}</li>" for a, b in t["etapes"])
    voisins = "".join(f'<li><a href="{v["page"]}">{E(v["nom"])}</a></li>' for v in SITE["services"] if v["id"] != s["id"])
    communes = "".join(f'<li><a href="{c["page"]}">Plombier à {E(c["nom"])}</a></li>' for c in SITE["communes"])
    d = SITE["deplacement"]
    prix = f'<p class="prix-depart">{E(apartir(s["prix"]))}{" TTC" if s["prix"] else ""}</p>'
    corps = tete_page(fil, t["h1"], t["chapo"], s["photo"], s["alt"], actions="devis") + f"""
<section class="section"><div class="conteneur mise-en-page">
  <article class="texte-long">
    <h2>Le problème</h2>{"".join(f"<p>{E(x)}</p>" for x in t["probleme"])}
    <h2>Notre solution</h2>{"".join(f"<p>{E(x)}</p>" for x in t["solution"])}
    <h2>Comment se passe l'intervention</h2><ol class="etapes">{etapes}</ol>
    <h2>Durée</h2><p>{E(t["duree"])}</p>
    <h2>Prix</h2><div class="encadre">{prix}<p>Main-d'œuvre comprise, TVA comprise. Déplacement pour un dépannage : {d["metz"]} € à Metz, {d["zone"]} € jusqu'à {SITE["geo"]["rayonKm"]} km ; gratuit pour un devis. Dépannage payé après l'intervention.</p></div>
    <h2>Questions fréquentes</h2>{faq_html(t["faq"])}
  </article>
  <aside class="colonne-cote">
    <div class="urgence-bloc"><div><h3>Une urgence ?</h3><p>Un plombier décroche 24h/24.</p></div><div><a class="gros-numero tel" href="{TEL_LIEN}">{TEL}</a></div></div>
    <nav aria-label="Autres services"><h2>Nos autres services</h2><ul class="liens-voisins">{voisins}</ul></nav>
    <nav aria-label="Communes"><h2>Où nous intervenons</h2><ul class="liens-voisins">{communes}</ul></nav>
  </aside>
</div></section>
{section_devis(s["id"])}"""
    ld_service = {"@context": "https://schema.org", "@type": "Service", "name": s["nom"], "serviceType": s["nom"], "description": t["description"],
                  "provider": {"@id": BASE + "/#entreprise"}, "areaServed": [{"@type": "City", "name": "Metz"}] + [{"@type": "City", "name": c["nom"]} for c in SITE["communes"]], "url": BASE + "/" + s["page"]}
    if s["prix"]:
        ld_service["offers"] = {"@type": "Offer", "priceCurrency": "EUR", "price": str(s["prix"]), "priceSpecification": {"@type": "PriceSpecification", "minPrice": s["prix"], "priceCurrency": "EUR", "valueAddedTaxIncluded": True}}
    page(s["page"], t["title"], t["description"], corps, courant="services", fil=fil, jsonld=[ld_service, jsonld_faq(t["faq"])], devis_ici=True, og_image=s["photo"])


def page_zones():
    fil = [("Accueil", "index.html"), ("Zones", "")]
    cartes = "".join(f'<li><a href="{c["page"]}">{E(c["nom"])} <span>{c["cp"]} · {E(c["delai"])}</span></a></li>' for c in SITE["communes"])
    corps = tete_page(fil, "Où intervenons-nous ? Metz et 30 km autour", "Notre atelier est à Metz. Nous intervenons dans toute la ville et dans un rayon de 30 km, de Thionville au nord à Ars-sur-Moselle au sud-ouest.") + f"""
<section class="section"><div class="conteneur">
  <div class="tete-section"><h2>À Metz, tous les quartiers</h2><p>Centre, Nouvelle Ville, Sablon, Queuleu, Borny, Devant-les-Ponts, Magny, Bellecroix… En urgence, un plombier est chez vous en une heure environ. Le déplacement pour un dépannage est facturé {SITE["deplacement"]["metz"]} €.</p></div>
  <div class="tete-section marge-haut"><h2>Les communes autour de Metz</h2><p>Chaque commune a sa page, avec le délai habituel d'intervention. Déplacement pour un dépannage : {SITE["deplacement"]["zone"]} €. Gratuit pour un devis.</p></div>
  <ul class="communes">{cartes}</ul>
  <p class="note-demo">Votre commune n'est pas dans la liste ? Appelez le <a class="tel" href="{TEL_LIEN}">{TEL}</a> : on vous dit tout de suite si on peut venir.</p>
  {bloc_urgence()}
</div></section>"""
    page("zones.html", "Zones d'intervention autour de Metz | Plomberie Duval",
         "Plombier à Metz et dans 30 km autour : Montigny-lès-Metz, Woippy, Marly, Longeville, Ars-sur-Moselle, Maizières, Hagondange, Thionville.",
         corps, courant="zones", fil=fil)


def page_commune(c):
    t = C.COMMUNES[c["page"]]
    fil = [("Accueil", "index.html"), ("Zones", "zones.html"), (c["nom"], "")]
    serv = "".join(f'<li><a href="{s["page"]}">{E(s["nom"])} <span>{E(apartir(s["prix"]))}</span></a></li>' for s in SITE["services"])
    autres = "".join(f'<li><a href="{x["page"]}">Plombier à {E(x["nom"])}</a></li>' for x in SITE["communes"] if x["page"] != c["page"])
    extra = f'<p class="chapo">Code postal {c["cp"]} · délai d\'intervention en urgence : {E(c["delai"])} · déplacement dépannage {SITE["deplacement"]["zone"]} €</p>'
    corps = tete_page(fil, t["h1"], extra=extra, actions=True) + f"""
<section class="section"><div class="conteneur mise-en-page">
  <article class="texte-long">{"".join(f"<p>{E(x)}</p>" for x in t["texte"])}
    <h2>Nos services à {E(c["nom"])}</h2>
    <ul class="communes communes-une">{serv}</ul>
    <div class="encadre"><p><b>Pour un devis</b> (chaudière, salle de bain, réseau d'eau), le déplacement est gratuit. Remplissez le <a href="contact.html#devis">formulaire de devis</a> ou appelez le <a class="tel" href="{TEL_LIEN}">{TEL}</a>.</p></div>
  </article>
  <aside class="colonne-cote">
    <div class="urgence-bloc"><div><h3>Urgence à {E(c["nom"])} ?</h3><p>Sur place en {E(c["delai"])}, 24h/24.</p></div><div><a class="gros-numero tel" href="{TEL_LIEN}">{TEL}</a></div></div>
    <nav aria-label="Autres communes"><h2>Communes voisines</h2><ul class="liens-voisins">{autres}<li><a href="zones.html">Toutes les zones</a></li></ul></nav>
  </aside>
</div></section>"""
    page(c["page"], t["title"], t["description"], corps, courant="zones", fil=fil)


def page_tarifs():
    fil = [("Accueil", "index.html"), ("Tarifs", "")]
    d = SITE["deplacement"]
    corps = tete_page(fil, "Nos prix, annoncés avant chaque intervention", "Des prix de départ TTC, main-d'œuvre comprise. Avant toute intervention, même en urgence, vous signez un devis écrit et détaillé.") + f"""
<section class="section"><div class="conteneur etroit">{tableau_prix()}</div></section>
<section class="section fond-clair"><div class="conteneur texte-long">
  <h2>Ce qui est compris, et ce qui ne l'est pas</h2>
  <ul><li>La main-d'œuvre et la TVA sont comprises dans les prix de départ.</li><li>Le déplacement pour un dépannage est facturé à part : {d["metz"]} € à Metz, {d["zone"]} € jusqu'à {SITE["geo"]["rayonKm"]} km.</li><li>Le déplacement pour établir un devis est gratuit.</li><li>Les pièces au-delà des petites fournitures courantes sont annoncées avant d'être posées.</li></ul>
  <h2>Nuits, week-ends et jours fériés</h2><p>Nous prenons les urgences 24h/24 et 7j/7. En dehors des horaires du bureau, la main-d'œuvre est majorée de 50 %. La majoration est annoncée au téléphone, avant le départ du plombier, puis écrite sur le devis que vous signez avant l'intervention.</p>
  <h2>Paiement</h2><p>Dépannage : paiement après intervention, par carte bancaire, virement, chèque ou espèces. Chantier : 30 % à la commande et le solde à la réception des travaux. Le détail figure dans nos <a href="cgv.html">conditions générales de vente</a>.</p>
  <p>Pour un prix adapté à votre situation, <a href="contact.html#devis">demandez un devis gratuit</a> ou consultez la page de chaque <a href="services.html">service</a>.</p>
</div></section>"""
    page("tarifs.html", "Tarifs plombier à Metz, prix TTC annoncés | Duval",
         "Tarifs de Plomberie Duval à Metz : prix de départ TTC des dépannages et travaux, déplacement, majorations, dépannage payé après intervention.",
         corps, courant="tarifs", fil=fil)


def page_realisations():
    fil = [("Accueil", "index.html"), ("Réalisations", "")]
    items = galerie("(min-width:64rem) 31vw, (min-width:40rem) 46vw, 100vw")
    corps = tete_page(fil, "Chantiers récents autour de Metz", "Quelques travaux réalisés à Metz et dans les communes voisines, avec la durée du chantier.") + f"""
<section class="section"><div class="conteneur"><ul class="galerie">{items}</ul>
<p class="note-demo">Photos d'illustration Unsplash, à remplacer par les vrais chantiers (dossier images/).</p>
<p class="marge-haut">Un projet similaire ? Voyez nos pages <a href="salle-de-bain-metz.html">salle de bain</a> et <a href="chaudiere-metz.html">chaudière</a>, ou <a href="contact.html#devis">demandez un devis</a>.</p></div></section>"""
    page("realisations.html", "Réalisations : chantiers de plomberie à Metz | Duval",
         "Douches de plain-pied, chauffe-eau, radiateurs, réseaux d'eau refaits : quelques chantiers de Plomberie Duval à Metz et alentour.",
         corps, courant="realisations", fil=fil)


def page_a_propos():
    fil = [("Accueil", "index.html"), ("À propos", "")]
    corps = tete_page(fil, f"Une entreprise de plomberie de Metz, depuis {SITE['creation']}", "Une petite équipe, un atelier en ville, et des prix écrits avant de commencer.") + f"""
<section class="section"><div class="conteneur apropos">
  <div class="apropos-photo">{image("photo-1676210134188-4c05dd172f89", "Plombier resserrant un siphon sous un évier", "(min-width:64rem) 45vw, 100vw")}</div>
  <div class="apropos-texte"><h2>Qui sommes-nous</h2>{"".join(f"<p>{E(x)}</p>" for x in C.A_PROPOS)}</div>
</div></section>
<section class="section fond-clair"><div class="conteneur"><div class="tete-section"><h2>Nos engagements</h2></div>
  <ul class="engagements engagements-grille">
    <li><h3>Rapidité</h3><p>À Metz, un plombier est chez vous en une heure environ pour une urgence, de jour comme de nuit.</p></li>
    <li><h3>Devis écrit</h3><p>Pièces, heures, déplacement et TVA sur chaque ligne. Le prix ne change pas sans votre accord.</p></li>
    <li><h3>Travaux garantis</h3><p>Garantie décennale sur les installations, deux ans sur les équipements posés.</p></li>
  </ul>
  <p class="note-demo">Entreprise fictive : aucune certification ni distinction n'est revendiquée sur ce site de démonstration.</p></div></section>
<section class="section fond-marine"><div class="conteneur"><div class="tete-section"><h2>Où nous intervenons</h2><p>Metz et {SITE["geo"]["rayonKm"]} km autour. Retrouvez le délai de chaque commune sur sa page.</p></div>
  <ul class="communes">{"".join(f'<li><a href="{c["page"]}">{E(c["nom"])} <span>{E(c["delai"])}</span></a></li>' for c in SITE["communes"])}</ul></div></section>"""
    page("a-propos.html", f"À propos : artisan plombier à Metz depuis {SITE['creation']} | Duval",
         f"Plomberie Duval, entreprise de plomberie et de chauffage à Metz depuis {SITE['creation']} : la même équipe pour le devis et le chantier, des prix écrits.",
         corps, courant="a-propos", fil=fil)


def page_contact():
    fil = [("Accueil", "index.html"), ("Contact", "")]
    corps = tete_page(fil, "Contact et demande de devis gratuit", "Le plus rapide : appelez, 24h/24. Sinon, laissez vos coordonnées, on vous rappelle dans les deux heures ouvrées.") + section_devis()
    page("contact.html", "Contact et devis gratuit, plombier à Metz | Duval",
         f"Contactez Plomberie Duval à Metz : {TEL}, 24h/24. Formulaire de devis gratuit, horaires, adresse et WhatsApp.",
         corps, courant="contact", fil=fil, devis_ici=True)


def page_mentions():
    fil = [("Accueil", "index.html"), ("Mentions légales", "")]
    sec = "".join(f"<h2>{E(t)}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps) for t, ps in C.MENTIONS)
    corps = tete_page(fil, "Mentions légales", actions=False) + f"""
<section class="section"><div class="conteneur texte-long">{sec}
<p>Voir aussi la <a href="confidentialite.html">politique de confidentialité</a> et les <a href="cgv.html">conditions générales de vente</a>.</p></div></section>"""
    page("mentions-legales.html", "Mentions légales | Plomberie Duval",
         "Mentions légales du site Plomberie Duval (démonstration) : éditeur, hébergeur, assurance, médiation, crédits.",
         corps, fil=fil)


def page_confidentialite():
    fil = [("Accueil", "index.html"), ("Politique de confidentialité", "")]
    sec = "".join(f"<h2>{E(t)}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps) for t, ps in C.CONFIDENTIALITE)
    corps = tete_page(fil, "Politique de confidentialité", "Quelles données nous recevons, pourquoi, combien de temps, et comment exercer vos droits.", actions=False) + f"""
<section class="section"><div class="conteneur texte-long">{sec}
<p>Voir aussi les <a href="mentions-legales.html">mentions légales</a>.</p></div></section>"""
    page("confidentialite.html", "Politique de confidentialité | Plomberie Duval",
         "Données du formulaire de devis de Plomberie Duval : finalité, base légale, durée de conservation, destinataires, absence de cookies, vos droits.",
         corps, fil=fil)


def page_cgv():
    fil = [("Accueil", "index.html"), ("Conditions générales de vente", "")]
    sec = "".join(f"<h2>{E(t)}</h2>" + "".join(f"<p>{E(x)}</p>" for x in ([p] if isinstance(p, str) else p)) for t, p in C.CGV)
    corps = tete_page(fil, "Conditions générales de vente", "Devis, prix, paiement, rétractation et garanties : les règles qui s'appliquent à nos interventions.", actions=False) + f"""
<section class="section"><div class="conteneur texte-long">{sec}<p>Questions ? Consultez nos <a href="tarifs.html">tarifs</a> ou <a href="contact.html">contactez-nous</a>.</p></div></section>"""
    page("cgv.html", "Conditions générales de vente | Plomberie Duval",
         "Conditions générales de vente de Plomberie Duval : devis gratuit, prix TTC, majorations, paiement du dépannage après intervention, rétractation, garanties.",
         corps, fil=fil)


def date_fr(iso):
    mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    a, m, j = map(int, iso.split("-"))
    return f"{j} {mois[m - 1]} {a}"


def page_blog():
    fil = [("Accueil", "index.html"), ("Conseils", "")]
    cartes = "".join(f"""<li class="carte"><div class="carte-photo">{image(a["photo"], a["alt"], "(min-width:64rem) 30vw, (min-width:40rem) 45vw, 100vw")}<span class="etiquette">Conseil</span></div>
  <div class="carte-corps"><h2 class="titre-carte">{E(a["h1"])}</h2><p>{E(a["resume"])}</p><p class="carte-prix carte-date"><time datetime="{a["date"]}">{date_fr(a["date"])}</time></p><a class="bouton bouton-bleu" href="{a["page"]}">Lire l'article<span class="visuellement-cache"> : {E(a["h1"])}</span></a></div></li>""" for a in C.BLOG)
    corps = tete_page(fil, "Conseils de plombier, pour les petits et gros soucis", "Fuite, chaudière, débouchage : ce qu'il faut savoir avant d'appeler, avec des prix indicatifs.", actions=False) + f"""
<section class="section"><div class="conteneur"><ul class="cartes">{cartes}</ul></div></section>"""
    page("blog.html", "Conseils plomberie et chauffage | Plomberie Duval Metz",
         "Conseils de plombier : que faire en cas de fuite d'eau, quand changer sa chaudière, combien coûte un débouchage. Prix indicatifs.",
         corps, courant="blog", fil=fil)


def page_article(a):
    fil = [("Accueil", "index.html"), ("Conseils", "blog.html"), (a["h1"], "")]
    s = service(a["service"])
    blocs = []
    for titre, ps in a["sections"]:
        if titre:
            blocs.append(f"<h2>{E(titre)}</h2>")
        blocs += [f"<p>{E(p)}</p>" for p in ps]
        if titre == "Les prix indicatifs" and a.get("tableau"):
            lignes = "".join(f'<tr><th scope="row">{E(x)}</th><td>{E(y)}</td></tr>' for x, y in a["tableau"])
            blocs.append(f'<table class="tableau-prix marge-haut"><thead><tr><th scope="col">Débouchage</th><th scope="col">Prix indicatif TTC</th></tr></thead><tbody>{lignes}</tbody></table>')
    extra = f'<p class="article-meta">Publié le <time datetime="{a["date"]}">{date_fr(a["date"])}</time> par {E(SITE["nom"])}</p>'
    corps = tete_page(fil, a["h1"], photo=a["photo"], alt=a["alt"], actions=False, extra=extra) + f"""
<section class="section"><div class="conteneur mise-en-page">
  <article class="texte-long">{"".join(blocs)}
    <div class="encadre"><p><b>Besoin d'un plombier ?</b> Voir notre page <a href="{s["page"]}">{E(s["nom"].lower())}</a>, appeler le <a class="tel" href="{TEL_LIEN}">{TEL}</a> ou <a href="contact.html#devis">demander un devis gratuit</a>.</p></div>
  </article>
  <aside class="colonne-cote"><nav aria-label="Autres articles"><h2>Autres conseils</h2><ul class="liens-voisins">{"".join(f'<li><a href="{b["page"]}">{E(b["h1"])}</a></li>' for b in C.BLOG if b["page"] != a["page"])}</ul></nav></aside>
</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["description"], "datePublished": a["date"], "dateModified": a["date"],
          "image": unsplash_absolu(a["photo"], 1200), "author": {"@type": "Organization", "name": SITE["nom"]}, "publisher": {"@id": BASE + "/#entreprise"}, "mainEntityOfPage": BASE + "/" + a["page"], "inLanguage": "fr-FR"}
    page(a["page"], a["title"], a["description"], corps, courant="blog", fil=fil, jsonld=[ld], og_image=a["photo"])


def page_404():
    corps = tete_page([("Accueil", "index.html"), ("Page introuvable", "")], "Page introuvable",
                      "Cette adresse ne mène à aucune page. Elle a peut-être changé. Revenez à l'accueil ou appelez-nous.")
    page("404.html", "Page introuvable | Plomberie Duval",
         "Cette page n'existe pas ou plus. Revenez à l'accueil de Plomberie Duval ou appelez-nous.", corps)


def toutes_les_pages():
    page_services()
    for s_ in SITE["services"]:
        page_service(s_)
    page_zones()
    for c in SITE["communes"]:
        page_commune(c)
    page_tarifs()
    page_realisations()
    page_a_propos()
    page_contact()
    page_mentions()
    page_confidentialite()
    page_cgv()
    page_blog()
    for a in C.BLOG:
        page_article(a)
    page_404()


ETAPES = [accueil, toutes_les_pages]

def sitemap_robots():
    """Génère sitemap.xml et robots.txt avec l'adresse BASE (SITE.siteWeb, ou l'adresse d'exemple tant qu'il est vide)."""
    jour = datetime.date.today().isoformat()
    urls = "".join(f"  <url><loc>{BASE}/{'' if f == 'index.html' else f}</loc><lastmod>{jour}</lastmod></url>\n" for f in PAGES if f != "404.html")
    with open(RACINE / "sitemap.xml", "w", encoding="utf-8") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(RACINE / "robots.txt", "w", encoding="utf-8") as fh:
        fh.write(f"User-agent: *\nAllow: /\nDisallow: /archive/\nDisallow: /outils/\n\nSitemap: {BASE}/sitemap.xml\n")


def controles():
    """Titres et descriptions uniques ; empreinte du script inline autorisée par la CSP de vercel.json."""
    import base64, hashlib
    csp = next(h["value"] for h in json.loads((RACINE / "vercel.json").read_text(encoding="utf-8"))["headers"][0]["headers"]
               if h["key"] == "Content-Security-Policy")
    for f, doc in SORTIES.items():
        for script in re.findall(r"<script>(.*?)</script>", doc, re.S):
            emp = "sha256-" + base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode()
            assert f"'{emp}'" in csp, (f"{f} : le script inline a changé ; mettez '{emp}' dans script-src de vercel.json, "
                                       "sinon le navigateur le bloque et les animations ne démarrent plus")
    for cle in ("title", "description"):
        vus = {}
        for f, v in PAGES.items():
            assert v[cle] not in vus, f"{cle} en double : {f} et {vus[v[cle]]}"
            vus[v[cle]] = f


if __name__ == "__main__":
    remplir_jetons()
    for f in ETAPES:
        f()
    controles()
    # page 404 : servie à n'importe quelle adresse, donc liens depuis la racine
    SORTIES["404.html"] = re.sub(r'((?:href|src)=")(?!https?:|/|#|data:|tel:|mailto:)(?:\./)?', r"\1/", SORTIES["404.html"])
    SORTIES["404.html"] = re.sub(r'srcset="[^"]*"', lambda m: re.sub(r'(["\s,])(images/)', r"\1/\2", m[0]), SORTIES["404.html"])
    telecharger_photos()
    for fichier, doc in SORTIES.items():
        (RACINE / fichier).write_text(doc, encoding="utf-8")
    sitemap_robots()
    print(f"{len(PAGES)} page(s) générée(s) : {', '.join(PAGES)}")
