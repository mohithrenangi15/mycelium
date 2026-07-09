import uuid
from datetime import datetime, timezone
from sqlalchemy import String, JSON, DateTime, ForeignKey, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Workflow(Base):
    __tablename__ = "workflows"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String, default="Untitled Workflow")
    prompt: Mapped[str] = mapped_column(String, nullable=True)  # Captures the raw text prompt used
    graph_data: Mapped[dict] = mapped_column(JSON)  # Stores the exact custom dict {"nodes": [], "edges": []}
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationship to cleanly query history profiles
    logs: Mapped[list["ExecutionLog"]] = relationship("ExecutionLog", back_populates="workflow", cascade="all, delete-orphan")


class ExecutionLog(Base):
    __tablename__ = "execution_logs"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    workflow_id: Mapped[str] = mapped_column(String, ForeignKey("workflows.id", ondelete="CASCADE"))
    status: Mapped[str] = mapped_column(String, default="pending")  # pending, running, completed, failed
    execution_order: Mapped[list] = mapped_column(JSON, nullable=True)  # Chronological array from engine.py
    duration_ms: Mapped[int] = mapped_column(Integer, default=0)  # Time taken to process the nodes
    total_cost: Mapped[float] = mapped_column(Float, default=0.0)  # Tracked financial cost for metrics panel
    error_message: Mapped[str] = mapped_column(String, nullable=True)
    triggered_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    workflow: Mapped["Workflow"] = relationship("Workflow", back_populates="logs")