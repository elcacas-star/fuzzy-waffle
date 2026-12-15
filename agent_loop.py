import anthropic
from anthropic import beta_tool

client = anthropic.Anthropic()


@beta_tool
def get_weather(location: str) -> str:
    """Get the current weather for a location.

    Args:
        location: The city name to get weather for.
    """
    # Replace with a real weather API call in production
    return f"72°F and sunny in {location}"


@beta_tool
def calculate(expression: str) -> str:
    """Evaluate a simple math expression.

    Args:
        expression: A Python math expression, e.g. '2 + 2' or '10 * 5'.
    """
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def run_agent(user_message: str) -> None:
    print(f"User: {user_message}\n")

    runner = client.beta.messages.tool_runner(
        model="claude-opus-5-5",
        max_tokens=16000,
        tools=[get_weather, calculate],
        messages=[{"role": "user", "content": user_message}],
    )

    for message in runner:
        for block in message.content:
            if block.type == "text" and block.text:
                print(f"Assistant: {block.text}")


if __name__ == "__main__":
    run_agent("What's the weather in Paris and Tokyo? Also, what is 42 * 17?")
