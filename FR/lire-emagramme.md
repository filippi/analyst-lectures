# Lire un émagramme pour analyser un feu

À quelle hauteur l’air soulevé commencerait-il à condenser ? Qu’est-ce qui pourrait encore freiner sa montée ? Ce film de **8 min 35 s**, en français et sans voix, part d’un profil pédagogique. On suit une parcelle sèche, puis saturée, avant de confronter ce raisonnement à deux radiosondages observés. Les commandes du lecteur permettent d’activer le commentaire écrit.

<video id="film-emagramme" controls playsinline preload="metadata" tabindex="0" poster="../assets/emagramme/apercu.jpg" aria-label="Lire un émagramme pour analyser un feu, film en français">
<source src="../assets/emagramme/lecture.mp4" type="video/mp4">
<track kind="chapters" src="../assets/emagramme/chapitres.vtt" srclang="fr" label="Chapitres">
<track kind="subtitles" src="../assets/emagramme/commentaire-fr.vtt" srclang="fr" label="Commentaire écrit">
</video>

[Film MP4 avec chapitres](../assets/emagramme/lecture.mp4) · [Notes du formateur, séquence par séquence](../assets/emagramme/notes-fr.txt)

## Parcours dans le film

Choisir un passage. Pour une projection en groupe, mettre en pause à la question, laisser lire le profil, puis reprendre au geste suivant.

| Début | Passage | Question à poser |
|---|---|---|
| <a id="mesure" data-sequence="opening" href="../assets/emagramme/lecture.mp4#t=0">00:00</a> | Du ballon aux deux courbes | Quelles grandeurs ont été mesurées pendant l’ascension ? Lesquelles sont calculées ensuite ? |
| <a id="axes" data-sequence="formats" href="../assets/emagramme/lecture.mp4#t=33">00:33</a> | Émagramme, Skew-T et lecture des axes | Quand les isothermes s’inclinent, quelle température lit-on encore à 500 hPa ? |
| <a id="couches" data-sequence="curves" href="../assets/emagramme/lecture.mp4#t=73">01:13</a> | Humidité et couches stables | À 850 hPa, que signifie l’écart entre les deux courbes ? Où voit-on ensuite une inversion ? |
| <a id="ascension-seche" data-sequence="parcel" href="../assets/emagramme/lecture.mp4#t=115">01:55</a> | Parcelle de surface et ascension sèche | Si la parcelle monte sans échange avec l’extérieur, comment évolue sa température avant la première condensation ? |
| <a id="condensation" data-sequence="lcl" href="../assets/emagramme/lecture.mp4#t=153">02:33</a> | LCL et ascension humide | Au LCL, qu’est-ce qui change dans le bilan thermique ? La parcelle peut-elle encore être plus dense que l’air ambiant ? |
| <a id="flottabilite" data-sequence="buoyancy" href="../assets/emagramme/lecture.mp4#t=195">03:15</a> | Température virtuelle, LFC et équilibre | À pression égale, laquelle des deux parcelles subit une accélération vers le haut ? |
| <a id="energies" data-sequence="cin" href="../assets/emagramme/lecture.mp4#t=252">04:12</a> | CIN puis CAPE | De quel niveau à quel niveau intègre-t-on chaque énergie ? Quel mécanisme pourrait soulever l’air jusqu’au LFC ? |
| <a id="panache" data-sequence="plume" href="../assets/emagramme/lecture.mp4#t=298">04:58</a> | Panache de feu, chauffage et entraînement | Si l’on chauffe la source de 6 °C en gardant son point de rosée initial, de quel côté se déplace le LCL ? |
| <a id="indices" data-sequence="evidence" href="../assets/emagramme/lecture.mp4#t=379">06:19</a> | Du potentiel aux observations | Quel signal ferait passer de « condensation possible » à « condensation observée » ? |
| <a id="descente" data-sequence="downdraft" href="../assets/emagramme/lecture.mp4#t=436">07:16</a> | Yarnell Hill, lecture de la DCAPE | Où chercher les précipitations qui pourraient alimenter la descente ? Comment vérifier l’arrivée du vent à la surface ? |
| <a id="saumos" data-sequence="saumos" href="../assets/emagramme/lecture.mp4#t=463">07:43</a> | Saumos, exercice sur les couches sèches et humides | Dans quelle couche l’entraînement d’air ambiant risque-t-il de diluer le plus fortement la colonne ? |
| <a id="observation" data-sequence="observations" href="../assets/emagramme/lecture.mp4#t=491">08:11</a> | Saumos, confrontation à l’image | Que peut-on dater avec la mosaïque quotidienne et avec le signalement de 15 h UTC ? |

