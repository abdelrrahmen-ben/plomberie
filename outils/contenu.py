"""Textes longs du site, lus par build.py. Les données courtes (prix, téléphone, communes…) sont dans SITE (site.js)."""
# Les chiffres qui viennent de SITE (site.js) s'écrivent entre accolades : {metz}, {zone}, {rayon}, {majoration},
# {creation}, {prix_<id du service>}. build.py les remplace, pour qu'un tarif changé dans site.js change partout.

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
    ("Le devis est-il vraiment gratuit ?", "Oui, déplacement compris, et il ne vous engage à rien. Seul le dépannage est facturé : {metz} € de déplacement à Metz, {zone} € jusqu'à {rayon} km, plus la réparation. Le prix est annoncé avant de commencer."),
    ("Comment peut-on payer ?", "Carte bancaire sur place, virement, chèque ou espèces. Pour un dépannage, on règle à la fin. Pour un chantier, 30 % à la commande et le solde à la réception des travaux."),
    ("Est-ce que vous venez chez moi ?", "On travaille à Metz et dans un rayon de {rayon} km, jusqu'à Thionville au nord. Un doute ? Donnez-nous votre commune au téléphone."),
    ("Et si ça fuit un dimanche ?", "Fermez l'arrivée d'eau générale, puis appelez. On prend les urgences le week-end et les jours fériés, avec une majoration de {majoration} % sur la main-d'œuvre, annoncée au téléphone avant de partir."),
]


