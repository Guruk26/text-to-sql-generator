"""Send a small Gemini request and display returned token usage metadata."""

from config import llm

response = llm.invoke("Reply with only the word OK.")

print("Gemini response:", response.content)
print("Token usage:", response.usage_metadata)