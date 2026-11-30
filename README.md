# Santa Cruz Coastal Digital Twin

A live 3D twin of the Santa Cruz waterfront — LiDAR terrain, buildings, tides,
and sea-level rise you can explore in the browser.

**Live links**
- Web Scene (ArcGIS Online): _TODO — paste public link here_
- StoryMap: _TODO — paste public link here_
- Portfolio: https://ashsager.odoo.com

**Study area (frozen for v1):** Natural Bridges State Beach → Santa Cruz Harbor /
Twin Lakes, plus the lower San Lorenzo River. About 4 miles of shoreline,
0.5–0.75 miles inland. Centre near the Santa Cruz Wharf, about 36.96° N,
122.02° W. E

**Scenarios:** present day / MHHW, king tide, +0.5 m, +1 m, and +2 m sea-level
rise above MHHW, plus a Jan 2023 storm replay. This is a screening-level
modified-bathtub model with hydrological connectivity.

## Repo / folder layout

```
santa-cruz-twin/
├── README.md                  # this file
├── data_raw/                  # downloads, untouched
│   ├── lidar_2020/            # USGS 3DEP CA_SantaCruzCounty_2020_A20 tiles
│   └── noaa_slr/              # NOAA CA Central extent rasters (see scripts/download_noaa_slr.py)
├── data_processed/            # DTM, DSM, nDSM, inundation rasters, exposure tables
├── scenes/                    # ArcGIS Pro project (.aprx)
├── scripts/                   # download_noaa_slr.py, ArcPy + GEE scripts as they are written
├── atlas/                     # 3 print maps: overview, scenarios, exposure
├── exports/                   # StoryMap / Web Scene screenshots, hero still
└── data-log.csv               # layer, source, date downloaded, datum, resolution, licence
```

## Data — all free / public

| Layer | Source | Notes |
|---|---|---|
| LiDAR + DEM | 2020 Santa Cruz County LiDAR, USGS 3DEP `CA_SantaCruzCounty_2020_A20` | Collected Mar 22–Apr 15, 2020; 0.35 m nominal pulse spacing; 2-ft hydro-flattened DEM; 1,804 tiles; NAD 1983 (2011) State Plane CA III, NAVD88 (Geoid 12b). Metadata: https://www.fisheries.noaa.gov/inport/item/63258 |
| Sea-level rise inundation | NOAA Sea Level Rise Viewer, CA Central rasters | 0–10 ft above MHHW, 0.5-ft steps. Download page: https://coast.noaa.gov/slrdata/Extent_Rasters/CA/ |
| Tides | NOAA Tides & Currents, station 9413745 Santa Cruz (subordinate, ref. Monterey 9413450) | 36.9583° N, 122.0170° W |
| Floodplain | FEMA National Flood Hazard Layer (NFHL) | Effective FIRM zones AE / VE / X — "today's regulatory floodplain" |
| Parcels | Santa Cruz County GIS — Assessor Parcels | Do **not** publish owner names |
| Buildings | OSM / Microsoft footprints, QA'd against NAIP | County footprints (2007–2008 / 2015) are incomplete under tree cover — prefer OSM/Microsoft + NAIP check |
| Imagery / land cover | USDA NAIP + Sentinel-2 via GEE (10 m) + ESA WorldCover 10 m | Drape NAIP; Sentinel-2 for the analysis panel only — don't pretend 10 m is LiDAR-sharp |

**NOAA ↔ metric scenario mapping:** NOAA steps are in 0.5-ft increments, so
there is no exact 0.5 / 1 / 2 m raster. Nearest equivalents used for
validation: **1.5 ft ≈ +0.5 m** (1.64 ft), **3.0 ft ≈ +1 m** (3.28 ft),
**6.5 ft ≈ +2 m** (6.56 ft). 

## Build order — 5 phases, ~3 weeks / 15 sessions

1. **Terrain (Sessions 1–3):** LAS dataset in ArcGIS Pro, DTM / DSM / nDSM,
   Hailshade on the DTM, 2–3 cross-shore profiles (West Cliff, Natural
   Bridges, harbor). 
2. **Buildings and place (4–6):** Clean footprints, join nDSM height
   (record max vs. 90th percentile), extrude in a Local Scene. 
3. **Water (7–10):** Own bathtub model for +0.5 / +1 / +2 m, connectivity
   rule, unconnected low areas as a separate hatched class. Difference
   against NOAA extent rasters; intersect with buildings / parcels / roads
   for the headline table (buildings, parcels, acres, road length per
   scenario). Add FEMA NFHL comparison map.
4. **Remote sensing (11–12):** GEE Sentinel-2 median composite, NDVI, simple
   land-cover / change view for the same extent.
5. **Publish and polish (13–15):** Public Web Scene with scenario control,
   pop-ups and bookmarks (Natural Bridges, West Cliff, Boardwalk/Wharf,
   River Mouth, Harbor); StoryMap (6–8 sections, one claim each); freeze
   repo; atlas PDFs; resume bullets with real numbers. 

## Session 1 checklist

- [ ] Create the folders above; start this README.
- [ ] Download the 2020 LiDAR tiles intersecting the frozen extent (via USGS
      3DEP / NOAA Digital Coast Data Access Viewer — the old USGS FTP path in
      the metadata is not the route to rely on).
- [ ] Run `python scripts/download_noaa_slr.py` — downloads the CA Central
      0.0 / 1.5 / 3.0 / 6.5 ft extent rasters into `data_raw/noaa_slr/`.
- [ ] Start `data-log.csv`: layer, source, date downloaded, datum,
      resolution, licence.
- [ ] Build the DTM, run one profile across West Cliff, save a bookmarked 3D
      view. If that view looks right, you have a project.
- [ ] Write the StoryMap outline (6 headings, no prose yet).

## QA / limits

- Scenario vs. NOAA extent agreement stats, datum conversion applied,
  building-height method, known issues list.
- LiDAR vintage is 2020.
- Screening-level bathtub model only.

## Sources

- USGS 3DEP: https://www.usgs.gov/3dep-product-news
- NOAA InPort, 2020 Santa Cruz County LiDAR: https://www.fisheries.noaa.gov/inport/item/63258
- NOAA SLR Viewer extent rasters, CA: https://coast.noaa.gov/slrdata/Extent_Rasters/CA/
- NOAA SLR Viewer DEMs, CA: https://coast.noaa.gov/slrdata/DEMs/CA/index.html
- FEMA NFHL: https://hazards.fema.gov/femaportal/NFHL/searchLoad.action
