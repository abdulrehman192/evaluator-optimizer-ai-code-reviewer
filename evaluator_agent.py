from prompts import EVALUATOR_PROMPT
from quality_metrics import static_quality_score
from utils import call_llm

def evaluate_code(code: str, language: str) -> tuple:
    prompt = EVALUATOR_PROMPT.format(language=language, code=code)
    feedback = call_llm(prompt)
    score = static_quality_score(code, language)
    return score, feedback
