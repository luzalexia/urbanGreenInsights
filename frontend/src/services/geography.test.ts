import { afterEach, describe, expect, it, vi } from 'vitest'

import { getMunicipality } from './geography'

describe('geography client', () => {
  afterEach(() => vi.unstubAllGlobals())

  it('returns a GeoJSON feature collection from the municipality endpoint', async () => {
    const data = { type: 'FeatureCollection', features: [] }
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(JSON.stringify(data))))

    await expect(getMunicipality()).resolves.toEqual(data)
    expect(fetch).toHaveBeenCalledWith('http://localhost:8000/api/v1/geography/municipality')
  })

  it('throws an actionable error when the API rejects a request', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(null, { status: 404 })))

    await expect(getMunicipality()).rejects.toThrow('Não foi possível carregar o limite municipal.')
  })
})
