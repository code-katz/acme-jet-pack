// Acme Jet Pack - Launch Sequence Wizard

import React, { useState, useRef, useEffect } from 'react';
import PreFlightCheck from '../components/PreFlightCheck';
import FlightCard from '../components/FlightCard';
import ConfirmLaunch from '../components/ConfirmLaunch';

const FLIGHT_PATHS = [
  { id: 1, name: 'Low Orbit Cruise', altitude: 200, duration: 60, status: 'available' },
  { id: 2, name: 'High Altitude Sprint', altitude: 800, duration: 30, status: 'available' },
  { id: 3, name: 'Scenic Glide', altitude: 150, duration: 120, status: 'available' },
];

const STEP_LABELS = ['Pre-Flight Check', 'Select Flight Path', 'Confirm Launch'];

function validatePreFlight(pilotName, fuelLevel) {
  const errors = {};
  if (!pilotName.trim()) {
    errors.pilotName = 'Pilot name is required.';
  }
  if (fuelLevel < 10) {
    errors.fuelLevel = 'Fuel level must be at least 10% for launch.';
  }
  return errors;
}

export default function LaunchWizard() {
  const [step, setStep] = useState(1);
  const [pilotName, setPilotName] = useState('');
  const [fuelLevel, setFuelLevel] = useState(100);
  const [selectedPathId, setSelectedPathId] = useState(null);
  const [errors, setErrors] = useState({});

  const wizardRef = useRef(null);
  const hasNavigated = useRef(false);

  useEffect(() => {
    if (hasNavigated.current && wizardRef.current) {
      const heading = wizardRef.current.querySelector('h2');
      if (heading) {
        heading.setAttribute('tabindex', '-1');
        heading.focus();
      }
    }
  }, [step]);

  function handlePreFlightChange({ pilotName: name, fuelLevel: fuel }) {
    setPilotName(name);
    setFuelLevel(fuel);
    if (Object.keys(errors).length > 0) {
      setErrors(validatePreFlight(name, fuel));
    }
  }

  function goNext() {
    hasNavigated.current = true;

    if (step === 1) {
      const validationErrors = validatePreFlight(pilotName, fuelLevel);
      if (Object.keys(validationErrors).length > 0) {
        setErrors(validationErrors);
        return;
      }
      setErrors({});
    }

    if (step === 2 && selectedPathId === null) {
      return;
    }

    setStep((s) => Math.min(s + 1, 3));
  }

  function goBack() {
    hasNavigated.current = true;
    setStep((s) => Math.max(s - 1, 1));
  }

  function handleLaunch() {
    const selectedPath = FLIGHT_PATHS.find((p) => p.id === selectedPathId);
    console.log('Launch initiated:', { pilotName, fuelLevel, selectedPath });
  }

  const selectedPath = FLIGHT_PATHS.find((p) => p.id === selectedPathId);

  return (
    <div className="launch-wizard" ref={wizardRef}>
      <h1>Launch Sequence</h1>

      {/* Progress Indicator */}
      <nav aria-label="Wizard progress">
        <ol className="wizard-steps">
          {STEP_LABELS.map((label, i) => {
            const stepNumber = i + 1;
            const isActive = stepNumber === step;
            const isCompleted = stepNumber < step;
            return (
              <li
                key={label}
                className={`step ${isActive ? 'active' : ''} ${isCompleted ? 'completed' : ''}`}
                aria-current={isActive ? 'step' : undefined}
              >
                <span className="step-number">{isCompleted ? '✓' : stepNumber}</span>
                {label}
              </li>
            );
          })}
        </ol>
      </nav>

      {/* Step Content */}
      <div className="wizard-content">
        {step === 1 && (
          <PreFlightCheck
            pilotName={pilotName}
            fuelLevel={fuelLevel}
            onChange={handlePreFlightChange}
            errors={errors}
          />
        )}

        {step === 2 && (
          <div role="group" aria-labelledby="select-path-heading">
            <h2 id="select-path-heading">
              Select Flight Path
            </h2>
            <div className="flight-card-list">
              {FLIGHT_PATHS.map((path) => (
                <FlightCard
                  key={path.id}
                  name={path.name}
                  altitude={path.altitude}
                  duration={path.duration}
                  status={path.status}
                  selected={selectedPathId === path.id}
                  onSelect={() => setSelectedPathId(path.id)}
                />
              ))}
            </div>
          </div>
        )}

        {step === 3 && selectedPath && (
          <ConfirmLaunch
            pilotName={pilotName}
            fuelLevel={fuelLevel}
            selectedPath={selectedPath}
            onLaunch={handleLaunch}
          />
        )}
      </div>

      {/* Navigation */}
      <div className="wizard-nav">
        {step > 1 && (
          <button type="button" className="btn-back" onClick={goBack}>
            Back
          </button>
        )}
        {step < 3 && (
          <button
            type="button"
            className="btn-next"
            onClick={goNext}
            disabled={step === 2 && selectedPathId === null}
          >
            Next
          </button>
        )}
      </div>
    </div>
  );
}