# ---------- Pages services ----------
# Pour chaque service : title (≤ 60), description (≤ 155), h1, chapo, problème, solution, étapes, durée, FAQ (3 questions).
SERVICES = {
    "fuite": {
        "title": "Dépannage fuite d'eau à Metz, 24h/24 | Plomberie Duval",
        "description": "Fuite d'eau à Metz : un plombier chez vous en 1 h environ, jour et nuit. Joint, raccord, tuyau percé, chasse d'eau. Dès 90 €, prix annoncé avant.",
        "h1": "Réparer une fuite d'eau à Metz, de jour comme de nuit",
        "chapo": "Une fuite ne s'arrête pas toute seule et l'eau trouve toujours le chemin du plafond du voisin. Appelez : on vous guide pour couper l'eau, puis un plombier arrive avec les pièces courantes.",
        "probleme": [
            "La plupart des fuites viennent d'un joint fatigué, d'un raccord desserré par les variations de température, d'un flexible sous évier qui a vieilli ou d'une chasse d'eau dont le mécanisme ne ferme plus. Plus rarement, c'est un tuyau percé par la corrosion ou par un clou planté dans une cloison.",
            "Une fuite lente coûte cher sur la facture d'eau : un robinet qui goutte gaspille plusieurs milliers de litres par an, une chasse qui coule en continu bien davantage. Une fuite franche, elle, abîme en quelques heures un parquet, un faux plafond ou un tableau électrique.",
        ],
        "solution": [
            "Au téléphone, on vous indique où se trouve votre robinet d'arrêt et comment protéger ce qui craint l'eau. Sur place, le plombier repère l'origine exacte avant de démonter quoi que ce soit, vous annonce le prix, puis remplace la pièce en cause : joint, raccord, flexible, mécanisme de chasse ou portion de tuyau en cuivre, multicouche ou PER.",
            "La camionnette contient les pièces les plus courantes, ce qui permet de régler la grande majorité des fuites en une seule visite. Avant de partir, on remet en eau, on contrôle l'étanchéité et on vous montre la pièce remplacée.",
        ],
        "etapes": [
            ("Appel", "description de la fuite, coupure de l'eau, prix du déplacement annoncé."),
            ("Diagnostic", "recherche de l'origine, devis écrit et détaillé de la réparation avant de commencer."),
            ("Réparation", "remplacement de la pièce, remise en eau et contrôle."),
            ("Facture", "détaillée, réglée sur place après intervention."),
        ],
        "duree": "Comptez 30 minutes à 1 h 30 sur place pour une fuite courante. Une portion de canalisation encastrée peut demander une demi-journée.",
        "faq": [
            ("Que faire en attendant le plombier ?", "Fermez le robinet d'arrêt général, souvent près du compteur ou sous l'évier, coupez l'électricité de la pièce si l'eau approche d'une prise, et épongez. Prévenez votre voisin du dessous si vous êtes en appartement."),
            ("La réparation est-elle prise en charge par l'assurance ?", "Les dégâts causés par l'eau le sont souvent par votre assurance habitation, la réparation de la fuite elle-même rarement. On vous remet une facture détaillée qui précise la cause, utile pour votre déclaration."),
            ("Intervenez-vous la nuit et le dimanche ?", "Oui, 24h/24 et 7j/7. La nuit, le week-end et les jours fériés, la main-d'œuvre est majorée de {majoration} %, et le montant vous est annoncé au téléphone avant le départ."),
        ],
    },
    "chaudiere": {
        "title": "Installation et remplacement de chaudière à Metz | Duval",
        "description": "Remplacement de chaudière à Metz : dépose, pose, mise en service et réglages en une journée. Devis gratuit sur place, à partir de {prix_chaudiere} TTC.",
        "h1": "Changer sa chaudière à Metz en une journée de travaux",
        "chapo": "Une chaudière qui tombe souvent en panne, qui chauffe mal ou dont les pièces ne se trouvent plus, c'est le moment d'y penser avant l'hiver. On vient voir votre installation et on vous remet un devis écrit, gratuit.",
        "probleme": [
            "Une chaudière gaz dure en général quinze à vingt ans. Passé ce cap, les pannes se rapprochent, les pièces deviennent difficiles à trouver et le rendement baisse : vous payez plus de gaz pour le même confort. Les signes qui ne trompent pas : redémarrages fréquents, eau chaude qui varie, bruits de claquement, pression qui chute.",
            "Remplacer à froid, au printemps ou en été, évite de rester sans chauffage en plein mois de janvier et laisse le temps de comparer les modèles.",
        ],
        "solution": [
            "La visite technique est gratuite : on regarde le conduit d'évacuation, la place disponible, vos besoins en eau chaude et le nombre de radiateurs. Le devis détaille la chaudière proposée, les accessoires, la dépose de l'ancienne et la main-d'œuvre. Il précise aussi les aides auxquelles vous pourriez prétendre, à vérifier selon votre situation au moment des travaux.",
            "Le jour du chantier, on dépose l'ancienne chaudière, on pose la nouvelle, on raccorde, on rince le circuit si besoin, puis on fait la mise en service et les réglages. On vous explique le thermostat et l'entretien avant de partir.",
        ],
        "etapes": [
            ("Visite technique gratuite", "relevés sur place et conseils sur le modèle adapté."),
            ("Devis écrit", "chaque ligne détaillée, valable trois mois."),
            ("Pose", "dépose, installation, raccordements et évacuation de l'ancien appareil."),
            ("Mise en service", "réglages, contrôle des fumées et explications."),
        ],
        "duree": "Une journée de travaux pour un remplacement à l'identique, pendant laquelle il n'y a ni chauffage ni eau chaude. Un changement d'emplacement ou de conduit peut demander une journée de plus.",
        "faq": [
            ("Quelle chaudière choisir ?", "Tout dépend du logement, du conduit existant et de vos besoins en eau chaude. On vous propose en général deux options au devis, avec la différence de prix et de consommation expliquée simplement."),
            ("Faut-il vider les radiateurs ?", "Le circuit est vidangé puis rempli pendant le chantier. Si l'eau est très sale, un désembouage est conseillé : il est chiffré à part sur le devis, vous décidez."),
            ("Quelle garantie sur la pose ?", "Les travaux d'installation sont couverts par la garantie décennale de l'entreprise, et la chaudière par la garantie du fabricant, généralement deux ans pièces."),
        ],
    },
    "entretien": {
        "title": "Entretien de chaudière à Metz, attestation remise | Duval",
        "description": "Entretien annuel de chaudière gaz à Metz : nettoyage, contrôle des fumées, attestation pour l'assurance ou le bailleur. À partir de 125 € TTC.",
        "h1": "L'entretien annuel de votre chaudière, attestation comprise",
        "chapo": "L'entretien de la chaudière est obligatoire chaque année. Il évite les pannes de l'hiver, limite la consommation et vous donne l'attestation demandée par votre assureur ou votre bailleur.",
        "probleme": [
            "Une chaudière qui n'est pas entretenue s'encrasse : le brûleur fonctionne moins bien, la consommation augmente et les risques de panne grimpent au premier froid. Surtout, une combustion mal réglée peut produire du monoxyde de carbone, un gaz invisible et inodore.",
            "En cas de sinistre, l'assureur peut demander l'attestation d'entretien de l'année. Pour un locataire, l'entretien annuel est à sa charge et le bailleur peut lui réclamer le justificatif.",
        ],
        "solution": [
            "Le technicien nettoie le corps de chauffe et le brûleur, vérifie les organes de sécurité, contrôle le tirage et mesure le monoxyde de carbone dans les fumées. Il règle la combustion pour que la chaudière consomme ce qu'il faut, sans plus.",
            "Vous recevez une attestation d'entretien qui indique l'état de l'appareil, les mesures relevées et nos éventuelles recommandations. Elle est à conserver deux ans au moins.",
        ],
        "etapes": [
            ("Rendez-vous", "un créneau de deux heures, du lundi au samedi."),
            ("Nettoyage", "corps de chauffe, brûleur, vérification des sécurités."),
            ("Mesures", "tirage, monoxyde de carbone, réglage de la combustion."),
            ("Attestation", "remise sur place ou par e-mail le jour même."),
        ],
        "duree": "Une heure environ sur place. Prévoyez un accès dégagé à la chaudière.",
        "faq": [
            ("À quel moment faire l'entretien ?", "Idéalement entre mai et septembre : les créneaux sont plus faciles à obtenir et la chaudière est prête pour l'hiver. L'essentiel est de ne pas dépasser un an entre deux visites."),
            ("Proposez-vous un contrat d'entretien ?", "Oui : la visite annuelle est planifiée d'office et le déplacement est offert en cas de panne pendant l'année. Le tarif dépend de la chaudière, demandez-le au téléphone."),
            ("Le ramonage est-il compris ?", "Le ramonage du conduit est une opération distincte. Il est chiffré à part si votre installation en a besoin, et peut être fait le même jour."),
        ],
    },
    "salle-de-bain": {
        "title": "Rénovation de salle de bain à Metz, sur devis | Duval",
        "description": "Salle de bain à Metz : douche à la place de la baignoire, WC, lavabo, robinetterie. Deux à huit jours de chantier, devis gratuit et détaillé.",
        "h1": "Refaire sa salle de bain à Metz, du projet aux finitions",
        "chapo": "Remplacer une baignoire par une douche de plain-pied, poser un WC suspendu ou tout refaire : on s'occupe de la plomberie et on coordonne le chantier pour que vous sachiez qui fait quoi, et quand.",
        "probleme": [
            "Une salle de bain vieillit par les joints et par la plomberie cachée : un siphon qui fuit sous le bac, une évacuation trop faible, des robinets qui entartrent. Et les besoins changent : une baignoire devient difficile à enjamber, une famille s'agrandit, on veut gagner de la place.",
            "Le plus délicat, c'est d'anticiper les contraintes : pente d'évacuation pour une douche de plain-pied, solidité du mur pour un WC suspendu, emplacement des arrivées d'eau.",
        ],
        "solution": [
            "On vient mesurer et vérifier ces points avant de chiffrer. Le devis sépare la dépose, la plomberie, la fourniture et la pose de chaque équipement, pour que vous puissiez comparer et arbitrer. Les meubles et la faïence peuvent être fournis par vous ou par nous.",
            "Pendant le chantier, la même équipe intervient du premier au dernier jour. Les points d'eau restent coupés le moins longtemps possible et la pièce est rangée chaque soir.",
        ],
        "etapes": [
            ("Visite et mesures", "contraintes techniques, envies, budget."),
            ("Devis détaillé", "poste par poste, avec un planning."),
            ("Chantier", "dépose, réseaux, pose des équipements, finitions."),
            ("Réception", "essais de chaque point d'eau et visite avec vous."),
        ],
        "duree": "Deux jours pour remplacer une baignoire par une douche, jusqu'à huit jours pour une rénovation complète avec carrelage.",
        "faq": [
            ("Peut-on garder la salle de bain utilisable pendant les travaux ?", "Rarement sur une rénovation complète. Pour un simple remplacement de baignoire par une douche, la pièce est indisponible deux jours environ."),
            ("Une douche de plain-pied est-elle toujours possible ?", "Elle dépend de la hauteur disponible sous le sol pour l'évacuation. On le vérifie à la visite ; sinon, un receveur extra-plat offre un résultat proche."),
            ("Comment se passe le paiement ?", "30 % à la commande, le solde à la réception des travaux, une fois que tout fonctionne."),
        ],
    },
    "debouchage": {
        "title": "Débouchage évier, WC et canalisation à Metz | Duval",
        "description": "Débouchage à Metz : évier, douche, WC ou évacuation principale, au furet ou à la haute pression. Intervention le jour même, à partir de {prix_debouchage} TTC.",
        "h1": "Déboucher un évier, des WC ou une canalisation à Metz",
        "chapo": "L'eau stagne dans l'évier, le WC déborde, la douche se vide lentement : un bouchon ne se résorbe jamais tout seul. On intervient le jour même, avec le matériel adapté à l'endroit bouché.",
        "probleme": [
            "Dans la cuisine, ce sont les graisses qui figent dans le siphon et les tuyaux. Dans la salle de bain, les cheveux et le savon. Côté WC, les lingettes dites « jetables » sont la première cause de bouchon : elles ne se désagrègent pas.",
            "Les produits chimiques vendus en magasin attaquent les joints et les tuyaux en PVC, sans venir à bout d'un bouchon tassé. Mieux vaut éviter d'en verser plusieurs à la suite.",
        ],
        "solution": [
            "Le plombier commence par localiser le bouchon : siphon, branchement ou colonne commune. Il démonte et nettoie le siphon si besoin, passe ensuite le furet électrique dans la canalisation, ou la haute pression pour les évacuations principales encrassées sur toute leur longueur.",
            "Une fois l'écoulement rétabli, on vérifie qu'il se maintient en faisant couler l'eau. Si le bouchon revient souvent au même endroit, on peut passer une caméra pour comprendre pourquoi : pente insuffisante, racines, tuyau écrasé.",
        ],
        "etapes": [
            ("Appel", "quel appareil, depuis quand, prix annoncé."),
            ("Localisation", "siphon, branchement ou canalisation principale."),
            ("Débouchage", "démontage, furet ou haute pression selon le cas."),
            ("Contrôle", "écoulement vérifié et conseils pour éviter que ça recommence."),
        ],
        "duree": "Une demi-heure à une heure pour un évier ou des WC. Une évacuation principale à la haute pression peut demander deux heures.",
        "faq": [
            ("Un débouchage est-il à la charge du locataire ?", "En général oui, s'il résulte de l'usage normal du logement. Si la cause vient de la canalisation elle-même (tuyau cassé, colonne commune), c'est au propriétaire ou à la copropriété."),
            ("Le passage caméra est-il obligatoire ?", "Non. On le propose seulement quand le bouchon revient ou quand on soupçonne un défaut de canalisation. Il est chiffré avant."),
            ("Comment éviter les bouchons ?", "Pas de graisse dans l'évier, une grille sur la bonde de douche, aucune lingette dans les WC, et de l'eau bien chaude dans l'évier de temps en temps."),
        ],
    },
    "recherche-de-fuite": {
        "title": "Recherche de fuite sans casse à Metz | Plomberie Duval",
        "description": "Recherche de fuite à Metz : caméra thermique et gaz traceur pour trouver la fuite sans casser au hasard. Rapport pour l'assurance. Dès 190 € TTC.",
        "h1": "Trouver une fuite cachée sans ouvrir tous les murs",
        "chapo": "Une tache au plafond, un compteur qui tourne alors que tout est fermé, une pression qui baisse sur la chaudière : la fuite est là, mais invisible. On la localise avec des appareils de mesure, puis on vous remet un rapport.",
        "probleme": [
            "Une fuite encastrée dans une dalle, une cloison ou sous un carrelage peut couler des semaines avant de se voir. Chercher au hasard coûte cher : chaque ouverture se répare, et rien ne garantit de tomber au bon endroit.",
            "Pour l'assurance, il faut aussi pouvoir dire d'où vient la fuite. C'est souvent la condition pour que les dégâts soient pris en charge, chez vous comme chez le voisin.",
        ],
        "solution": [
            "On commence par isoler le circuit en cause, eau froide, eau chaude ou chauffage, grâce au compteur et à des tests de pression. Ensuite, la caméra thermique repère les différences de température d'un tuyau qui fuit, et le gaz traceur, injecté dans le réseau, ressort à l'endroit exact de la fuite où un détecteur le capte.",
            "On marque l'emplacement et on vous remet un rapport avec photos et explications. La réparation peut être faite dans la foulée, en n'ouvrant qu'à l'endroit nécessaire.",
        ],
        "etapes": [
            ("Analyse", "relevé du compteur et tests de pression par circuit."),
            ("Détection", "caméra thermique, gaz traceur ou écoute selon le réseau."),
            ("Rapport", "emplacement, photos et cause probable, pour l'assurance."),
            ("Réparation", "au point exact, si vous le souhaitez."),
        ],
        "duree": "Une à trois heures selon la taille du logement et le nombre de circuits à tester. Le rapport est envoyé sous 48 heures.",
        "faq": [
            ("La recherche de fuite est-elle remboursée ?", "De nombreux contrats d'assurance habitation prennent en charge la recherche de fuite quand elle a causé des dégâts. Vérifiez votre contrat : notre rapport est rédigé pour cette démarche."),
            ("Faut-il casser pour trouver la fuite ?", "Non, la détection se fait sans ouverture. Seule la réparation demande d'ouvrir, et seulement à l'endroit repéré."),
            ("Comment savoir si j'ai une fuite ?", "Fermez tous les robinets et relevez le compteur, puis relevez-le à nouveau deux heures plus tard sans avoir utilisé d'eau. S'il a tourné, il y a une fuite quelque part."),
        ],
    },
}

