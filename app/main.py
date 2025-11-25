from fastapi import FastAPI, HTTPException
from .models import PRReviewRequest
from .github_client import fetch_pr_diff
from .orchestrator import run_multi_agent_review
from .diff_parser import split_diff_by_file

app = FastAPI(title="PR Review Agent")

@app.get("/")
async def root():
    return {"status": "running"}

@app.post("/review")
async def review(payload: PRReviewRequest):
    if not payload.github_pr_url and not payload.diff_text:
        raise HTTPException(400, "Provide github_pr_url or diff_text")

    if payload.github_pr_url:
        diff = await fetch_pr_diff(payload.github_pr_url)
    else:
        diff = payload.diff_text

    files = split_diff_by_file(diff)

    combined = "\n".join([f["diff"] for f in files])

    return await run_multi_agent_review(combined, payload.max_comments)