<script defer src="../assets/emagramme/chapitres.js"></script>

## Trois lectures à refaire avec le groupe

**1. Suivre une parcelle sur le profil pédagogique.** Partir de 34 °C et d’un point de rosée de 16 °C. Le soulèvement à sec conduit au LCL vers **2,28 km** au-dessus du sol. La condensation ralentit alors le refroidissement. Dans cet exemple, il faut encore monter jusqu’à **3,23 km** pour atteindre le niveau de convection libre. Cette couche entre LCL et LFC explique comment un nuage peut se former alors que son développement profond reste incertain. MetPy donne environ **−132 J/kg de CIN** et **3 137 J/kg de CAPE** pour cette parcelle de surface. Les zones colorées suivent les différences de température virtuelle. [Profil pédagogique en CSV](../assets/emagramme/lesson01_synthetic.csv) · [Calcul de la CAPE et de la CIN, MetPy](https://unidata.github.io/MetPy/latest/api/generated/metpy.calc.cape_cin.html)

**2. Changer de question à Yarnell Hill.** Repérer la courbe violette de descente saturée sur le sondage régional de Phoenix. Le 30 juin 2013 à 12 UTC, la DCAPE calculée atteint **1 879 J/kg**. Ce potentiel dépend de l’apport d’eau dans la descente. Le ballon se trouve à **115 km** et le repère du feu vient **11 h 40** plus tard. Pour établir ce qui atteint la lisière, reprendre la séquence des échos, les mesures de vent et la réorientation du feu. [Sondage observé et bulletin source](sondage-yarnell.md) · [Rejeu des virgas et rafales descendantes](virga.md)

**3. Distinguer condensation et convection profonde à Saumos.** Sur la montée de Mérignac du 24 juillet à **11 h 15 UTC**, comparer la médiane des écarts *T − Td* entre **1 000–1 250 m** (40,4 °C) et **2 750–3 000 m** (11,6 °C). Les altitudes sont rapportées au niveau de la mer. L’air de la seconde couche est plus proche de la saturation. Le feu possède sa propre source de chaleur et d’humidité. Le signalement de **15 h UTC** étaye un pyroCu attaché à la colonne. Pour conclure à une convection humide profonde, il faudrait encore documenter l’extension verticale et l’évolution du sommet. [Niveaux de Mérignac et calcul SHARPpy](sondage-saumos-24.md) · [Rejeu du panache avec sources de l’image et du signalement](panache-pyrocu.md) · [Convection humide profonde](pyrocb.md)

## Sources et reproduction

Le scénario et les calculs du profil synthétique reprennent la leçon Manim de **Jean-Baptiste Filippi et Antonella Massaiu**. La présente édition ajoute les exercices sur les ascensions observées de Phoenix et de Mérignac. Leurs diagnostics proviennent du traitement SHARPpy du cours. Le film, les chapitres, le commentaire écrit et les notes se régénèrent depuis le dépôt. [Scènes et données pédagogiques](https://github.com/filippi/analyst-lectures/tree/main/animations/emagramme) · [Script de rendu](https://github.com/filippi/analyst-lectures/blob/main/animations/render_emagramme.py) · [Tous les profils observés](radiosondages.md)
