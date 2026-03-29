# Acme Jet Pack API - Data Models
# This is a demo file for claude-conductor testing

from dataclasses import dataclass

from pydantic import BaseModel, Field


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


@dataclass
class FuelEstimate:
    flight_path_id: int
    altitude: int  # meters
    duration: int  # seconds
    estimated_fuel: float  # liters
    unit: str = "liters"


# Pydantic models for request/response validation

class FlightPathCreate(BaseModel):
    name: str = Field(..., min_length=1)
    altitude: int = Field(..., gt=0)
    duration: int = Field(..., gt=0)


class FlightPathResponse(BaseModel):
    id: int
    name: str
    altitude: int
    duration: int
    status: str


class FuelEstimateResponse(BaseModel):
    flight_path_id: int
    altitude: int
    duration: int
    estimated_fuel: float
    unit: str
