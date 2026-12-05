"""Centralised configuration: ``config.yaml`` for parameters, ``.env`` for secrets/paths."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[1]


class PathsConfig(BaseModel):
    sources_file: Path
    raw_dir: Path
    processed_dir: Path
    index_dir: Path
    manifest_file: Path
    audit_log: Path = Path("data/audit/investigations.jsonl")
    reports_dir: Path = Path("data/reports")
    regwatch_dir: Path = Path("data/regwatch")
    elliptic_cache_dir: Path = Path("data/elliptic")

    def resolved(self, root: Path) -> PathsConfig:
        """Return a copy with every relative path anchored at ``root``."""
        return PathsConfig(**{name: (p if p.is_absolute() else root / p) for name, p in self.model_dump().items()})


class DownloadConfig(BaseModel):
    timeout_s: int = 120
    user_agent: str = "AML-Investigation-Copilot/0.1"


class ChunkingConfig(BaseModel):
    max_tokens: int = Field(350, gt=0)
    overlap_tokens: int = Field(60, ge=0)
    min_tokens: int = Field(30, ge=0)


class EmbeddingsConfig(BaseModel):
    model_name: str
    query_prefix: str = ""
    passage_prefix: str = ""
    batch_size: int = 32
    device: str = "cpu"


class RerankerConfig(BaseModel):
    model_name: str
    batch_size: int = 16
    device: str = "cpu"


class RetrievalConfig(BaseModel):
    vector_top_k: int = 50
    bm25_top_k: int = 50
    rrf_k: int = 60
    rerank_top_n: int = 20
    final_top_k: int = 5
    default_mode: Literal["vector", "bm25", "hybrid", "hybrid_rerank"] = "hybrid"


class LLMConfig(BaseModel):
    temperature: float = 0.0
    max_tokens: int = 4000
    timeout_s: int = 120
    max_retries: int = 6
    reasoning_effort: str = ""


class RiskConfig(BaseModel):
    train_end: int = 30
    val_end: int = 34
    drift_time_step: int = 43
    n_local_features: int = 93
    top_contributions: int = Field(8, gt=0)
    high_risk_percentile: float = Field(95, gt=0, lt=100)
    fan_percentile: float = Field(99, gt=0, lt=100)


class AgentConfig(BaseModel):
    passages_per_query: int = Field(3, gt=0)
    max_passages: int = Field(7, gt=0)
    min_passages: int = Field(2, ge=0)
    legal_queries: list[str] = []
    legal_passages_per_query: int = Field(2, gt=0)
    red_team_queries: list[str] = []
    red_team_passages_per_query: int = Field(2, gt=0)
    max_charges: int = Field(5, gt=0)
    max_discharges: int = Field(5, gt=0)
    min_valid_charges: int = Field(1, ge=1)
    min_extract_chars: int = Field(20, gt=0)
    max_attempts: int = Field(2, ge=1)


class RecommendationConfig(BaseModel):
    str_min_percentile: float = 99.0
    str_min_charges: int = 2
    escalate_min_percentile: float = 95.0
    escalate_min_charges: int = 2


class DemoConfig(BaseModel):
    reveal_ground_truth: bool = False


class LoggingConfig(BaseModel):
    level: str = "INFO"


class AppConfig(BaseModel):
    paths: PathsConfig
    download: DownloadConfig = DownloadConfig()
    chunking: ChunkingConfig = ChunkingConfig()
    embeddings: EmbeddingsConfig
    reranker: RerankerConfig
    retrieval: RetrievalConfig = RetrievalConfig()
    llm: LLMConfig = LLMConfig()
    risk: RiskConfig = RiskConfig()
    agent: AgentConfig = AgentConfig()
    recommendation: RecommendationConfig = RecommendationConfig()
    demo: DemoConfig = DemoConfig()
    logging: LoggingConfig = LoggingConfig()


class Settings(BaseSettings):
    """Secrets and machine-specific values read from the environment / ``.env``."""

    model_config = SettingsConfigDict(env_file=PROJECT_ROOT / ".env", extra="ignore")

    groq_api_key: str = ""
    groq_model: str = ""
    elliptic_dir: Path | None = None
    lgbm_model_path: Path | None = None
    aml_config: Path = Path("config.yaml")


def load_config(path: Path | None = None) -> AppConfig:
    """Load ``config.yaml`` (or ``path``) and resolve relative paths against the project root."""
    if path is None:
        path = get_settings().aml_config
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    with open(path, encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    cfg = AppConfig.model_validate(raw)
    cfg.paths = cfg.paths.resolved(PROJECT_ROOT)
    return cfg


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


@lru_cache(maxsize=1)
def get_config() -> AppConfig:
    return load_config(Path(os.environ["AML_CONFIG"]) if "AML_CONFIG" in os.environ else None)
