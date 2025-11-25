from typing import List, Optional
from pydantic import BaseModel, Field

class ReviewComment(BaseModel):
    file_path: str = Field(..., description="Path of the file in the repo")
    line_start: Optional[int] = None
    line_end: Optional[int] = None
    severity: str
    category: str
    title: str
    body: str
    suggestion: Optional[str] = None

class PRReviewRequest(BaseModel):
    github_pr_url: Optional[str] = None
    diff_text: Optional[str] = None
    max_comments: int = 20

class PRReviewResponse(BaseModel):
    comments: List[ReviewComment]
    summary: str
