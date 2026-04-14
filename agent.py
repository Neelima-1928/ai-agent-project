from google.adk.agents import Agent

def answer_tool(input_text: str) -> str:
    if "ai" in input_text.lower():
        return "AI agent is a system that can perform tasks automatically."
    elif "hello" in input_text.lower():
        return "Hello! How can I help you?"
    else:
        return "I can answer basic questions about AI."

agent = Agent(
    name="basic_agent",
    description="Simple Q&A agent",
    tools=[answer_tool],
)

if __name__ == "__main__":
    user_input = input("Ask something: ")
    print(answer_tool(user_input))
