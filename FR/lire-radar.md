# Lire un volume radar de feu

À Saumos, le 25 juillet 2026, Momuy détecte à haute altitude quatre portes très faiblement réfléchissantes. Quinze minutes plus tard, le même tour en trouve plusieurs centaines. À quel moment peut-on parler d’un écho profond ? Ce film de **6 min 36 s** remonte de la porte radar au diagnostic. Il se regarde sans voix, avec des questions à mettre en pause et un commentaire écrit activable.

<video id="film-radar" controls playsinline preload="metadata" tabindex="0" poster="../assets/radar/apercu.jpg" aria-label="Lire un volume radar de feu, film en français">
<source src="../assets/radar/lecture.mp4" type="video/mp4">
<track kind="chapters" src="../assets/radar/chapitres.vtt" srclang="fr" label="Chapitres">
<track kind="subtitles" src="../assets/radar/commentaire-fr.vtt" srclang="fr" label="Commentaire écrit">
</video>

[Film MP4 chapitré](../assets/radar/lecture.mp4) · [Notes du formateur](../assets/radar/notes-fr.txt) · [Feu de Saumos dans THERRA · AYTdsIBqYKA](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AYTdsIBqYKA)

## Parcours dans le film

Les cartes et la courbe utilisent l’heure de Paris (UTC + 2 h le 25 juillet). Les titres des cartes donnent l’heure d’acquisition du tour. Les points du chronogramme portent l’heure nominale de fin du volume. Les altitudes sont exprimées au-dessus du niveau moyen de la mer (MSL).

| Début | Passage | Question à poser au groupe |
|---|---|---|
| <a id="balayage" data-sequence="balayage" href="../assets/radar/lecture.mp4#t=0">00:00</a> | De l’impulsion au volume | Quelles coordonnées faut-il pour retrouver une porte ? |
| <a id="geometrie" data-sequence="geometrie" href="../assets/radar/lecture.mp4#t=36">00:36</a> | Hauteur du faisceau | À quelle altitude passe le tour à 3° au-dessus du point suivi ? |
| <a id="tours" data-sequence="tours" href="../assets/radar/lecture.mp4#t=72">01:12</a> | Trois tours de Bordeaux | Lequel a réellement été acquis le premier ? |
| <a id="reflectivite" data-sequence="reflectivite" href="../assets/radar/lecture.mp4#t=108">01:48</a> | Réflectivité | Que reste-t-il du noyau en passant de 5 à 40 dBZ ? |
| <a id="doppler" data-sequence="doppler" href="../assets/radar/lecture.mp4#t=144">02:24</a> | Projection Doppler | Comment une cible qui se déplace vite peut-elle donner 0 m/s ? |
| <a id="point" data-sequence="point" href="../assets/radar/lecture.mp4#t=180">03:00</a> | Trois mesures au point A | Que signifie −2,7 m/s dans le produit français PAG ? |
| <a id="correlation" data-sequence="correlation" href="../assets/radar/lecture.mp4#t=216">03:36</a> | Corrélation copolaire | Quelles explications restent ouvertes à ρHV = 0,83 ? |
| <a id="volumes" data-sequence="volumes" href="../assets/radar/lecture.mp4#t=252">04:12</a> | Même élévation à trois heures | Comment distinguer transport en altitude et avancée du feu ? |
| <a id="momuy" data-sequence="momuy" href="../assets/radar/lecture.mp4#t=288">04:48</a> | Les portes hautes de Momuy | Que change le deuxième passage à 4,6° ? |
| <a id="sommet" data-sequence="sommet" href="../assets/radar/lecture.mp4#t=324">05:24</a> | Chronogramme d’écho-top | Les deux seuils racontent-ils la même évolution ? |
| <a id="encadrer" data-sequence="encadrer" href="../assets/radar/lecture.mp4#t=360">06:00</a> | Interpoler un sommet | Que transmettre lorsque le balayage supérieur manque ? |

<script defer src="../assets/emagramme/chapitres.js"></script>

## Exercice 1 · Retrouver la même cible

![Trois cartes centrées sur la colonne, nord en haut. Le cercle A indique la même position sur la réflectivité, la vitesse radiale et la corrélation à 3°.](../assets/radar/trois-moments.png)

