import { GeoJSON, LayersControl, MapContainer, TileLayer } from 'react-leaflet'
import L from 'leaflet'
import type { GeographicLayer } from '../types/geography'
import 'leaflet/dist/leaflet.css'

export function GreenMap({ municipality, greenAreas }: { municipality: GeographicLayer; greenAreas: GeographicLayer }) {
  return <MapContainer center={[-23.2237, -45.9009]} zoom={11} className="map">
    <TileLayer attribution='&copy; OpenStreetMap contributors' url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
    <LayersControl position="topright">
      <LayersControl.Overlay checked name="Limite municipal"><GeoJSON data={municipality} style={{ color: '#2563eb', weight: 2, fillOpacity: 0.04 }} /></LayersControl.Overlay>
      <LayersControl.Overlay checked name="Áreas verdes OSM"><GeoJSON data={greenAreas} pointToLayer={(_, latlng) => L.circleMarker(latlng, { radius: 7, color: '#166534', fillColor: '#22c55e', fillOpacity: .9, weight: 2 })} style={{ color: '#15803d', fillColor: '#22c55e', fillOpacity: 0.55, weight: 1 }} /></LayersControl.Overlay>
    </LayersControl>
  </MapContainer>
}
