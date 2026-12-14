"""French copy for the simple site (vous, plain and short). Same keys as T["en"] / WHY["en"] in simple-site.py."""


def fr(G, I, BL, GB):
    t = {
      "signin": "Se connecter", "footer": ["Google", "Instagram", "Tarifs", "Comment ça marche", "Pourquoi ça marche", "Qui sommes-nous", "Investisseurs", "Conditions", "Confidentialité", "Cookies", "Mentions légales"],
      "other": "Français", "cookies": "Paramètres des cookies",
      "legal": "BabyRock est un produit de BabyFactory LTD, société britannique (numéro 17523851). Sans lien avec Google ni Meta.",
      "ask": "Que voulez-vous que l’on gère pour vous ?", "unsure": "Besoin d’aide ? On vous aide à démarrer",
      "choice": {"both": ("Google et Instagram", "Avis, fiche, commentaires, publications"), "google": ("Google", "Avis et fiche"), "instagram": ("Instagram", "Commentaires et publications")},
      "free": "30 jours gratuits, puis {p}/mois", "start": "Essayer 30 jours gratuits", "then": "Puis {p}/mois. Résiliable à tout moment.",
      "ai": "Votre assistante IA sur WhatsApp", "example": "Exemple de conversation",
      "chat": {
        "review": ("de Léa. J’ai répondu pour vous :", "Merci beaucoup, Léa ! À très vite pour le petit-déjeuner."),
        "low": ("de Paul : 15 minutes d’attente. J’ai préparé une réponse. Je la publie ?", "Oui, publie-la"),
        "comment": ("Nouveau commentaire de Claire : « Vous ouvrez à quelle heure dimanche ? » J’ai répondu :", "De 8 h à 14 h. À dimanche !"),
        "photo": ("Notre cheesecake est de retour", "Une part de cheesecake aux fruits rouges"),
        "post": ("Votre publication est prête pour {where} :", "Notre cheesecake aux fruits rouges est de retour dès aujourd’hui. Venez tôt, il part vite.", "Je la publie ?", "Publier"),
        "where": {"both": "Google et Instagram", "instagram": "Instagram"},
        "booking": ("Réservation Instagram", "Table pour 4, samedi 21 h, de la part de Marie. Je confirme ?", "Confirmer", "Proposer une autre heure")},
      "get": "Ce que vous obtenez", "end": "Des clients plus engagés et un commerce en meilleure santé.", "more": "En savoir plus", "faq": "Bon à savoir",
      "q": {
        "install": ("Faut-il installer quelque chose ?", "Non. Vous nous parlez sur WhatsApp, via Rosalia, votre assistante IA. Il y a aussi un espace en ligne."),
        "tone": ("Les réponses auront-elles mon ton ?", "Oui. Dites-nous votre ton une fois, et modifiez n’importe quelle réponse quand vous voulez."),
        "after": ("Que se passe-t-il après les 30 jours ?", "Votre formule démarre au prix affiché. Résiliez avant et vous ne payez rien."),
        "who": ("C’est Google ou Meta ?", "Non. BabyRock est une société indépendante. Vous vous connectez avec leur propre connexion, et nous ne voyons jamais votre mot de passe."),
        "low": ("Vous répondez seuls aux mauvais avis ?", "Non. Les réponses aux avis de 1 à 3 étoiles vous arrivent d’abord sur WhatsApp."),
        "limit": ("Y a-t-il une limite de réponses aux avis ?", "Non. Chaque nouvel avis reçoit une réponse."),
        "noprofile": ("Mon commerce n’est pas encore sur Google Maps. Je peux commencer ?", "Il vous faut d’abord une fiche d’établissement Google. <a href=\"/add-business-to-google-maps/\" hreflang=\"en\">Voici comment l’ajouter</a> (en anglais)."),
        "igtype": ("Quels comptes Instagram fonctionnent ?", "Les comptes professionnels, entreprise ou créateur. Le changement est gratuit dans les paramètres d’Instagram."),
        "own": ("Puis-je continuer à publier moi-même ?", "Oui. Nous travaillons avec vous et ne supprimons jamais ce que vous publiez."),
        "neg": ("Et les commentaires négatifs ?", "Ils vous arrivent sur WhatsApp au lieu de recevoir une réponse automatique."),
        "contract": ("Y a-t-il un engagement ?", "Non. Les formules se renouvellent chaque mois. Résiliez quand vous voulez depuis votre espace."),
        "tax": ("Le prix est-il définitif ?", "Oui, aucune taxe n’est ajoutée. Les commerces au Royaume-Uni paient en livres, tous les autres en euros."),
        "change": ("Puis-je changer de formule plus tard ?", "Oui, depuis votre espace, quand vous voulez."),
        "twice": ("Faut-il une carte ?", "Oui, pour démarrer les 30 jours. Vous payez 0 € aujourd’hui. Un essai gratuit par compte.")},
      "home": {"title": "Avis Google et Instagram gérés pour vous | BabyRock", "desc": "Nous répondons à vos avis Google et à vos commentaires Instagram, et transformons vos photos en publications. Vous gardez la main sur WhatsApp. 30 jours gratuits.",
        "h1": "Votre Google et votre Instagram, gérés pour vous", "sub": "Nous répondons à vos avis et commentaires, et transformons vos photos en publications. Vous gardez la main sur WhatsApp.",
        "h2": "On s’occupe de tout. Vous dites oui.", "p": "Nous répondons aux bons avis pour vous. Tout ce qui est délicat, et chaque publication, attend votre accord.",
        "ticks": ["30 jours gratuits", "Résiliable à tout moment", "Rien à installer"],
        "get": [("⭐", "Avis et commentaires répondus", "Avec votre ton, sur Google et Instagram, y compris les avis Google de vos 2 derniers mois."), ("📸", "Publications et Stories à partir de vos photos", "Envoyez une photo sur WhatsApp. Nous écrivons la publication, vous appuyez sur Publier."),
                ("📅", "Réservations depuis Instagram", "Vos clients réservent en message privé. Vous confirmez d’un geste, et nous leur rappelons le rendez-vous."), ("🛍️", "Commandes depuis Instagram", "Les commandes à emporter arrivent sur WhatsApp avec les détails. Vous acceptez, nous répondons au client."),
                ("🕒", "Une fiche toujours à jour", "Horaires de fêtes, téléphone, photos sur Google. Il suffit de nous le dire."), ("💬", "Tout depuis WhatsApp", "Rien à installer. Tout ce qui est délicat attend votre accord.")]},
      "google": {"title": "Gestion de votre fiche Google depuis WhatsApp | BabyRock", "desc": "Nous répondons à chaque avis Google, publions vos photos et gardons vos horaires à jour. Vous gardez la main sur WhatsApp. 30 jours gratuits, puis à partir de 19 € par mois.",
        "h1": "Votre fiche Google et vos avis, gérés pour vous", "sub": "Nous répondons à chaque avis et gardons votre fiche à jour. Vous gardez la main sur WhatsApp.",
        "get": [("Chaque avis répondu", "Avec votre ton, sans limite mensuelle, y compris vos 2 derniers mois. Vous validez les réponses aux avis de 1 à 3 étoiles."), ("Publications et photos", "Jusqu’à 30 publications et 30 photos par mois, faites à partir de vos propres photos."), ("Horaires, téléphone et infos", "Modifiés quand vous le demandez, jours fériés compris. Demandez vos vues, appels et itinéraires quand vous voulez.")]},
      "instagram": {"title": "Gestion de votre Instagram depuis WhatsApp | BabyRock", "desc": "Nous répondons à vos commentaires Instagram avec votre ton et transformons vos photos en publications et Stories. Vous gardez la main sur WhatsApp. 30 jours gratuits.",
        "h1": "Votre Instagram, géré pour vous", "sub": "Nous répondons à vos commentaires et transformons vos photos en publications et Stories. Vous gardez la main sur WhatsApp.",
        "get": [("Commentaires répondus", "Avec votre ton. Tout ce qui est négatif vous arrive d’abord."), ("Publications et Stories à partir de vos photos", "Jusqu’à 30 publications et 60 Stories par mois. Nous les écrivons, vous appuyez sur Publier."), ("Idées et résultats", "Quoi partager cette semaine et pour les dates importantes, et quelles publications ont marché.")]},
      "pricing": {"title": "Tarifs BabyRock : Google, Instagram ou les deux, 30 jours gratuits", "desc": "Google 19 €, Instagram 29 €, les deux 39 € par mois. 30 jours gratuits, résiliable à tout moment. Prix définitif, sans taxe ajoutée.",
        "h1": "30 jours gratuits sur toutes les formules", "sub": "0 € aujourd’hui. Résiliez avant la fin des 30 jours et vous ne payez rien.", "h2": "Ce qui est inclus",
        "inc": [("Google", G, ["Réponse à chaque avis", "Vous validez les réponses de 1 à 3 étoiles", "Vos 2 derniers mois répondus", "30 publications et 30 photos par mois", "Horaires et infos à jour", "Vues, appels et itinéraires"]), ("Instagram", I, ["Réponses aux commentaires", "Commentaires négatifs envoyés à vous", "30 publications et 60 Stories par mois", "Idées de publications pour la semaine et les dates importantes", "Portée et abonnés"]), ("Toutes les formules", "", ["Rosalia, votre assistante IA, sur WhatsApp", "Espace en ligne", "Votre ton, modifiable quand vous voulez"])]},
      "how": {"title": "Comment marche BabyRock : choisir, connecter, démarrer | BabyRock", "desc": "Choisissez Google, Instagram ou les deux, connectez-vous avec leur connexion officielle et démarrez 30 jours gratuits. Ensuite, nous travaillons pendant que vous tenez votre commerce.",
        "h1": "Trois étapes, puis on s’occupe de tout", "sub": "Vous tenez votre commerce. Nous nous occupons de votre Google et de votre Instagram.",
        "steps": [("Choisir", "Google, Instagram ou les deux."), ("Connecter", "Avec la connexion officielle de Google ou d’Instagram. Nous ne voyons jamais votre mot de passe."), ("Démarrer 30 jours gratuits", "Ajoutez une carte, payez 0 € aujourd’hui et dites bonjour à Rosalia, votre assistante IA, sur WhatsApp.")],
        "h2": "Ce que nous faisons, et ce qui attend votre accord", "lists": [("Nous le faisons pour vous", ["Réponses aux avis 4 et 5 étoiles", "Réponses aux commentaires sympathiques", "Idées et rappels pour les dates importantes"]), ("Nous vous demandons d’abord", ["Réponses aux avis de 1 à 3 étoiles", "Commentaires négatifs ou délicats", "Chaque publication et Story", "Changements d’horaires, de téléphone ou d’infos"])]},
      "about": {"title": "Qui sommes-nous : l’équipe qui gère votre Google et votre Instagram | BabyRock", "desc": "BabyRock est fait par BabyFactory LTD, société britannique. Nous nous occupons de votre fiche Google et de votre Instagram, et vous gardez la main sur WhatsApp.", "h1": "Qui sommes-nous",
        "body": [("Benjamin Pommeraud, fondateur", "Commerçants, restaurateurs, coiffeurs : ils sont excellents dans leur métier, mais personne n’a le temps d’exceller dans son métier et de faire son propre marketing. Les grandes marques ont des équipes pour ça. BabyRock le fait pour tous les autres."),
          ("Ce que nous faisons", "Nous répondons aux avis et aux commentaires dans la langue de vos clients, transformons vos photos en publications et Stories, vous suggérons quoi publier et gardons vos horaires et infos à jour. Vous nous parlez sur WhatsApp via Rosalia, votre assistante IA, jour et nuit."),
          ("Vous gardez la main", "Nous répondons aux bons avis et aux commentaires sympathiques pour que vous n’ayez pas à le faire. Tout ce qui est délicat attend votre accord. Modifiez ou désactivez ce que vous voulez, quand vous voulez."),
          ("La société", "BabyRock est un produit de BabyFactory LTD, immatriculée au Royaume-Uni sous le numéro 17523851. Écrivez-nous à contact@babyrock.ai.")]},
      "guide": {"h": "Ou laissez-nous le faire pour vous", "p": "Nous répondons à vos avis, publions vos photos et gardons vos horaires à jour. Vous gardez la main sur WhatsApp."},
    }
    why = {"title": "Pourquoi ça marche : ce que disent les études sur les avis et l’engagement | BabyRock", "desc": "Des études publiées sur ce qui se passe quand un commerce répond à ses avis, garde sa fiche Google complète et répond à ses clients. Chaque chiffre a sa source.",
      "h1": "Des clients plus engagés, un commerce en meilleure santé", "sub": "Ce que disent les études publiées sur le travail que nous faisons pour vous.",
      "groups": [
       ("Répondez à vos avis", [
         ("80 %", "des gens disent qu’ils choisiraient plutôt un commerce qui répond à tous ses avis.", "BrightLocal, 2026. Enquête auprès de 1 002 adultes aux États-Unis.", BL),
         ("89 %", "attendent du gérant qu’il réponde aux avis.", "BrightLocal, 2026. Enquête auprès de 1 002 adultes aux États-Unis.", BL),
         ("+12 %", "d’avis, et une note en hausse de 0,12 étoile, pour les hôtels qui se sont mis à répondre.", "Proserpio et Zervas, Marketing Science, 2017. Hôtels sur TripAdvisor.", "https://doi.org/10.1287/mksc.2017.1043")]),
       ("Meilleures notes, plus de ventes", [
         ("5 à 9 %", "de chiffre d’affaires en plus pour chaque étoile supplémentaire.", "Michael Luca, Harvard Business School, 2016. Restaurants sur Yelp.", "https://econpapers.repec.org/RePEc:hbs:wpaper:12-016"),
         ("49 %", "plus souvent complet avec une demi-étoile de plus.", "Anderson et Magruder, The Economic Journal, 2012. Restaurants de San Francisco sur Yelp.", "https://doi.org/10.1111/j.1468-0297.2012.02512.x")]),
       ("Gardez votre fiche Google complète", [
         ("70 %", "de chances en plus qu’un client se déplace quand la fiche est complète.", "Aide Fiche d’établissement Google.", GB),
         ("50 %", "de chances en plus qu’il envisage d’acheter.", "Aide Fiche d’établissement Google.", GB),
         ("2,7 fois", "plus de chances qu’il vous juge digne de confiance.", "Aide Fiche d’établissement Google.", GB)]),
       ("Échangez avec vos clients sur les réseaux", [
         ("73 %", "disent qu’ils iront chez un concurrent si une marque ne leur répond pas.", "Sprout Social. Enquête auprès d’utilisateurs des réseaux sociaux.", "https://sproutsocial.com/insights/social-media-statistics/"),
         ("20 à 40 %", "de dépenses en plus chez les clients qui échangent avec une entreprise sur les réseaux.", "Bain &amp; Company, 2011. Enquête auprès de plus de 3 000 personnes.", "https://www.bain.com/insights/putting-social-media-to-work/")])],
      "note": "Ce sont des études indépendantes sur d’autres entreprises, pas des résultats de BabyRock. Les vôtres dépendront de votre commerce."}
    return _nbsp(t), _nbsp(why)


def _nbsp(x):
    """French typography: keep : ? ! ; and » on the line of the word before them (no-break space)."""
    import re
    if isinstance(x, str): return re.sub(r" ([:?!;»])", "\u00a0\\1", x).replace("« ", "«\u00a0")
    if isinstance(x, dict): return {k: _nbsp(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(_nbsp(v) for v in x)
    return x
