# ArcGIS Pro scaffold — Santa Cruz Coastal Digital Twin

Do this in Session 1, before any analysis. It is the "data-download +
ArcGIS Pro project scaffold" half of the starter; the GitHub half is
`README.md` + `scripts/download_noaa_slr.py` in this same folder.

## 1. Project setup

- Create the project in `scenes/` as `santa-cruz-twin.aprx`.
- **Working coordinate system:** NAD 1983 (2011) State Plane California
  Zone III — the datum/projection of the 2020 county LiDAR. Publish the web
  scene in WGS 84 Web Mercator as ArcGIS Online expects; let Pro handle the
  transformation and note that you did so in the methods.
- **Vertical datum:** NAVD88 for terrain. Keep a datum note on every map:
  "Elevations in NAVD88; inundation above MHHW."
- Folder connections: `data_raw/`, `data_processed/`, `atlas/`, `exports/`.

## 2. Study-area extent — freeze it now

- Natural Bridges State Beach → Santa Cruz Harbor / Twin Lakes, plus the
  lower San Lorenzo River; 0.5–0.75 miles inland.
- Centre near the Santa Cruz Wharf, ~36.96° N, 122.02° W.
- Draw the AOI polygon, save it as `data_processed/aoi_santa_cruz.*`, and
  do not expand it. Scope-freeze after Session 6.

## 3. Terrain (Sessions 1–3)

1. Download only the 2020 LiDAR tiles intersecting the AOI — via USGS 3DEP /
   NOAA Digital Coast Data Access Viewer (`CA_SantaCruzCounty_2020_A20`,
   1,804 tiles total for the county; you need only the AOI subset).
2. LAS dataset in Pro; check ground vs. building vs. vegetation classes.
3. Derive DTM (bare earth), DSM, and nDSM = DSM − DTM.
4. Run Hailshade on the DTM (reuse of your USGS-elevation hillshade pipeline).
5. Cliff test: 2–3 cross-shore profiles (West Cliff, Natural Bridges,
   harbor) against imagery. Fix terrain now if profiles look wrong.

## 4. Buildings and place (Sessions 4–6)

1. Building footprints: OSM / Microsoft, QA'd against NAIP (county
   2007–2008 / 2015 footprints are incomplete under tree cover).
2. Join nDSM height per footprint — record whether you used zonal maximum
   or 90th percentile.
3. Extrude in a Local Scene; symbolize by height first, then by land use
   once parcels are joined.
4. Add roads, West Cliff path, Boardwalk, harbor, beach, river. Label only
   what helps orientation at each scale; test at the exact zoom levels the
   StoryMap will use.

## 5. Water — scenarios (Sessions 7–10)

1. Bathtub model from the DTM for +0.5 / +1 / +2 m above MHHW (converted to
   NAVD88), with hydrological connectivity. Unconnected low areas = separate
   hatched "low-lying, not connected" class, as NOAA does.
2. Clip the downloaded NOAA CA Central extent rasters (1.5 / 3.0 / 6.5 ft)
   to the AOI and difference them against your model — extent agreement,
   not depth (the NOAA extent rasters contain no depth).
3. Intersect each scenario with buildings, parcels, roads → headline table:
   buildings exposed, parcels touched, acres inundated, road length, per
   scenario.
4. Add FEMA NFHL (Zones AE / VE / X) as "today's regulatory floodplain" and
   make the NFHL vs. +1 m comparison map.

## 6. Publish (Sessions 13–15)

- Publish the Local Scene to ArcGIS Online as a public Web Scene.
- Pop-ups: building height, parcel land use, inundation depth per scenario.
- Bookmarks: Natural Bridges, West Cliff, Boardwalk / Wharf, River Mouth,
  Harbor.
- One scenario control the reviewer cannot miss (+0.5 / +1 / +2 m).
- Test the public link in a private browser window — if it asks for a
  login, it is not public yet.
- StoryMap: 6–8 sections, one claim per section, embeds the Web Scene.
- Atlas (in `atlas/`): (1) overview with LiDAR hillshade, (2) scenarios as
  three small multiples at identical extent/scale, (3) exposure with the
  headline table.

## Design notes

- Palette: deep navy (water/titles), teal (inundation), warm sand
  (beach/low ground), one amber accent (exposed buildings). No rainbow
  elevation, no default blue-on-blue.
- True vertical scale by default; label any exaggeration in a hero image.
- Legends in metres *and* feet. One sans-serif family throughout.
