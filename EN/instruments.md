# Instruments, measurements and products

Open the fire record in **Tabula Caloris** and pair its unique identifier with the fire’s commonly used name. The identifier refers to hotspots close in space and time. At Saumos, two instruments answer complementary questions. Where does the satellite detect activity on the ground, and how high does radar detect particles above that sector? [Event map](https://forefire.univ-corse.fr/tabula-caloris/index.html?view=map) · [Saumos event record](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA)

<a id="tabula-caloris"></a>

## Opening and tracking an event in Tabula Caloris

1. **Identify new thermal activity.** Select the time window and sector on the map. Check acquisition time, sensor and earlier detections. The first detection dates the first signal visible to that sensor. A late overpass, cloud or industrial heat source may affect interpretation.
2. **Identify the cluster.** Open its record and save the fire name, Tabula Caloris identifier and link together. At the next acquisition, check whether new points extend the activity being tracked or indicate a separate fire. Preserve the correspondence between keys when clusters merge.
3. **Connect the other evidence.** Use this identifier in the timeline. For each radar volume, sounding, observation at the fire edge or forecast, record the source, sector and UTC time. An upwind sounding may describe the inflow while a radar echo top moves downwind. State the physical basis for each association.

**Worked example · Saumos, Gironde, July 2026.** The archive marks the historical key `87184dc05ffffff_8201a9964400` as merged. Its destination is `87184ddb0ffffff_8201a9828000`, displayed as **AYTdsIBqYKA**. This record identifies the same event across sessions. For 24 July, the pyroCu chapter provides the sounding and imagery to examine alongside the hotspots. [Event record](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA) · [Key correspondence in the public archive](https://forefire.univ-corse.fr/tabula-caloris/stfyhotspot.php?api=resolve&key=87184dc05ffffff_8201a9964400&db=ARCH) · [24 July replay](panache-pyrocu.md)

<a id="satellites"></a>

## Satellites · From radiance to a tracked fire

*Thermal* refers to a range of wavelengths. *Geostationary* and *polar-orbiting* describe orbits. Meteosat’s FCI frequently observes the same sector, helping to time renewed activity. A polar-orbiting VIIRS overpass can separate nearby fires thanks to its finer ground footprint. To compare views, keep each acquisition time, pixel size and cloud cover. [EUMETSAT MTG-FCI products](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [NASA FIRMS active fire products](https://firms.modaps.eosdis.nasa.gov/active_fire/)

| Analysis stage | What it provides | Question to ask |
|---|---|---|
| **Instrument measurement** | The imager measures radiation in several bands. Calibration and geolocation provide radiances for each pixel. Visible imagery shows the plume’s shape by day. Infrared records radiation from the ground or the cloud top, depending on the scene. | Can the sensor see the fire through the atmosphere, or mainly a cloud obscuring it? |
| **First product · hotspot and FRP** | The algorithm detects a thermal anomaly. For a valid fire pixel, **fire radiative power** (FRP, MW) is estimated from excess mid-infrared radiance above the local background, accounting for pixel area. Background estimation, cloud and sensor saturation affect quality. | Does the product report only a detection, or also FRP and its uncertainty? Activity during a gap in coverage remains unknown. |
| **Second product · Tabula Caloris event** | Successive hotspots are grouped and tracked through time. The event record gives access to acquisitions, renewed activity by sector and the evolution of detected radiative activity for the event. | Is this an extension of the existing cluster, a nearby fire or an improvement in visibility? Check imagery and, where possible, field reports. |

These stages describe the analysis used in this course. Providers use their own processing levels. **FCI L2 FIR** classifies pixels by the likelihood of fire. LSA SAF’s **MTG FRP-Pixel** gives radiative power. Summing FRP across distinct pixels in one acquisition estimates the radiative power detected at that time. A hotspot envelope or its displacement between views is a spatial approximation to check against field perimeters. [LSA SAF, MTG Fire Radiative Power](https://lsa-saf.eumetsat.int/en/data/products/fire-products/mtfrp/) · [EUMETSAT, FCI L2 FIR](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [Paugam et al., preprint on FET event tracking](https://arxiv.org/abs/2606.06016)

<a id="radar-et-foudre"></a>

## Radar · Tracking plume rise

Radar emits pulses and measures the signal backscattered by particles. At each range, azimuth and elevation, processing yields horizontal reflectivity **Z** (dBZ), radial Doppler velocity, differential reflectivity **ZDR** (dB) and correlation coefficient **ρHV**. Locate echoes relative to the hotspots and winds aloft, then compare successive scans. [Polarimetric plume observations, Aydell and Clements](https://journals.ametsoc.org/view/journals/mwre/149/5/MWR-D-20-0198.1.xml)

| Product | How to derive or interpret it | Interpretive limits |
|---|---|---|
| **Echo top and time series** | Across elevations, find the highest return associated with the plume above a stated Z threshold. Repeat for each volume and plot height against time. Keep the threshold, vertical datum and area being tracked consistent. | Range, beam width and missing elevations limit precision. If the highest beam still contains an echo, its height is a lower bound. Radar detects scatterers such as ash. The cloud top can be elsewhere. |
| **Differential reflectivity and correlation** | ZDR compares horizontal and vertical reflectivity within the same volume. Read it alongside Z and ρHV. Heterogeneous scatterers connected to the fire over several scans support an interpretation of ash or debris. | Mixed precipitation and debris, noise and biological targets can yield ambiguous signatures. A value of ρHV alone cannot identify smoke. |
| **Change between radar volumes** | Compare Z at the same altitude or echo tops at a fixed threshold to identify rising, moving or weakening echoes. Record the time interval between volumes. | A difference over time measures change. ZDR compares two polarisations at one instant. A moving echo can leave a deficit at its former position while retaining its intensity. |

To examine **convergence or rotation**, compare Doppler velocities in neighbouring sample volumes, accounting for beam direction. Check a couplet of opposing radial velocities at other elevations and, where geometry allows, from a second radar.

**Fire products under development.** A plume mask could link contiguous echoes within a volume to a Tabula Caloris event and track them into the next volume. Association would use the fire location, transport direction and polarimetric consistency. A 3D view with vertical cross-sections would show successive cores, nearby rain cells and gaps in coverage. Validate the mask against independent outlines, satellite views and photographs with known viewing direction. Include days without a detectable plume to measure false associations. Published studies already allow the approach to be tested. [Automatic plume identification with S-band radar](https://www.sciencedirect.com/science/article/pii/S0169809526001778)

<a id="depuis-le-terrain"></a>

## Field observations, soundings and lightning

| Instrument or source | Original signal | Fire analysis product and its limitations |
|---|---|---|
| Eye, still camera, video camera | View of the fire, column edge or sky from a given location. | Timed sequence with viewing direction, fire sector and landscape landmarks. A second angle helps distinguish an unrelated cloud in the background from cloud growing in the plume. |
| Weather station | Wind, temperature, humidity and pressure time series at the sensor site. | Gust or wind-shift time series, and vapour pressure deficit (VPD) from simultaneous temperature and humidity. Document exposure, height and averaging interval. A narrow gust can pass between stations. |
| Radiosonde | Pressure, temperature, humidity and successive balloon positions, from which the wind is derived. | Thermodynamic and wind profiles, heights of dry and moist layers, and convective inhibition (CIN) for a specified parcel. Record actual launch time and balloon drift. An ambient sounding describes the air available to the fire. |
| Ground lightning network or satellite Lightning Imager (LI) | Electromagnetic signals at network stations or optical pulses observed from space. | Locations and timing of electrical activity as defined by the product. Compare with radar echo and cloud top, allowing for coverage and satellite parallax. Attributing a new ignition also requires ground confirmation. |

[WMO guidance on *flammagenitus* clouds](https://cloudatlas.wmo.int/en/flammagenitus.html) · [Upper-air soundings, NWS](https://www.weather.gov/upperair/factsheet) · [MTG instruments, EUMETSAT](https://www.eumetsat.int/meteosat-third-generation) · [Density current at Pedrógão Grande](bibliographie.md#r26)

<a id="modèles-et-simulations"></a>

Once activity is detected, observations initialise and verify scenarios. Tool selection depends on the phenomenon, sector size and time available for the decision. [Choosing a forecasting tool](prevision.md)
