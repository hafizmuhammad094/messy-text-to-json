# Customer Inquiry Extractor

## Project Description
This project is a Python CLI application that extracts customer and business information from unstructured messages and converts it into structured JSON.

It uses Google Gemini for information extraction and Pydantic for data validation.

## Extracted Information
- Customer name
- Business name
- Email
- Phone number
- City
- Requested service
- Preferred contact method
- Urgency
- Additional notes

## Technologies Used
- Python
- Google Gemini API
- Pydantic
- python-dotenv
- uv

## Project Structure
```text
messy-text-to-json/
├── prompts/
│   └── extract.txt
├── extract.py
├── schema.py
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## How to Run

Install dependencies:

```bash
uv sync
```

Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Run the program:

```bash
uv run python extract.py "Your customer message here"
```

## Validation and Retry
The application validates Gemini's structured response using the Pydantic model.

If validation fails, it retries up to three times and sends the validation error back to Gemini.

## Testing
The application was tested with:
1. Customer inquiry containing name, email, city and contact preference.
2. Business inquiry containing company name and phone number.
3. Menu design inquiry with WhatsApp preference.
4. Vague business service inquiry.
5. Roman Urdu customer inquiry.
6. Empty input.
7. Prompt injection attempt.

## Security
The API key is stored locally in `.env`. The `.env` file is excluded from Git using `.gitignore`.