# Lire un volume radar de feu

Le cas de Saumos du 25 juillet 2026 est enseigné à partir de deux produits Météo-France. Le PAM fournit ici la réflectivité et la corrélation copolaire. Le PAG fournit la vitesse radiale et les élévations utilisées pour le chronogramme. Les unités, les signes et les seuils figurent sur la [page de la leçon](../../FR/lire-radar.md).

## Refaire le film depuis les données du dépôt

Depuis la racine du cours, avec les dépendances de `animations/requirements.txt`, FFmpeg et les bibliothèques système Manim installées, exécuter :

```sh
python animations/render_radar.py
python scripts/build.py
```

`scenario.py` décrit les 11 chapitres, les 33 gestes de lecture et les notes. `film.py` anime le balayage, la projection Doppler et le rejeu des volumes. `planches.py` met en carte les fenêtres observées. `--if-needed` vérifie les empreintes des données, des scripts et des produits avant de décider d’un rendu. Le MP4 contient des chapitres et une seule piste vidéo. Le lecteur propose les commentaires écrits en WebVTT.

## Reprendre les mesures

Les [données du cours](../../assets/radar) incluent les tableaux nécessaires à la lecture. Dans `secteur.npz`, les indices suivent l’ordre nord, est, tous deux croissants. L’origine des axes (km) est 44,70° N, 0,90° O dans une projection azimutale équidistante WGS84. La grille de lecture de 250 m réemploie la porte native la plus proche en azimut et la porte contenant la portée calculée. Les 97 × 97 cases ne constituent donc pas autant de mesures indépendantes. Les décomptes de l’exercice de Momuy se font en coordonnées polaires avant projection.

```python
import numpy as np

with np.load("assets/radar/secteur.npz") as data:
    i = np.flatnonzero(data["axis_km"] == 0).item()
    for field in ("z", "v", "rho"):
        print(field, data["BORD_1700_C_" + field][i, i])
```

`tours.csv` relie chaque champ au fichier BUFR, à son empreinte SHA-256, à l’heure UTC, à l’angle et au pas natif. `volumes.csv` inventorie les 480 tours PAG du chronogramme. `sommets.csv` donne les 80 diagnostics sur le disque de 12 km. `portes_hautes.csv` contient les quatre contrôles natifs PAG et PAM à 4,6°. Le catalogue de distribution est [AERIS / radar Météo-France](https://radarsmf.aeris-data.fr/).

## Recalculer depuis les volumes polaires

Le décodage nécessite les archives du 25 juillet dans leur arborescence d’origine et la bibliothèque C++ `radarBUFR` avec ses tables OPERA/Météo-France et ses deux bibliothèques statiques compilées. Définir `RADAR_LIB` sur ce répertoire, `RADAR_ARCHIVE` sur le parent de `BORD_PAG_072026`, `BORD_PAM_072026`, `MOMU_PAG_072026` et `MOMU_PAM_072026`. Depuis la racine du cours :

```sh
c++ -O2 -std=c++17 -I"$RADAR_LIB/include" animations/radar/portes.cpp \
    "$RADAR_LIB/build-release/libradar_bufr.a" "$RADAR_LIB/build-release/libopera_bufr.a" \
    -lz -o /tmp/cours-radar-portes
python animations/radar/recalculer.py "$RADAR_ARCHIVE" /tmp/cours-radar-portes "$RADAR_LIB/tables"
```

Cette commande vérifie l’empreinte de chaque volume et recalcule les seuils de 5 et 10 dBZ, le plus haut centre retenu, son encadrement éventuel et les nombres de portes natives. Pour réexporter les fenêtres cartographiques et le sous-ensemble des tables de travail historiques, définir également `RADAR_RETEX` sur le dossier contenant `hauteurs_echo.csv`, `balayages.csv` et `controle_portes_natives.csv`, puis exécuter :

```sh
python animations/radar/extraire.py "$RADAR_ARCHIVE" "$RADAR_RETEX" /tmp/cours-radar-portes "$RADAR_LIB/tables"
python animations/render_radar.py --if-needed
```
