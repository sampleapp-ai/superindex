from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Config:
    url_path: str
    manual_retries: int = 3
    backoff_base: int = 2
    timeout_s: int = 60

    @staticmethod
    def load() -> "Config":
        url = (os.getenv("URL_PATH") or "").strip()
        if not url:
            raise RuntimeError("URL_PATH is not set.")
        # Optionally read retry params from env:
        r = int(os.getenv("MCP_MANUAL_RETRIES", 3))
        b = int(os.getenv("MCP_BACKOFF_BASE", 2))
        t = int(os.getenv("MCP_TIMEOUT_S", 60))
        return Config(url_path=url, manual_retries=r, backoff_base=b, timeout_s=t)
