"""Textes longs du site, lus par build.py. Les données courtes (prix, téléphone, communes…) sont dans SITE (site.js)."""

HISTOIRE = ("Plomberie Duval est née en 2009 d'un atelier de quartier à Metz, avec une idée simple : décrocher, "
            "annoncer un prix et venir avec les pièces. La même équipe fait le devis et le chantier, chez les particuliers "
            "de Metz et des communes voisines.")

# Avis existants du projet : fictifs, à remplacer par de vrais avis Google.
AVIS = [
    {"texte": "Plus de chauffage un mardi matin, appelé à 8 h, réparé à 14 h. Il m'a montré la pièce et la facture correspondait au prix annoncé.", "auteur": "Nathalie, Montigny-lès-Metz"},
    {"texte": "Douche refaite en cinq jours comme prévu. Chantier balayé tous les soirs.", "auteur": "Karim, Woippy"},
    {"texte": "Fuite trouvée sans casser toute la cuisine. Le rapport a suffi à l'assurance.", "auteur": "Sylvie, Marly"},
]

REALISATIONS = [
    {"photo": "photo-1771929662486-f793e08f0f16", "alt": "Douche de plain-pied avec paroi en verre", "titre": "Douche de plain-pied", "legende": "À la place d'une baignoire, Woippy, 5 jours"},
    {"photo": "photo-1620653713380-7a34b773fef8", "alt": "Main serrant un raccord au-dessus d'un chauffe-eau", "titre": "Chauffe-eau 200 litres", "legende": "Ars-sur-Moselle, une demi-journée"},
    {"photo": "photo-1669725341213-7379ff6c90d5", "alt": "Radiateur blanc neuf sous une fenêtre", "titre": "Radiateurs remplacés", "legende": "Montigny-lès-Metz, 2 jours"},
    {"photo": "photo-1658595149299-c23ae5fd73fe", "alt": "Salle de bain avec douche sombre et baignoire sur pieds", "titre": "Salle de bain refaite", "legende": "Marly, 8 jours"},
    {"photo": "photo-1768321913920-d3ac011e0683", "alt": "Tuyaux neufs posés dans un mur ouvert", "titre": "Réseau d'eau refait", "legende": "Maison de 1962, Metz-Sablon, 3 jours"},
    {"photo": "photo-1676210134050-6f12c6898395", "alt": "Plombier posant une plaque de commande de WC suspendu", "titre": "WC suspendu", "legende": "Metz Nouvelle Ville, 1 jour"},
]

# FAQ existante du projet. La première réponse est ajustée au dépannage 24h/24 (voir outils/NOTES.md).
FAQ_ACCUEIL = [
    ("En combien de temps pouvez-vous venir ?", "À Metz, en une heure environ pour une urgence (fuite, plus de chauffage), de jour comme de nuit. Dans les communes autour, comptez une heure à une heure trente. Pour un chantier prévu, comptez une à trois semaines."),
    ("Le devis est-il vraiment gratuit ?", "Oui, déplacement compris, et il ne vous engage à rien. Seul le dépannage est facturé : 39 € de déplacement à Metz, 55 € jusqu'à 30 km, plus la réparation. Le prix est annoncé avant de commencer."),
    ("Comment peut-on payer ?", "Carte bancaire sur place, virement, chèque ou espèces. Pour un dépannage, on règle à la fin. Pour un chantier, 30 % à la commande et le solde à la réception des travaux."),
    ("Est-ce que vous venez chez moi ?", "On travaille à Metz et dans un rayon de 30 km, jusqu'à Thionville au nord. Un doute ? Donnez-nous votre commune au téléphone."),
    ("Et si ça fuit un dimanche ?", "Fermez l'arrivée d'eau générale, puis appelez. On prend les urgences le week-end et les jours fériés, avec une majoration de 50 % sur la main-d'œuvre, annoncée au téléphone avant de partir."),
]
