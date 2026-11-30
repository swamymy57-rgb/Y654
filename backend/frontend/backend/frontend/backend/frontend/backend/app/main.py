from pathlib import Path
from fastapi.staticfiles import StaticFiles

_fe = Path(__file__).resolve().parents[1] / "frontend"
if _fe.exists():
    app.mount("/", StaticFiles(directory=str(_fe), html=True), name="frontend")
