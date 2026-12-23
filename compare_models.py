
import time
from studybuddy.llm import get_llm

models = {
    "Groq GPT-OSS 120B": get_llm(
        provider="groq",
        model="openai/gpt-oss-120b"
    ),
    "Groq GPT-OSS 20B": get_llm(
        provider="groq",
        model="openai/gpt-oss-20b"
    ),
    "Local Llama 3.2": get_llm(
        provider="ollama",
        model="llama3.2"
    )
}

prompts = [
    "Explain Generative AI in simple words.",
    "Explain Python functions using a cricket example.",
    "What is the difference between AI and Machine Learning? Give three points."
]

for prompt in prompts:
    print("\n" + "=" * 70)
    print("PROMPT:", prompt)

    for name, model in models.items():
        print(f"\n--- {name} ---")

        try:
            start = time.perf_counter()
            response = model.invoke(prompt)
            end = time.perf_counter()

            print(response.content)
            print("Time:", round(end - start, 2), "seconds")

        except Exception as error:
            print("ERROR:", error)
