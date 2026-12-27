from datetime import datetime, timezone
from typing import Any

from sqlalchemy import Column, JSON
from sqlmodel import Field, SQLModel


class ImageAnalysis(SQLModel, table=True):
    """Store an uploaded image's path, AI result, and creation time."""

    id: int | None = Field(default=None, primary_key=True)
    image_path: str = Field(max_length=1024)
    analysis_result: dict[str, Any] = Field(
        sa_column=Column(JSON, nullable=False)
    )
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )