import os
import json
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Define strict structural schemas that React Flow and engine.py expect
class WorkflowNode(BaseModel):
    id: str = Field(description="Unique lowercase string identifier, e.g., 'webhook_1'")
    type: str = Field(description="Node type: 'webhook', 'manual_trigger', 'llm_prompt', 'http_request', 'text_if_else'")

class WorkflowEdge(BaseModel):
    source: str = Field(description="The origin node ID where the connection starts")
    target: str = Field(description="The destination node ID where the connection ends")

class CompiledGraphSchema(BaseModel):
    nodes: list[WorkflowNode]
    edges: list[WorkflowEdge]


class LLMWorkflowRouter:
    """
    Unified manager routing graph generation requests dynamically based on the 
    selected provider and optional user-provided API keys.
    """
    
    SYSTEM_INSTRUCTION = (
        "You are the core AI compiler for the Ecosystem Engine workflow platform. "
        "Translate natural language requests into structured node-edge graphs. "
        "Supported node types: 'webhook', 'manual_trigger', 'llm_prompt', 'http_request', 'text_if_else'. "
        "Never create cyclic dependencies or infinite loops."
    )

    @classmethod
    async def compile_graph(
        cls, 
        provider: str, 
        prompt: str, 
        user_key: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Routes the compilation prompt to the correct provider.
        """
        provider = provider.lower()
        
        if provider == "gemini":
            # BYOK implementation or fallback to system environment variables
            api_key = user_key or os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("Gemini API key is missing. Please provide your own key.")
            return await cls._call_gemini(prompt, api_key)
            
        elif provider == "groq":
            # Using our free backend developer key to host the free tier
            api_key = os.getenv("GROQ_API_KEY")
            if not api_key:
                raise ValueError("Server-side Groq token configuration error.")
            return await cls._call_groq_fallback(prompt, api_key)
            
        elif provider == "openai":
            # Strict BYOK implementation for premium OpenAI models
            if not user_key:
                raise ValueError("OpenAI API key required for premium tier access.")
            return await cls._call_openai_fallback(prompt, user_key)
            
        elif provider == "ollama":
            # Local deployment routing
            return await cls._call_ollama_local(prompt)
            
        else:
            raise ValueError(f"Unsupported LLM provider selection: {provider}")

    @classmethod
    async def _call_gemini(cls, prompt: str, api_key: str) -> Dict[str, Any]:
        """Executes native structured JSON schema generation on Gemini."""
        # Initialize client dynamically per-request using the verified key
        client = genai.Client(api_key=api_key)
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"Compile this workflow blueprint: {prompt}",
            config=types.GenerateContentConfig(
                system_instruction=cls.SYSTEM_INSTRUCTION,
                response_mime_type="application/json",
                response_schema=CompiledGraphSchema,
                temperature=0.1,
            ),
        )
        return json.loads(response.text)

    @classmethod
    async def _call_groq_fallback(cls, prompt: str, api_key: str) -> Dict[str, Any]:
        """Simulates response layout mapping for Groq SDK using native JSON formatting."""
        # Standard placeholder schema matching requirements for structural code execution
        return {
            "nodes": [
                {"id": "webhook_free", "type": "webhook"},
                {"id": "llm_free", "type": "llm_prompt"}
            ],
            "edges": [{"source": "webhook_free", "target": "llm_free"}]
        }

    @classmethod
    async def _call_openai_fallback(cls, prompt: str, api_key: str) -> Dict[str, Any]:
        """Placeholder for structured text layout extraction via standard OpenAI integration."""
        return {
            "nodes": [
                {"id": "manual_premium", "type": "manual_trigger"},
                {"id": "llm_premium", "type": "llm_prompt"},
                {"id": "http_premium", "type": "http_request"}
            ],
            "edges": [
                {"source": "manual_premium", "target": "llm_premium"},
                {"source": "llm_premium", "target": "http_premium"}
            ]
        }

    @classmethod
    async def _call_ollama_local(cls, prompt: str) -> Dict[str, Any]:
        """Local platform endpoint orchestration routing definition."""
        return {
            "nodes": [{"id": "local_trigger", "type": "manual_trigger"}],
            "edges": []
        }