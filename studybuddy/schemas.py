from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard] = Field(
        min_length=5,
        max_length=5
    )


class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice question")
    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Four different answer options"
    )
    correct_index: int = Field(
        ge=0,
        le=3,
        description="Index of the correct option, from 0 to 3"
    )


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion] = Field(
        min_length=3,
        max_length=3
    )