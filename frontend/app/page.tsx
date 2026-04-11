"use client";
import { useEffect, useState } from "react";
import dynamic from "next/dynamic";
import { ToastContainer, toast } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import './globals.css';

// Dynamically import Map to prevent SSR errors with Leaflet
const MapComponent = dynamic(() => import("./components/Map"), { ssr: false });

export default function Dashboard() {
  const [events, setEvents] = useState<any[]>([]);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [lastEventId, setLastEventId] = useState<string | null>(null);

  // TODO: When you flash the ESP32-CAM, paste its IP address here! (e.g. "http://192.168.1.100/")
  const STREAM_URL = "";

  useEffect(() => {
    // Fetch events every 3 seconds
    const fetchEvents = async () => {
      try {
        /// Magically supports BOTH localhost and wifiURL cleanly
        const host = typeof window !== 'undefined' ? window.location.hostname : 'localhost';
        const res = await fetch(`http://${host}:8000/api/events?limit=20`);
        const data = await res.json();

        if (data.events && data.events.length > 0) {
          const latestEvent = data.events[0];

          if (lastEventId !== latestEvent.timestamp) {
            if (lastEventId !== null) {
              if (latestEvent.event_type === "littering") {
                toast.error("🚨 LITTERING VIOLATION DETECTED!");
              } else if (latestEvent.event_type === "garbage_pile") {
                toast.error("⚠️ MASSIVE GARBAGE PILE DETECTED!");
              } else if (latestEvent.event_type === "garbage") {
                toast.warning("🗑️ New garbage detected.");
              }
            }
            setLastEventId(latestEvent.timestamp);
          }
          setEvents(data.events);
        }
      } catch (err) {
        console.warn("Backend offline. Awaiting fastAPI server...");
      }
    };
    fetchEvents();
    const intv = setInterval(fetchEvents, 3000);
    return () => clearInterval(intv);
  }, [lastEventId]);

  return (
    <main className="dashboard-container">
      <ToastContainer position="top-right" theme="dark" pauseOnHover={false} />

      {/* Full Screen Map View */}
      <section className="map-section">
        <MapComponent events={events} />
      </section>

      {/* Floating Sidebar Alerts panel */}
      {sidebarOpen ? (
        <aside className="alerts-sidebar">
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", borderBottom: "1px solid var(--border-color)", paddingBottom: "0.75rem", marginBottom: "0.5rem" }}>
            <h2 style={{ borderBottom: "none", margin: 0, padding: 0 }}>Live Detections</h2>
            <button onClick={() => setSidebarOpen(false)} style={{ background: "none", color: "var(--text-muted)", border: "none", cursor: "pointer", fontSize: "1.5rem" }}>×</button>
          </div>
          {events.length === 0 ? (
            <p style={{ color: "var(--text-muted)", fontSize: "0.9rem", textAlign: "center", marginTop: "2rem" }}>No events logged yet. Awaiting camera stream.</p>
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
      ) : (
        <button className="sidebar-toggle-btn" onClick={() => setSidebarOpen(true)}>
          ☰ View Alerts
        </button>
      )}

      {/* Floating Stream Overlay Thumbnail */}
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
    </main>
  );
}
