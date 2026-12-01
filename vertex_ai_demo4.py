import os

from google import genai
from google.genai import types

# Same Google Cloud project that hosts the stocksuggestor-api Cloud Run service
# (https://stocksuggestor-api-451764641506.northamerica-northeast2.run.app).
# Set GOOGLE_CLOUD_PROJECT to your project ID to override the project number.
PROJECT = os.environ.get("GOOGLE_CLOUD_PROJECT", "451764641506")

client = genai.Client(
    vertexai=True,
    project=PROJECT,
    location="global",
    http_options=types.HttpOptions(api_version="v1"),
)

prompt = input("Enter your prompt: ").strip()

if prompt:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a financial analyst for the G17 Stock Suggestor. "
                "Evaluate stock and fund picks for a long-term portfolio, "
                "considering sector/industry, risk (beta), and diversification."
            ),
            thinking_config=types.ThinkingConfig(
                thinking_level=types.ThinkingLevel.LOW,
            ),
            max_output_tokens=1024,
        ),
    )

    print("\nResponse:\n")
    print(response.text)

    if response.usage_metadata:
        print("\nToken usage:")
        print(response.usage_metadata)
