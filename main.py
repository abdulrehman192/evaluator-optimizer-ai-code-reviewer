import gradio as gr
from optimizer_agent import optimize_code
from evaluator_agent import evaluate_code

MAX_ITERATIONS = 5
QUALITY_THRESHOLD = 8

def review_code(input_code: str, language: str):
    print(f'language: {language}')
    current_code = input_code
    iteration = 0

    while iteration < MAX_ITERATIONS:
        yield f"### 🌀 Iteration {iteration + 1}\n_Optimizing..._"
        improved_code = optimize_code(current_code, language)
        score, feedback = evaluate_code(improved_code, language)
        res = f"### 🌀 Iteration {iteration + 1} Result\n" \
              f"**Evaluation Score:** `{score}/10`\n" \
              f"**Feedback:**\n```\n{feedback}\n```\n"
        print(res)
        yield res

        if score >= QUALITY_THRESHOLD:
            yield f"\n✅ **Quality threshold met. Optimization complete.**\n" \
                  f"### ✅ Final Code\n```python\n{improved_code}\n```"
            return

        current_code = improved_code
        iteration += 1

    yield f"\n⚠️ **Max iterations reached. Final version shown below.**\n" \
          f"### 🚧 Final Code\n```python\n{current_code}\n```"

with gr.Blocks() as demo:
    gr.Markdown("# 🌍 Code Optimizer")

    with gr.Column():
        language = gr.Dropdown(
            choices=["python", "javascript", "java", "c++", "html", "dart"],
            label="💬 Select Language",
            value="`python`"
        )
        code_input = gr.Code(label="✍️ Paste Your Code",)
        print(language.value)
    output_display = gr.Markdown(label="📋 Review Output", show_label=False, value="",)

    review_btn = gr.Button("🔍 Review and Optimize")

    def run_review(code, lang):
        return review_code(code, lang)

    review_btn.click(fn=review_code, inputs=[code_input, language], outputs=output_display,)


demo.launch()
