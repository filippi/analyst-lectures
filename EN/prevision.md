# Forecasting fire development

New activity appears in the Tabula Caloris event record. What wind will reach the sector? Where could the fire edge be in an hour under that wind? Could the fire itself change the wind enough to alter that trajectory? Each question calls for a different calculation.

## Choosing a model and a scale

The distances and lead times below are **orders of magnitude for choosing a domain and a forecast horizon**. Domain size, grid spacing and forecast accuracy describe different properties.

| Question | Tool and inputs | Where and when to look |
|---|---|---|
| **What weather will reach the fire?** | Use an atmospheric forecast. Locate the trough or front on a synoptic chart. A limited-area model such as AROME refines the wind, humidity profiles, ambient convection and timing of a wind shift. Check against stations and soundings. | Use several hundred kilometres and one to a few days for context, then tens of kilometres around and upwind of the fire for the next few hours. A breeze or nearby thunderstorm can influence the fire independently of its heat release. |
| **Where will the fire edge move if the wind forecast verifies?** | **Uncoupled ForeFire.** Initialise the front from a dated perimeter, specify terrain and fuels, and prescribe wind that can vary in space and time. Compare two wind directions or shift times. Isochrones mark the predicted fire edge at successive times. | Examine the active flank and a few kilometres downwind over the next tens of minutes to a few hours. Accuracy depends on the initial perimeter, prescribed wind and spread law. |
| **Will the plume modify the wind driving the fire?** | **ForeFire coupled to Meso-NH.** The front releases heat and moisture into the atmosphere. The atmospheric model calculates the wind response and returns that wind to the fire model. This feedback can reveal inflow towards the column, plume tilt or changes in spread induced by the fire. | Examine the fire edge and low levels, then the full plume depth and the area downwind over the next minutes to hours. The domain must extend high enough for the phenomenon. Moist convection also requires condensation and cloud microphysics. |

[ARPEGE and AROME, Météo-France](https://education.meteofrance.fr/meteo-a-z/les-modeles-de-prevision-meteo) · [ForeFire code and examples](https://github.com/forefireAPI/forefire) · [Coupling and exchanged fluxes, Meso-NH](https://mesonh.cnrs.fr/wildfire/) · [Evaluation against the instrumented FireFlux experiment](https://www.sciencedirect.com/science/article/pii/S1540748912003148)

## Exercise · One wind shift, two fire-edge scenarios

1. **Set the starting point.** Open the event record. Save its identifier and the UTC time of the latest known perimeter. If hotspots initialise the fire, flag sections of the front with uncertain positions. Record the weather model cycle, valid times and when the results became available. [Explore the Saumos event record](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA)
2. **Isolate the forecast wind effect.** From the same initial perimeter, run ForeFire with the wind shift on time and then delayed. Identify the flank where the two trajectories diverge and when an upwind station could distinguish the scenarios.
3. **Test fire feedback.** To examine inflow towards the plume, compare a coupled simulation with a run without feedback. Match terrain, atmospheric state and initial fire as closely as possible. Examine winds near the edge, then a cross-section through the column. Compare the modelled difference with observations. [Illustrated coupled and uncoupled ForeFire runs, University of Corsica](https://ricerca.universita.corsica/article.php?id_art=2140&id_rub=572)
4. **Verify at the valid time.** Compare the wind shift with station data and the isochrones with dated perimeters. Compare simulated plume structure with satellite images and radar cross-sections, specifying what each sensor detects. Compensating errors can yield a correct edge trajectory while the atmospheric mechanism still needs verification. [Observation products](instruments.md) · [Coupled modelling at Waroona](bibliographie.md#r55)
