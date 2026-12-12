# Notes de construction

Choix faits sans poser de question, quand le brief laissait un point ouvert. Le plus simple a été retenu à chaque fois.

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
- **Polices** : Google Fonts avec `display=swap`, deux graisses au plus par famille : Plus Jakarta Sans 800 pour les titres, Inter 400 et 700 pour le texte (les anciens 600 passent en 700). Signalées dans la politique de confidentialité.
- **Menu ordinateur** : il s'affiche à partir de 1200 px de large. En dessous, c'est l'en-tête mobile avec le bouton « Menu ».
- **Carrousel des réalisations** : défilement au doigt (`scroll-snap`), boutons Précédent / Suivant, avance automatique lente seulement à la souris (jamais sur téléphone, pour ne rien faire bouger pendant la lecture), mise en pause au survol et au focus, coupée si le visiteur demande moins de mouvement.
- **Adresse du site** : `SITE.siteWeb` est vide (l'adresse Vercel n'est pas connue ici). En attendant, le sitemap, robots.txt et le JSON-LD utilisent `https://plomberie-duval.example`, et les balises canonical sont en commentaire. Renseigner `siteWeb` puis relancer `python3 outils/build.py` corrige tout d'un coup.
- **JSON-LD** : Plumber/LocalBusiness sur chaque page, Service sur les pages services, FAQPage seulement là où la FAQ est affichée (accueil et pages services), Article sur les articles du blog, BreadcrumbList partout sauf l'accueil. Pas de note agrégée.
- **Contrôles du générateur** : il refuse un title de plus de 60 caractères, une description de plus de 155, ou un doublon.

## Palette, animations et téléphone (décembre 2026)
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
- **Bloc d'urgence sur téléphone** : un seul bouton « Appeler maintenant », le grand numéro réapparaît à partir de la tablette.
- **Retour en haut** : affiché seulement sur ordinateur ; sur téléphone, l'en-tête revient dès qu'on remonte.
- **Photos** : `picture` avec une source téléphone limitée à 480 et 800 px de large, même sur un écran très dense.