# ---------- Pages communes ----------
# Contenu propre à chaque commune. Seuls des repères géographiques connus et vérifiables sont cités.
COMMUNES = {
    "plombier-montigny-les-metz.html": {
        "title": "Plombier à Montigny-lès-Metz, dépannage rapide | Duval",
        "description": "Plombier à Montigny-lès-Metz (57950) : fuite, chaudière, débouchage. Sur place en 30 min à 1 h depuis Metz, devis gratuit, urgences 24h/24.",
        "h1": "Votre plombier chauffagiste à Montigny-lès-Metz",
        "texte": [
            "Montigny-lès-Metz touche Metz par le sud, dans le prolongement du quartier du Sablon. Depuis notre atelier, il suffit de quelques minutes pour être chez vous, que vous habitiez près du jardin botanique ou dans les rues pavillonnaires vers Marly : c'est l'une des communes où nous intervenons le plus souvent.",
            "On y trouve beaucoup de maisons mitoyennes et de petits immeubles : les demandes portent souvent sur des canalisations anciennes à remplacer, des chauffe-eau en fin de vie et des chaudières à changer avant l'hiver. Pour une copropriété, on peut intervenir à la demande du syndic comme d'un particulier.",
            "En urgence, comptez 30 minutes à une heure. Pour un devis de salle de bain ou de chaudière, on vous propose un rendez-vous dans la semaine.",
        ],
    },
    "plombier-woippy.html": {
        "title": "Plombier à Woippy, urgences et devis gratuit | Duval",
        "description": "Plombier à Woippy (57140) : dépannage de fuite, débouchage, chaudière, salle de bain. Intervention en 30 min à 1 h, devis gratuit, urgences 24h/24.",
        "h1": "Dépannage et travaux de plomberie à Woippy",
        "texte": [
            "Woippy est la première commune au nord de Metz, connue dans toute la région pour sa fête de la fraise. Elle mêle des quartiers d'immeubles, des lotissements récents et un vieux centre : on y intervient aussi bien dans un appartement que dans une maison de village.",
            "Les appels viennent souvent pour des fuites sous évier, des WC qui coulent et des débouchages dans les immeubles, où une colonne bouchée peut gêner plusieurs logements. Pour ces cas, on vous indique au téléphone si le problème relève de votre logement ou des parties communes.",
            "En urgence, nous sommes chez vous en 30 minutes à une heure. Le déplacement est facturé au tarif de la zone, annoncé avant le départ.",
        ],
    },
    "plombier-longeville-les-metz.html": {
        "title": "Plombier à Longeville-lès-Metz | Plomberie Duval",
        "description": "Plombier à Longeville-lès-Metz (57050) : fuite, chauffe-eau, chaudière, salle de bain. Rive gauche de la Moselle, sur place en 30 min à 1 h.",
        "h1": "Un plombier à Longeville-lès-Metz, au pied du mont Saint-Quentin",
        "texte": [
            "Longeville-lès-Metz s'étend sur la rive gauche de la Moselle, entre la rivière et les pentes du mont Saint-Quentin. Il suffit de traverser les ponts pour y être depuis Metz : la commune fait partie de notre secteur le plus proche.",
            "Le bâti y est varié, des maisons anciennes du centre aux résidences plus récentes. Dans les maisons anciennes, on rencontre encore des réseaux d'eau en acier galvanisé ou en plomb, qu'il vaut mieux remplacer : on vous conseille sur l'ordre des travaux pour étaler la dépense.",
            "Comptez 30 minutes à une heure pour une urgence. Les visites de devis sont gratuites et se font sur rendez-vous, y compris le samedi matin.",
        ],
    },
    "plombier-marly.html": {
        "title": "Plombier à Marly (57155), dépannage et chauffage | Duval",
        "description": "Plombier chauffagiste à Marly (57155) : fuite, chaudière, entretien, débouchage. Intervention en 45 min à 1 h, devis gratuit, urgences 24h/24.",
        "h1": "Plombier chauffagiste à Marly et le long de la Seille",
        "texte": [
            "Marly se trouve au sud de Metz, traversée par la Seille, à côté de Montigny-lès-Metz. Commune résidentielle avec beaucoup de maisons individuelles, elle nous appelle surtout pour le chauffage : entretien annuel, panne de chaudière, radiateurs qui chauffent mal.",
            "Pour une maison, on vous propose volontiers un entretien groupé de la chaudière et un contrôle de l'installation d'eau, qui permet de repérer un réducteur de pression fatigué ou un groupe de sécurité qui fuit avant qu'ils ne posent problème.",
            "En urgence, comptez 45 minutes à une heure selon l'heure et la circulation. Les rendez-vous d'entretien se prennent du lundi au samedi.",
        ],
    },
    "plombier-ars-sur-moselle.html": {
        "title": "Plombier à Ars-sur-Moselle, devis gratuit | Plomberie Duval",
        "description": "Plombier à Ars-sur-Moselle (57130) : chauffe-eau, fuite, chaudière, débouchage. Intervention en 45 min à 1 h 15, devis gratuit, urgences 24h/24.",
        "h1": "Plomberie et chauffage à Ars-sur-Moselle",
        "texte": [
            "Ars-sur-Moselle est au sud-ouest de Metz, sur la rive gauche de la Moselle, là où subsistent les arches de l'aqueduc romain qui amenait l'eau de Gorze à Metz. Deux mille ans plus tard, l'eau y arrive par des tuyaux plus discrets, et c'est de ceux-là qu'on s'occupe.",
            "Nous y posons régulièrement des chauffe-eau électriques et thermodynamiques, et nous intervenons pour des fuites et des débouchages. Pour un remplacement de chauffe-eau, on vient avec l'appareil le jour même quand la capacité est standard (100, 150 ou 200 litres).",
            "Comptez 45 minutes à 1 h 15 en urgence. Le tarif de déplacement de la zone vous est annoncé au téléphone.",
        ],
    },
    "plombier-maizieres-les-metz.html": {
        "title": "Plombier à Maizières-lès-Metz, 24h/24 | Plomberie Duval",
        "description": "Plombier à Maizières-lès-Metz (57280) : fuite, débouchage, chaudière, salle de bain. Accès rapide par l'A31, intervention en 45 min à 1 h 15.",
        "h1": "Votre plombier à Maizières-lès-Metz",
        "texte": [
            "Maizières-lès-Metz est au nord de Metz, le long de l'A31 en direction de Thionville. L'autoroute nous permet d'y être rapidement, sauf aux heures de pointe où l'on vous prévient si le délai s'allonge.",
            "La commune compte beaucoup de pavillons, où l'on nous appelle pour des salles de bain à moderniser, des remplacements de chaudière et des débouchages d'évacuation extérieure. Pour une rénovation, on passe mesurer et on vous remet un devis poste par poste.",
            "En urgence, comptez 45 minutes à 1 h 15. Les visites de devis sont gratuites.",
        ],
    },
    "plombier-hagondange.html": {
        "title": "Plombier à Hagondange, dépannage et devis | Duval",
        "description": "Plombier à Hagondange (57300) : fuite d'eau, chaudière, débouchage, recherche de fuite. Intervention en 1 h à 1 h 30, devis gratuit, 24h/24.",
        "h1": "Dépannage de plomberie à Hagondange",
        "texte": [
            "Hagondange se trouve dans la vallée de la Moselle, au nord de Metz, dans une commune marquée par son passé sidérurgique. Les cités ouvrières, les maisons de ville et les immeubles plus récents y cohabitent, chacun avec sa plomberie et ses petites surprises.",
            "Dans les logements anciens, les demandes portent souvent sur des recherches de fuite et des réseaux à reprendre ; dans les plus récents, sur l'entretien et le remplacement des chaudières. On adapte le matériel avant de partir, sur la base de ce que vous nous décrivez au téléphone.",
            "Comptez une heure à une heure trente pour une urgence, selon la circulation sur l'A31. On vous donne un horaire d'arrivée au téléphone.",
        ],
    },
    "plombier-thionville.html": {
        "title": "Plombier à Thionville, urgences 24h/24 | Plomberie Duval",
        "description": "Plombier à Thionville (57100) : fuite, chaudière, débouchage, salle de bain. Limite nord de notre zone, intervention en 1 h à 1 h 30, devis gratuit.",
        "h1": "Plombier chauffagiste jusqu'à Thionville",
        "texte": [
            "Thionville, sur la Moselle, marque la limite nord de notre zone d'intervention, à une trentaine de kilomètres de Metz par l'A31. Du centre, autour de la tour aux Puces, jusqu'aux quartiers périphériques, nous y intervenons pour les urgences comme pour les chantiers planifiés.",
            "Vu la distance, on regroupe autant que possible les rendez-vous non urgents : entretien de chaudière, devis de salle de bain, remplacement de chauffe-eau. Vous gagnez un créneau plus précis, et le déplacement reste au tarif de la zone.",
            "En urgence, comptez une heure à une heure trente. Si un autre dépannage nous retient, on vous le dit franchement au téléphone pour que vous puissiez décider.",
        ],
    },
}

