# Urban Green Insights

Aplicação web de análise geoespacial de áreas verdes urbanas em São José dos
Campos (SP). A Sprint 1 estabelece o backend FastAPI, o pipeline de dados
IBGE/OSM e a visualização cartográfica em React.

## Executar localmente

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m app.gis.collect_data
.\.venv\Scripts\uvicorn app.main:app --reload
```

Em outro terminal:

```powershell
cd frontend
npm install
npm run dev
```

Abra `http://localhost:5173`. A API fornece `/health`,
`/docs` e `/api/v1/geography/{municipality,green-areas}`. Execute os testes
com `backend\.venv\Scripts\python -m pytest -v` e `npm run test -- --run`.

As áreas OSM são uma fonte inicial, não um inventário oficial. Veja
`docs/data-sources.md` e `docs/architecture.md`.
