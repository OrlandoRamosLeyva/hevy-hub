from datetime import date
from typing import List

from fastapi import APIRouter, HTTPException, Query

from app.schemas.measurments import MeasurementResponse
from app.services import measurments as service

router = APIRouter(prefix="/measurements", tags=["Measurements"])


@router.post("/sync_full")
async def create_or_update_all_exist_measurement():
    """Sync all existing measurements."""
    result = await service.upsert_n_measurement(all_registers=True)
    return result


@router.get("/", response_model=List[MeasurementResponse])
async def list_measurements(
    limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0)
):
    """List measurements paginated, newest first."""
    return await service.get_measurements(limit, offset)


@router.get("/{target_date}", response_model=MeasurementResponse)
async def get_measurement(target_date: date):
    """Get a measurement by date (YYYY-MM-DD)."""
    result = await service.get_measurement_by_date(target_date)
    if not result:
        raise HTTPException(status_code=404, detail="Measurement not found")
    return result
