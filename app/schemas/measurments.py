from datetime import date as DateType
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class MeasurementBase(BaseModel):
    date: DateType = Field(..., description="Measurement date in YYYY-MM-DD format")

    weight_kg: Optional[float] = None
    lean_mass_kg: Optional[float] = None
    fat_percent: Optional[float] = None

    neck_cm: Optional[float] = None
    shoulder_cm: Optional[float] = None
    chest_cm: Optional[float] = None
    left_bicep_cm: Optional[float] = None
    right_bicep_cm: Optional[float] = None
    left_forearm_cm: Optional[float] = None
    right_forearm_cm: Optional[float] = None
    abdomen_cm: Optional[float] = None
    waist_cm: Optional[float] = None
    hips_cm: Optional[float] = None
    left_thigh_cm: Optional[float] = None
    right_thigh_cm: Optional[float] = None
    left_calf_cm: Optional[float] = None
    right_calf_cm: Optional[float] = None

    picture_url: Optional[str] = None


# --- 2. INPUT SCHEMA (For POST/PUT) ---
class MeasurementCreate(MeasurementBase):
    pass


# --- 3. OUTPUT SCHEMA (For HTTP responses) ---
class MeasurementResponse(MeasurementBase):
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