**Bordeaux-Mérignac, 18 h 56 min 32 s (16 h 56 min 32 s UTC).** Placer le doigt sur le cercle A de chaque carte. La réflectivité atteint **47 dBZ**, la vitesse radiale **−2,7 m/s** et le coefficient de corrélation **0,83**. Dans ce produit Météo-France, le signe négatif correspond à l’éloignement. C’est la composante du déplacement des diffuseurs le long du faisceau. Leur mouvement transverse, le vent à 10 m et la vitesse du front de feu restent à établir par d’autres observations. [Notice PAG, convention de signe p. 3](https://donneespubliques.meteofrance.fr/client/document/description_donnees_polaires_concatenees_pag_280.pdf)

**Pourquoi les pixels ont-ils des formes différentes ?** La réflectivité Z et la corrélation ρHV proviennent du même tour PAM à 0,5° × 240 m. Le Doppler PAG échantillonne à 1° × 1 km. Chaque produit est projeté par plus proche porte sur la même grille de lecture de 250 m. Le gris regroupe valeurs masquées ou absentes. Le seuil d’affichage vaut 5 dBZ pour Z et 10 dBZ pour lire les deux autres champs. Un coefficient abaissé peut traduire des particules de tailles et de formes diverses, y compris des débris mêlés à des hydrométéores. Le bruit affaiblit aussi la corrélation. Pour attribuer un écho au feu, suivre sa continuité avec la source thermique, son déport d’un tour au suivant et l’évolution du nuage au satellite. [Aydell et Clements, observations polarimétriques de panaches](https://doi.org/10.1175/MWR-D-20-0198.1) · [Lareau et al., suivi de feux au radar](https://doi.org/10.1029/2021JD036158)

## Exercice 2 · Dater l’extension verticale

| Heure de Paris | Ce que l’on peut transmettre |
|---|---|
| 18 h 45, fin de volume | À 5 et 10 dBZ, le plus haut centre retenu atteint **6,75 km** dans le secteur. Une poursuite du développement est envisageable. |
| 19 h 05 min 56 s, tour de Momuy à 4,6° | Dans le disque de 12 km, seules **4 portes PAM** atteignent 5 dBZ et aucune 10 dBZ. Un retour ténu mérite de reprendre la même élévation au cycle suivant. |
| 19 h 20 min 55 s, même tour | **394 portes PAM** atteignent 5 dBZ, dont **270** à 10 dBZ ou plus, sur un maximum de **31 dBZ**. Dans le volume PAG nominal de 19 h 25, les plus hauts centres retenus atteignent **11,02 km** à 5 dBZ et **10,93 km** à 10 dBZ. L’extension d’un écho profond est alors étayée. |
| 20 h 40, fin de volume | Au seuil de 10 dBZ, la dernière porte retenue donne **13 dBZ à 4,39 km**. Le tour supérieur donne **0 dBZ à 6,51 km** à la même case. L’interpolation linéaire en dBZ situe le passage du seuil vers **4,88 km**. |

![Évolution du plus haut centre retenu pour les seuils de 5 et 10 dBZ de 18 h à 21 h 15, heure de Paris.](../assets/radar/chronogramme.png)

**Pourquoi la courbe présente-t-elle des dents ?** Les angles disponibles varient avec le cycle de balayage. Le maximum peut aussi changer de radar ou de case dans le disque. Calculer une vitesse verticale à partir de deux points de cette courbe confondrait ces effets avec l’ascendance. Pour qualifier un pyroCb, confronter l’écho profond à la continuité avec le panache, au sommet nuageux en infrarouge et à la foudre coïncidente. Pour dater une rafale en lisière, reprendre le vent de station et les observations de terrain. [Convection humide profonde](pyrocb.md) · [Sondage observé de Mérignac le 25 juillet](sondage-saumos-25.md)

## Sources, méthode et reproduction

Les cartes sont dérivées des fichiers polaires BUFR **Météo-France, réseau ARAMIS**, stations de Bordeaux-Mérignac (BORD) et de Momuy (MOMU). Le rejeu utilise les copies archivées pour Saumos. Le catalogue AERIS décrit leur distribution. L’URL du téléchargement initial n’a pas été conservée. Le centre commun, **44,70° N, 0,90° O**, couvre la colonne au stade profond. La position du foyer peut évoluer à l’intérieur ou à l’extérieur du secteur. [Catalogue radar AERIS](https://radarsmf.aeris-data.fr/) · [Fichiers des tours, heures UTC, pas et empreintes SHA-256](../assets/radar/tours.csv) · [Provenance du rejeu](../assets/radar/provenance.json)

Le chronogramme porte sur **40 volumes de cinq minutes**. À chaque seuil, le calcul retient au moins trois portes contiguës sur deux rayons, puis deux élévations consécutives du même radar dépassant ou égalant le seuil sur une même case de 1 km. On prend le centre du faisceau le plus haut parmi les deux radars dans le disque de 12 km. Le calcul géométrique suppose une réfraction standard (rayon terrestre effectif de 4/3). L’interpolation locale demande un tour supérieur valide entre 0 dBZ inclus et le seuil exclu, à une distance verticale maximale de 3 km. Le sommet d’écho ainsi estimé dépend du seuil et de l’échantillonnage. [Inventaire des 480 balayages](../assets/radar/volumes.csv) · [Série des hauteurs, centres et encadrements](../assets/radar/sommets.csv) · [Contrôles en portes natives](../assets/radar/portes_hautes.csv) · [Lakshmanan et al., estimation des sommets d’écho](https://journals.ametsoc.org/abstract/journals/wefo/28/2/waf-d-12-00084_1.xml)

Les fenêtres numériques, le scénario et les sources Manim permettent de refaire le film et les planches. [Champs radar utilisés (NPZ)](../assets/radar/secteur.npz) · [Sources Python et mode de reproduction](https://github.com/filippi/analyst-lectures/tree/main/animations/radar) · [Revenir aux instruments](instruments.md#radar-et-foudre)
