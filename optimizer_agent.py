from prompts import OPTIMIZER_PROMPT
from utils import call_llm

def optimize_code(code: str, language: str) -> str:
    prompt = OPTIMIZER_PROMPT.format(code=code, language=language)
    return call_llm(prompt)
