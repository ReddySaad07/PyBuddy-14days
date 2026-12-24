from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Step 1: Explain a topic at the selected level
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful teacher. Explain topics to a "
        "{level} learner in under 120 words."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()

# Step 2: Convert the explanation into revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a study assistant. Return exactly three "
        "short, accurate revision bullet points."
    ),
    ("human", "Turn this explanation into revision points:\n\n{text}")
])

# Connect both steps
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


if __name__ == "__main__":
    # Test the explanation chain
    print("EXPLANATION CHAIN TEST")
    print(explain_chain.invoke({
        "level": "school",
        "topic": "Embeddings"
    }))

    # Run the study chain on three topics
    topics = [
        {"level": "college", "topic": "Tokens in LLMs"},
        {"level": "college", "topic": "Temperature in LLMs"},
        {"level": "college", "topic": "Context windows"}
    ]

    results = study_chain.batch(
        topics,
        config={"max_concurrency": 1}
    )

    for topic, result in zip(topics, results):
        print("\nTopic:", topic["topic"])
        print("Level:", topic["level"])
        print(result)
        print("-" * 50)