# ---------- À propos ----------
A_PROPOS = [
    "Plomberie Duval est une entreprise individuelle de plomberie et de chauffage installée à Metz depuis {creation}. L'atelier est en ville, le stock de pièces aussi : la plupart des pannes se règlent en une visite.",
    "C'est la même équipe qui établit le devis et réalise le chantier. Chaque ligne du devis est détaillée (pièces, heures, TVA) et le prix ne change pas sans votre accord écrit.",
    "Nous intervenons chez les particuliers pour le dépannage, l'entretien et la rénovation : fuites, chaudières, salles de bain, débouchage. Les syndics et les propriétaires bailleurs nous confient aussi des interventions dans leurs logements.",
]

# ---------- Mentions légales et confidentialité ----------
MENTIONS = [
    ("Éditeur", ["Plomberie Duval, entreprise individuelle, 12 rue de l'Exemple, 57000 Metz. Téléphone : 03 87 00 00 00. E-mail : contact@plomberie-duval.example. SIRET 123 456 789 00012 (fictif). Immatriculation au registre national des entreprises (RNE) et numéro de TVA intracommunautaire : [À COMPLÉTER]. Responsable de la publication : [À COMPLÉTER : prénom et nom]. Site de démonstration : l'entreprise est fictive."]),
    ("Hébergeur", ["Cloudflare, Inc. (service Cloudflare Pages), 101 Townsend Street, San Francisco, CA 94107, États-Unis. Téléphone : +1 650 319 8930."]),
    ("Assurance et médiation", ["Assurance décennale : [À COMPLÉTER : nom et coordonnées de l'assureur, zone géographique couverte]. Médiateur de la consommation : [À COMPLÉTER : nom, adresse postale et site internet]. Aucune assurance ni aucun médiateur n'est cité ici tant qu'il n'est pas réel."]),
    ("Photos et polices", ["Photos d'illustration : Unsplash (licence Unsplash). Polices Barlow et Barlow Semi Condensed : licence SIL Open Font License. Toutes sont servies depuis ce site."]),
    ("Données personnelles", ["Voir la politique de confidentialité."]),
]

