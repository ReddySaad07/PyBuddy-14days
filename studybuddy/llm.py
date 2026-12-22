
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3):
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature
    )
    return llm


if __name__ == "__main__":

    question = "Explain Artificial Intelligence in a creative way."

    for temp in [0, 1]:

        llm = get_llm(temperature=temp)

        reply = llm.invoke([
            ("system", "You are a friendly teacher."),
            ("human", question)
        ])

        print("\nTemperature:", temp)
        print("Answer:", reply.content)
        print("-" * 40)
