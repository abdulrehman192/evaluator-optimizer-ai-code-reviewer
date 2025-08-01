CODE_SAMPLE = """
def add(a,b):
    return a+b

def subtract(x,y):
    return x-y

print(add(5,3))
print(subtract(10,4))
"""

CODE_SAMPLE_2 = """
from optimizer_agent import optimize_code
from evaluator_agent import evaluate_code
from examples.sample_code_1 import CODE_SAMPLE

MAX_ITERATIONS = 5
QUALITY_THRESHOLD = 9

def main():
    current_code = CODE_SAMPLE
    iteration = 0

    while iteration < MAX_ITERATIONS:
        print(f"\n🌀 Iteration {iteration + 1}:\n")
        improved_code = optimize_code(current_code)
        score, feedback = evaluate_code(improved_code)

        print(f"\n🔍 Evaluation Score: {score}/10")
        print("📝 Feedback:", feedback)

        if score >= QUALITY_THRESHOLD:
            print("\n✅ Final Optimized Code:\n")
            print(improved_code)
            break

        current_code = improved_code
        iteration += 1

    else:
        print("\n⚠️ Max iterations reached. Final version below:\n")
        print(current_code)

if __name__ == "__main__":
    main()


"""
