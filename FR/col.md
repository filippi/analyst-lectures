# Canalisation, vent de col ou de vallée

Le vent annoncé sur les crêtes arrive de biais sur une vallée. **Dans quelle direction la fumée basse et la tête du feu vont-elles partir au débouché ?** La réponse dépend du vent qui traverse réellement ce passage et de la position de la lisière.

## Description · Pourquoi le vent prend-il l’axe du passage ?

Les parois peuvent guider les basses couches le long d’une vallée, même quand le vent au-dessus des crêtes suit un autre axe. Si l’air amont est stable, une partie du flux peut contourner la barrière en empruntant un col. Une différence de pression entre les deux extrémités entretient alors le courant. Le maximum de vitesse peut se trouver dans le passage ou en aval. Un rétrécissement sur la carte suffit à désigner un secteur à examiner, mais sa géométrie seule ne donne ni le sens ni la vitesse du vent. Une circulation thermique de vallée peut aussi s’installer sur le même axe. [Guide météo du NWCG](https://www.nwcg.gov/publications/pms437/weather/estimating-winds-for-fire-behavior) · [Brises de vallée](brises.md)

## Anticiper · Quel axe reporter sur le contour ?

À **H − 12 h**, repérer sur la carte de relief l’entrée, le col, la sortie et leurs altitudes. Sur une coupe de prévision, comparer la profondeur de la couche stable à la hauteur de la barrière. Examiner le vent dans le passage et au-dessus des crêtes, puis les pressions à altitude comparable de part et d’autre. Si le modèle lisse le col sur sa grille, élargir la fenêtre et le secteur d’exposition envisagés.

À **H − 2 h**, tracer sur le dernier contour deux directions de propagation possibles, l’une dans l’axe du passage, l’autre selon le vent régional. Les stations à l’entrée et à la sortie permettent de choisir entre ces hypothèses ou de les conserver pour deux secteurs différents.

## Observer · Le flux est-il canalisé au niveau du feu ?

| Instrument | Lecture |
|---|---|
| Anémomètres en vallée, au débouché et sur une crête | Comparer des moyennes de même durée, les directions et les rafales. Un flux durablement aligné en vallée, alors qu’il reste oblique en crête, étaye la canalisation. |
| Mesures de pression et sondage amont | Comparer les pressions après réduction au même niveau de référence. Sur le profil, rechercher la couche stable susceptible de maintenir le courant sous la crête. |
| Caméras orientées, observations de lisière et contours successifs | Suivre la fumée basse dans le passage puis la fumée plus haute. Dater le premier déplacement de la lisière sur l’axe retenu et vérifier s’il se prolonge après le débouché. |

## Conséquences · Où le feu sort-il du couloir ?

À la sortie d’une vallée, un côté du front peut rester dans le courant rapide et l’autre se trouver abrité. Suivre séparément la progression de ces deux secteurs. Un foyer apparu par saute en aval renseigne sur le transport des brandons. Pour estimer la vitesse de la tête, suivre la lisière continue entre deux observations.

## Rejeu · Camp Fire, Feather River Canyon, 8 novembre 2018

Le feu débute près de Pulga dans le canyon de la Feather River, qui canalise les vents d’est depuis la Sierra Nevada. À **Jarbo Gap**, les rafales de nord-est atteignent environ **23 m/s entre 03 et 05 h PST** (11 à 13 h UTC), avant l’allumage vers 06 h 15 PST. Cet ordre permet d’établir qu’un vent fort touchait déjà le couloir avant que le feu puisse y modifier l’air. La reconstitution du NIST permet ensuite de suivre les départs secondaires et les chemins empruntés vers Paradise. Une extrapolation du seul vent de Jarbo Gap à toute la ville perdrait cette information. [Mass et Ovens, figure 3](https://doi.org/10.1175/BAMS-D-20-0124.1) · [Reconstitution du NIST, section 9.4](https://doi.org/10.6028/NIST.TN.2135) · [THERRA · AoFKAYBb5Hw](https://pyroscope.ecmwf-pyroscope.compute.cci2.ecmwf.int/therra/event.html?events=AoFKAYBb5Hw)

## Animation · Suivre le passage

<video controls playsinline preload="none" poster="../assets/figures/col.png" src="../assets/figures/col.mp4" aria-label="Vue en plan schématique. Les flèches du vent près du sol suivent le coude entre deux reliefs. Le vent au-dessus des crêtes garde un autre axe."></video>

Suivre une flèche depuis l’entrée jusqu’à la sortie. À quel emplacement une station donnerait-elle la meilleure direction pour une lisière engagée dans le coude ? Le schéma illustre le guidage du flux. Les observations de Jarbo Gap sont celles citées dans le rejeu. [Image fixe](../assets/figures/col.png) · [Vidéo MP4](../assets/figures/col.mp4) · [Animation Python](https://github.com/filippi/analyst-lectures/blob/main/animations/relief.py)

**Radiosondages du rejeu.** [Lecture guidée du diagramme](lire-emagramme.md#couches) · [Camp Fire (Concow et Paradise)](sondage-camp.md).

[Précédent · Brises et convergences](brises.md) · [Catalogue des phénomènes](phenomenes.md) · [Suivant · Vent descendant, foehn et onde de montagne](foehn.md)
