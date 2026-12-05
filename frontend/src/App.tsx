import { useEffect, useState } from 'react'
import { GreenMap } from './components/GreenMap'
import { getGreenAreas, getMunicipality, getIndicators } from './services/geography'
import type { GeographicLayer } from './types/geography'
import './App.css'

function App() {
  const [municipality, setMunicipality] = useState<GeographicLayer | null>(null)
  const [greenAreas, setGreenAreas] = useState<GeographicLayer | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [indicators, setIndicators] = useState<Record<string, unknown> | null>(null)
  useEffect(() => {
    Promise.all([getMunicipality(), getGreenAreas(), getIndicators()]).then(([boundary, greens, analysis]) => {
      setMunicipality(boundary); setGreenAreas(greens); setIndicators(analysis)
    }).catch(() => setError('Os dados ainda não estão disponíveis. Execute a aquisição no backend e tente novamente.'))
  }, [])
  return <main className="dashboard"><header className="hero"><p className="hero__location">São José dos Campos · SP</p><h1>Urban Green Insights</h1><p className="hero__subtitle">Análise geoespacial de áreas verdes urbanas</p></header>
    {error ? <p className="status">{error}</p> : null}
    {!error && (!municipality || !greenAreas) ? <p className="status">Carregando camadas geográficas…</p> : null}
    {municipality && greenAreas ? <GreenMap municipality={municipality} greenAreas={greenAreas} /> : null}
    {indicators ? <section className="metrics"><strong>{String(indicators.green_area_count)} áreas verdes</strong><strong>{String(indicators.green_area_hectares)} ha</strong><strong>{String(indicators.coverage_500m_percent)}% cobertos em 500 m</strong></section> : null}
    <footer>Limite: IBGE 2022 · Áreas verdes: © OpenStreetMap contributors, ODbL</footer></main>
}
export default App
