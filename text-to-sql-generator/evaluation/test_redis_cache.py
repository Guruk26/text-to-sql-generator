"""Check Redis connectivity and confirm that sample cache data can be written and read."""

from config import redis_client

def test_redis_connection():

    if redis_client is None:
        print("Redis is not configured or connection failed.")
        return

    try:
        # Check Redis connection
        response = redis_client.ping()

        print("Redis connection:", response)

        # Store sample data
        redis_client.set(
            "text_to_sql_test",
            "Redis caching is working",
            ex=60
        )

        print("Test data stored successfully.")

        # Retrieve cached data
        cached_data = redis_client.get("text_to_sql_test")

        print("Retrieved data:", cached_data)

        # Verify retrieved data
        if cached_data == "Redis caching is working":
            print("PASS: Redis caching test successful!")
        else:
            print("FAIL: Retrieved data does not match.")

        # Remove test data
        redis_client.delete("text_to_sql_test")

    except Exception as error:
        print("Redis test failed:", error)


if __name__ == "__main__":
    test_redis_connection()
