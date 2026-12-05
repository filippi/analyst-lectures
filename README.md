# Météorologie des feux de végétation

[Lire le cours](https://filippi.github.io/analyst-lectures/) · [Parcourir les sources en français](FR/index.md)

Le cours s’adresse aux analystes qui relient la météorologie au comportement des incendies. Il associe un [catalogue illustré](FR/phenomenes.md), les [instruments et observations](FR/instruments.md) et la [démarche d’analyse](FR/analyse.md). La [revue](FR/revue.md), la [bibliographie annotée](FR/bibliographie.md) et les [notices BibTeX](references.bib) documentent les mécanismes.

Le [guide international des formations et ressources](documentation/index.md) et ses exercices restent en anglais dans le répertoire commun `documentation/`. Ils ouvrent la rubrique Documentation des quatre éditions du cours.

## Éditer et prévisualiser

Les pages du cours sont les fichiers Markdown de `FR/`, `EN/`, `ES/` et `PT/`. Donner à chaque page un seul titre de niveau 1. Les liens relatifs entre fichiers `.md`, vers les figures et vers les références fonctionnent dans le dépôt. Le générateur adapte les liens pour le site.

Pour chaque feu étudié dans une nouvelle fiche, rapprocher les détections THERRA du lieu et de la date de la publication. Afficher la clé courte cliquable près du cas. Consigner la clé native, la version de l’archive et la portée du rapprochement dans le [répertoire des feux](FR/feux-therra.md). Si plusieurs clés correspondent, préciser le secteur ou le passage associé à chacune. Si aucune ne convient, indiquer la fenêtre et la zone recherchées.

Avec Python 3.10 ou ultérieur et Pandoc installé, depuis la racine du dépôt :

```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory _site
```

Ouvrir [l’aperçu local](http://localhost:8000/). Le générateur vérifie les pages, les ancres et les médias internes. Le dossier `_site/` contient le résultat du rendu.

Le [cours radar sur Saumos](FR/lire-radar.md) associe le film Manim, les fenêtres radar et un contrôle des hauteurs sur les 480 tours natifs. [Rendu et reproduction des mesures](animations/radar/README.md)

Le [rejeu synoptique de Saumos](FR/lire-situation-synoptique.md) associe huit bulletins, les pictogrammes du catalogue, les fréquences GEFS et la vérification en station. [Données et reproduction du film](animations/synoptique/README.md)

## Traduire

La configuration [des langues](site/langues.json) prévoit le français, l’espagnol, l’anglais et le portugais. Les quatre éditions sont disponibles. Traduire les nouvelles pages en conservant leur chemin relatif, par exemple `ES/analyse.md` et `PT/analyse.md`. Les titres et le texte du lien peuvent être traduits librement. Les ancres bibliographiques explicites, par exemple `r26`, restent communes. Pendant une traduction partielle, un lien explicite vers `../FR/chapitre.md` peut renvoyer à la source française.

Le sélecteur d’une page présente les langues dans lesquelles le même chapitre existe. Pour ajouter le grec, définir `el` et ses libellés dans la configuration, puis ajouter `EL/index.md`. Les mêmes pictogrammes, figures et vidéos sont utilisés par toutes les éditions. Les légendes et les descriptions accessibles appartiennent au Markdown de chaque langue.

## Produire les figures et les animations

Les [pictogrammes SVG](assets/pictos/) ont des noms de fichiers stables et ne contiennent aucun texte. Les figures et vidéos sont dans [assets/figures](assets/figures/). Les scènes Manim illustrent la [bascule du vent](animations/bascule.py) et le [passage du panache sec au pyroCu](animations/panache_pyrocu.py). Les commentaires, transcriptions et légendes d’un futur enregistrement audio peuvent être ajoutés au chapitre qui l’utilise, avec un lien vers le média hébergé ailleurs.

Après installation de FFmpeg, de Cairo, de Pango et de pkg-config, utiliser Python 3.12 ou 3.13 dans un environnement virtuel :

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r animations/requirements.txt
python animations/render.py
python animations/render_emagramme.py
python animations/profil_saumos.py
python animations/secteur_sec.py
python animations/blocage.py
python animations/kilmore.py
python animations/couche_limite.py
python animations/relief.py
python animations/lahaina.py
python animations/convection_feu.py
python animations/orages.py
python animations/rotation.py
python scripts/build.py
```

Le rendu produit une vidéo H.264 et extrait l’image fixe de sa dernière séquence. Les fichiers fournis permettent aussi de travailler sur le texte avec Python et Pandoc seuls.

## Leçon longue sur l’émagramme

La [leçon française](FR/lire-emagramme.md) reprend le scénario de Jean-Baptiste Filippi et Antonella Massaiu. Dans `animations/emagramme/fr.json`, chaque séquence comporte son texte à l’écran, ses notes pour le formateur et sa durée. Les deux exercices d’observation utilisent les fichiers archivés dans `assets/sondages` et `assets/saumos`. Le profil d’exercice peut être recréé avec `python animations/emagramme/generate_synthetic.py`. Le script de rendu produit le MP4 silencieux, son image de présentation, les chapitres, le commentaire WebVTT et le texte du formateur. Sur GitHub Actions, `--if-needed` contrôle les empreintes des scripts, des données et des cinq produits du film. Toute modification d’une entrée ou d’un média déclenche le recalcul. La commande sans option force le rendu complet. Le rendu synchronise aussi les minutages de la page française grâce aux identifiants de séquence.

### Consigne pour une leçon sur les modèles et les ensembles

> Choisir un épisode publié avec un cycle déterministe, les membres d’un ensemble et des observations indépendantes. Poser une question de briefing à une échéance précise. Sur une carte à grande échelle, suivre le déplacement du système. À validité et variable identiques, comparer le déterministe, la dispersion des membres et le franchissement d’un seuil défini. Masquer les observations pendant l’exercice, puis les révéler et expliquer ce qui aurait conduit à réviser le scénario au voisinage du feu. Donner producteur, cycle UTC, validité, climatologie du seuil et limites de représentativité.

Première application dans le cours : [la chaleur du 19 juillet 2022 sur l’ouest de l’Europe](FR/prevision.md#chaleur-ensemble).

## Reproduire les radiosondages du cours français

Les [profils archivés](assets/sondages/inventaire.json) permettent le calcul hors ligne. Utiliser un environnement Python 3.10 distinct du rendu Manim. Depuis la racine du dépôt :

```sh
python3.10 -m venv /tmp/analyst-sharppy
. /tmp/analyst-sharppy/bin/activate
python -m pip install numpy==1.23.5 matplotlib==3.7.5
python -m pip install --no-deps SHARPpy==1.4.0a5
python animations/sondages.py
python scripts/build.py
```

Pour refaire la collecte depuis les serveurs d’origine, lancer `python scripts/collecte_sondages.py --cache /tmp/analyst-archives`. L’option `--mf` accepte un répertoire contenant les JSON publics de Météo-France déjà téléchargés. Le fichier `assets/sondages/cas.csv` fixe les lieux, les repères UTC et les fiches concernées.

La montée partielle de Saumos du 25 juillet est également prolongée par la télémétrie publique du même ballon. Pour réextraire les tranches de pression, utiliser `python scripts/telemetrie_saumos.py 310-2-01868.json.gz` sur [l’archive SondeHub](https://history.sondehub.org/serial/310-2-01868.json.gz).

## Publier

Le [workflow GitHub Actions](.github/workflows/pages.yml) régénère les médias, construit les éditions disponibles et contrôle les liens. Une pull request déclenche la construction. Un envoi sur `main` publie également le résultat sur GitHub Pages. La source de déploiement, dans **Settings → Pages**, est **GitHub Actions**.

Le [cas de Saumos](FR/panache-pyrocu.md) donne les liens de téléchargement de la mosaïque MODIS et du radiosondage. Pour recalculer les médianes de la montée depuis le JSON Météo-France, lancer `python animations/profil_saumos.py /chemin/07510.2026072412.json`. Le rendu courant utilise le tableau de médianes versionné.
