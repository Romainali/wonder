# Landsat visibility over two Earhart expedition record searches

The sites are two overlapping 10 by 10 nautical mile squares previously proposed for checking the northern edge of historical sonar coverage. Their centers are 75 and 79 nautical miles along a 337° axis, each offset −11 nautical miles on its perpendicular. The origin is 0.807176° N, 176.617361° W. Each point uses one WGS84 geodesic from the origin. Neither square denotes a verified aircraft location.

## Run

Use Python 3.12 in a virtual environment with `pip install -r requirements.txt`. Run `python cloud_audit.py --dates 2017-02-18 2017-04-05` for the 2017 expedition window. Omit the dates to include the two later windows from Wonder result R421. Downloaded QA files stay in a reusable local cache. The program queries Microsoft Planetary Computer for both Landsat 8/9 processing tiers at WRS path 074, row 059. It obtains short-lived public raster access in memory. [Catalogue](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) · [USGS quality flags](https://www.usgs.gov/landsat-missions/landsat-collection-2-quality-assessment-bands)

Each number is a fraction of 600 × 600 equal-spaced sample centers within a square. The three columns require a usable native pixel, then a distance greater than 90 m or 300 m to the nearest rejected pixel center. Bits 0–5 reject fill, dilated cloud, cirrus, cloud, cloud shadow and snow. Buffering runs on the native grid with padding before sampling. All three fractions count the full square in the denominator. Unflagged pixels can still contain haze, glint, waves or small clouds. A satellite pass samples one instant. Even clear water and a verified surface vessel would leave underwater sonar coverage unresolved.

## 2017 observations

| UTC date | Scene cloud | 75 NM square usable / 300 m margin | 79 NM square usable / 300 m margin |
|---|---:|---:|---:|
| Feb 24 | 12.95% | 48.75% / 16.07% | 34.81% / 8.17% |
| Mar 12 | 25.34% | 58.11% / 39.99% | 78.44% / 58.99% |
| Mar 28 | 2.96% | 85.24% / 55.15% | 82.01% / 51.30% |

March 12 beats March 28 inside the 79 NM square when requiring the 300 m margin. The ranking changes with the chosen margin, which is a sensitivity test. February 24 was worse locally than March 12 in both squares despite its lower catalogue cloud percentage. Between the three dates, 78.07% and 81.10% of the respective squares had at least one observation with the 300 m margin. This measures an opportunity to inspect historical imagery. The data do not identify a vessel or an aircraft.
