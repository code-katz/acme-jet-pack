// Acme Jet Pack - Flight Path Card Component

import React from 'react';

export default function FlightCard({ name, altitude, duration, status, selected, onSelect }) {
  return (
    <button
      type="button"
      className={`flight-card ${selected ? 'flight-card--selected' : ''}`}
      onClick={onSelect}
      aria-pressed={selected}
    >
      <h3>{name}</h3>
      <p>Altitude: {altitude}m</p>
      <p>Duration: {duration}s</p>
      <span className={`status-badge ${status}`}>{status}</span>
    </button>
  );
}
