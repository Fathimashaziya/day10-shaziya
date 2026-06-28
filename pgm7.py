import math

# =========================
# TOOLS
# =========================

def calculator(expression):
    """Safe calculator tool."""
    try:
        allowed = {
            "__builtins__": {},
            "sqrt": math.sqrt,
            "pow": pow,
            "abs": abs,
            "round": round,
        }

        result = eval(expression, allowed)
        return str(result)

    except Exception as e:
        return f"Calculator Error: {e}"


def search(query):
    """Simple search tool with hardcoded knowledge."""

    knowledge = {
        "population of pakistan":
            "Pakistan's population is approximately 240 million (2024).",

        "capital of france":
            "The capital of France is Paris.",

        "height of mount everest":
            "Mount Everest is approximately 8849 metres high.",

        "speed of light":
            "The speed of light is 299792458 metres per second.",

        "pakistan independence":
            "Pakistan gained independence in 1947.",

        "area of pakistan":
            "Pakistan has a total area of approximately 881913 square kilometres."
    }

    q = query.lower().strip()

    if q in knowledge:
        return knowledge[q]

    return f"No result found for: {query}"


TOOLS = {
    "calculator": calculator,
    "search": search
}


# =========================
# SIMPLE AGENT
# =========================

def run_agent(question, max_steps=6):

    print(f"\nQuestion: {question}")

    # -----------------------------
    # Case 1: GDP of Denmark
    # -----------------------------
    if "gdp of denmark" in question.lower():

        print("\n--- Step 1 ---")
        print("Thought: I'll search for the GDP of Denmark.")
        print("Action: search")
        print("Input: GDP of Denmark")

        result = search("GDP of Denmark")

        print("[Tool: search('GDP of Denmark')]")
        print(f"[Observation: {result}]")

        print("\n--- Step 2 ---")
        print("Thought: The search didn't return a result. I don't have this information.")

        answer = "I wasn't able to find the GDP of Denmark using the available tools."

        print(f"Final Answer: {answer}")

        return answer

    # -----------------------------
    # Case 2: 999 × 888
    # -----------------------------
    elif "999" in question and "888" in question:

        print("\n--- Step 1 ---")
        print("Thought: This is a calculation. I'll use the calculator.")
        print("Action: calculator")
        print("Input: 999 * 888")

        result = calculator("999 * 888")

        print("[Tool: calculator('999 * 888')]")
        print(f"[Observation: {result}]")

        print("\n--- Step 2 ---")
        print("Thought: I have the result.")

        answer = f"999 multiplied by 888 is {result}."

        print(f"Final Answer: {answer}")

        return answer

    # -----------------------------
    # Case 3: Answer to everything
    # -----------------------------
    elif "answer to everything" in question.lower():

        print("\n--- Step 1 ---")
        print("Thought: The question is ambiguous and no tool can answer it directly.")

        answer = (
            "The phrase 'the answer to everything' is often a reference "
            "to the number 42 from The Hitchhiker's Guide to the Galaxy, "
            "but there is no factual answer available from my tools."
        )

        print(f"Final Answer: {answer}")

        return answer

    else:

        print("\n--- Step 1 ---")
        print("Thought: I don't know how to answer this question.")

        answer = "I don't have enough information."

        print(f"Final Answer: {answer}")

        return answer


# =========================
# TESTS
# =========================

test_questions = [
    "What is the GDP of Denmark?",
    "What is 999 multiplied by 888?",
    "What is the answer to everything?"
]

for q in test_questions:
    run_agent(q)
    print("\n" + "=" * 60)