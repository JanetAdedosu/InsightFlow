
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# Find .env in the project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def generate_business_insights(analysis: dict) -> str:

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. Check your project .env file."
        )

    client = OpenAI(api_key=api_key)

    prompt = f"""
You are InsightFlow, a professional business data analyst.

Analyse the following sales data:

{json.dumps(analysis, indent=2)}

Provide:

1. A short overview of business performance.
2. Three important findings.
3. Two practical business recommendations.
4. Any limitations in the data.

Only make claims supported by the supplied data.
Do not invent trends or causes.
Use simple language and clear headings.
"""

    try:
        response = client.responses.create(
            model="gpt-6.3-astra",
            input=prompt,
            max_output_tokens=700
        )

        return response.output_text

    except OpenAIError as error:
        print(
            f"OpenAI API error: {type(error).__name__}: {error}"
        )
        raise RuntimeError(
            "OpenAI request failed. Check the backend terminal for details."
        ) from error
