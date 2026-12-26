
# Day 06 – A Chatbot That Remembers

**Date:** 26/12/2026  
**Project:** StudyBuddy  
**Topic:** Chat History, Memory and Persona

## What I Learned

- LLMs are stateless and do not automatically remember previous calls.
- Chat history helps an LLM maintain context by sending previous messages with every new request.
- Longer histories consume more tokens and can increase cost and response time.
- History trimming helps control the size of the conversation.
- System messages define the chatbot's personality, behavior and rules.

## What I Built

Created `studybuddy/chat.py` with:

- A friendly StudyBuddy persona.
- A `chat(history, user_text)` function.
- Conversation history using LangChain messages.
- A trimming rule that keeps the system message and the latest four conversation messages.
- An interactive terminal chatbot with `exit` and `quit` commands.

## StudyBuddy's Persona

- Friendly and patient with beginners.
- Explains concepts in simple language.
- Encourages learners and uses examples.
- Asks a check-your-understanding question after explanations.

## How It Works

1. The user enters a message.
2. The message is added to the conversation history.
3. The history is sent to the LLM.
4. The AI response is added to the history.
5. Older messages are removed when the history exceeds the limit.

## Memory Experiment

**Before trimming:** Sending the full conversation allows the model to refer to earlier details, such as the user's name and exam date.

**After trimming:** The system persona remains, but older conversation messages are removed. The chatbot may forget details that are no longer included in the history.

Four conversation messages represent approximately two user-assistant exchanges.

## Files Created

- `studybuddy/chat.py`
- `Daily/day06.md`

## Run the Chatbot

```bash
python -m studybuddy.chat
```

## Key Takeaway

An LLM does not automatically remember past conversations. The application manages memory by storing and sending relevant messages with each request.

## Next Steps

- Explore persistent conversation memory.
- Learn how to summarize older messages instead of simply removing them.
