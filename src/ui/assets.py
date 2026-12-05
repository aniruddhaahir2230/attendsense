import base64
from functools import lru_cache
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"


@lru_cache
def asset_data_uri(name: str) -> str:
    data = (ASSETS_DIR / name).read_bytes()
    return f"data:image/png;base64,{base64.b64encode(data).decode()}"