# ---------- Politique de confidentialité (page confidentialite.html) ----------
# Décrit le site tel qu'il est : aucun cookie, statistiques Cloudflare Web Analytics sans cookie, polices et photos servies par le site, formulaire de devis.
CONFIDENTIALITE = [
    ("Responsable du traitement", ["Plomberie Duval, 12 rue de l'Exemple, 57000 Metz, contact@plomberie-duval.example. Site de démonstration : l'entreprise est fictive."]),
    ("Données du formulaire de devis", [
        "Nous recevons votre nom, votre téléphone, votre code postal et le type d'intervention, et, si vous les donnez, votre e-mail et la description de votre demande. N'y indiquez pas d'informations sur votre santé.",
        "Finalité : vous rappeler et établir le devis que vous demandez. Base légale : les mesures précontractuelles prises à votre demande (article 6.1.b du RGPD). Aucune case à cocher n'est donc nécessaire, et vos données ne servent à aucune prospection.",
        "Durée : 12 mois après notre dernier échange si aucun chantier ne suit. Si un chantier suit, pendant la durée du contrat, puis le devis et la facture sont archivés 10 ans, comme l'exige la loi comptable.",
        "Destinataires : Plomberie Duval uniquement. Le formulaire transite par un service d'envoi de formulaires : [À COMPLÉTER : nom, pays d'hébergement et contrat de sous-traitance]. Vos données ne sont ni vendues ni louées."]),
    ("Hébergement et journaux techniques", ["Le site est hébergé par Cloudflare, Inc. (États-Unis). Comme tout hébergeur, Cloudflare enregistre l'adresse IP et le navigateur des visiteurs dans des journaux techniques, pour faire fonctionner et protéger le site. Base légale : notre intérêt légitime à assurer la sécurité du site. Ce transfert hors de l'Union européenne s'appuie sur la certification de Cloudflare, Inc. au cadre de protection des données UE-États-Unis (Data Privacy Framework), reconnu par la décision d'adéquation de la Commission européenne du 10 juillet 2023."]),
    ("Mesure d'audience", ["Nous utilisons Cloudflare Web Analytics, le service de statistiques de notre hébergeur, pour connaître la fréquentation du site et sa vitesse. Il recueille la page consultée, la page de provenance, le type de navigateur et d'appareil, le pays et le temps de chargement. Il ne dépose aucun cookie et n'enregistre rien sur votre appareil : il produit uniquement des statistiques globales. Base légale : notre intérêt légitime à connaître la fréquentation du site. Le script est chargé depuis static.cloudflareinsights.com ; les données sont traitées par Cloudflare, Inc., dans les conditions de transfert décrites ci-dessus. Durée : fixée par Cloudflare, qui ne la publie pas."]),
    ("Cookies et ressources tierces", ["Ce site ne dépose aucun cookie et n'utilise aucun traceur nécessitant votre consentement : aucun bandeau n'est donc nécessaire. Les polices et les photos sont servies par le site lui-même ; seul le script de statistiques décrit ci-dessus vient d'un service de Cloudflare, déjà hébergeur du site.",
        "Le bouton WhatsApp et les liens d'appel n'envoient rien avant que vous cliquiez. Si vous nous écrivez sur WhatsApp, le service est fourni par WhatsApp (groupe Meta), selon sa propre politique de confidentialité."]),
    ("Vos droits", ["Vous pouvez accéder à vos données, les corriger, les faire effacer, en limiter l'usage, vous opposer à leur traitement et en demander une copie. Écrivez à contact@plomberie-duval.example : nous répondons sous un mois. Si la réponse ne vous satisfait pas, vous pouvez saisir la CNIL (cnil.fr, 3 place de Fontenoy, 75007 Paris)."]),
    ("Sécurité", ["Le site est servi uniquement en HTTPS, avec des en-têtes de sécurité qui limitent les scripts autorisés. En cas de fuite de données, nous prévenons la CNIL sous 72 heures et, si le risque est élevé, les personnes concernées."]),
    ("Mise à jour", ["Politique mise à jour le 17 décembre 2026."]),
]

