"use client";
import { useEffect, useState } from "react";
import dynamic from "next/dynamic";
import './globals.css';

// Dynamically import Map to prevent SSR errors with Leaflet
const MapComponent = dynamic(() => import("./components/Map"), { ssr: false });

export default function Dashboard() {
  const [events, setEvents] = useState([]);
  
  useEffect(() => {
    // Fetch events every 5 seconds
    const fetchEvents = async () => {
      try {
        const res = await fetch("http://localhost:8000/api/events?limit=20");
        const data = await res.json();
        setEvents(data.events || []);
      } catch (err) {
        console.error("Failed to fetch backend events. Ensure FastAPI is running.");
      }
    };
    fetchEvents();
    const intv = setInterval(fetchEvents, 5000);
    return () => clearInterval(intv);
  }, []);

  // TODO: When you flash the ESP32-CAM, paste its IP address here! (e.g. "http://192.168.1.100/")
  const STREAM_URL = "";

  return (
    <main className="dashboard-container">
      {/* Sidebar Alerts panel */}
      <aside className="alerts-sidebar">
        <h2>Live Detections</h2>
        {events.length === 0 ? (
          <p style={{ color: "var(--text-muted)", fontSize: "0.9rem" }}>No events logged yet. Awaiting camera stream.</p>
        ) : (
          events.map((evt: any, i: number) => (
            <div key={i} className={`alert-card type-${evt.event_type}`}>
              <div className="alert-header">
                <span className="alert-type">{evt.event_type} Alert</span>
                <span className="alert-conf">{(evt.confidence * 100).toFixed(0)}%</span>
              </div>
              <div className="alert-details">
                {evt.classes_detected?.join(", ")} found.
              </div>
            </div>
          ))
        )}
      </aside>

      {/* Main Map View */}
      <section className="map-section">
        <MapComponent events={events} />
        
        {/* Stream Overlay Thumbnail */}
        <div className="video-feed">
          {STREAM_URL ? (
            <img src={STREAM_URL} alt="ESP32 Live Feed" />
          ) : (
            <div style={{ padding: "10px", textAlign: "center", color: "#64748b", fontSize: "0.8rem" }}>
              [ESP32-CAM Stream Feed]<br />
              Awaiting IP connection...<br /><br />
              (See run_laptop_cam.py window for local testing)
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
