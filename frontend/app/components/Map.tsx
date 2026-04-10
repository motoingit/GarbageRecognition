"use client";
import React, { useEffect } from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Fix leaflet icon issue in Next.js
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://unpkg.com/leaflet@1.7.1/dist/images/marker-icon-2x.png',
  iconUrl: 'https://unpkg.com/leaflet@1.7.1/dist/images/marker-icon.png',
  shadowUrl: 'https://unpkg.com/leaflet@1.7.1/dist/images/marker-shadow.png',
});

export default function Map({ events }: { events: any[] }) {
  // Default bounds to some location, wait for frontend update
  const defaultPosition: [number, number] = [37.7749, -122.4194];

  return (
    <MapContainer center={defaultPosition} zoom={13} style={{ height: "100%", width: "100%", zIndex: 1 }}>
      <TileLayer
        attribution='&copy; <a href="https://carto.com/">Carto</a>'
        url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
      />
      {events.map((evt, index) => (
        <Marker key={index} position={[evt.location.lat, evt.location.lng]}>
          <Popup>
            <div style={{ color: "black" }}>
              <strong>{evt.event_type.toUpperCase()}</strong>
              <br />
              Confidence: {(evt.confidence * 100).toFixed(1)}%<br />
              Items: {evt.classes_detected?.join(", ") || "N/A"}
            </div>
          </Popup>
        </Marker>
      ))}
    </MapContainer>
  );
}