# ---------- CGV ----------
CGV = [
    ("Objet", "Les présentes conditions s'appliquent aux prestations de plomberie et de chauffage réalisées par Plomberie Duval chez les particuliers. Site de démonstration : ces conditions sont un modèle à faire relire par un professionnel du droit avant tout usage réel."),
    ("Devis", ["Aucune intervention ne commence sans devis écrit et détaillé, y compris en urgence : pour un dépannage, le plombier établit le devis sur place et vous le signez avant qu'il commence. Le devis indique le prix de chaque prestation, des pièces et du déplacement, toutes taxes comprises.",
               "Le devis est gratuit. Pour un chantier, il est valable trois mois et les travaux commencent après sa signature."]),
    ("Prix", "Les prix sont exprimés en euros toutes taxes comprises. Taux horaire de main-d'œuvre : [À COMPLÉTER] € TTC. Le déplacement pour un dépannage est facturé {metz} € à Metz et {zone} € jusqu'à {rayon} km ; le déplacement pour un devis est gratuit. Les interventions de nuit, le week-end et les jours fériés sont majorées de {majoration} % sur la main-d'œuvre ; la majoration est annoncée avant le départ et figure sur le devis."),
    ("Délais", "Dépannage : intervention dans la journée à Metz, en général sous une heure, selon la disponibilité de l'équipe. Chantier : la date de début et la durée des travaux sont écrites sur le devis."),
    ("Paiement", "Dépannage : paiement à la fin de l'intervention, par carte bancaire, virement, chèque ou espèces. Chantier : acompte de 30 % à la commande, solde à la réception des travaux."),
    ("Droit de rétractation", ["Pour un contrat signé à votre domicile, vous disposez de 14 jours à compter de la signature pour vous rétracter, sans avoir à vous justifier, en nous envoyant le formulaire ci-dessous ou toute déclaration claire, par courrier ou par e-mail. Si vous avez demandé que les travaux commencent avant la fin de ce délai, vous payez la part déjà réalisée. Nous remboursons les sommes versées dans les 14 jours, par le même moyen de paiement.",
               "Exception : il n'y a pas de droit de rétractation pour les travaux d'entretien ou de réparation à réaliser en urgence à votre domicile et que vous avez expressément demandés, dans la limite des pièces et travaux strictement nécessaires pour répondre à l'urgence (article L221-28 du Code de la consommation).",
               "Formulaire de rétractation, à renvoyer à Plomberie Duval, 12 rue de l'Exemple, 57000 Metz, ou à contact@plomberie-duval.example : « Je vous notifie par la présente ma rétractation du contrat portant sur la prestation de services ci-dessous. Commandé le : … Nom du consommateur : … Adresse du consommateur : … Signature (seulement pour un envoi papier) : … Date : … »"]),
    ("Garanties", ["Garanties légales : vous bénéficiez de la garantie légale de conformité (articles L217-3 et suivants du Code de la consommation) pour les équipements fournis et de la garantie des vices cachés (articles 1641 et suivants du Code civil). Pour les travaux qui y sont soumis, s'appliquent aussi la garantie de parfait achèvement (un an), la garantie de bon fonctionnement (deux ans) et la garantie décennale.",
                   "Assurance décennale : [À COMPLÉTER : nom et coordonnées de l'assureur, zone couverte]. Ces références figurent aussi sur chaque devis et chaque facture. Les équipements posés sont en plus couverts par la garantie du fabricant."]),
    ("Réclamations et litiges", ["Pour toute réclamation, écrivez à contact@plomberie-duval.example ou au 12 rue de l'Exemple, 57000 Metz ; nous répondons sous 15 jours.",
                                 "Si aucune solution n'est trouvée, vous pouvez recourir gratuitement au médiateur de la consommation : [À COMPLÉTER : nom, adresse postale et site internet du médiateur]. Les présentes conditions sont soumises au droit français."]),
]

