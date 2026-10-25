"""
LLM Factory for LaiNUX OS
Centralizes model creation.
Now reverting back to the official Mistral AI API for native, stable access.
"""
import os
from langchain_mistralai import ChatMistralAI


# ============================================================
# MISTRAL AI MODEL SELECTION
# Free API keys available at: https://console.mistral.ai/api-keys/
# ============================================================
# 
# FREE TIER OPTIONS (verified working on the free tier):
# "codestral-latest"       <- Default for reasoning / planning / tool creation
# "open-mistral-nemo"      <- General-purpose alternative
# "ministral-8b-latest"    <- Small, fast general model
# "open-mistral-7b"        <- Very fast free loop agent
#
# NOT AVAILABLE ON THE FREE TIER (0 requests/minute -> HTTP 429):
# "mistral-small-latest", "mistral-medium-latest", "magistral-*", "devstral-*"
#
# PAID TIER OPTIONS:
# "mistral-large-latest"   <- Best overall intelligence
# ============================================================

DEFAULT_REASONING_MODEL = os.getenv("LLM_MODEL", "codestral-latest")
DEFAULT_FAST_MODEL = os.getenv("FAST_LLM_MODEL", "open-mistral-7b")

def create_reasoning_llm() -> ChatMistralAI:
    """Creates the best available model for planning, critic, and evolving."""
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key or "YOUR_" in api_key:
        raise ValueError("MISTRAL_API_KEY is missing! Get one from console.mistral.ai")

    return ChatMistralAI(
        model=DEFAULT_REASONING_MODEL,
        mistral_api_key=api_key,
        temperature=0.3
    )

def create_fast_llm() -> ChatMistralAI:
    """Creates a fast, cheap model for the executor loops."""
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key or "YOUR_" in api_key:
        raise ValueError("MISTRAL_API_KEY is missing! Get one from console.mistral.ai")

    return ChatMistralAI(
        model=DEFAULT_FAST_MODEL,
        mistral_api_key=api_key,
        temperature=0.2
    )

