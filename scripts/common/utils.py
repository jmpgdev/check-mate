from datetime import datetime, UTC
import requests
import logging

logger = logging.getLogger(__name__)

class Utils:

    @staticmethod
    def get_json(url):
        response = requests.get(url, headers={"User-Agent": "Tool"})
        if response.status_code == 200:
            return response.json()

        print(f"Could not download [{url}], code {response.status_code}")
        return None


    @staticmethod
    def get_datetime(date):
        return datetime.fromtimestamp(date, tz=UTC)
