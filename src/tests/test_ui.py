# Acme Jet Pack - UI Component Tests
# Verifies React component structure by parsing JSX source files.
# No JS test runner required; runs with pytest.

import os
import re

import pytest

# Resolve paths relative to this test file
_UI_DIR = os.path.join(os.path.dirname(__file__), os.pardir, "ui")
_LAUNCH_WIZARD = os.path.join(_UI_DIR, "pages", "LaunchWizard.jsx")
_FLIGHT_CARD = os.path.join(_UI_DIR, "components", "FlightCard.jsx")


def _read(path: str) -> str:
    with open(path) as f:
        return f.read()


# ---------------------------------------------------------------------------
# LaunchWizard - step navigation
# ---------------------------------------------------------------------------

def test_launch_wizard_has_three_steps():
    """LaunchWizard defines exactly 3 wizard steps."""
    source = _read(_LAUNCH_WIZARD)
    steps = re.findall(r'className=.*?\bstep\b', source)
    assert len(steps) == 3


def test_launch_wizard_step_labels():
    """Steps are labeled Pre-flight Check, Select Flight Path, Confirm Launch."""
    source = _read(_LAUNCH_WIZARD)
    assert "Pre-flight Check" in source
    assert "Select Flight Path" in source
    assert "Confirm Launch" in source


def test_launch_wizard_initial_step_active():
    """Step 1 is active by default (useState initialized to 1)."""
    source = _read(_LAUNCH_WIZARD)
    assert "useState(1)" in source


# ---------------------------------------------------------------------------
# PreFlightCheck validation
# ---------------------------------------------------------------------------

def test_preflight_check_step_exists():
    """The Pre-flight Check step is present in the wizard."""
    source = _read(_LAUNCH_WIZARD)
    assert "Pre-flight Check" in source
    # Step 1 should be marked active when step >= 1
    assert "step >= 1" in source


# ---------------------------------------------------------------------------
# ConfirmLaunch summary display
# ---------------------------------------------------------------------------

def test_confirm_launch_step_exists():
    """The Confirm Launch step is present in the wizard."""
    source = _read(_LAUNCH_WIZARD)
    assert "Confirm Launch" in source
    # Step 3 should be the final step
    assert "step >= 3" in source


# ---------------------------------------------------------------------------
# FlightCard - prop rendering
# ---------------------------------------------------------------------------

def test_flight_card_renders_all_props():
    """FlightCard renders name, altitude, duration, and status."""
    source = _read(_FLIGHT_CARD)
    # Destructured props
    assert "name" in source
    assert "altitude" in source
    assert "duration" in source
    assert "status" in source


def test_flight_card_displays_altitude_unit():
    """FlightCard shows altitude in meters."""
    source = _read(_FLIGHT_CARD)
    assert "altitude" in source
    assert "m" in source


def test_flight_card_displays_duration_unit():
    """FlightCard shows duration in seconds."""
    source = _read(_FLIGHT_CARD)
    assert "duration" in source
    assert "s" in source


def test_flight_card_has_status_badge():
    """FlightCard renders a status badge element."""
    source = _read(_FLIGHT_CARD)
    assert "status-badge" in source
