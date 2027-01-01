"""Load application settings and create the shared Gemini and Redis clients."""

import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv(override=True)

# Read API configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

# Check API key
if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY is missing. "
        "Please configure it in your .env file."
    )

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY,
    request_timeout=45,
    max_retries=1
)

print("Gemini LLM initialized successfully!")

import redis
import os

REDIS_URL = os.getenv("REDIS_URL")

redis_client = None

if REDIS_URL:

    try:
        redis_client = redis.Redis.from_url(
            REDIS_URL,
            decode_responses=True,
            socket_connect_timeout=2,
            socket_timeout=2
        )

        # Redis connects on the first cache operation.

    except redis.RedisError as error:

        print("Redis connection failed:", error)

        redis_client = None

else:
    print("Redis URL not configured. Cache is disabled.")
