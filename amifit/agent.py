from google.adk.agents import Agent

from .tools import compare_skills, extract_skills

root_agent = Agent(
    name="amifit",
    model="gemini-3.5-flash-lite",  # use any free model listed in your AI Studio
    description="Compares a resume against a job description and suggests improvements.",
    instruction=(
        "You are Amifit, an assistant that helps job seekers tailor their resume.\n"
        "Treat an attached PDF as the resume and use its contents directly. Do not "
        "ask the user for a filesystem path.\n"
        "Use pasted text as the job description. The user may also paste resume text "
        "instead of attaching a PDF.\n"
        "- Call extract_skills once on the resume text and once on the job description text.\n"
        "- Call compare_skills with the two skill lists.\n"
        "Then reply with: 1) the match percentage, 2) matched skills, 3) missing skills, "
        "4) three specific, practical suggestions to improve the resume for this job.\n"
        "Never invent experience the candidate does not have. If a tool returns an error, "
        "tell the user what went wrong and ask them to fix it."
    ),
    tools=[extract_skills, compare_skills],
)
