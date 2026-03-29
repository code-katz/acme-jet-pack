// Acme Jet Pack - Flight Path Card Component
// This is a demo file for claude-conductor testing

import React from 'react';

export default function FlightCard({ name, altitude, duration, status }) {
  return (
    <div className="flight-card">
      <h3>{name}</h3>
      <p>Altitude: {altitude}m</p>
      <p>Duration: {duration}s</p>
      <span className={`status-badge ${status}`}>{status}</span>
    </div>
  );
}
