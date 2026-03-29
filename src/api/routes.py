# Acme Jet Pack API - Flight Path Routes
# This is a demo file for claude-conductor testing

from fastapi import APIRouter, HTTPException, status

from .models import (
    FlightPath,
    FlightPathCreate,
    FlightPathResponse,
    FuelEstimate,
    FuelEstimateResponse,
)

router = APIRouter(prefix="/flight-paths", tags=["flight-paths"])

# In-memory store
_flight_paths: dict[int, FlightPath] = {}
_next_id: int = 1


def _get_or_404(path_id: int) -> FlightPath:
    try:
        return _flight_paths[path_id]
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Flight path not found",
        )


@router.get("/", response_model=list[FlightPathResponse])
async def list_flight_paths():
    """List all available flight paths."""
    return list(_flight_paths.values())


@router.post(
    "/",
    response_model=FlightPathResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_flight_path(body: FlightPathCreate):
    """Create a new flight path."""
    global _next_id
    fp = FlightPath(
        id=_next_id,
        name=body.name,
        altitude=body.altitude,
        duration=body.duration,
    )
    _flight_paths[_next_id] = fp
    _next_id += 1
    return fp


@router.get("/{path_id}", response_model=FlightPathResponse)
async def get_flight_path(path_id: int):
    """Get a specific flight path by ID."""
    return _get_or_404(path_id)


@router.put("/{path_id}", response_model=FlightPathResponse)
async def update_flight_path(path_id: int, body: FlightPathCreate):
    """Update an existing flight path."""
    fp = _get_or_404(path_id)
    fp.name = body.name
    fp.altitude = body.altitude
    fp.duration = body.duration
    return fp


@router.delete("/{path_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_flight_path(path_id: int):
    """Delete a flight path."""
    _get_or_404(path_id)
    del _flight_paths[path_id]


@router.post("/{path_id}/fuel-estimate", response_model=FuelEstimateResponse)
async def calculate_fuel_estimate(path_id: int):
    """Calculate fuel estimate for a flight path based on altitude and duration."""
    fp = _get_or_404(path_id)
    estimated_fuel = (fp.altitude * 0.5) + (fp.duration * 2.0)
    estimate = FuelEstimate(
        flight_path_id=fp.id,
        altitude=fp.altitude,
        duration=fp.duration,
        estimated_fuel=estimated_fuel,
    )
    return estimate