# ---------- Blog : trois articles d'environ 500 mots, prix indicatifs ----------
BLOG = [
    {
        "page": "blog-fuite-d-eau-que-faire.html",
        "title": "Fuite d'eau : que faire en attendant le plombier ?",
        "description": "Fuite d'eau chez vous : les bons gestes dans les dix premières minutes, comment trouver le robinet d'arrêt, quoi dire au plombier et à l'assurance.",
        "h1": "Fuite d'eau à la maison : les bons gestes, minute par minute",
        "date": "2026-11-18",
        "photo": "photo-1637939157381-fe0d03755314", "alt": "Goutte d'eau tombant d'un robinet",
        "resume": "Couper l'eau, protéger l'électricité, limiter les dégâts, puis appeler : l'ordre compte.",
        "sections": [
            (None, ["Une fuite surprend toujours au mauvais moment : un dimanche soir, juste avant de partir au travail, en pleine nuit. Les gestes qui limitent les dégâts sont simples et prennent quelques minutes. Voici dans quel ordre les faire."]),
            ("1. Couper l'arrivée d'eau", [
                "C'est le geste qui compte le plus. Le robinet d'arrêt général se trouve en principe près du compteur d'eau : dans une cave, un placard technique, un regard dans le jardin, ou sur le palier dans un immeuble. Il suffit de le tourner dans le sens des aiguilles d'une montre jusqu'à la butée.",
                "Si la fuite vient d'un seul appareil (WC, lave-linge, évier), un petit robinet d'arrêt est souvent placé juste avant lui. Le fermer permet de garder l'eau dans le reste du logement. Profitez d'un jour calme pour repérer ces robinets : le jour de la fuite, vous gagnerez de précieuses minutes.",
            ]),
            ("2. Mettre l'électricité à l'abri", [
                "L'eau et l'électricité ne font pas bon ménage. Si l'eau coule près d'une prise, d'un luminaire ou du tableau électrique, coupez le disjoncteur de la pièce, voire le disjoncteur général. Ne touchez pas un appareil électrique les pieds dans l'eau.",
            ]),
            ("3. Limiter les dégâts", [
                "Épongez, placez une bassine sous la fuite, surélevez les meubles et les cartons, roulez les tapis. Si un plafond gonfle sous le poids de l'eau, éloignez-vous : il peut céder. En appartement, prévenez sans attendre le voisin du dessous, et celui du dessus si l'eau semble venir de chez lui.",
                "Prenez quelques photos de la fuite et des dégâts avant de nettoyer : elles serviront pour l'assurance.",
            ]),
            ("4. Appeler le plombier, avec les bonnes informations", [
                "Au téléphone, dites d'où vient l'eau (sous l'évier, au plafond, derrière les WC), depuis quand, si vous avez réussi à couper l'eau, et si le logement est une maison ou un appartement. Ces détails permettent au plombier de prévoir les bonnes pièces et de vous annoncer un prix avant de venir.",
                "Méfiez-vous des numéros trouvés sur des prospectus glissés dans la boîte aux lettres qui ne donnent ni adresse ni prix. Un artisan sérieux vous annonce le coût du déplacement et un ordre de prix au téléphone.",
            ]),
            ("Combien coûte la réparation d'une fuite ?", [
                "À titre indicatif, une fuite courante (joint, raccord, flexible, mécanisme de chasse) se répare entre 90 et 200 € TTC hors déplacement. Une portion de tuyau encastré, qu'il faut ouvrir puis refermer, coûte davantage, souvent entre 250 et 600 €. La nuit, le week-end et les jours fériés, la main-d'œuvre est majorée. Ces prix sont indicatifs : seul le devis fait foi.",
            ]),
            ("Et l'assurance ?", [
                "Déclarez le dégât des eaux à votre assureur dans les cinq jours ouvrés. En copropriété, un constat amiable dégât des eaux se remplit avec le voisin concerné. Gardez la facture du plombier : elle indique la cause de la fuite, ce que l'assureur demandera presque toujours.",
                "Une fois la fuite réparée, pensez à surveiller votre compteur pendant quelques jours : s'il tourne encore alors que tout est fermé, une seconde fuite, cachée celle-là, peut justifier une recherche de fuite.",
            ]),
        ],
        "service": "fuite",
    },
    {
        "page": "blog-quand-changer-sa-chaudiere.html",
        "title": "Quand changer sa chaudière ? Les signes à surveiller",
        "description": "Âge, pannes, consommation, pièces introuvables : les signes qui montrent qu'il est temps de changer de chaudière, et le budget indicatif à prévoir.",
        "h1": "Réparer ou remplacer sa chaudière : comment trancher",
        "date": "2026-10-07",
        "photo": "photo-1751486289950-5c4898a4c773", "alt": "Tuyaux isolés et manomètre dans une chaufferie",
        "resume": "Une chaudière ne prévient pas toujours avant de lâcher. Quelques signes ne trompent pas.",
        "sections": [
            (None, ["Une chaudière peut fonctionner longtemps, mais pas éternellement. Faut-il la réparer une fois de plus, ou la remplacer ? La réponse dépend de son âge, de son état et de ce que coûtent les réparations à venir. Voici les signes à surveiller et la façon de faire le calcul."]),
            ("Son âge", [
                "Une chaudière gaz murale dure en moyenne quinze à vingt ans, parfois plus si elle a été entretenue chaque année. Passé quinze ans, chaque panne doit poser la question du remplacement : les pièces se raréfient, leur prix augmente, et le rendement d'un appareil ancien est nettement inférieur à celui d'un modèle récent à condensation.",
                "L'année de fabrication figure sur la plaque signalétique, souvent derrière la trappe en façade, ou sur l'attestation d'entretien.",
            ]),
            ("Les pannes à répétition", [
                "Une panne isolée n'a rien d'alarmant. Deux ou trois interventions dans le même hiver, en revanche, sont un signal. Additionnez le coût des réparations des deux dernières années : s'il approche le tiers du prix d'une chaudière neuve, le remplacement devient souvent le choix le plus raisonnable.",
            ]),
            ("La consommation qui grimpe", [
                "À usage égal, une facture de gaz qui augmente d'année en année trahit un appareil qui s'encrasse ou qui vieillit. L'entretien annuel permet de régler la combustion, mais il ne rend pas sa jeunesse à un échangeur fatigué.",
            ]),
            ("Les signes à ne jamais ignorer", [
                "Une flamme jaune ou orangée au lieu de bleue, des traces noires autour de l'appareil, une odeur inhabituelle, des maux de tête dans la pièce : arrêtez la chaudière, aérez et faites-la contrôler sans attendre. Ce peut être le signe d'une mauvaise combustion et d'un risque de monoxyde de carbone. Un détecteur de monoxyde près de la chaudière est une précaution peu coûteuse.",
                "Moins graves mais révélateurs : la pression qui chute souvent, l'eau chaude qui alterne entre chaud et froid, des bruits de claquement au démarrage.",
            ]),
            ("Quel budget prévoir ?", [
                "À titre indicatif, le remplacement d'une chaudière gaz murale à condensation coûte entre 3 400 et 6 000 € TTC, pose et mise en service comprises, selon la puissance, la production d'eau chaude et les travaux annexes (conduit, désembouage, thermostat). Les prix sont indicatifs : seul un devis établi après visite fait foi.",
                "Des aides publiques existent selon les équipements et les ressources du foyer ; leurs conditions changent régulièrement. Vérifiez-les sur les sites officiels au moment de votre projet, avant de signer le devis.",
            ]),
            ("Le bon moment pour changer", [
                "Le printemps et l'été sont les meilleures saisons : les délais sont courts, vous avez le temps de comparer, et une journée sans chauffage ne gêne personne. Attendre la panne de janvier, c'est risquer de choisir dans l'urgence, et de grelotter quelques jours.",
            ]),
            ("Bien comparer les devis", [
                "Deux devis ne se comparent que s'ils décrivent la même chose. Vérifiez que chacun précise la marque et la référence de la chaudière, la puissance, la dépose et l'évacuation de l'ancien appareil, le conduit, la mise en service et la garantie. Un prix plus bas qui oublie le conduit ou le désembouage finit souvent par coûter plus cher. N'hésitez pas à demander à l'artisan pourquoi il propose tel modèle plutôt qu'un autre.",
            ]),
        ],
        "service": "chaudiere",
    },
    {
        "page": "blog-prix-debouchage.html",
        "title": "Combien coûte un débouchage ? Prix indicatifs",
        "description": "Prix indicatifs d'un débouchage d'évier, de WC ou de canalisation, ce qui fait varier la facture, et comment éviter que le bouchon revienne.",
        "h1": "Le prix d'un débouchage, évier, WC ou canalisation",
        "date": "2026-09-15",
        "photo": "photo-1676210133055-eab6ef033ce3", "alt": "Plombier démontant un siphon sous un évier",
        "resume": "Évier, WC, colonne : ce que vous paierez, et pourquoi la facture varie autant.",
        "sections": [
            (None, ["Un évier qui ne se vide plus ou des WC qui débordent : le débouchage fait partie des dépannages les plus fréquents. Son prix varie pourtant beaucoup d'un cas à l'autre. Voici des fourchettes indicatives et ce qui les fait bouger, pour savoir à quoi vous attendre avant d'appeler."]),
            ("Les prix indicatifs", [
                "Ces fourchettes s'entendent TTC, déplacement non compris, en journée et en semaine. Elles sont indicatives : seul le prix annoncé avant l'intervention fait foi.",
            ]),
            ("Ce qui fait varier la facture", [
                "L'endroit du bouchon est le premier critère. Un bouchon dans le siphon, juste sous l'évier, se règle en quelques minutes. S'il se trouve plus loin dans la canalisation, il faut un furet électrique ; s'il bloque l'évacuation principale de la maison, la haute pression devient nécessaire, avec un matériel plus lourd.",
                "L'accès compte aussi : un regard enterré dans le jardin, une colonne dans une gaine technique ou un WC suspendu demandent plus de temps. Enfin, l'horaire : la nuit, le week-end et les jours fériés, la main-d'œuvre est majorée. Un artisan sérieux vous l'annonce avant de se déplacer.",
            ]),
            ("Le passage caméra, quand est-il utile ?", [
                "Si le même bouchon revient tous les deux mois, ce n'est plus un bouchon : c'est un défaut. Une contre-pente, des racines, un tuyau écrasé ou un raccord décalé retiennent les déchets. Une inspection par caméra, entre 150 et 300 € à titre indicatif, permet de voir l'intérieur du tuyau et de décider en connaissance de cause s'il faut réparer.",
            ]),
            ("Qui paie, locataire ou propriétaire ?", [
                "Le débouchage lié à l'usage normal du logement (graisses, cheveux, lingettes) est en principe à la charge du locataire. Si la cause vient de la canalisation elle-même ou d'une colonne commune, la dépense revient au propriétaire ou à la copropriété. La facture du plombier précise la cause : gardez-la.",
            ]),
            ("Éviter que ça recommence", [
                "La plupart des bouchons s'évitent avec quelques habitudes : jeter les graisses de cuisson à la poubelle plutôt que dans l'évier, poser une grille sur la bonde de douche, ne jamais mettre de lingettes dans les WC même si l'emballage les dit jetables, et verser de temps en temps une casserole d'eau bien chaude dans l'évier de la cuisine.",
                "Évitez en revanche d'enchaîner les produits déboucheurs chimiques : ils abîment les joints et les tuyaux en PVC, et compliquent le travail du plombier s'il doit démonter derrière vous.",
            ]),
            ("Ce que vous pouvez tenter avant d'appeler", [
                "Pour un évier ou un lavabo, la ventouse règle souvent le problème : bouchez le trop-plein avec un chiffon humide, laissez quelques centimètres d'eau et pompez énergiquement une dizaine de fois. Vous pouvez aussi démonter le siphon, une bassine en dessous, et le nettoyer à la main. Si l'eau ne s'écoule toujours pas, ou si plusieurs appareils sont bouchés en même temps, le bouchon est plus loin dans la canalisation : c'est le moment d'appeler.",
                "Au téléphone, précisez quels appareils sont touchés, depuis quand, et si vous êtes en maison ou en immeuble. Ces informations permettent d'apporter directement le bon matériel et de vous annoncer un prix fiable.",
            ]),
        ],
        "tableau": [("Évier ou lavabo (siphon)", "70 à 120 €"), ("WC", "90 à 160 €"), ("Douche ou baignoire", "80 à 140 €"), ("Canalisation au furet électrique", "110 à 220 €"), ("Évacuation principale à la haute pression", "200 à 450 €")],
        "service": "debouchage",
    },
]
