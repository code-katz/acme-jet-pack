// Acme Jet Pack - Launch Sequence Wizard
// This is a demo file for claude-conductor testing

import React, { useState } from 'react';

export default function LaunchWizard() {
  const [step, setStep] = useState(1);

  return (
    <div className="launch-wizard">
      <h1>Launch Sequence</h1>
      <div className="wizard-steps">
        <div className={`step ${step >= 1 ? 'active' : ''}`}>Pre-flight Check</div>
        <div className={`step ${step >= 2 ? 'active' : ''}`}>Select Flight Path</div>
        <div className={`step ${step >= 3 ? 'active' : ''}`}>Confirm Launch</div>
      </div>
    </div>
  );
}
