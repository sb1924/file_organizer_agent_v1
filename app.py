from dotenv import load_dotenv
from langchain.agents import initialize_agent, AgentType
from langchain_ollama import ChatOllama
from tools import organize_files

load_dotenv()

llm = ChatOllama(model="mistral")



SYSTEM_PROMPT = """
You are a file organization assistant.

Your job:
- Organize files into clean folder structures
- Use available tools when needed
- Always confirm what will happen before executing
"""

agent = initialize_agent(
    tools=[organize_files],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)


def main():
    print("📂 File Organizer Agent Ready")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("Command: ")

        if user_input.lower() == "exit":
            break

        response = agent.run(
            SYSTEM_PROMPT + "\nUser request: " + user_input
        )

        print("\nResult:")
        print(response)
        print()


if __name__ == "__main__":
    main()