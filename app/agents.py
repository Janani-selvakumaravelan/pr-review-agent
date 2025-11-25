import json
from .llm_client import call_llm
from .models import ReviewComment

BASE = """
Return ONLY valid JSON in this format:
{ "comments": [ { "file_path": "...", "line_start": null, "line_end": null, "severity": "...", "category": "...", "title": "...", "body": "...", "suggestion": null } ] }
"""

async def run_logic_agent(diff: str):
    sys = "Check for LOGIC errors only. " + BASE
    user = f"Analyze this diff:\n{diff}"
    res = await call_llm(sys, user)
    return parse(res, "logic")

async def run_readability_agent(diff: str):
    sys = "Check for READABILITY issues only. " + BASE
    user = f"Analyze this diff:\n{diff}"
    res = await call_llm(sys, user)
    return parse(res, "readability")

async def run_performance_agent(diff: str):
    sys = "Check for PERFORMANCE problems only. " + BASE
    user = f"Analyze this diff:\n{diff}"
    res = await call_llm(sys, user)
    return parse(res, "performance")

async def run_security_agent(diff: str):
    sys = "Check for SECURITY vulnerabilities only. " + BASE
    user = f"Analyze this diff:\n{diff}"
    res = await call_llm(sys, user)
    return parse(res, "security")

def parse(raw: str, category: str):
    try:
        data = json.loads(raw).get("comments", [])
        return [ReviewComment(**{**c, "category": category}) for c in data]
    except:
        return []
