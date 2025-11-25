import httpx
from .config import settings

def parse_github_pr_url(pr_url: str):
    parts = pr_url.rstrip("/").split("/")
    owner = parts[-4]
    repo = parts[-3]
    pr_number = int(parts[-1])
    return owner, repo, pr_number

async def fetch_pr_diff(pr_url: str) -> str:
    owner, repo, pr_number = parse_github_pr_url(pr_url)

    headers = {"Accept": "application/vnd.github.v3.diff"}
    if settings.GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {settings.GITHUB_TOKEN}"

    url = f"{settings.GITHUB_API_BASE}/repos/{owner}/{repo}/pulls/{pr_number}"

    async with httpx.AsyncClient() as client:
        res = await client.get(url, headers=headers)
        return res.text
