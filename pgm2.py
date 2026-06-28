import math

# ----------------------------------------
# Calculator Tool
# ----------------------------------------
def calculator(expression):

    try:
        allowed_names = {
            name: getattr(math, name)
            for name in dir(math)
            if not name.startswith("_")
        }

        result = eval(
            expression,
            {"__builtins__": {}},
            allowed_names
        )

        return str(result)

    except Exception as e:
        return f"Calculator Error: {e}"


# ----------------------------------------
# Search Tool
# ----------------------------------------
def search(query):

    knowledge_base = {

        "population of pakistan":
        "Pakistan's population is approximately 240 million (2024).",

        "capital of france":
        "The capital of France is Paris.",

        "height of mount everest":
        "Mount Everest is 8,848.86 metres high.",

        "speed of light":
        "The speed of light is 299,792,458 metres per second.",

        "pakistan independence":
        "Pakistan gained independence on 14 August 1947.",

        "area of pakistan":
        "Pakistan has an area of approximately 881,913 square kilometres."
    }

    return knowledge_base.get(
        query.lower(),
        f"No result found for: {query}"
    )


# ----------------------------------------
# Test Calculator
# ----------------------------------------
print("Calculator Tests")
print(calculator("17 * 38"))
print(calculator("144 ** 0.5"))
print(calculator("sqrt(144)"))

print("-" * 50)

# ----------------------------------------
# Test Search
# ----------------------------------------
print("Search Tests")
print(search("population of pakistan"))
print(search("capital of france"))
print(search("weather in tokyo"))