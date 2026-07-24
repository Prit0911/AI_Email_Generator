# AI Email Generator

A Django web app that uses Google's Gemini API to analyze a customer support issue and automatically generate a prioritized, professional support email response.

Given a customer's name, issue description, and email type, the app returns:
- A priority level (High / Medium / Low)
- A reason for that priority
- A recommended next action for the support team
- A ready-to-use email subject line and body

## Tech Stack

- **Backend:** Django 5.2
- **AI Model:** Google Gemini API (`google-genai` SDK)
- **Language:** Python 3.13

## Prerequisites

- Python 3.10+
- A Gemini API key ([get one here](https://ai.google.dev/gemini-api/docs/api-key))

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Prit0911/AI_Email_Generator
   cd AI_Email_Generator
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install django google-genai python-dotenv
   ```
   > If you have a `requirements.txt`, use `pip install -r requirements.txt` instead.

4. **Set up environment variables**

   Create a `.env` file in the project root (same folder as `manage.py`):
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```
   Do not commit this file — it should already be listed in `.gitignore`.

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/` in your browser.

## Usage

1. Go to the home page and navigate to the email generation form.
2. Fill in:
   - **Customer Name**
   - **Email Type** (e.g. complaint, refund request, general inquiry)
   - **Customer Issue** (a description of the problem)
3. Submit the form.
4. The app sends the details to the Gemini API, which returns a structured analysis and a generated email that you can copy directly.

## Project Structure

```
AI_Email_Generator/
├── ai_email/              # Django project settings
│   ├── settings.py
│   └── urls.py
├── email_ai_gen/           # Main app
│   ├── models.py           # Email entry model
│   ├── views.py             # Core logic: builds prompt, calls Gemini API, saves results
│   ├── urls.py
│   └── templates/
│       ├── home.html
│       ├── email_form.html
│       └── result.html
├── .env                     # API key (not committed)
└── manage.py
```

## How It Works

1. `views.py` builds a prompt from the submitted form data and sends it to the Gemini API (`gemini-flash-latest`) requesting a structured JSON response.
2. The JSON response is parsed for: `priority`, `reason`, `next_action`, `subject`, and `body`.
3. The result is saved to the database via the `EmailModel`, and rendered on `result.html` for the user to review and copy.

## Notes

- The Gemini model alias used is `gemini-flash-latest`, which Google automatically points to its current recommended flash model. If you need version stability, pin to a specific model name instead (check [Gemini's model list](https://ai.google.dev/gemini-api/docs/models) for current options, as older model names are periodically retired).
- If the AI response fails to parse as JSON, the app shows an error message and redirects back to the form — check your Django console output for the raw model response when debugging.

## Troubleshooting

| Issue | Likely Cause |
|---|---|
| `ValueError: No API key was provided` | `.env` file missing, not loaded, or in the wrong directory |
| `404 NOT_FOUND` on model calls | Model name deprecated — update to a current Gemini model |
| `NoReverseMatch` on redirect | URL pattern `name=` in `urls.py` doesn't match the name used in `redirect()` |
| Blank fields in result page | Template variable names don't match the context dict passed to `render()` |

## Author - Prit Gajjar
Email - pritgajjar0911@gmail.com
Linkedin - https://linkedin.com/in/prit-gajjar-09d1104
Github - https://github.com/Prit0911