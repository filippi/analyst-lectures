# From a dry plume to pyrocumulus

Smoke reveals the updraft above a fire long before a cloud forms. Does any of the rising air reach saturation, and where do the first droplets appear? Three steps take the analyst from a plausible scenario based on the atmospheric profile to a diagnosis at the fire.

## Before · How high can the column rise?

**Dry plume.** The fire heats the air. At comparable pressure the warm mixture is less dense than its surroundings and rises through buoyancy. Here, dry means **unsaturated**. The plume contains water vapour and smoke particles. It expands, cools and entrains outside air as it rises. A stable layer can slow the ascent. Wind can tilt and dilute the plume. Even a tall, turbulent column can remain dry and already loft firebrands. [Lareau and Clements, 2017](bibliographie.md#r18) · [Moisseeva and Stull, 2021](bibliographie.md#r19)

**Transition to pyroCu.** If the mixture remains buoyant enough to reach saturation, its temperature reaches its dewpoint. Some vapour condenses into droplets. Cloud turrets can grow above the smoke. Condensation releases latent heat and slows cooling of the rising mixture. What happens next depends on the plume supply, wind shear, stability and the humidity of entrained air. A pyroCu can remain shallow or dissipate. [Bald and Rocky fire study](bibliographie.md#r20) · [Role of moisture](bibliographie.md#r45) · [WMO definition of *flammagenitus*](https://cloudatlas.wmo.int/en/flammagenitus.html)

On a sounding, locate dry, moist and stable layers and examine how the wind changes with height. The lifting condensation level (LCL) is calculated for a specified parcel lifted from its initial level. At the Bald and Rocky fires, the convective condensation level (CCL) better approximated the observed cloud base than the surface LCL. Both refer to the ambient environment. The rising plume has its own temperature and moisture. [Lareau and Clements, 2016](bibliographie.md#r20)

## Animation · Follow the same updraft

<video controls playsinline preload="none" poster="../assets/figures/panache_pyrocu.png" src="../assets/figures/panache_pyrocu.mp4" aria-label="Animated cross-section showing a dry plume and the first droplets where temperature reaches the dewpoint"></video>

**On the left**, grey smoke traces the ascent above the fire. **On the right**, the ochre line tracks the temperature *T* of the rising mixture and blue dashes its dewpoint *Td*. At the first pause the curves remain apart. If the ascent stopped there, the plume would remain dry. Where they meet, the horizontal line marks the base of condensation. Above it the green line follows saturated ascent and a cumulus appears. [Still figure](../assets/figures/panache_pyrocu.png) · [MP4 video](../assets/figures/panache_pyrocu.mp4) · [Python animation source](https://github.com/filippi/analyst-lectures/blob/main/animations/panache_pyrocu.py)

This idealised parcel starts at *T* = 34 °C and *Td* = 14 °C. In the dry phase these decrease at prescribed rates of 9.8 and 1.8 °C/km. The initial 20 °C gap closes **2.5 km above the source in this example**. After saturation the diagram uses an illustrative 5.8 °C/km. It does not calculate the entrainment or shear that vary in a real plume. The Bordeaux–Mérignac sounding for Saumos appears below.

## During · What should you examine first?

| Question | Instrument and interpretation | Possible decision |
|---|---|---|
| Does the profile suggest that the plume could reach saturation? | **Upwind sounding** and forecast profile near the fire. Compare times, dry layers, winds and estimated condensation levels. | Retain dry ascent and, if the column rises far enough, a pyroCu scenario. The balloon drifts from its launch point during ascent. |
| Does the cloud originate within the column? | **Visual observations, timed and oriented photos or video.** Look for sharply defined turrets repeatedly developing at the top of the smoke. A second viewing angle helps exclude ordinary cumulus in the background. | Cloud growth linked to the fire in space and time supports a transition to pyroCu. A pale or rounded smoke top alone is ambiguous. |
| Does the top evolve with the fire? | **Geostationary satellite.** Animate daytime visible imagery, compare texture and motion with surrounding clouds, then inspect infrared brightness temperature trends. Position the top relative to the fire allowing for parallax. | Continuity across images strengthens attribution. A thermal detection locates fire activity. A single polar overpass can show shape in detail while leaving onset time open. |
| Does the column also rise in radar volumes? | **Multi-elevation radar.** Track echo extent and trajectory above the fire. Ash and debris can dominate the signal even as small droplets begin to form. | Radar describes vertical structure. Neither the highest echo nor low polarimetric correlation alone establishes first condensation. |
| What effect reaches the fire edge? | **Stations, field observations and successive perimeters.** Compare winds and front displacement before and after the cloud signal, sector by sector. | Document a wind shift, acceleration or spotting separately. PyroCu alone cannot establish a downburst, a spot fire or a thunderstorm. |

[Instruments chapter](instruments.md) · [Observations of a column and its downdrafts](bibliographie.md#r51)

## Afterwards · Replay Saumos on 24 July 2026

**1. Potential in the ambient atmosphere.** The Bordeaux–Mérignac balloon launched at **11:15 UTC (13:15 local time)**. Median *T − Td* was **40.4 °C** across 22 levels at 1,000–1,250 m altitude. It fell to **11.6 °C** across 24 levels at 2,750–3,000 m. Entrainment from the first layer could strongly dilute a plume. The second layer was closer to saturation. Updraft strength, entrainment and actual plume height remain uncertain. This is a retrospective reading of the profile available that day. [Original ascent, Météo-France, WMO station 07510, nominal 12 UTC cycle](https://meteofrance.s3.sbg.io.cloud.ovh.net/data/OBS/RS/2026/07/24/07510.2026072412.json)

![Mérignac sounding. The curves diverge strongly between 1 and 1.5 km and draw closer near 3 km.](../assets/saumos/merignac-20260724.svg)

**Reading the observed profile.** The curves describe **air sampled by the balloon**. Heights are geopotential metres above mean sea level. Each point is the median of ascent measurements in a 250 m layer. The table also gives the median of the differences calculated level by level. [Plot data](../assets/saumos/merignac-20260724.csv) · [Python calculation and plot](https://github.com/filippi/analyst-lectures/blob/main/animations/profil_saumos.py)

**2. Observed above the fire.** On the Aqua/MODIS view for the 24th, Arcachon Bay is at the bottom and the Gironde estuary on the right. Looking north from the bay reveals a pronounced column spreading northwest. The daily image documents plume shape. In that afternoon’s public discussion an observer explicitly identified a pyroCu top in visible imagery at **15:00 UTC (17:00 local time)**. That is the report time. The geostationary animation allows the earlier sequence to be replayed. [Time-stamped observation](https://forums.infoclimat.fr/f/topic/61034-incendies-2026/?page=35#comment-4117693) · [24 July Meteosat-12 sequence, EUMETSAT](https://www.youtube.com/watch?v=AW3CACTOmnw)

![Gironde from Aqua on 24 July 2026. Smoke extends northwest, with a growing turret north of Arcachon Bay. North is up.](../assets/saumos/aqua-20260724.jpg)

Natural-colour MODIS/Aqua corrected reflectance, NASA EOSDIS GIBS. Extent from 1.85° W to 0.38° W and 44.38° N to 45.42° N. North is up. The date identifies the daily mosaic. [Download the original image extent](https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=MODIS_Aqua_CorrectedReflectance_TrueColor&STYLES=&SRS=EPSG:4326&BBOX=-1.85,44.38,-0.38,45.42&WIDTH=750&HEIGHT=750&FORMAT=image/jpeg&TIME=2026-07-24)

**3. Diagnosis.** The sounding supported dry ascent followed by possible condensation if the column retained enough buoyancy. Imagery and the report support **a pyroCu present that afternoon**. These sources leave the minute of first condensation, actual base height and the cloud’s contribution to fire spread undetermined. In the replay, log launch time, each image acquisition and the time someone stated the diagnosis separately.
