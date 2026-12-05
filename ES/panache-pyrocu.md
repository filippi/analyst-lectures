# De la columna seca al pirocúmulo

El humo hace visible la ascendencia sobre el incendio mucho antes de que se forme una nube. ¿Alcanza la saturación parte del aire que asciende y dónde aparecen las primeras gotas? Tres etapas llevan de una hipótesis basada en el perfil atmosférico a un diagnóstico en el incendio.

## Antes · ¿Hasta dónde puede ascender la columna?

**Columna seca.** El fuego calienta el aire. A presión comparable, la mezcla caliente es menos densa que el aire circundante y asciende por flotabilidad. «Seca» significa aquí **no saturada**. Contiene vapor de agua y partículas de humo. Al subir se expande, se enfría e incorpora aire exterior. Una capa estable puede frenar el ascenso. El viento puede inclinar la columna y favorecer su dilución. Incluso una columna alta y turbulenta puede seguir seca y elevar pavesas. [Lareau y Clements, 2017](bibliographie.md#r18) · [Moisseeva y Stull, 2021](bibliographie.md#r19)

**Paso a pyroCu.** Si la mezcla conserva suficiente flotabilidad para alcanzar la saturación, su temperatura llega al punto de rocío. Parte del vapor se condensa en gotas y pueden crecer torres nubosas sobre el humo. La condensación libera calor latente y frena el enfriamiento de la mezcla ascendente. La evolución depende de la alimentación de la columna, la cizalladura, la estabilidad y la humedad del aire que incorpora. Un pyroCu puede quedarse poco profundo o disiparse. [Estudio de los incendios Bald y Rocky](bibliographie.md#r20) · [Papel de la humedad](bibliographie.md#r45) · [Definición de *flammagenitus*, OMM](https://cloudatlas.wmo.int/en/flammagenitus.html)

En el sondeo, localizar las capas secas, húmedas y estables y observar cómo varía el viento con la altura. El nivel de condensación por ascenso (LCL) se calcula para una parcela elevada desde su nivel inicial. En los incendios Bald y Rocky, el nivel de condensación convectiva (CCL) estimó mejor la base nubosa observada que el LCL de superficie. Ambos son referencias ambientales. La mezcla que asciende sobre el incendio tiene su propia temperatura y humedad. [Lareau y Clements, 2016](bibliographie.md#r20)

## Animación · Seguir la misma corriente ascendente

<video controls playsinline preload="none" poster="../assets/figures/panache_pyrocu.png" src="../assets/figures/panache_pyrocu.mp4" aria-label="Corte animado de la columna seca y las primeras gotas en el nivel donde la temperatura alcanza el punto de rocío"></video>

**A la izquierda**, el humo gris muestra el ascenso sobre el foco. **A la derecha**, la línea ocre sigue la temperatura *T* de la mezcla ascendente y los trazos azules su punto de rocío *Td*. En la primera pausa las curvas siguen separadas. Si cesara allí el ascenso, la columna permanecería seca. Donde se juntan, la línea horizontal marca la base de condensación. Por encima, la línea verde sigue el ascenso saturado y aparece un cúmulo. [Imagen fija](../assets/figures/panache_pyrocu.png) · [Vídeo MP4](../assets/figures/panache_pyrocu.mp4) · [Código Python de la animación](https://github.com/filippi/analyst-lectures/blob/main/animations/panache_pyrocu.py)

La parcela idealizada parte de *T* = 34 °C y *Td* = 14 °C. En la fase seca se imponen descensos de 9,8 y 1,8 °C/km. Por tanto, la diferencia inicial de 20 °C se cierra **a 2,5 km sobre la fuente en este ejemplo**. Tras la saturación se usa un gradiente ilustrativo de 5,8 °C/km. El esquema omite la incorporación de aire y la cizalladura, variables en condiciones reales. Más abajo se muestra el sondeo de Burdeos-Mérignac utilizado para Saumos.

## Durante · ¿Qué observar y en qué orden?

| Pregunta | Instrumento e interpretación | Decisión posible |
|---|---|---|
| ¿Permite el perfil que la columna alcance la saturación? | **Sondeo a barlovento** y perfil previsto cerca del incendio. Comparar horas, capas secas, viento y niveles de condensación estimados. | Considerar un ascenso seco y, si la columna alcanza suficiente altura, un escenario de pyroCu. El globo se aleja del punto de lanzamiento mientras asciende. |
| ¿Nace la nube en la columna? | **Observación visual, fotos o vídeos fechados y orientados.** Buscar en imágenes sucesivas torres de bordes definidos que se renuevan en la cima del humo. Un segundo ángulo ayuda a descartar un cúmulo ordinario al fondo. | Un crecimiento nuboso ligado al foco en el espacio y el tiempo sustenta el paso a pyroCu. Una cima de humo clara o redondeada sigue siendo ambigua por sí sola. |
| ¿Evoluciona el tope con el foco? | **Satélite geoestacionario.** Animar las imágenes visibles diurnas, comparar textura y desplazamiento con las nubes vecinas y examinar la evolución de la temperatura de brillo infrarroja. Situar el tope respecto al foco teniendo en cuenta la paralaje. | La continuidad entre imágenes refuerza la atribución. Una detección térmica sitúa la actividad del fuego. Una sola pasada polar muestra la forma con detalle, pero deja abierta la hora de inicio. |
| ¿Asciende también la columna en los volúmenes radar? | **Radar a varias elevaciones.** Seguir la extensión y la trayectoria de los ecos sobre el incendio. Las cenizas y los residuos pueden dominar la señal incluso cuando ya se forman pequeñas gotas. | El radar describe la estructura vertical. El eco más alto o una correlación polarimétrica baja no bastan para identificar la primera condensación. |
| ¿Qué efecto llega al perímetro? | **Estaciones, observaciones de campo y perímetros sucesivos.** Comparar sector por sector el viento y el desplazamiento del frente antes y después de la señal nubosa. | Documentar por separado un giro del viento, una aceleración o un salto de fuego. La aparición de pyroCu por sí sola no demuestra un reventón, un foco secundario ni una tormenta. |

[Capítulo sobre instrumentos](instruments.md) · [Observaciones de una columna y sus descendencias](bibliographie.md#r51)

## Después · Reconstruir Saumos el 24 de julio de 2026

**1. Lo que permitía la atmósfera ambiental.** El globo de Burdeos-Mérignac se lanzó a las **11:15 UTC (13:15 locales)**. Entre 1.000 y 1.250 m de altitud, la mediana de *T − Td* fue de **40,4 °C** en 22 niveles. Entre 2.750 y 3.000 m bajó a **11,6 °C** en 24 niveles. Una columna que incorporase aire de la primera capa podía diluirse mucho. El aire de la segunda estaba más cerca de la saturación. Siguen abiertas la intensidad de la ascendencia, la cantidad de aire incorporado y la altura alcanzada. Es una lectura retrospectiva del perfil disponible aquel día. [Ascenso original, Météo-France, estación OMM 07510, ciclo nominal de las 12 UTC](https://meteofrance.s3.sbg.io.cloud.ovh.net/data/OBS/RS/2026/07/24/07510.2026072412.json)

![Sondeo de Mérignac. Las curvas se separan claramente entre 1 y 1,5 km y se acercan hacia los 3 km.](../assets/saumos/merignac-20260724.svg)

**Lectura del perfil observado.** Las curvas describen **el aire atravesado por el globo**. La altitud geopotencial se refiere al nivel del mar. Cada punto representa la mediana de las medidas de ascenso en una capa de 250 m. La tabla incluye la mediana de las diferencias calculadas nivel a nivel. [Datos del gráfico](../assets/saumos/merignac-20260724.csv) · [Cálculo y gráfico en Python](https://github.com/filippi/analyst-lectures/blob/main/animations/profil_saumos.py)

**2. Lo observado sobre el incendio.** En la imagen Aqua/MODIS del día 24, la bahía de Arcachón está abajo y el estuario de la Gironda a la derecha. Hacia el norte desde la bahía se distingue una columna con relieve marcado que se extiende al noroeste. La imagen diaria documenta su forma. En el seguimiento público de esa tarde, un observador identificó expresamente una cima de pyroCu en las imágenes visibles a las **15:00 UTC (17:00 locales)**. Es la hora del aviso. La animación geoestacionaria permite reconstruir la secuencia anterior. [Observación con hora registrada](https://forums.infoclimat.fr/f/topic/61034-incendies-2026/?page=35#comment-4117693) · [Secuencia de Meteosat-12 del 24 de julio, EUMETSAT](https://www.youtube.com/watch?v=AW3CACTOmnw)

![Gironda desde Aqua el 24 de julio de 2026. El humo se extiende al noroeste y destaca una cima en crecimiento al norte de la bahía de Arcachón. Norte arriba.](../assets/saumos/aqua-20260724.jpg)

Imagen en color natural, reflectancia corregida MODIS/Aqua, NASA EOSDIS GIBS. Extensión de 1,85° O a 0,38° O y de 44,38° N a 45,42° N. Norte arriba. La fecha corresponde al mosaico diario. [Descargar la imagen con el encuadre original](https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=MODIS_Aqua_CorrectedReflectance_TrueColor&STYLES=&SRS=EPSG:4326&BBOX=-1.85,44.38,-0.38,45.42&WIDTH=750&HEIGHT=750&FORMAT=image/jpeg&TIME=2026-07-24)

**3. Diagnóstico de la secuencia.** El sondeo permitía considerar un ascenso seco seguido de condensación si la columna conservaba suficiente flotabilidad. Las imágenes y el aviso respaldan la **presencia de un pyroCu esa tarde**. Estas fuentes dejan indeterminados el minuto de la primera condensación, la altura real de la base y la contribución de la nube al avance del incendio. En la reconstrucción, registrar por separado el lanzamiento, cada adquisición y la hora en que se formuló el diagnóstico.
