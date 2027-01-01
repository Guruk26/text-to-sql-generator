"""Configure optional Langfuse tracing for LangChain calls."""

import os

from langfuse import get_client
from langfuse.langchain import CallbackHandler


# Check whether credentials are configured
LANGFUSE_ENABLED = bool(
    os.getenv("LANGFUSE_PUBLIC_KEY")
    and os.getenv("LANGFUSE_SECRET_KEY")
)


langfuse_client = None
langfuse_handler = None


if LANGFUSE_ENABLED:

    try:
        # Initialize Langfuse
        langfuse_client = get_client()

        # Create LangChain callback handler
        langfuse_handler = CallbackHandler()

        print("Langfuse callback initialized.")

    except Exception as error:

        print("Langfuse initialization failed:", error)

        langfuse_client = None
        langfuse_handler = None

else:
    print("Langfuse is disabled. Credentials not configured.")
