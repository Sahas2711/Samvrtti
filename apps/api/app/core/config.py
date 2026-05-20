from __future__ import annotations

import os
from pathlib import Path

from pydantic import BaseModel


ROOT_DIR = Path(__file__).resolve().parents[4]


class Settings(BaseModel):
    app_env: str = os.getenv("APP_ENV", "development")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    postgres_url: str = os.getenv("POSTGRES_URL", "sqlite:///./apps/api/.data/samvritti.db")
    demo_mode: bool = os.getenv("DEMO_MODE", "true").lower() == "true"
    audit_output_dir: Path = ROOT_DIR / os.getenv("AUDIT_OUTPUT_DIR", "demo_output")
    llm_model_extract: str = os.getenv("LLM_MODEL_EXTRACT", "gpt-4.1-mini")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    root_dir: Path = ROOT_DIR
    fixtures_dir: Path = ROOT_DIR / "packages" / "shared" / "fixtures"
    prompts_dir: Path = ROOT_DIR / "packages" / "shared" / "prompts"


settings = Settings()
settings.audit_output_dir.mkdir(parents=True, exist_ok=True)
(ROOT_DIR / "apps" / "api" / ".data").mkdir(parents=True, exist_ok=True)

