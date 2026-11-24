from app.core.database import db
from app.schemas.measurments import MeasurementCreate


async def upsert_measurement(data: MeasurementCreate):
    """
    Insert or update a measurement.
    If the date already exists, update the provided fields.
    """
    data_dict = data.model_dump(exclude_unset=True)

    # Build the query dynamically
    columns = list(data_dict.keys())
    values = list(data_dict.values())

    # Generate placeholders ($1, $2, $3...)
    placeholders = [f"${i + 1}" for i in range(len(columns))]

    # Build the UPDATE clause for ON CONFLICT
    update_set = ", ".join(
        [f"{col} = EXCLUDED.{col}" for col in columns if col != "date"]
    )

    query = f"""
        INSERT INTO measurements ({", ".join(columns)})
        VALUES ({", ".join(placeholders)})
        ON CONFLICT (date) DO UPDATE SET
        {update_set},
        updated_at = NOW()
        RETURNING *;
    """

    row = await db.fetchrow(query, *values)
    return row


async def get_measurements(limit: int = 50, offset: int = 0):
    """Get a paginated list of measurements."""
    query = """
        SELECT * FROM measurements 
        ORDER BY date DESC 
        LIMIT $1 OFFSET $2;
    """
    rows = await db.fetch(query, limit, offset)
    return rows


async def get_measurement_by_date(target_date):
    """Get a specific measurement by date."""
    query = "SELECT * FROM measurements WHERE date = $1;"
    return await db.fetchrow(query, target_date)
