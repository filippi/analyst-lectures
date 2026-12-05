# Instrumentos, medidas y productos

Abrir la ficha del incendio en **Tabula Caloris** y asociar su identificador único al nombre habitual del fuego. El identificador corresponde a un grupo de puntos calientes próximos en el espacio y el tiempo. En Saumos, dos instrumentos responden a preguntas complementarias. ¿Dónde detecta el satélite actividad en el suelo y hasta qué altitud detecta el radar partículas sobre ese sector? [Mapa de eventos](https://forefire.univ-corse.fr/tabula-caloris/index.html?view=map) · [Ficha de Saumos](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA)

<a id="tabula-caloris"></a>

## Abrir y seguir un evento en Tabula Caloris

1. **Detectar nueva actividad térmica.** Seleccionar el periodo y el sector en el mapa. Comprobar la hora de adquisición, el sensor y las detecciones anteriores. La primera detección fecha la primera señal visible para ese sensor. Una pasada tardía, una nube o una fuente de calor industrial pueden cambiar su interpretación.
2. **Identificar la agrupación.** Abrir la ficha del grupo de puntos y guardar juntos el nombre del incendio, el identificador de Tabula Caloris y el enlace. En la siguiente adquisición, comprobar si los puntos prolongan la actividad seguida o dibujan un foco distinto. Si se fusionan dos grupos, conservar la correspondencia entre sus claves.
3. **Relacionar los demás datos.** Utilizar la referencia en la cronología. Para cada volumen radar, sondeo, observación del perímetro o predicción, registrar la fuente, el sector y la hora UTC. Un sondeo a barlovento puede describir el aire que alimenta el fuego mientras un tope de eco se desplaza a sotavento. Explicitar el vínculo físico que justifica cada asociación.

**Ejemplo verificable · Saumos, Gironda, julio de 2026.** El archivo registra como fusionada la clave histórica `87184dc05ffffff_8201a9964400`. La clave de destino es `87184ddb0ffffff_8201a9828000`, que se muestra como **AYTdsIBqYKA**. La ficha permite retomar el mismo evento en sesiones sucesivas. Para el 24 de julio, el capítulo sobre el pyroCu aporta el sondeo y las imágenes que se pueden contrastar con los puntos calientes. [Ficha del evento](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA) · [Correspondencia de claves en el archivo público](https://forefire.univ-corse.fr/tabula-caloris/stfyhotspot.php?api=resolve&key=87184dc05ffffff_8201a9964400&db=ARCH) · [Reconstrucción del 24 de julio](panache-pyrocu.md)

<a id="satellites"></a>

## Satélites · De la radiancia al seguimiento del incendio

*Térmico* designa una gama de longitudes de onda. *Geoestacionaria* y *polar* describen órbitas. El sensor FCI de Meteosat observa con frecuencia el mismo sector, lo que ayuda a fechar una reactivación. Una pasada de VIIRS en órbita polar puede separar focos próximos gracias a su menor huella en el terreno. Al comparar dos vistas, conservar sus horas, tamaños de píxel y nubosidad. [Productos MTG-FCI de EUMETSAT](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [Productos de fuego activo de NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/active_fire/)

| Etapa del análisis | Qué se obtiene | Pregunta que conviene hacerse |
|---|---|---|
| **Medida instrumental** | El sensor mide la radiación en varias bandas. Tras la calibración y la geolocalización se obtienen radiancias por píxel. El visible muestra la forma de la columna durante el día. El infrarrojo recoge la radiación del suelo o del tope nuboso según la escena. | ¿Ve el sensor el foco a través de la atmósfera o principalmente la nube que lo oculta? |
| **Primer producto · punto caliente y FRP** | El algoritmo detecta una anomalía térmica. Para un píxel de fuego válido, la **potencia radiativa del fuego** (FRP, MW) se estima a partir del exceso de radiancia en el infrarrojo medio respecto al fondo local, teniendo en cuenta el área del píxel. La calidad depende del fondo, las nubes y la saturación del sensor. | ¿Proporciona el producto solo una detección o también la FRP y su incertidumbre? Durante una laguna de observación se desconoce la actividad. |
| **Segundo producto · evento Tabula Caloris** | Se agrupan e identifican los puntos calientes sucesivos. La ficha permite recuperar las adquisiciones, seguir las reactivaciones por sector y examinar la evolución de la actividad radiativa del evento. | ¿Es una extensión del grupo, un foco próximo o una mejora de la visibilidad? Comprobarlo en las imágenes y, si es posible, sobre el terreno. |

Estas etapas describen la secuencia del análisis en el curso. Los distribuidores utilizan sus propios niveles de procesado. **FCI L2 FIR** clasifica los píxeles según la probabilidad de fuego. **MTG FRP-Pixel** de LSA SAF proporciona potencia radiativa. Sumar la FRP de píxeles distintos de una misma adquisición permite estimar la potencia radiativa detectada en ese instante. La envolvente de los puntos o su desplazamiento entre dos imágenes es una aproximación que se debe contrastar con los perímetros de campo. [LSA SAF, MTG Fire Radiative Power](https://lsa-saf.eumetsat.int/en/data/products/fire-products/mtfrp/) · [EUMETSAT, FCI L2 FIR](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [Paugam et al., prepublicación sobre seguimiento de eventos con FET](https://arxiv.org/abs/2606.06016)

<a id="radar-et-foudre"></a>

## Radar · Seguir el ascenso de la columna

El radar emite pulsos y recibe la señal retrodispersada por las partículas. Para cada distancia, acimut y elevación se obtienen la reflectividad horizontal **Z** (dBZ), la velocidad radial Doppler, la reflectividad diferencial **ZDR** (dB) y el coeficiente de correlación **ρHV**. Localizar los ecos respecto a los puntos calientes y al viento en altura y comparar barridos sucesivos. [Observaciones polarimétricas de columnas, Aydell y Clements](https://journals.ametsoc.org/view/journals/mwre/149/5/MWR-D-20-0198.1.xml)

| Producto | Cómo obtenerlo o interpretarlo | Posibles errores de interpretación |
|---|---|---|
| **Tope del eco y serie temporal** | En varias elevaciones, buscar el eco más alto asociado a la columna que supere un umbral de Z declarado. Repetir para cada volumen y representar la altura frente al tiempo. Mantener el umbral, la referencia vertical y el área de seguimiento. | El alcance, la anchura del haz y las elevaciones ausentes limitan la precisión. Si el haz más alto aún contiene eco, su altura es una cota inferior. El radar detecta dispersores como la ceniza. El tope nuboso puede estar en otro lugar. |
| **Reflectividad diferencial y correlación** | ZDR compara las reflectividades horizontal y vertical en el mismo volumen. Interpretarla junto con Z y ρHV. Una zona de dispersores heterogéneos conectada al foco en varios barridos apoya la presencia de cenizas o residuos. | Las mezclas de precipitación y residuos, el ruido y los blancos biológicos pueden dar señales ambiguas. El valor de ρHV por sí solo no permite identificar humo. |
| **Evolución entre dos volúmenes** | Para distinguir ascenso, desplazamiento y debilitamiento, comparar Z a la misma altitud o los topes con un umbral fijo. Registrar el intervalo entre volúmenes. | La diferencia en el tiempo describe una evolución. ZDR compara dos polarizaciones en un mismo instante. Al moverse, un eco puede dejar un déficit en su posición anterior y conservar su intensidad. |

Para examinar una **convergencia o rotación**, comparar la velocidad Doppler en volúmenes vecinos teniendo en cuenta la dirección del haz. Comprobar un par de velocidades radiales opuestas en otras elevaciones y, si la geometría lo permite, con un segundo radar.

**Productos para incendios aún por desarrollar.** Una máscara de columna podría asociar ecos contiguos de un volumen a un evento Tabula Caloris y seguirlos en el siguiente. La asociación utilizaría el foco, la dirección de transporte y la coherencia polarimétrica. Una vista 3D con cortes verticales mostraría los núcleos sucesivos, las células de lluvia vecinas y las zonas sin cobertura. Para validar la máscara, contrastarla con trazados independientes, imágenes de satélite y fotografías orientadas. Incluir días sin columna detectable para medir asociaciones falsas. Los trabajos publicados ya permiten ensayar este método. [Identificación automática de columnas con radar en banda S](https://www.sciencedirect.com/science/article/pii/S0169809526001778)

<a id="depuis-le-terrain"></a>

## Observaciones de campo, sondeos y rayos

| Instrumento o fuente | Señal original | Producto útil para el incendio y sus limitaciones |
|---|---|---|
| Observación visual, fotografía y vídeo | Vista del foco, el borde de la columna o el cielo desde una posición conocida. | Secuencia fechada y orientada, con el sector del perímetro y puntos de referencia del paisaje. Un segundo ángulo ayuda a distinguir una nube de fondo de un desarrollo nuboso en la columna. |
| Estación meteorológica | Series de viento, temperatura, humedad y presión en el emplazamiento del sensor. | Serie de rachas o de giros del viento y déficit de presión de vapor (VPD) a partir de temperatura y humedad simultáneas. Documentar la exposición, la altura y el intervalo de cálculo. Una racha localizada puede pasar entre estaciones. |
| Radiosonda | Presión, temperatura, humedad y posiciones sucesivas del globo, de las que se deduce el viento. | Perfil termodinámico y de viento, altura de capas secas o húmedas e inhibición convectiva (CIN) para una parcela definida. Registrar la hora real del lanzamiento y la deriva del globo. Un sondeo ambiental describe el aire disponible para el fuego. |
| Red terrestre de rayos o sensor satelital LI | Señales electromagnéticas en las estaciones de la red o pulsos luminosos observados desde el espacio. | Localización y cronología de la actividad eléctrica según la definición del producto. Comparar con el eco radar y el tope nuboso teniendo en cuenta la cobertura y la paralaje del satélite. Atribuir una nueva ignición requiere confirmación sobre el terreno. |

[Nubes *flammagenitus*, OMM](https://cloudatlas.wmo.int/en/flammagenitus.html) · [Radiosondeos, NWS](https://www.weather.gov/upperair/factsheet) · [Instrumentos MTG, EUMETSAT](https://www.eumetsat.int/meteosat-third-generation) · [Corriente de densidad en Pedrógão Grande](bibliographie.md#r26)

<a id="modèles-et-simulations"></a>

Una vez detectada la actividad, las observaciones permiten inicializar y verificar los escenarios. La herramienta se elige según el fenómeno, el tamaño del sector y el plazo para decidir. [Elegir una herramienta de predicción](prevision.md)
