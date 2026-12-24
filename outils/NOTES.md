# Notes de construction

Choix faits sans poser de question, quand le brief laissait un point ouvert. Le plus simple a été retenu à chaque fois.

## Corrections après la revue de code (13 décembre 2026)
- Menu du téléphone fermé = `display:none` (avant, il était seulement poussé hors de l'écran et restait atteignable au clavier).
- Formulaire de devis : il n'attend plus son animation, et les blocs dépassés pendant un saut vers une ancre s'affichent aussitôt au lieu de bloquer la file.
- Chiffres de `contenu.py` (déplacement, rayon, majoration, année, prix de départ) écrits en jetons `{metz}`, `{prix_chaudiere}`… et remplis depuis `site.js` : un tarif changé dans `site.js` change partout.
- Sans JavaScript, le bouton d'envoi reste désactivé et un message donne le téléphone et l'e-mail ; le formulaire est en `post` (rien dans l'adresse).
- `siteWeb` = https://plomberie-puce.vercel.app (sitemap, robots, partage, JSON-LD) ; liens vers l'accueil en `./` et redirection `/index.html` → `/` dans `vercel.json`.
- `build.py` écrit les pages seulement après tous les contrôles ; il s'arrête si le script inline ne correspond plus à l'empreinte de la CSP, en donnant la nouvelle valeur.
- Envoi du formulaire abandonné après 15 s sans réponse ; code inutilisé retiré (`liste_communes`, `HISTOIRE`), galerie de chantiers factorisée.

## Sécurité et conformité (13 décembre 2026)
Rapport complet dans `SECURITE-CONFORMITE.md` (fichier local, non publié).

**Fait**
- Polices Barlow hébergées dans `polices/` (licence OFL) et photos Unsplash servies depuis `images/` : aucune requête vers un tiers. `build.py` télécharge une seule fois les photos manquantes.
- `vercel.json` : CSP stricte (aucun domaine tiers ; le petit script inline de `<head>` est autorisé par son empreinte sha256), nosniff, Referrer-Policy, Permissions-Policy, X-Frame-Options, COOP. **Si ce script inline change, recalculer l'empreinte**, sinon les animations ne démarrent plus.
- `.vercelignore` : `outils/`, `design-system/`, `archive/`, `maquette/`, `captures/` et les `.md` ne sont plus servis. `.gitignore` : `.env*`, `archive/`, le rapport.
- Formulaire : la case « J'accepte » obligatoire est remplacée par une mention d'information, car la base légale est la demande du visiteur. Avertissement santé sous le message.
- Nouvelle page `confidentialite.html` ; mentions légales complétées ; CGV : devis écrit avant toute intervention (arrêté du 24/01/2017), formulaire de rétractation, garanties légales, réclamations, droit applicable ; ligne « taux horaire » sur les tarifs.
- Les étoiles des avis (3,5:1) restent : c'est un symbole graphique avec un libellé, au-dessus du seuil de 3:1.

**À compléter avant un usage réel** : RNE et TVA, responsable de publication, téléphone de Vercel, assureur décennal, médiateur, taux horaire, outil de formulaire (et son domaine dans `connect-src`), domaine définitif (`siteWeb`). Le hero et le bandeau citent la garantie décennale : à retirer si l'artisan n'a pas d'assurance réelle.

**Plan d'incident** : 1) couper l'endpoint du formulaire (`SITE.formulaire.endpoint` vide, puis push) et révoquer toute clé chez le service ; 2) noter ce qui s'est passé, quand, quelles données ; 3) si des données personnelles ont fuité, notifier la CNIL sous 72 h (notifications.cnil.fr) et prévenir les personnes si le risque est élevé ; 4) revenir à un commit sain (`git revert`, jamais `--force`) ; 5) relancer l'audit.

## Habillage V2 : mélange de la maquette et du site d'origine (décembre 2026)
Réglages extraits de la maquette dans `outils/maquette-tokens.md`. La maquette elle-même (`maquette/`) n'est jamais publiée.

**Pris de la maquette V2**
- Palette : marine #14284B, ardoise #384E6F, fond beige #F7F3EB, crème #FDFBF7, bouton d'appel corail #FF7A6B à texte marine, accent #FF6F61.
- Titres en Barlow Semi Condensed 700, texte en Barlow 400 et 600.
- Logo « DUVAL » tracé en SVG, goutte corail dans le U ; icône d'onglet marine à goutte corail.
- **En-tête et pied de page copiés à l'identique de la maquette, à votre demande** (voir plus bas) ; ordre de l'accueil : hero, 4 mentions, « Six métiers… », 4 étapes, tableau « Ce que vous payez… », bloc d'urgence marine, chantiers, avis, délais par commune + formulaire, FAQ, pied marine.
- Cartes de service : photo dans un cadre pastel, étiquette marine, prix et bouton « Voir plus » en pied.
- Étapes reliées par un « tuyau » (aussi sur les pages service) ; tableau à filets ; FAQ et avis à trait marine ; chantiers en grille de 3 sur ordinateur.

**Gardé du site d'origine**
- Toutes les pages, textes, titres SEO, JSON-LD et URL. Le panneau du menu sur téléphone garde ses accordéons Services et Zones.
- Photos Unsplash (hero, cartes, chantiers, pages intérieures), structure des pages service, communes et blog.
- `site.js` : menu, « Lire la suite », défilements avec indicateur, formulaire, pulsation, compteurs, apparitions.
- Bandeau de confiance avec les valeurs du site (note, ancienneté, délai, garantie) plutôt que les 4 phrases de la maquette, qui répétaient le hero.

**Aller dans un sens ou dans l'autre** (tout est dans `:root` de `style.css`)
- Couleurs : `--marine`, `--bleu`, `--corail` / `--sur-corail` (texte du bouton d'appel), `--fond`, `--surface`, `--accent`, `--pastel-1` à `--pastel-6`.
- Typographie : `--police-titre`, `--police-texte` (et le lien Google Fonts dans `outils/build.py`), `--t1` à `--t3`, `--t-base`, `--interligne`.
- Formes : `--rayon`, `--rayon-carte`, `--rayon-etiquette`, `--ombre-carte`, `--ombre-forte`, `--pastel-cadre` (0px : photo sans cadre, comme avant).
- Densité : `--section`, `--marge`, `--largeur-max`.
- Un bloc en commentaire sous `:root` redonne les valeurs du site d'origine.

**Points tranchés**
- **Accueil** : la section « Un artisan de Metz », les grands chiffres et le bloc « Nous joindre » ne sont pas dans l'ordre de la maquette ; ils sont retirés de l'accueil seulement. Leur contenu reste sur À propos, Zones, Contact et dans le pied de page. Les compteurs animés passent sur le bandeau de confiance.
- **Titres de l'accueil** : « Six métiers, un seul interlocuteur » et « Ce que vous payez, avant de commencer » deviennent les titres de section, comme demandé ; l'ancien titre des services est gardé en tête du paragraphe.
- **Textes nouveaux, pris de la maquette** : les 4 étapes d'un dépannage et l'encadré « En attendant le plombier ». Ils ne promettent rien de plus que le site (prix annoncé avant, paiement après).
- **Majoration de 50 %** : ajoutée au tableau des prix ; elle figurait déjà dans les CGV et la FAQ. Valeur dans `SITE.majoration`.
- **Voile du hero** : 60 % de marine comme la maquette, renforcé vers le bas sous le texte. Sur une photo toute blanche, le blanc reste à 4,1 en haut (titre, texte large) et 7,3 sous les boutons.
- **Bouton d'appel** : texte marine sur corail (5,7), au lieu du blanc qui ne passait qu'en 19 px gras.
- **Étoiles** : le jaune de la maquette (#E9A800) ne faisait que 2,0 sur la crème ; il passe à #B07D00 (3,5, seuil des graphismes). La note est lue en texte par les lecteurs d'écran.
- **Bord des champs** : le beige de la maquette (#E4DAC6) était invisible (1,3) ; les champs prennent #857A66 (3,8).
- **Mouvement** : seulement `transform` et `opacity`. La FAQ et l'accordéon du menu s'ouvrent d'un coup, la réponse apparaît en fondu (plus d'animation de hauteur ni de `clip-path`).
- **En-tête, comme la maquette** : marine, collé en haut, 56 px, toujours visible. Logo DUVAL, six liens (Services, Tarifs, Réalisations, Zones, À propos, Contact) sans sous-menu à partir de 900 px, bouton d'appel de 34 px (« Appeler » sur téléphone, le numéro sur ordinateur), bouton à trois barres jusqu'à 900 px. Réglages : `--entete-bouton`, `--entete-bouton-pad`, `--logo`, `--marge-maquette`, `--nav-ecart`.
- **Pied de page, comme la maquette** : logo et présentation, Contact, Horaires du bureau, Le site (4 liens), puis mentions, SIRET et « Site de démonstration, entreprise fictive. ». Les listes de services et de communes du pied ont disparu : ces pages restent accessibles depuis Services, Zones et le menu du téléphone.
- **Retirés car absents de la maquette** : le bandeau du haut (urgence, e-mail, ouvert ou fermé), la barre fixe du bas sur téléphone, la pastille « Appeler maintenant », le bouton « Haut de page », le masquage de l'en-tête au défilement et la pulsation du bouton de l'en-tête (celle du hero reste).
- **Cibles tactiles** : les boutons de l'en-tête (34 px) et les liens du pied sont plus petits que les 48 px demandés au départ, car la maquette prime pour ces deux zones. Pour revenir à 48 px : `--entete-bouton:48px`.
- **Tailles** : seules les tailles de texte, rayons, ombres et dimensions clés (marges, sections, cibles, tuyau) sont en variables ; les petits espacements internes restent dans les règles.

## Organisation
- **Données** : l'objet `SITE` est dans `site.js` (bloc entre `SITE-DEBUT` et `SITE-FIN`). `outils/build.py` le lit pour générer les pages. Les textes longs (pages services, communes, blog, CGV…) sont dans `outils/contenu.py` : ils ne servent qu'à la génération, inutile de les faire télécharger à chaque visiteur dans `site.js`.
- **Générer** : `python3 outils/build.py`. Les pages HTML générées sont à la racine et conservées dans git (Vercel les sert telles quelles).
- **Photos** : photos Unsplash déjà choisies dans le projet (licence Unsplash, crédit en pied de page), chargées depuis images.unsplash.com avec `srcset`. À remplacer par de vraies photos de chantier dans `images/`.

## Contenu
- **Délais** : le brief demande « dépannage 24h/24 · 7j/7 » et « intervention sous 1 h à Metz ». La première réponse de la FAQ existante (« sous 24 h du lundi au samedi ») contredisait ce message : elle a été ajustée. Les autres textes existants (services, prix, avis, FAQ, mentions) sont repris tels quels.
- **Statut ouvert/fermé** : il suit les horaires du bureau (`SITE.horaires`). En dehors, il affiche « Fermé · urgences par téléphone », cohérent avec les urgences 24h/24.
- **Bandeau de confiance et chiffres** : valeurs de démonstration signalées comme telles. La note n'est pas déclarée dans le JSON-LD (`SITE.confiance.noteDansSchema` à `false`).
- **Fil d'Ariane** : affiché sur toutes les pages sauf l'accueil, où il n'aurait qu'un seul élément.
- **Carte Google Maps retirée** : elle déposait des cookies. Le site n'en dépose aucun, donc pas de bandeau de cookies.

## Technique
- **Polices** : Google Fonts avec `display=swap` : Barlow Semi Condensed 700 pour les titres, Barlow 400 et 600 pour le texte (voir « Habillage V2 »). Signalées dans la politique de confidentialité.
- **Menu ordinateur** : il s'affiche à partir de 1200 px de large. En dessous, c'est l'en-tête mobile avec le bouton « Menu ».
- **Carrousel des réalisations** : défilement au doigt (`scroll-snap`), boutons Précédent / Suivant, avance automatique lente seulement à la souris (jamais sur téléphone, pour ne rien faire bouger pendant la lecture), mise en pause au survol et au focus, coupée si le visiteur demande moins de mouvement.
- **Adresse du site** : `SITE.siteWeb` est vide (l'adresse Vercel n'est pas connue ici). En attendant, le sitemap, robots.txt et le JSON-LD utilisent `https://plomberie-duval.example`, et les balises canonical sont en commentaire. Renseigner `siteWeb` puis relancer `python3 outils/build.py` corrige tout d'un coup.
- **JSON-LD** : Plumber/LocalBusiness sur chaque page, Service sur les pages services, FAQPage seulement là où la FAQ est affichée (accueil et pages services), Article sur les articles du blog, BreadcrumbList partout sauf l'accueil. Pas de note agrégée.
- **Contrôles du générateur** : il refuse un title de plus de 60 caractères, une description de plus de 155, ou un doublon.

## Palette, animations et téléphone (première passe, décembre 2026)
La palette bleue et les polices de cette passe sont remplacées par l'habillage V2 ci-dessus ; le reste tient toujours.
- **Palette** : toutes les couleurs sont dans `:root` de `style.css`. Seules exceptions, hors CSS par nature : `theme-color` et l'icône d'onglet, tirées de la même palette (constantes en tête de `build.py`). La variante verte est en commentaire juste en dessous.
- **Contrastes corrigés** : le bleu vif #1E6BFF ne fait que 4,27 sur le fond clair #F2F8FF. Il reste pour les boutons (texte blanc 4,56) et les grands titres. Les liens et le petit texte bleu prennent #1D63F0 (5,1 sur blanc, 4,8 sur fond clair). Le corail #FF5A1F avec du texte blanc fait 3,12 : il n'est utilisé qu'en 19 px gras, qui compte comme texte large en AA (seuil 3). Le voile du hero et des photos d'en-tête est à 72 % de marine sous le texte : le blanc y reste à 6,6 même sur une photo toute blanche. Les bords des champs passent à #6B7C93 (4,3 ; l'ancien gris faisait 2,8).
- **Variante verte** : en l'état, blanc sur #0FA37F (3,2) et sur #FF6A13 (2,87) ne passent pas en texte normal ; les nuances à prendre sont notées dans le commentaire.
- **Bandeau de confiance** : il reste sur le bleu vif plutôt que sur le marine, pour ne pas coller deux grands blocs sombres sous le hero (texte blanc, 4,56).
- **Animations** : uniquement `transform` (y compris `translate` et `scale`), `opacity` et `clip-path`. Les classes d'animation et les petits calques décoratifs (reflet, onde, anneau, barre de progression) sont ajoutés par `site.js`. Sans JavaScript, tout est visible et immobile.
- **« 3 animations à la fois »** : une liste (cartes, lignes de prix, communes…) compte pour un seul effet, avec sa cascade de 70 ms ; une file d'attente n'en lance jamais plus de 3 en même temps. Compter chaque ligne à part retardait l'affichage d'une liste de plus d'une seconde, ce qui gênait la lecture.
- **Script en tête de page** : une seule ligne en ligne pose la classe `js-anime` avant l'affichage, pour éviter que le hero apparaisse puis disparaisse. Elle ne télécharge rien ; `site.js` est chargé en `defer`.
- **Pulsation du bouton « Appeler »** : elle s'arrête au premier geste du visiteur (clic, toucher, touche du clavier, molette, glissement du doigt).
- **Téléphone** : sur un écran de moins de 40rem, les services, les avis et la galerie défilent au doigt, avec un indicateur « 2 / 6 ». Les longs paragraphes s'arrêtent à 3 lignes avec « Lire la suite » : le texte reste complet dans la page (lecteurs d'écran, référencement). La seconde phrase du sous-titre du hero et la phrase de présentation du pied de page sont masquées sur téléphone (texte inchangé, visible dès la tablette).
- **Espacement des sections** : 2,5rem de marge intérieure en haut et en bas de chaque section sur téléphone.
- **Formulaire** : nom, téléphone, type d'intervention et code postal sont visibles ; l'e-mail et le message sont dans un repli natif (`details`) « Ajouter des précisions », qui marche sans JavaScript. Si une adresse remplie automatiquement est invalide, le repli s'ouvre sur elle.
- **Photos** : `picture` avec une source téléphone limitée à 480 et 800 px de large, même sur un écran très dense.


## Signature commune avec abdelben.fr (décembre 2026)
- Texte en Public Sans (polices/public-sans-latin.woff2), titres à empattements propres au métier.
- Petits titres au-dessus des titres de section : `SURTITRES` et `ajouter_surtitres()` dans outils/build.py (ajoutés à la génération, dans `<main>` seulement). Pour en ajouter un : début du titre → petit mot.
- Couleurs d'accompagnement et réglages `--sig-*` dans `:root` de style.css ; bloc « Signature commune » en fin de style.css.
- Barre « Appeler / Devis » du bas : visible seulement quand aucun bouton d'appel ou de devis, formulaire ou pied de page n'est à l'écran (site.js, fin du fichier). Sans JavaScript, elle reste affichée.
- Fondu entre les pages (@view-transition), questions fréquentes animées, mouvement coupé si « réduire les animations ».
- Duval : titres en Zilla Slab, laiton (#B8893B) pour les détails, bleu pâle pour le dépannage, cartes de service sans cadre pastel, en-tête qui se cache en descendant.

## Page 404 (23/12/2026)
`wrangler.jsonc` demande à Cloudflare d'afficher `404.html` pour une adresse inconnue (sinon, page vide). `.assetsignore` liste les fichiers de travail à ne pas envoyer en ligne.

## Démos personnalisées pour la prospection (décembre 2026)

- Un lien `plomberie.abdelben.fr/?prospect=CODE` affiche la page d'accueil au nom d'un prospect. Tout se passe dans
  `programme/index.js` (serveur), `prospect.js` et `prospect.css`. Sans code, la démo normale est servie telle quelle.
- Les informations viennent du programme `prospection` (dossier `prospection/` du projet abdelben.fr), à mettre en ligne en premier.
- Après un changement de `index.html`, relancer `python3 tests/parcours.py` dans ce dossier `prospection/` : le test vérifie
  qu'aucune donnée de Plomberie Duval n'apparaît sur la démo d'un prospect.
