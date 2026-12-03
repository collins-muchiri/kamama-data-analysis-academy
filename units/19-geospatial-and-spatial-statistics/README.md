# Week 19: Geospatial Analysis & Spatial Statistics

**Level:** Advanced  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
CRS and coordinate systems; vector/raster data; spatial joins; buffers; overlays; spatial autocorrelation; choropleths; geocoding risks; raster sampling; spatial cross-validation; map accessibility.

## Free learning resources
[GeoPandas](https://geopandas.org/en/stable/) · [sf](https://r-spatial.github.io/sf/) · [QGIS Training Manual](https://docs.qgis.org/latest/en/docs/training_manual/) · [OSM attribution](https://www.openstreetmap.org/copyright)

## Video lesson
**GeoSpatial Analysis With Python For Beginners | Use Python For GIS Analysis** — The GIS Hub · ~1h 08m
Link: https://www.youtube.com/watch?v=IRJC67zm6nk
Hands-on GeoPandas, coordinate data, vector layers, spatial geometry and map visualisation; use it as the Python introduction before the paired sf/terra lab in R.

## Learning outcomes
Read and transform spatial data; choose an appropriate CRS; perform spatial joins and overlays; explain ecological fallacy and spatial dependence.

## Project brief
Map access to selected public facilities in one Kenyan county. Create a population-weighted proximity indicator using synthetic/public facility points only; discuss incomplete mapping.

### Dataset and source
OpenStreetMap roads/facilities and WorldPop population raster for a selected Kenyan county; use OSM attribution/ODbL and WorldPop dataset-specific licence.

Source: https://www.worldpop.org/ · https://www.openstreetmap.org/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Choose county boundary source. 2) Verify CRS and licences. 3) Load roads/facilities/population. 4) Create spatial join and distance measures. 5) Map underserved areas. 6) Test sensitivity to distance threshold and spatial resolution.

### Checkpoints
CRS is reported; OSM attribution included; raster resampling method documented; no exact home addresses are mapped.

### Expected deliverables
spatial notebook; GeoPackage; map; methods and limitations note.

## Tools
Python: geopandas, shapely, rasterio, pyproj; R: sf, terra, tmap; QGIS.

## Suggested completion sequence
1. Read this brief and record your research/analysis question.
2. Create a source manifest and a data dictionary before analysis.
3. Complete `starter.py` and document Python decisions.
4. Complete `starter.R` and reproduce the same analytical decisions in R.
5. Compare key counts, summary statistics, estimates and plots. Explain differences if libraries use different defaults.
6. Add tests/checks, a clean-run instruction and a short reflection.
7. Commit the finished work on a feature branch and open a pull request.

## Reflection prompts
- What assumption was most consequential?
- Which data-quality issue could change the conclusion?
- What cannot be inferred from this dataset?
- What would you ask the data owner before operational use?
