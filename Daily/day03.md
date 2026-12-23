
# Day 3 - Open and Closed Models: Groq, Ollama and LangChain

## 1. Objective

Understand the difference between open-weight and closed models, compare cloud-based and local inference, and learn how LangChain supports multiple model providers.

## 2. Open-weight vs Closed models

| Open-weight models | Closed models |
|---|---|
| Model weights are available for download under their licences. | Model weights are generally not publicly downloadable. |
| Can often be run locally. | Usually accessed through hosted services or APIs. |
| Examples: Llama, Gemma, Mistral. | Examples: GPT, Gemini, Claude. |

Note: Open-weight does not automatically mean unrestricted or fully open-source.

## 3. Groq vs Ollama

| Feature | Groq | Ollama |
|---|---|---|
| Execution | Cloud | Local |
| Internet | Required | Not required after model download |
| Hardware | Provider hardware | My computer |
| Cost | Depends on model and usage limits | No per-request cloud inference fee |
| Privacy | Prompts sent to cloud provider | Can keep inference local |
| Speed | Depends on model and network | Depends on local hardware and model |

## 4. Model comparison

| Model | Provider | Response time | Quality score (1-5) |
|---|---|---|---|
| GPT-OSS 120B | Groq | [actual result] | [your score] |
| GPT-OSS 20B | Groq | [actual result] | [your score] |
| Llama 3.2 | Ollama | [actual result] | [your score] |

The comparison used the same three prompts for all models.

## 5. LangChain ecosystem

- langchain-core: Core interfaces and components.
- langchain: Framework for building LLM applications.
- langchain-groq: Connects LangChain to Groq.
- langchain-ollama: Connects LangChain to local Ollama models.
- LangGraph: Builds stateful, multi-step agent workflows.
- LangSmith: Helps trace, evaluate and monitor LLM applications.

## 6. Implementation

Updated `studybuddy/llm.py` to select a provider through environment variables.

Supported providers:
- groq
- ollama

The application can switch between them without changing the rest of the application code.

## 7. Key learnings

1. Understood open-weight and closed models.
2. Ran Llama 3.2 locally using Ollama.
3. Connected Ollama with Python using LangChain.
4. Compared cloud and local inference.
5. Measured response time using `time.perf_counter()`.
6. Built a configurable LLM provider function.
7. Learned the purpose of LangChain, LangGraph and LangSmith.

## 8. Conclusion

Different models and providers have different trade-offs in speed, quality, cost, privacy and hardware requirements. The right choice depends on the application.
