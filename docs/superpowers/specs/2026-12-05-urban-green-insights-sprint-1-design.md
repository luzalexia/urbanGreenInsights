# Urban Green Insights — Sprint 1 Design

## Intent

Build a portfolio-ready, full-stack web foundation for analysing urban green
areas in São José dos Campos (SP). The first demonstrable outcome is a local
web application that shows the municipal boundary and OpenStreetMap green
areas on an interactive map, backed by a documented and reproducible GIS data
pipeline.

## Goals

- Create a React + TypeScript frontend and a Python + FastAPI backend in one
  repository.
- Acquire the official municipal boundary from IBGE through `geobr`.
- Query initial parks, gardens and nature reserves from OpenStreetMap.
- Validate, standardise and persist each layer as GeoJSON.
- Serve layers as GeoJSON FeatureCollections through versioned REST endpoints.
- Render the layers with Leaflet, including loading, error and empty-data
  states.
- Document provenance, CRS, limitations and local setup; cover the core
  behaviour with automated tests.

## Non-goals

- Census-sector population integration, proximity buffers, indicators and data
  exports beyond the stored GeoJSON files.
- A database, authentication, Docker, production hosting or live updates.
- Treating OpenStreetMap features as a complete municipal inventory.
- Requiring the heavy ArcGIS API for Python package in the core application.

## Constraints and data decisions

- Study area: São José dos Campos, São Paulo (IBGE code `3549904`), using the
  fixed 2022 IBGE municipal mesh for this sprint so reruns use the same
  territorial reference.
- Analytical CRS: SIRGAS 2000 / UTM zone 23S (`EPSG:31983`) for processing;
  API output: WGS 84 (`EPSG:4326`) to comply with common GeoJSON/map tooling.
- IBGE is the authoritative boundary source. OSM is an initial, contributory
  green-area source, queried by tags `leisure=park|garden|nature_reserve`.
- Source access is inherently external and variable. Acquired files are kept
  out of Git; unit tests use small synthetic GeoDataFrames and fixtures.
- ArcGIS remains an optional integration in `requirements-gis.txt` and is
  represented by a documented extension point, rather than a speculative
  service integration.
- The UI and documentation credit OpenStreetMap contributors and link to the
  Open Database License (ODbL). The frontend defaults to the local FastAPI
  address but reads an optional Vite environment variable for deployment.

## Approaches considered

1. **React + FastAPI + GeoJSON (selected):** a true web architecture with
   separable frontend, API and GIS concerns. It demonstrates both web and GIS
   engineering and keeps a future PostGIS migration straightforward.
2. **GIS backend first:** reduces initial integration work but postpones the
   requested visual result, weakening the first portfolio milestone.
3. **Streamlit application:** faster to prototype, but does not match the
   selected React/FastAPI architecture or show client/API separation.

## Architecture

```text
IBGE / OSM --> source adapters --> validation + normalisation --> GeoJSON files
                                                         |
React + Leaflet <-- JSON/HTTP <-- FastAPI service <-- GeoJSON repository
```

The backend owns file paths, input validation and serialisation. Source
adapters know external APIs only; processing functions remain deterministic.
The frontend fetches published FeatureCollections and has no GIS credentials or
filesystem knowledge.

## Repository layout

```text
backend/
  app/
    api/routes/geography.py
    core/config.py
    gis/{sources,processing}/
    services/geography_service.py
    main.py
  data/{raw,processed}/
  tests/
  requirements.txt
  requirements-gis.txt
frontend/
  src/{components,services,types}/
  tests/
docs/{architecture.md,data-sources.md}
README.md
```

## Backend behaviour

- `GET /health` returns application health metadata.
- `GET /api/v1/geography/municipality` returns the processed municipal
  FeatureCollection, or a clear 404 before acquisition runs.
- `GET /api/v1/geography/green-areas` follows the same contract.
- `python -m app.gis.collect_data` acquires both layers, validates geometry,
  clips OSM features to the municipal boundary, converts output to WGS 84 and
  stores it under `backend/data/processed/`.
- The processing layer removes null/empty geometries, repairs invalid geometry
  when possible and deduplicates features using stable geometry/attribute keys.

## Frontend behaviour

- A single dashboard page identifies the study area and its data sources.
- It loads both endpoints in parallel, renders the municipal outline and green
  areas in distinct styles, fits the map to the municipal boundary and exposes
  a layer control.
- It reports a useful error if the acquisition command has not produced data.

## Quality plan

- Pytest covers CRS conversion, invalid-geometry handling, persistence and API
  success/404 behaviour without network access.
- Vitest covers API client success/error handling and the page state model.
- Formatting/linting is configured only if the generated tooling supports it
  without introducing a separate configuration stack.
- The README gives exact setup, acquisition, run and test commands.

## Acceptance criteria

1. A developer can install backend and frontend dependencies from documented
   commands on Windows.
2. The acquisition command writes `municipality.geojson` and
   `green_areas.geojson`, carrying source metadata in properties or sidecar
   metadata.
3. API endpoints return valid GeoJSON FeatureCollections after acquisition and
   HTTP 404 with an actionable message before it.
4. The React application renders an interactive map containing the municipal
   outline and available green features.
5. Automated tests pass without fetching data from third parties.

## Builder choices

- Use `geobr` as the IBGE adapter rather than hard-coding a remote archive URL.
- Use `osmnx.features_from_polygon` for the initial OSM query and degrade to an
  empty valid layer when no matching features are returned.
- Pin compatible dependency ranges only after the installed runtime confirms
  them; maintain the ArcGIS dependency separately.
- No external data will be committed, both to keep the repository lightweight
  and because source snapshots change over time.
