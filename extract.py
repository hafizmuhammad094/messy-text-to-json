
import os
import sys
import json
import argparse

from pathlib import Path
from dotenv import load_dotenv
from google import genai
from pydantic import ValidationError

from schema import Extracted

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY is missing.", file=sys.stderr)
    sys.exit(1)

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"
MAX_RETRIES = 3

PROMPT_FILE = Path(__file__).parent / "prompts" / "extract.txt"


def read_prompt():
    return PROMPT_FILE.read_text(encoding="utf-8")


def extract_information(user_text):
    prompt = read_prompt()
    last_error = None

    for attempt in range(MAX_RETRIES):
        request = f"""
{prompt}

TEXT TO EXTRACT:
{user_text}
"""

        if last_error:
            request += f"""
Your previous response failed validation.

Validation error:
{last_error}

Correct the response and return valid structured data.
"""

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=request,
                config={
                    "response_mime_type": "application/json",
                    "response_schema": Extracted
                }
            )

            result = Extracted.model_validate_json(response.text)
            return result

        except ValidationError as error:
            last_error = str(error)
            print(
                f"Attempt {attempt + 1} failed validation.",
                file=sys.stderr
            )

        except Exception as error:
            print(f"Gemini error: {error}", file=sys.stderr)
            raise

    raise ValueError(
        f"Could not get valid output after {MAX_RETRIES} attempts: "
        f"{last_error}"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Extract customer inquiry information."
    )

    parser.add_argument(
        "text",
        nargs="?",
        default=None,
        help="Text to extract information from"
    )

    args = parser.parse_args()

    # Read text from command-line argument or standard input
    if args.text is not None:
        user_text = args.text
    elif not sys.stdin.isatty():
        user_text = sys.stdin.read()
    else:
        user_text = ""

    # Handle empty input without calling Gemini
    if not user_text.strip():
        result = Extracted()
    else:
        result = extract_information(user_text)

    print(json.dumps(
        result.model_dump(),
        indent=2,
        ensure_ascii=False
    ))


if __name__ == "__main__":
    main()
