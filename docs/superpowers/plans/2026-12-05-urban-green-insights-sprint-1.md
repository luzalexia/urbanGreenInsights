# Urban Green Insights Sprint 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a runnable React/FastAPI web application that acquires, stores, serves and maps São José dos Campos' boundary and initial OSM green areas.

**Architecture:** Source adapters acquire external GIS layers into GeoPandas objects; pure processing normalises them, then an acquisition command persists WGS84 GeoJSON. FastAPI reads only processed files and publishes stable GeoJSON endpoints. React fetches those endpoints and visualises the result with Leaflet.

**Tech Stack:** Python 3.12, FastAPI, GeoPandas, Shapely, PyProj, geobr, OSMnx, pytest, HTTPX, React, TypeScript, Vite, React Leaflet, Vitest.

**Spec:** `docs/superpowers/specs/2026-12-05-urban-green-insights-sprint-1-design.md`

## Global Constraints

- Use IBGE municipality `3549904` and the fixed 2022 municipal mesh.
- Process metrics in `EPSG:31983`; publish valid WGS84 (`EPSG:4326`) GeoJSON.
- Treat IBGE as authoritative boundary data and OSM as incomplete, contributory green-area data.
- Keep external data out of Git; network-free tests must use synthetic data or fixtures.
- Keep ArcGIS optional in `backend/requirements-gis.txt`; never make core startup depend on it.
- Credit OpenStreetMap contributors and link its ODbL licence in UI and documentation.
- Frontend API address defaults locally and accepts a Vite environment override.

## Review Focus

- Missing processed files must give the API a clear 404 rather than a 500 (Task 3 test).
- An invalid, empty or null geometry must never be persisted as a feature (Task 2 test).
- GeoJSON output must always be WGS84 even if source data uses UTM (Task 2 test).
- An empty OSM response must still produce a valid, renderable FeatureCollection (Task 2 test).
- Browser users must see an actionable acquisition/error state rather than an empty map (Task 4 test).

---

### Task 1: Initialise repository and backend application shell

**Files:**
- Create: `.gitignore`, `README.md`, `backend/requirements.txt`, `backend/requirements-gis.txt`, `backend/.env.example`
- Create: `backend/app/__init__.py`, `backend/app/main.py`, `backend/app/core/config.py`, `backend/tests/test_health.py`

**Interfaces:**
- Produces `app: FastAPI` in `app.main` and `GET /health -> {"status": "healthy", "application": "Urban Green Insights"}`.

- [ ] **Step 1: Write the failing health endpoint test** in `backend/tests/test_health.py` using `fastapi.testclient.TestClient`.
- [ ] **Step 2: Run `pytest tests/test_health.py -v`** from `backend`; expect import failure.
- [ ] **Step 3: Implement `create_app() -> FastAPI` and `app`** in `backend/app/main.py`, with title, version, CORS origins read through `Settings` in `backend/app/core/config.py`.
- [ ] **Step 4: Run `pytest tests/test_health.py -v`**; expect PASS.
- [ ] **Step 5: Add dependency manifests, ignores and concise README setup scaffold; commit** with `chore: initialize application foundation`.

### Task 2: Implement deterministic GIS processing and storage

**Files:**
- Create: `backend/app/gis/__init__.py`, `backend/app/gis/processing/__init__.py`, `backend/app/gis/processing/validation.py`, `backend/tests/test_validation.py`

**Interfaces:**
- Produces `normalise_geodata(data: gpd.GeoDataFrame, target_crs: str = "EPSG:4326") -> gpd.GeoDataFrame`.
- Produces `save_geodata(data: gpd.GeoDataFrame, filename: str, output_dir: Path) -> Path`.

- [ ] **Step 1: Write failing tests** for repair/removal of invalid/null/empty geometry, CRS conversion to `EPSG:4326`, and persisted GeoJSON existence.
- [ ] **Step 2: Run `pytest tests/test_validation.py -v`**; expect missing module failure.
- [ ] **Step 3: Implement normalisation and storage**; repair geometries where possible, remove unusable rows, deduplicate and preserve CRS before serialisation.
- [ ] **Step 4: Run `pytest tests/test_validation.py -v`**; expect PASS.
- [ ] **Step 5: Commit** with `feat: add geospatial validation and storage`.

### Task 3: Add source adapters, acquisition command and geography API

**Files:**
- Create: `backend/app/gis/sources/__init__.py`, `backend/app/gis/sources/ibge.py`, `backend/app/gis/sources/osm.py`, `backend/app/gis/collect_data.py`
- Create: `backend/app/services/geography_service.py`, `backend/app/api/__init__.py`, `backend/app/api/routes/__init__.py`, `backend/app/api/routes/geography.py`
- Create: `backend/tests/test_geography_api.py`, `backend/tests/test_sources.py`
- Modify: `backend/app/main.py`

