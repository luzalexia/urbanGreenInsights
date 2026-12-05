import type { GeographicLayer } from '../types/geography'

const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api/v1/geography'

async function getLayer(path: string, message: string): Promise<GeographicLayer> {
  const response = await fetch(`${API_URL}/${path}`)
  if (!response.ok) throw new Error(message)
  return response.json() as Promise<GeographicLayer>
}

export const getMunicipality = () => getLayer('municipality', 'Não foi possível carregar o limite municipal.')
export const getGreenAreas = () => getLayer('green-areas', 'Não foi possível carregar as áreas verdes.')
