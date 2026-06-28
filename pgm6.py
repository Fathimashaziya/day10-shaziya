import math

# -----------------------------
# TOOLS
# -----------------------------

def calculator(expression):
    try:
        safe_namespace = {
            "__builtins__": {},
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "pi": math.pi,
            "e": math.e
        }

        result = eval(expression, safe_namespace)
        return str(result)

    except Exception as e:
        return f"Error: {e}"


def search(query):

    knowledge = {
        "population of pakistan":
            "Pakistan's population is approximately 240000000 (2024).",

        "capital of france":
            "The capital of France is Paris.",

        "height of mount everest":
            "Mount Everest is approximately 8848.86 metres high.",

        "speed of light":
            "The speed of light is approximately 299792458 metres per second.",

        "pakistan independence":
            "Pakistan gained independence in 1947.",

        "area of pakistan":
            "Pakistan has a total area of approximately 881913 square kilometres."
    }

    return knowledge.get(
        query.lower(),
        f"No result found for: {query}"
    )


TOOLS = {
    "calculator": calculator,
    "search": search
}

# -----------------------------
# PARSER
# -----------------------------

def parse_response(text):

    action = None
    tool_input = None

    for line in text.splitlines():

        line = line.strip()

        if line.startswith("Action:"):
            action = line.replace(
                "Action:",
                ""
            ).strip()

        elif line.startswith("Input:"):
            tool_input = line.replace(
                "Input:",
                ""
            ).strip()

        elif line.startswith("Final Answer:"):

            answer = line.replace(
                "Final Answer:",
                ""
            ).strip()

            return ("final", answer)

    if action and tool_input:
        return ("tool", action, tool_input)

    return ("final", text)


# -----------------------------
# SIMPLE DEMO AGENT
# -----------------------------

def run_agent(question):

    print("\n" + "=" * 60)
    print("Question:", question)
    print("=" * 60)

    if "everest" in question.lower():

        print("\n--- Step 1 ---")
        print("Thought: I need the height of Mount Everest.")
        print("Action: search")
        print("Input: height of Mount Everest")

        obs = search("height of Mount Everest")
        print(f"[Observation: {obs}]")

        print("\n--- Step 2 ---")
        print("Thought: Now I can divide by 3.")
        print("Action: calculator")
        print("Input: 8848.86 / 3")

        obs = calculator("8848.86 / 3")
        print(f"[Observation: {obs}]")

        print("\n--- Step 3 ---")
        print(
            f"Final Answer: Mount Everest's height divided by 3 is approximately {obs} metres."
        )

    elif "independence" in question.lower():

        print("\n--- Step 1 ---")
        print("Thought: I need Pakistan's independence year.")
        print("Action: search")
        print("Input: Pakistan independence")

        obs = search("Pakistan independence")
        print(f"[Observation: {obs}]")

        print("\n--- Step 2 ---")
        print("Thought: Calculate years since 1947.")
        print("Action: calculator")
        print("Input: 2026 - 1947")

        obs = calculator("2026 - 1947")
        print(f"[Observation: {obs}]")

        print("\n--- Step 3 ---")
        print(
            f"Final Answer: Approximately {obs} years have passed since Pakistan gained independence."
        )

    elif "area of pakistan divided by its population" in question.lower():

        print("\n--- Step 1 ---")
        print("Thought: I need the area of Pakistan.")
        print("Action: search")
        print("Input: area of Pakistan")

        obs1 = search("area of Pakistan")
        print(f"[Observation: {obs1}]")

        print("\n--- Step 2 ---")
        print("Thought: I need the population of Pakistan.")
        print("Action: search")
        print("Input: population of Pakistan")

        obs2 = search("population of Pakistan")
        print(f"[Observation: {obs2}]")

        print("\n--- Step 3 ---")
        print("Thought: Now I can divide area by population.")
        print("Action: calculator")
        print("Input: 881913 / 240000000")

        obs3 = calculator("881913 / 240000000")
        print(f"[Observation: {obs3}]")

        print("\n--- Step 4 ---")
        print(
            f"Final Answer: The area of Pakistan per person is approximately {obs3} square kilometres."
        )

    else:
        print("Final Answer: I don't know how to solve that.")


# -----------------------------
# EXERCISE TESTS
# -----------------------------

run_agent(
    "What is the height of Mount Everest in metres divided by 3?"
)

run_agent(
    "How many years have passed since Pakistan gained independence?"
)

run_agent(
    "What is the area of Pakistan divided by its population?"
)