**Interfaces:**
- Produces `get_municipality_boundary() -> gpd.GeoDataFrame` in the analytical CRS.
- Produces `get_green_areas(municipality: gpd.GeoDataFrame) -> gpd.GeoDataFrame` and returns an empty GeoDataFrame with CRS when OSM has no matches.
- Produces `collect_initial_data() -> dict[str, Path]`.
- Produces `load_feature_collection(filename: str) -> dict` and router endpoints `/api/v1/geography/municipality`, `/green-areas`.

- [ ] **Step 1: Write failing source tests** that mock `geobr`/`osmnx` and assert code `3549904`, year `2022`, selected OSM tags, clipping and empty-layer contract.
- [ ] **Step 2: Write failing API tests** for successful FeatureCollection responses and missing-file 404 messages.
- [ ] **Step 3: Run `pytest tests/test_sources.py tests/test_geography_api.py -v`**; expect import failures.
- [ ] **Step 4: Implement source adapters and acquisition orchestration** using Task 2 functions; write provenance fields and normalise to WGS84 before persistence.
- [ ] **Step 5: Implement file repository/service and versioned API router; include it in `create_app()`**.
- [ ] **Step 6: Run `pytest tests/test_sources.py tests/test_geography_api.py -v`**; expect PASS.
- [ ] **Step 7: Commit** with `feat: acquire and expose geographic layers`.

### Task 4: Build the React map application

**Files:**
- Create: `frontend/` Vite React TypeScript scaffold, `frontend/.env.example`
- Create: `frontend/src/services/geography.ts`, `frontend/src/types/geography.ts`, `frontend/src/components/GreenMap.tsx`, `frontend/src/components/StatusPanel.tsx`, `frontend/src/services/geography.test.ts`
- Modify: `frontend/src/App.tsx`, `frontend/src/index.css`, `frontend/package.json`

**Interfaces:**
- Produces `getMunicipality(): Promise<FeatureCollection>` and `getGreenAreas(): Promise<FeatureCollection>`.
- Produces `GreenMap({ municipality, greenAreas }: GreenMapProps): JSX.Element`.

- [ ] **Step 1: Create the Vite scaffold and add Leaflet, React Leaflet, GeoJSON type dependencies and Vitest configuration.**
- [ ] **Step 2: Write failing client tests** for API base-URL override, non-OK response and valid FeatureCollection parsing.
- [ ] **Step 3: Run `npm run test -- --run`**; expect client-module test failure.
- [ ] **Step 4: Implement the typed API client and dashboard state** for loading, unavailable data and acquisition error.
- [ ] **Step 5: Implement `GreenMap`** with OpenStreetMap attribution, a municipal outline, green features, layer control and bounds fitting.
- [ ] **Step 6: Run `npm run test -- --run` and `npm run build`**; expect PASS/success.
- [ ] **Step 7: Commit** with `feat: render municipal green-area map`.

### Task 5: Complete documentation, integration verification and data run

**Files:**
- Create: `docs/architecture.md`, `docs/data-sources.md`
- Modify: `README.md`, `.gitignore`

**Interfaces:**
- Documents commands for backend install/test/run, acquisition and frontend install/test/run.

- [ ] **Step 1: Document architecture boundaries, CRS lifecycle, source dates/licensing and OSM completeness limitations.**
- [ ] **Step 2: Complete README** with local commands, endpoint list, expected map behaviour, configuration and future ArcGIS extension.
- [ ] **Step 3: Run `pytest -v` from `backend` and `npm run test -- --run && npm run build` from `frontend`**; expect all pass.
- [ ] **Step 4: With installed dependencies and network available, run `python -m app.gis.collect_data`, inspect generated GeoJSON metadata/CRS, then start FastAPI and request both endpoints.**
- [ ] **Step 5: Commit** with `docs: document sprint one workflow`.

## Self-review

- **Spec coverage:** Tasks 1–5 cover the stack, source acquisition, normalisation, persistence, API, map, documentation, provenance, tests and separate ArcGIS dependencies. Deferred analytical features are explicitly non-goals.
- **Step scan:** Each task follows red/green verification and yields a usable, independently reviewable capability.
- **Type consistency:** source adapters return `GeoDataFrame`; processing stores `GeoDataFrame`; service emits `dict` FeatureCollections; frontend uses `FeatureCollection`.
- **Review focus:** Each stated risk is assigned to Tasks 2–4 and has an explicit test step.
- **Proportion:** The plan records contracts and checks without transcribing implementations.
