# Interview Universe

**[Open the live browser demo](https://interview-universe-shara.convivialfoxglove2.chatgpt.site)** — A key-free Streamlit walkthrough with explicitly fictional, hand-authored examples and fixed practice prompts. The original AI backend is not hosted; the first visit loads a browser-based Python runtime.

A university Generative AI coursework project developed with AI-assisted coding: an interactive interview-preparation app that compares a résumé to a target job description, suggests tailored content, conducts a mock interview, and provides structured feedback.

## Features

- Extract text from TXT, PDF, and DOCX files.
- Compare candidate evidence with role requirements and surface gaps.
- Generate a tailored summary and experience bullets for review.
- Practice with different interviewer roles and tones, including follow-up questions.
- Review results and download available reports.

## Tech stack

Python, Streamlit, OpenRouter (OpenAI-compatible API), python-dotenv, pypdf, python-docx.

## Run locally

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set `OPENROUTER_API_KEY` with your own key. For macOS/Linux use `cp .env.example .env`; in PowerShell use `Copy-Item .env.example .env`.

Launch the final standalone app:

```bash
python -m streamlit run stage5_evaluation.py
```

Stage 1 does not call the API and can be used without an API key. Other stages require an OpenRouter key. Windows users can also run `START_APP.bat` after setup.

## Development stages

| File | Purpose |
| --- | --- |
| `stage1_cv_input.py` | Extract CV text and capture job description |
| `stage2_analysis.py` | Compare CV evidence with requirements; JSON output |
| `stage3_cv_tailoring.py` | Tailor summary and bullets; document download |
| `stage4_interview.py` | Interview personas with conversation memory |
| `stage5_evaluation.py` | Final interface, interview practice and evaluation |

The repository includes all five development stages, from the initial input flow to the final application.

## Walkthrough

1. Upload a text-based CV and paste a job description in **CV & Role**.
2. Generate the comparison in **Analysis**, then optionally create tailored content.
3. Choose a single interviewer (two-question trial) or a full panel (six questions).
4. Complete the interview and review your feedback in **Results**.

The practice rubric weights required skills 40%, examples 30%, clarity 20%, and motivation 10%. An overall score is available after a complete full panel with all four criteria assessed. The feedback is a practice aid, not a validated hiring measure or hiring probability.

## Privacy and limitations

- This app sends CV/job-description text and interview content to an external AI API when you request AI features. For a demo, use fictional or redacted details; never upload an actual résumé or other third-party personal information without permission.
- Do not commit `.env`, API keys, sample résumés, screenshots of private data, or generated reports. The included configuration file contains only a placeholder.
- API availability, pricing, model behavior and limits may vary. Review generated content against the original information before use.
- All five Python files passed syntax validation, and the initial page of the final app loaded without exceptions in a Streamlit AppTest on Python 3.12. Live API requests and a full interview run were not performed in this verification.

## Hosted public demonstration

For Streamlit Community Cloud, use the entrypoint `portfolio_demo.py` with Python 3.12. No app-owner API key or hosting secret is required. The default screen uses an explicitly labeled fictional walkthrough, including a static comparison and fixed practice prompts. No AI request runs in that view. The optional live AI page is based on the original final stage, with the visitor's own password-masked OpenRouter key and explicit external-processing consent. The public version never reads a host-owned key. Visitors should use fictional or redacted documents: file upload occurs on the hosted server and live AI inputs go to OpenRouter and its model provider. No provider test has been performed without an authorized key.

Local smoke testing on Python 3.12 with Streamlit 1.69.0 and OpenAI SDK 2.54.0 passed startup, navigation, fixed-prompt switching, sample practice response controls, live page startup, and visitor-key consent gating. No external AI requests were made.
