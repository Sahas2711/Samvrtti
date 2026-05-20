from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.core.config import settings


def load_fixture(*parts: str) -> Any:
    path = Path(settings.fixtures_dir, *parts)
    return json.loads(path.read_text(encoding="utf-8"))

