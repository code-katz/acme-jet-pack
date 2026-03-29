// Acme Jet Pack - Pre-Flight Check Component (Step 1)

import React from 'react';

export default function PreFlightCheck({ pilotName, fuelLevel, onChange, errors }) {
  return (
    <div role="group" aria-labelledby="preflight-heading">
      <h2 id="preflight-heading">Pre-Flight Check</h2>

      <div className="form-field">
        <label htmlFor="pilot-name">Pilot Name</label>
        <input
          id="pilot-name"
          type="text"
          value={pilotName}
          onChange={(e) => onChange({ pilotName: e.target.value, fuelLevel })}
          aria-invalid={!!errors.pilotName}
          aria-describedby={errors.pilotName ? 'pilot-name-error' : undefined}
        />
        {errors.pilotName && (
          <p id="pilot-name-error" className="error-message" role="alert">
            {errors.pilotName}
          </p>
        )}
      </div>

      <div className="form-field">
        <label htmlFor="fuel-level">Fuel Level (%)</label>
        <input
          id="fuel-level"
          type="number"
          min={0}
          max={100}
          value={fuelLevel}
          onChange={(e) => onChange({ pilotName, fuelLevel: Number(e.target.value) })}
          aria-invalid={!!errors.fuelLevel}
          aria-describedby={
            [errors.fuelLevel && 'fuel-level-error', fuelLevel < 20 && fuelLevel >= 10 && 'fuel-warning']
              .filter(Boolean)
              .join(' ') || undefined
          }
        />
        {errors.fuelLevel && (
          <p id="fuel-level-error" className="error-message" role="alert">
            {errors.fuelLevel}
          </p>
        )}
        {!errors.fuelLevel && fuelLevel < 20 && fuelLevel >= 10 && (
          <p id="fuel-warning" className="warning-message">
            Warning: Fuel level is low. Consider refueling before launch.
          </p>
        )}
      </div>
    </div>
  );
}
