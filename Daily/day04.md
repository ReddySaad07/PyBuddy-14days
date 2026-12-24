# Day 4 – Prompt Templates, LCEL and Chains

## Objective
Build reusable LLM workflows using LangChain.

## Concepts Covered
- Prompt templates
- LangChain Expression Language (LCEL)
- Output parsers
- Sequential chains
- Batch processing
- Workflows vs. agents

## What I Built
- Explain Chain: Generates explanations based on a topic
  and difficulty level.
- Study Chain: Converts an explanation into three
  revision points.
- Batch Processing: Runs the study chain on multiple
  topics.

## Workflow
1. Accept topic and difficulty level.
2. Format the prompt using ChatPromptTemplate.
3. Generate an explanation using the LLM.
4. Convert the output into a string.
5. Generate three revision points.
6. Repeat for multiple topics using batch processing.

## Key Learning
A chain follows a predefined sequence of steps, while
an agent can choose actions dynamically based on its
goal and available tools.

## Files
- studybuddy/chains.py
- daily/day04.md

## Test Results
- Explanation chain: [Pass/Fail]
- Study chain: [Pass/Fail]
- Batch processing: [Pass/Fail]