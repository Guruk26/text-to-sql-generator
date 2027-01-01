"""Check that the configured Gemini model responds successfully."""

if __name__ == "__main__":
    from config import llm

    response = llm.invoke(
        "Explain SQL in two simple sentences."
    )

    print("Gemini Response:")
    print(response.content)
