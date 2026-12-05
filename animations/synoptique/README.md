# Lire la situation synoptique avant de prévoir le comportement du feu

Le [cours en français](../../FR/lire-situation-synoptique.md) rejoue huit fenêtres de trois heures en heure de Paris. Les archives GEFS, AROME et ERA5T ont des rôles et des horloges distincts. Les 31 lignes de la grille de lecture reprennent les pictogrammes et les liens du catalogue français.

## Refaire le film

Depuis la racine du cours, avec les dépendances Manim du dépôt, FFmpeg et Pandoc :

```sh
python animations/render_synoptique.py --if-needed
python scripts/build.py
```

Sans l’option, le rendu est intégral. Le script actualise les tableaux et les minutages de la page, les illustrations, les chapitres MP4/WebVTT, les sous-titres et les notes. Les tables et les fenêtres numériques nécessaires sont [incluses dans le dépôt](../../assets/synoptique). Le rendu courant fonctionne hors ligne. Le scénario, les horaires de priorité et les questions sont éditables dans `parcours.py`. Les couleurs bleues en tirets indiquent Z500 et les isobares noires la pression au niveau de la mer. Toutes les latitudes sont tracées dans l’ordre croissant vers le nord.

## Reprendre l’ensemble NOAA

Le script utilise NumPy, Python 3.10+ et les outils ecCodes `grib_get` et `grib_get_data` dans le PATH. Depuis la racine du cours :

```sh
python animations/synoptique/collecter_gefs.py /tmp/gefs-saumos-2026072412
```

Le cache conserve uniquement des valeurs décodées par membre et des sous-domaines du contrôle. Utiliser un répertoire vide pour une vérification indépendante des sources distantes. Chaque champ lu possède une URL d’objet reconstituable, une plage d’octets, une empreinte SHA-256 et la date de modification annoncée par S3 dans `inventaire_gefs.csv`. Former l’URL en ajoutant la colonne `object` à `https://noaa-gefs-pds.s3.amazonaws.com/gefs.20260724/12/atmos/pgrb2ap5/`. L’index est l’URL de l’objet suivie de `.idx`. Les limites des messages GRIB, le cycle, le numéro de perturbation et l’échéance sont contrôlés au décodage. Pour auditer les seuils au point 45° N, 1° O, utiliser `membres.csv` (contrôle plus 30 membres). La validité à 17 h de Paris correspond à 15 UTC, H+27 du cycle du 24 à 12 UTC.

- **CAPE.** Champ CAPE « 180–0 mb above ground » de GEFS, en J/kg. Le seuil inclusif vaut 500 J/kg.
- **Pluie.** Champ APCP au sol (kg/m², soit mm d’eau). La différence de deux cumuls de même origine isole trois heures lorsque le message porte sur six heures. Un résultat négatif reste dans `difference_mm`, laisse `pluie_3h_mm` vide et sort du dénominateur. Un cumul de 1 mm entre dans le compte.
- **Bascule.** À partir de U et V à 10 m, calculer la direction de provenance et la plus petite rotation entre la validité et trois heures auparavant. Les deux vitesses doivent atteindre 3 m/s et la rotation absolue 45°. La condition conjointe utilise 31 membres au dénominateur, y compris les vents faibles pour lesquels le critère est faux. Elle vise une différence entre directions aux deux extrémités.
- **Dépression.** Minimum de pression strictement inférieur à 985 hPa dans 57–68° N, 18° O–14° E. Le calcul du seuil accepte un minimum situé sur le bord. La trajectoire l’omet et laisse une discontinuité. La méthode suit un minimum de fenêtre et peut changer de centre lorsqu’il y a plusieurs systèmes.

Les seuils sont des choix pédagogiques documentés. Les huit échéances montrent l’évolution prévue par un seul cycle. L’évaluation de la calibration du modèle exige d’autres cas.

## Reprendre le contexte et la vérification

```sh
python animations/synoptique/preparer_retex.py /chemin/vers/le/retex/data
```

Cette étape facultative utilise `netCDF4` et NumPy. Le répertoire du RETEX contient les NetCDF synoptiques ERA5T, les réponses AROME archivées par cycle, les relevés horaires, le tableau des normales et le fond Natural Earth. Le manifeste `sources_retex.csv` conserve leurs origines. Les heures de réception opérationnelle d’AROME ne sont pas archivées. Le rejeu impose une marge de six heures depuis l’initialisation. Le contrôle final compare AROME à la maille de Mérignac et la station de Mérignac. Le radar à 10 dBZ et ses temps de fin de volume viennent du [cours radar](../radar/README.md).
