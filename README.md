# Amifit

Amifit compares a resume with a job description and suggests practical ways to tailor the resume. It uses Google ADK and Gemini to handle the chat, then Python tools to find known skills and calculate the match.

## How it works

1. Attach a PDF resume in the chat, or paste the resume text.
2. Paste the job description as text.
3. Amifit finds skills from a fixed keyword list in both inputs.
4. It reports the matching and missing skills, calculates a match percentage, and suggests resume edits.

The score is the percentage of job-description keywords also found in the resume. Each keyword counts equally. It measures keyword overlap, not skill proficiency or likelihood of getting the job. See [`SKILL_KEYWORDS`](amifit/tools.py) to review or edit the list.

## Screenshots

The first screenshot shows a PDF resume attached in the ADK chat while Amifit processes the resume and job description.

![Amifit chat with an attached resume PDF](amifit/images/img2.png)

This screenshot shows the match score, matched skills, missing skills, and suggested resume edits.

![Amifit's resume comparison results](amifit/images/img3.png)

This screenshot shows another comparison and the skill lists passed to the comparison tool.

![Amifit comparing a resume with a second job description](amifit/images/img4.png)

## Run locally

From the project directory, create and activate a virtual environment, then install the dependencies:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
export GOOGLE_API_KEY=your_api_key
adk web
```

Open `http://localhost:8000`, select `amifit`, attach a resume PDF with **Upload local file**, and paste the job description. Do not commit your API key.

## Deploy to Cloud Run

Deploy the agent with the ADK chat UI and require Cloud Run authentication:

```sh
adk deploy cloud_run --with_ui --project PROJECT_ID --region REGION amifit -- --no-allow-unauthenticated
```

Store `GOOGLE_API_KEY` in Secret Manager and grant the Cloud Run service account access to it. Users also need Cloud Run access through IAM. The ADK web UI is for development, so do not expose it to anonymous public traffic.
