import asyncio
from .agents import (
    run_logic_agent,
    run_readability_agent,
    run_performance_agent,
    run_security_agent
)

from .models import PRReviewResponse

async def run_multi_agent_review(diff: str, max_comments: int = 20):
    tasks = [
        run_logic_agent(diff),
        run_readability_agent(diff),
        run_performance_agent(diff),
        run_security_agent(diff)
    ]

    results = await asyncio.gather(*tasks)

    all_comments = [c for group in results for c in group]
    all_comments = all_comments[:max_comments]

    summary = f"Generated {len(all_comments)} review comments from multi-agent system."

    return PRReviewResponse(comments=all_comments, summary=summary)
