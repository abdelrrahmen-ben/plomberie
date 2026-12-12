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
- **Polices** : Google Fonts avec `display=swap` (Plus Jakarta Sans pour les titres, Inter pour le texte), signalées dans la politique de confidentialité.
- **Orange #F26A1B** : texte blanc gras en 19 px minimum (contraste 3,07:1, seuil AA pour le gros texte gras).
- **Menu ordinateur** : il s'affiche à partir de 1200 px de large. En dessous, c'est l'en-tête mobile avec le bouton « Menu ».
- **Carrousel des réalisations** : défilement au doigt (`scroll-snap`), boutons Précédent / Suivant, avance automatique lente mise en pause au survol, au toucher et au focus, coupée si le visiteur demande moins de mouvement.
- **Adresse du site** : `SITE.siteWeb` est vide (l'adresse Vercel n'est pas connue ici). En attendant, le sitemap, robots.txt et le JSON-LD utilisent `https://plomberie-duval.example`, et les balises canonical sont en commentaire. Renseigner `siteWeb` puis relancer `python3 outils/build.py` corrige tout d'un coup.
- **JSON-LD** : Plumber/LocalBusiness sur chaque page, Service sur les pages services, FAQPage seulement là où la FAQ est affichée (accueil et pages services), Article sur les articles du blog, BreadcrumbList partout sauf l'accueil. Pas de note agrégée.
- **Contrôles du générateur** : il refuse un title de plus de 60 caractères, une description de plus de 155, ou un doublon.
