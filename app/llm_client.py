# Mock LLM response (NO API REQUIRED)

async def call_llm(system_prompt: str, user_prompt: str) -> str:

    if "divide" in user_prompt:
        return """
Findings:
1. Potential ZeroDivisionError if second argument is 0.
2. No input validation for numeric types.
3. Consider adding exception handling.
Suggestion:
Add a check to avoid division by zero.
"""

    if "process_items" in user_prompt:
        return """
Findings:
1. Time complexity is O(n^2) due to nested loops.
2. Inefficient for large lists.
Suggestion:
Consider using list comprehension or numpy for optimization.
"""

    return """
General Review:
- Code structure is acceptable
- Consider adding docstrings
- Add unit tests
"""
