
"""Create cache keys and read or save validated SQL responses in Redis."""

import json
import hashlib

from config import redis_client


# Cache expiry: 1 hour
CACHE_EXPIRY = 3600


def generate_cache_key(
    database_schema,
    user_question,
    model_name,
    sql_dialect="generic"
):
    """
    Generate a unique cache key using
    schema, question, model and SQL dialect.
    """

    cache_data = {
        "schema": database_schema.strip(),
        "question": user_question.strip(),
        "model": model_name,
        "dialect": sql_dialect
    }

    serialized_data = json.dumps(
        cache_data,
        sort_keys=True
    )

    return "text_to_sql:" + hashlib.sha256(
        serialized_data.encode("utf-8")
    ).hexdigest()


def get_cached_result(cache_key):
    """
    Retrieve an existing result from Redis.
    """

    if redis_client is None:
        return None

    try:
        cached_data = redis_client.get(cache_key)

        if cached_data:
            return json.loads(cached_data)

        return None

    except Exception as error:
        print("Cache read failed:", error)
        return None


def save_cached_result(cache_key, result):
    """
    Save a validated result in Redis.
    """

    if redis_client is None:
        return False

    try:
        redis_client.setex(
            cache_key,
            CACHE_EXPIRY,
            json.dumps(result)
        )

        return True

    except Exception as error:
        print("Cache write failed:", error)
        return False
