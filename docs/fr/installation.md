# Guide d'installation simple

Aucune connaissance informatique n'est nécessaire. Si vous hésitez, prenez la **méthode 1 (copier-coller)** : elle fonctionne dans un assistant de discussion qui sait lire le texte que vous lui donnez.

## Méthode 1 — Copier-coller (sans installation)

1. Ouvrez <https://brain972.onrender.com/fine-print/> et cliquez sur **Copier les instructions** (ou ouvrez le fichier [`brain972-fine-print-prompt.txt`](../../downloads/brain972-fine-print-prompt.txt), sélectionnez tout et copiez).
2. Ouvrez une nouvelle conversation avec votre assistant (ChatGPT, Claude, Gemini ou autre), collez le texte et envoyez-le.
3. L'assistant répond qu'il est prêt. Collez alors votre contrat, ou joignez le PDF ou la photo si votre assistant les accepte.
4. Lisez la réponse rapide (environ 150 mots, 30 à 40 secondes). Répondez « analyse complète » pour tous les risques avec les citations exactes, ou posez une question : « Comment résilier ? », « Rédige le courriel avec ces questions. »

Remarque : le texte à coller est long (environ 3 600 mots). Certaines offres gratuites ou petits modèles peuvent le tronquer. Si la réponse n'utilise pas le format (points 🔴/🟠, ou citations de l'analyse complète), recollez les instructions en ajoutant : « Applique les instructions Brain972 Fine Print. »

## Méthode 2 — Téléchargement du ZIP

1. Téléchargez [`brain972-fine-print.zip`](../../downloads/brain972-fine-print.zip). Ne le décompressez pas pour l'importer.
2. Dans une application qui accepte les Skills personnalisés au format ZIP, importez-le à l'endroit prévu. L'archive contient un seul dossier `brain972-fine-print` à la racine, avec `SKILL.md` dedans : c'est la structure que décrit Anthropic pour Claude.
3. Activez le Skill, puis donnez votre contrat à l'assistant.

Pour les applications Claude, Anthropic indique d'activer l'exécution de code (Paramètres, Capacités), puis d'aller dans Personnaliser, Skills et d'importer le ZIP ([aide Anthropic](https://support.claude.com/en/articles/12512198-use-custom-skills)). Les noms des menus changent : suivez la page d'aide actuelle de l'éditeur.

## Méthode 3 — Installer le dossier (assistants pour développeurs)

Copiez le dossier `skills/brain972-fine-print/` dans le dossier de Skills de votre assistant, par exemple `~/.claude/skills/brain972-fine-print/` pour Claude Code. Les emplacements des autres outils sont dans le [guide anglais](../INSTALL.md) (sources de l'éditeur, non vérifiées par nous). Demandez ensuite : « Utilise Brain972 Fine Print sur ce contrat. »

## Ce que nous avons vérifié

Voir le tableau du [README](README.fr.md#ce-que-nous-avons-réellement-testé). Nous n'avons pas installé le Skill via l'interface de chaque éditeur : si une étape diffère chez vous, suivez l'aide de votre application et dites-le-nous.

## Bonnes pratiques

- Donnez le contrat **en entier**, annexes et conditions générales comprises.
- Photos : à plat, bien éclairées, une page par photo, les quatre coins visibles. L'assistant doit vous dire si un passage est illisible.
- Masquez ce qui n'est pas nécessaire (numéro de pièce d'identité, IBAN).
- Indiquez votre pays si le contrat ne le précise pas.
- Ne considérez jamais le résultat comme une décision. Pour un engagement important, faites relire le contrat par un professionnel (avocat, notaire, association de consommateurs).
