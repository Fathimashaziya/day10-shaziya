
import os
import math
import google.generativeai as genai
from dotenv import load_dotenv

# --------------------------------------------------
# Load API Key
# --------------------------------------------------
load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# --------------------------------------------------
# Calculator Tool
# --------------------------------------------------
def calculator(expression):

    allowed = {
        "sqrt": math.sqrt,
        "pow": pow,
        "abs": abs
    }

    try:
        result = eval(
            expression,
            {"__builtins__": None},
            allowed
        )
        return str(result)

    except Exception as e:
        return f"Calculator Error: {e}"

# --------------------------------------------------
# Search Tool
# --------------------------------------------------
def search(query):

    database = {
        "population of pakistan":
            "Pakistan's population is approximately 240 million (2024).",

        "capital of france":
            "The capital of France is Paris.",

        "height of mount everest":
            "Mount Everest is 8,849 metres high.",

        "speed of light":
            "The speed of light is 299,792,458 metres per second.",

        "pakistan independence":
            "Pakistan became independent on 14 August 1947.",

        "area of pakistan":
            "Pakistan covers approximately 881,913 square kilometres."
    }

    return database.get(
        query.lower(),
        f"No result found for: {query}"
    )

# --------------------------------------------------
# Tools Dictionary
# --------------------------------------------------
TOOLS = {
    "calculator": calculator,
    "search": search
}

# --------------------------------------------------
# System Prompt
# --------------------------------------------------
SYSTEM_PROMPT = """
You are an agent that can use tools to answer questions.

You have access to these tools:

- calculator: Evaluates a mathematical expression.
Input: a mathematical expression, e.g. "17 * 38"

- search: Searches for factual information.
Input: a short search query, e.g. "population of Pakistan"

To use a tool:

Thought: <your reasoning>
Action: <tool name>
Input: <tool input>

When you have a final answer:

Thought: <your reasoning>
Final Answer: <your answer>

Always use tools for calculations and facts.
Never guess at numbers.
"""

# --------------------------------------------------
# Parser
# --------------------------------------------------
def parse_response(text):

    lines = text.splitlines()

    action = None
    tool_input = None

    for line in lines:

        if line.startswith("Action:"):
            action = (
                line.replace(
                    "Action:",
                    ""
                )
                .strip()
            )

        elif line.startswith("Input:"):
            tool_input = (
                line.replace(
                    "Input:",
                    ""
                )
                .strip()
            )

        elif line.startswith("Final Answer:"):
            answer = (
                line.replace(
                    "Final Answer:",
                    ""
                )
                .strip()
            )

            return ("final", answer)

    if action and tool_input:
        return (
            "tool",
            action,
            tool_input
        )

    return ("final", text)

# --------------------------------------------------
# Agent Loop
# --------------------------------------------------
def run_agent(question, max_steps=6):

    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=SYSTEM_PROMPT
    )

    history = [
        {
            "role": "user",
            "parts": [question]
        }
    ]

    for step in range(max_steps):

        response = model.generate_content(
            history
        )

        reply = response.text.strip()

        print(f"\nSTEP {step + 1}")
        print("-" * 50)
        print(reply)

        parsed = parse_response(reply)

        if parsed[0] == "final":

            answer = parsed[1]

            print("\nFINAL ANSWER:")
            print(answer)

            return answer

        elif parsed[0] == "tool":

            tool_name = parsed[1]
            tool_input = parsed[2]

            if tool_name not in TOOLS:

                observation = (
                    f"Unknown tool: {tool_name}"
                )

            else:

                observation = TOOLS[
                    tool_name
                ](tool_input)

            print(
                f"\nObservation: {observation}"
            )

            history.append(
                {
                    "role": "model",
                    "parts": [reply]
                }
            )

            history.append(
                {
                    "role": "user",
                    "parts": [
                        f"Observation: {observation}"
                    ]
                }
            )

    return "Step limit reached."

# --------------------------------------------------
# Run Agent
# --------------------------------------------------
run_agent(
    "What is the population of Pakistan multiplied by 2?"
)

