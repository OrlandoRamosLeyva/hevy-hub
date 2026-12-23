import httpx

from app.core.config import hevy_config
from app.utils.logs import setup_logger

logger = setup_logger()


class HevyClient:
    def __init__(self):
        self.base_url = "https://api.hevyapp.com/v1"
        self.headers = {
            "accept": "*/*",
            "api-key": hevy_config.HEVY_API_KEY,
        }

    async def get_n_measurements(self, page_size: int = 10, page: int = 1):
        """Fetch 10 Hevy measurements by page number."""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/body_measurements",
                headers=self.headers,
                params={"page": page, "pageSize": page_size},
            )
            response.raise_for_status()
            data = response.json()
            return data.get("body_measurements", []), data["page_count"]
