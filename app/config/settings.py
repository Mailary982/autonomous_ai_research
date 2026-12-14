from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Autonomous AI Research"
    app_version: str = "0.2.0"
    environment: str = "development"

    database_url: str = Field(
        default="postgresql+psycopg://research:research@localhost:5432/research",
        alias="DATABASE_URL",
    )
    redis_url: str = Field(
        default="redis://localhost:6379/0",
        alias="REDIS_URL",
    )

    api_prefix: str = "/api/v1"
    log_level: str = "INFO"

    # Security & Authentication
    auth_enabled: bool = False
    api_keys: str = "dev-research-key"

    # LLM & Embedding configuration
    llm_provider: str = "deterministic"
    model_name: str = "deterministic-research-v1"
    fast_model_name: str = "deterministic-fast-v1"
    embedding_model_name: str = "hash-embedding-384"
    llm_api_key: str = ""
    llm_base_url: str = ""
    prompt_version: str = "v1.0"

    # Source & Tool policy
    search_provider: str = "hybrid_local"
    tavily_api_key: str = ""
    source_policy_mode: str = "public_web_safe"
    allowed_domains: str = ""
    fetch_timeout_seconds: float = 10.0
    max_source_bytes: int = 524_288

    # Bounded autonomy budgets
    research_max_tasks: int = 10
    research_max_steps: int = 30
    research_max_tool_calls: int = 50
    research_max_runtime_seconds: int = 900
    research_max_retries: int = 2
    research_max_cost_units: int = 10_000

    # Artifact storage
    artifacts_dir: str = "./data/artifacts"
    s3_bucket: str = ""
    s3_endpoint_url: str = ""
    aws_region: str = "us-east-1"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        populate_by_name=True,
    )

    @property
    def valid_api_keys(self) -> set[str]:
        return {k.strip() for k in self.api_keys.split(",") if k.strip()}

    @property
    def domain_allowlist(self) -> set[str]:
        return {d.strip().lower() for d in self.allowed_domains.split(",") if d.strip()}


@lru_cache
def get_settings() -> Settings:
    return Settings()
