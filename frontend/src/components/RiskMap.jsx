import React, { useEffect, useRef, useState } from "react";
import maplibregl from "maplibre-gl";
import axios from "axios";

export default function RiskMap() {
  const mapContainer = useRef(null);
  const mapRef = useRef(null);
  const [loading, setLoading] = useState(true);
  const apiBase = import.meta.env.VITE_API_BASE || "http://localhost:8000";

  useEffect(() => {
    if (mapRef.current) return;

    mapRef.current = new maplibregl.Map({
      container: mapContainer.current,
      style: {
        version: 8,
        sources: {
          "osm-tiles": {
            type: "raster",
            tiles: ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
            tileSize: 256,
            attribution: "© OpenStreetMap contributors"
          }
        },
        layers: [{
          id: "osm-tiles",
          type: "raster",
          source: "osm-tiles"
        }]
      },
      center: [73.50, 4.18],
      zoom: 12
    });

    mapRef.current.addControl(new maplibregl.NavigationControl(), "top-right");

    // fetch geojson and add as a source/layer
    axios.get(`${apiBase}/api/risk/geojson`).then((res) => {
      const geo = res.data;
      if (!mapRef.current.getSource("risk")) {
        mapRef.current.addSource("risk", { type: "geojson", data: geo });
        mapRef.current.addLayer({
          id: "risk-fill",
          type: "fill",
          source: "risk",
          paint: {
            "fill-color": [
              "interpolate",
              ["linear"],
              ["get", "risk_score"],
              0, "#00ff00",
              0.3, "#ffff00",
              0.6, "#ff7f00",
              0.9, "#ff0000"
            ],
            "fill-opacity": 0.45
          }
        });
        mapRef.current.addLayer({
          id: "risk-line",
          type: "line",
          source: "risk",
          paint: {
            "line-color": "#000000",
            "line-width": 1
          }
        });
      } else {
        mapRef.current.getSource("risk").setData(geo);
      }
      setLoading(false);
    }).catch((err) => {
      console.error(err);
      setLoading(false);
    });

    return () => {
      if (mapRef.current) mapRef.current.remove();
    };
  }, []);

  return (
    <div className="map-container">
      <div className="sidebar">
        <div><strong>Demo Flood Risk</strong></div>
        <div style={{ fontSize: 12, marginTop: 6 }}>
          API: <code>{apiBase}/api/risk/geojson</code>
        </div>
        <div style={{ fontSize: 12, marginTop: 6 }}>
          {loading ? "Loading..." : "Loaded"}
        </div>
      </div>
      <div ref={mapContainer} className="map" />
    </div>
  );
}
