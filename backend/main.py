import uuid
from typing import Optional, List
from fastapi import FastAPI, HTTPException, BackgroundTasks, Header, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

# Import internal modular system components
from database import engine, Base, AsyncSessionLocal, get_db
import models
from engine import compute_execution_order
from llm_service import LLMWorkflowRouter
from executor import WorkflowExecutor

app = FastAPI(
    title="Ecosystem Engine API",
    description="Premium Async AI Workflow Orchestration Core",
    version="1.0.0"
)

# Enforce secure network boundaries for UI delivery
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Swap out for strict Vercel domains when deploying
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- PYDANTIC VALIDATION SCHEMAS ---

class NodeSchema(BaseModel):
    id: str
    type: str

class EdgeSchema(BaseModel):
    source: str
    target: str

class WorkflowPipelineSchema(BaseModel):
    id: Optional[str] = None
    nodes: List[NodeSchema]
    edges: List[EdgeSchema]

class GenerationPayload(BaseModel):
    prompt: str
    provider: str  # 'gemini', 'groq', 'openai', 'ollama'


# --- LIFECYCLE HOOKS ---

@app.on_event("startup")
async def init_tables():
    """Ensures database schemas are materialized in Postgres immediately on launch."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# --- ROUTE CONTROLLERS ---

@app.get('/')
def read_root():
    """System heartbeat verification check."""
    return {'status': 'Ecosystem Engine core runtime is active'}


@app.post('/api/workflow/generate')
async def generate_workflow(
    payload: GenerationPayload, 
    x_user_api_key: Optional[str] = Header(None, alias="X-User-API-Key")
):
    """
    Accepts natural text prompt instructions, extracts API authorization tokens 
    from secure request headers, and routes compilation to the designated LLM wrapper.
    """
    try:
        graph = await LLMWorkflowRouter.compile_graph(
            provider=payload.provider,
            prompt=payload.prompt,
            user_key=x_user_api_key
        )
        return graph
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal compilation crash: {str(e)}")


@app.post('/api/workflow/execute')
async def execute_pipeline(
    pipeline: WorkflowPipelineSchema, 
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    x_user_api_key: Optional[str] = Header(None, alias="X-User-API-Key")
):
    """
    Validates a graph layout configuration, logs a pending state tracking ledger record, 
    and hands off processing loop operations asynchronously to background tasks.
    """
    workflow_data = pipeline.model_dump()
    
    try:
        # Resolve mathematical sequencing logic & check for circular loops via engine.py
        execution_order = compute_execution_order(workflow_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Generate tracking log entity
    log_id = str(uuid.uuid4())
    new_log = models.ExecutionLog(
        id=log_id,
        workflow_id=workflow_data.get("id") or f"unassigned-graph-{str(uuid.uuid4())[:8]}",
        status="pending",
        duration_ms=0,
        total_cost=0.0
    )
    db.add(new_log)
    await db.flush()  # Capture database entity binding state

    # Dispatch long-running task processing worker without blocking the network client thread
    background_tasks.add_task(
        WorkflowExecutor.run,
        log_id=log_id,
        execution_order=execution_order,
        graph_data=workflow_data,
        db_session_factory=AsyncSessionLocal,
        user_llm_key=x_user_api_key
    )

    return {
        "status": "queued",
        "log_id": log_id,
        "execution_order": execution_order,
        "is_dag": True
    }


@app.get('/api/workflows')
async def get_all_workflows(db: AsyncSession = Depends(get_db)):
    """Fetches persistent history logs to populate user analytics metrics profiles."""
    result = await db.execute(select(models.Workflow).order_by(models.Workflow.created_at.desc()))
    workflows = result.scalars().all()
    return workflows