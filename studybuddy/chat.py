
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


# StudyBuddy's personality and rules
PERSONA = """
You are StudyBuddy, a friendly study assistant for beginners.

Your responsibilities:
- Explain concepts in simple language.
- Encourage learners and be patient.
- Use examples whenever helpful.
- Do not make up facts.
- Ask one check-your-understanding question at the end of explanations.
- Remember details shared earlier in the conversation when they are available.
"""


# Keep the system message + last 4 conversation messages
MAX_HISTORY = 10


def chat(history, user_text):
    llm = get_llm()

    # Add the user's message
    history.append(HumanMessage(content=user_text))

    # Send the conversation history to the LLM
    reply = llm.invoke(history)

    # Save the AI's reply
    history.append(reply)

    # Keep the system message and only the latest 4 messages
    history = [history[0]] + history[-MAX_HISTORY:]

    return reply.content, history


if __name__ == "__main__":
    history = [SystemMessage(content=PERSONA)]

    print("StudyBuddy is ready! Type 'exit' to stop.\n")

    while True:
        user_text = input("You: ")

        if user_text.lower() in {"quit", "exit"}:
            print("StudyBuddy: Good luck with your studies!")
            break

        reply, history = chat(history, user_text)

        print("StudyBuddy:", reply)
