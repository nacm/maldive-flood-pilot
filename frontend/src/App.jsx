import React from "react";
import RiskMap from "./components/RiskMap";

export default function App() {
  return (
    <div style={{ height: "100vh", display: "flex", flexDirection: "column" }}>
      <header style={{ padding: 12, background: "#0f172a", color: "white" }}>
        <h2 style={{ margin: 0 }}>Maldives Flood Pilot — Open Source Stack</h2>
      </header>
      <main style={{ flex: 1 }}>
        <RiskMap />
      </main>
    </div>
  );
}
