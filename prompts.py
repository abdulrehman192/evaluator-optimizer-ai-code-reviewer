# prompts.py
OPTIMIZER_PROMPT = """
You are an expert {language} developer. Improve the following code for clarity, performance, and best practices.

{language} code: 
{code}
Return only the improved code.
"""


EVALUATOR_PROMPT = """
You are a Professional {language} code reviewer. Evaluate the following code and give clear feedback on:

- Readability
- Efficiency
- Maintainability

{language} code :
{code}"""
