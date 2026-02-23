import logging
import re

from google.adk.tools.tool_context import ToolContext
from vertexai import rag

from ..config import (
    LOCATION,
    PROJECT_ID,
)

logger = logging.getLogger(__name__)


def get_corpus_resource_name(corpus_name: str) -> str:
    # Already a full resource name - return as-is
    if re.match(r"^projects/[^/]+/locations/[^/]+/ragCorpora/[^/]+$", corpus_name):
        return corpus_name

    # Try to match by display name - helps when user provides human-readable name
    try:
        corpora = rag.list_corpora()
        for corpus in corpora:
            if hasattr(corpus, "display_name") and corpus.display_name == corpus_name:
                return corpus.name
    except Exception as e:
        logger.warning(f"Error when checking for corpus display name: {str(e)}")
        pass

    # Extract corpus ID from partial paths, sanitize for resource naming
    if "/" in corpus_name:
        corpus_id = corpus_name.split("/")[-1]
    else:
        corpus_id = corpus_name

    corpus_id = re.sub(r"[^a-zA-Z0-9_-]", "_", corpus_id)

    return f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{corpus_id}"


def check_corpus_exists(corpus_name: str, tool_context: ToolContext) -> bool:
    # Fast path - check cached state first to avoid API calls
    if tool_context.state.get(f"corpus_exists_{corpus_name}"):
        return True

    try:
        corpus_resource_name = get_corpus_resource_name(corpus_name)

        corpora = rag.list_corpora()
        for corpus in corpora:
            if (
                corpus.name == corpus_resource_name
                or corpus.display_name == corpus_name
            ):
                # Cache the result in state for subsequent calls
                tool_context.state[f"corpus_exists_{corpus_name}"] = True
                # Auto-set as current corpus if none selected
                if not tool_context.state.get("current_corpus"):
                    tool_context.state["current_corpus"] = corpus_name
                return True

        return False
    except Exception as e:
        logger.error(f"Error checking if corpus exists: {str(e)}")
        return False


def set_current_corpus(corpus_name: str, tool_context: ToolContext) -> bool:
    if check_corpus_exists(corpus_name, tool_context):
        tool_context.state["current_corpus"] = corpus_name
        return True
    return False
