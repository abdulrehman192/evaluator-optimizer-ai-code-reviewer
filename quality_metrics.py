def static_quality_score(code: str, language: str) -> float:
    # Simplistic heuristic based on lines and comments — language-agnostic
    lines = code.strip().splitlines()
    comment_tokens = {
        "python": "#",
        "javascript": "//",
        "java": "//",
        "cpp": "//",
        "c": "//",
        "dart": "//",
        "html": "<!--",
    }

    comment_symbol = comment_tokens.get(language.lower(), "#")
    comment_lines = [line for line in lines if comment_symbol in line]

    length_score = 10 if len(lines) < 100 else 7
    comment_score = 10 if len(comment_lines) > 0 else 5
    return round((length_score + comment_score) / 2, 2)
