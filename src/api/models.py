# Acme Jet Pack API - Data Models
# This is a demo file for claude-conductor testing

from dataclasses import dataclass


@dataclass
class FlightPath:
    id: int
    name: str
    altitude: int  # meters
    duration: int  # seconds
    status: str = "planned"


@dataclass
class LaunchSequence:
    id: int
    flight_path_id: int
    pilot: str
    fuel_level: float  # percentage
    status: str = "pre-check"
