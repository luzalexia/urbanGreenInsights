import type { FeatureCollection, Geometry } from 'geojson'

export type GeographicLayer = FeatureCollection<Geometry, Record<string, unknown>>
