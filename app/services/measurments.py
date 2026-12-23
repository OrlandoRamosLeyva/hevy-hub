from app.clients.hevy import HevyClient
from app.core.database import db
from app.schemas.measurments import MeasurementCreate
from app.utils.logs import setup_logger

logger = setup_logger()


async def upsert_n_measurement(all_registers: bool = False):
    """
    Insert or update all measurement.
    If the date already exists, update the provided fields.
    If n is not specified, fetch the entire history.
    """
    data, page_count = await HevyClient().get_n_measurements(page=1)
    if not data:
        logger.info("No hay datos para sincronizar.")
        return {"status": "no_data", "count": 0}

    validated_measurements = [MeasurementCreate(**item) for item in data]
    first_dict = validated_measurements[0].model_dump()
    columns = list(first_dict.keys())

    flat_values = []
    for measurement in validated_measurements:
        flat_values.extend(list(measurement.model_dump().values()))

    '''while n <= page_count:
        data = await HevyClient().get_n_measurements(page=n)
        if data["body_measurements"]:
            # Build the query dynamically
            
            values = list(MeasurementCreate(data["body_measurements"][0]).values())
            logger.info(f"{columns}  {values}")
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
                RETURNING *;"""
            logger.info(query)
            # row = await db.fetchrow(query, *values)
            n += 1
            if all_registers:
                page_count = data["page_count"]
            else:
                page_count = 3
        else:
            logger.info("No measurements found")
            break'''

    return {"status": "done"}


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
