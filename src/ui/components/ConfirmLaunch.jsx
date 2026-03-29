// Acme Jet Pack - Confirm Launch Component (Step 3)

import React from 'react';

export default function ConfirmLaunch({ pilotName, fuelLevel, selectedPath, onLaunch }) {
  return (
    <div role="group" aria-labelledby="confirm-heading">
      <h2 id="confirm-heading">Confirm Launch</h2>

      <dl className="launch-summary">
        <dt>Pilot</dt>
        <dd>{pilotName}</dd>

        <dt>Fuel Level</dt>
        <dd>{fuelLevel}%</dd>

        <dt>Flight Path</dt>
        <dd>{selectedPath.name}</dd>

        <dt>Altitude</dt>
        <dd>{selectedPath.altitude}m</dd>

        <dt>Duration</dt>
        <dd>{selectedPath.duration}s</dd>
      </dl>

      <button type="button" className="btn-launch" onClick={onLaunch}>
        Launch
      </button>
    </div>
  );
}
