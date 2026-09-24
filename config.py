from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    env: str = os.getenv('GIVA_ENV', 'development')
    db_path: str = os.getenv('GIVA_DB_PATH', ':memory:')
    bale_token: str = os.getenv('BALE_BOT_TOKEN', '')
    bale_api_base_url: str = os.getenv('BALE_API_BASE_URL', '')
