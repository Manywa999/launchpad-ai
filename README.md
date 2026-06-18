# LaunchPad AI

An AI-powered career assistant that helps international students, young professionals, and foreign workers tailor their job applications. Built in Python with Flask on the Anthropic API.

> This is an early, self-contained version of a project I later evolved into a live product, **[Clavio AI](https://clavioai.com)**. I built it as a self-taught developer using Python and AI-assisted development (Claude Code), as part of my path into AI safety and the economics of AI.

## What it does

- **Tailored analysis** — given a resume and a job description, it returns a match score, a rewritten resume, a personalized cover letter, a list of missing information, and concrete improvement tips.
- **Build from scratch** — for users without a resume, it constructs one from a set of guided answers.
- **Multilingual** — responses are generated in the user's chosen language, lowering the language barrier for newcomers to a job market.
- **Multiple input formats** — accepts PDF uploads (parsed with PyPDF2) or pasted text.

## Design choices worth noting

- **Privacy by design.** Resume content and job descriptions are processed in real time and not stored. See `templates/privacy.html`.
- **Honest framing of AI output.** A disclaimer makes clear that all content is AI-generated and must be reviewed by the user before submission, with no guarantee of employment. See `templates/disclaimer.html`.
- **Secrets stay out of the code.** The API key is loaded from an environment variable and is never committed. See `.env.example`.

## Tech stack

Python · Flask · Anthropic API · PyPDF2 · python-dotenv · Gunicorn

## Running it locally

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/launchpad-ai.git
cd launchpad-ai

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API key
cp .env.example .env
# then open .env and paste your own Anthropic API key

# 5. Run
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Project structure

```
launchpad-ai/
├── app.py                  # Flask routes + Anthropic API calls
├── templates/
│   ├── index.html          # main UI
│   ├── disclaimer.html
│   ├── privacy.html
│   └── terms.html
├── requirements.txt
├── .env.example            # template for your API key (copy to .env)
└── .gitignore              # ensures .env is never committed
```

## Note

This is a portfolio version intended to show how the application is built. It is not the production deployment, and the branding and pricing pages reflect an earlier iteration.
