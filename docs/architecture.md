# Arquitetura

O frontend React consome camadas GeoJSON da API FastAPI. Adaptadores IBGE e
OpenStreetMap retornam GeoDataFrames; o processamento corrige geometrias,
remove duplicidades e persiste GeoJSON em WGS84. Cálculos futuros usam
EPSG:31983 antes da publicação em EPSG:4326.
