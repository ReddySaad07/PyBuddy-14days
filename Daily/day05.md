# Day 5 – Structured Output: Flashcards and Quizzes

## Objective
Build structured study tools using LangChain and Pydantic.

## Features Added
- Generate five flashcards for a given topic.
- Generate three multiple-choice questions.
- Provide four options for each question.
- Accept user input in the terminal.
- Calculate the final score and percentage.

## Concepts Learned
- Pydantic BaseModel and Field
- Structured output with with_structured_output()
- Field descriptions and validation
- Zero-based indexing
- Interactive terminal quizzes

## Workflow
Topic → LLM → Structured Output → Pydantic Validation
→ Flashcards / Quiz → Final Score

## Files Updated
- studybuddy/schemas.py
- studybuddy/chains.py
- daily/day05.md

## Key Learning
Structured output makes LLM responses easier to use in
applications. Validating the format does not guarantee
that the generated answer is factually correct.