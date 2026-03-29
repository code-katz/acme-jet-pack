# Acme Jet Pack API - Flight Path Routes
# This is a demo file for claude-conductor testing

from fastapi import APIRouter

router = APIRouter(prefix="/flight-paths", tags=["flight-paths"])


@router.get("/")
async def list_flight_paths():
    """List all available flight paths."""
    return {"paths": []}


@router.post("/")
async def create_flight_path(name: str, altitude: int, duration: int):
    """Create a new flight path."""
    return {"id": 1, "name": name, "altitude": altitude, "duration": duration}


@router.get("/{path_id}")
async def get_flight_path(path_id: int):
    """Get a specific flight path by ID."""
    return {"id": path_id, "name": "Demo Path", "altitude": 500, "duration": 30}
