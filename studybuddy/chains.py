# studybuddy/chains.py

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Day 4: Explanation and study chains

llm = get_llm()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful teacher. Use simple examples."),
    ("human", "Explain {topic} at a {level} level.")
])

explain_chain = explain_prompt | llm | StrOutputParser()

revision_prompt = ChatPromptTemplate.from_messages([
    ("system", "Create exactly three short revision points."),
    ("human", "Create revision points from this explanation:\n{text}")
])

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# Day 5: Flashcard generator

def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    return card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}. "
        "Use short questions and correct one-line answers."
    )


# Day 5: Quiz generator

def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    return quiz_maker.invoke(
        f"Create exactly 3 multiple-choice questions about {topic}. "
        "Give 4 distinct options per question and exactly one "
        "correct answer. Set correct_index to the zero-based "
        "index of the correct option (0, 1, 2, or 3)."
    )


def display_flashcards(topic):
    flashcards = make_flashcards(topic)

    print("\n===== FLASHCARDS =====")
    print("Topic:", flashcards.topic)

    for i, card in enumerate(flashcards.cards, start=1):
        print(f"\nCard {i}")
        print("Q:", card.question)
        print("A:", card.answer)


def run_quiz(topic):
    quiz = make_quiz(topic)
    score = 0

    print("\n===== QUIZ =====")
    print("Topic:", quiz.topic)

    for i, q in enumerate(quiz.questions, start=1):
        if not 0 <= q.correct_index <= 3:
            raise ValueError("Correct index must be between 0 and 3.")

        print(f"\nQuestion {i}: {q.question}")

        for j, option in enumerate(q.options, start=1):
            print(f"{j}. {option}")

        while True:
            answer = input("Enter your answer (1-4): ").strip()

            if answer in ["1", "2", "3", "4"]:
                break

            print("Please enter a number from 1 to 4.")

        if int(answer) - 1 == q.correct_index:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
            print("Correct answer:", q.options[q.correct_index])

    print("\n===== QUIZ RESULTS =====")
    print(f"Final Score: {score}/{len(quiz.questions)}")
    print(f"Percentage: {score / len(quiz.questions) * 100:.2f}%")


if __name__ == "__main__":
    topic = input("Enter a topic: ").strip() or "Prompt Engineering"

    display_flashcards(topic)
    run_quiz(topic)