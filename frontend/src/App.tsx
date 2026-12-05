import { useEffect, useState } from 'react'
import { GreenMap } from './components/GreenMap'
import { getGreenAreas, getMunicipality } from './services/geography'
import type { GeographicLayer } from './types/geography'
import './App.css'

function App() {
  const [municipality, setMunicipality] = useState<GeographicLayer | null>(null)
  const [greenAreas, setGreenAreas] = useState<GeographicLayer | null>(null)
  const [error, setError] = useState<string | null>(null)
  useEffect(() => {
    Promise.all([getMunicipality(), getGreenAreas()]).then(([boundary, greens]) => {
      setMunicipality(boundary); setGreenAreas(greens)
    }).catch(() => setError('Os dados ainda não estão disponíveis. Execute a aquisição no backend e tente novamente.'))
  }, [])
  return <main className="dashboard"><header><p>São José dos Campos · SP</p><h1>Urban Green Insights</h1><p>Análise geoespacial de áreas verdes urbanas.</p></header>
    {error ? <p className="status">{error}</p> : null}
    {!error && (!municipality || !greenAreas) ? <p className="status">Carregando camadas geográficas…</p> : null}
    {municipality && greenAreas ? <GreenMap municipality={municipality} greenAreas={greenAreas} /> : null}
    <footer>Limite: IBGE 2022 · Áreas verdes: © OpenStreetMap contributors, ODbL</footer></main>
}
export default App
