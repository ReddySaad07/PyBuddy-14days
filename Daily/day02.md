# Day 02 - My First LLM

## What I Learned

- Learned how to connect an LLM using LangChain and Groq.
- Created a reusable `get_llm()` function.
- Understood system messages and human messages.
- Learned how temperature affects LLM responses.
- Explored how different prompts change the style and content of an answer.

## Experiment 1: Temperature Comparison

**Question:** Explain Artificial Intelligence in a creative way.

**Temperatures tested:** 0 and 1.

### Temperature 0

- Generated a structured and detailed explanation.
- Used an art gallery analogy to explain AI.
- Explained Machine Learning, Neural Networks, types of AI and AI ethics.
- Included a mini-project idea using Teachable Machine.

### Temperature 1

- Generated a more imaginative and story-driven explanation.
- Used an ocean adventure analogy to explain AI.
- Explained Machine Learning, NLP, Computer Vision, Generative AI, Ethics and Data.
- Used a smart garden example to demonstrate how AI works in real life.

### Observation

- Temperature 0 produced a more structured response.
- Temperature 1 produced a more varied and creative response.
- Both explained the same topic but used different examples and approaches.

### Conclusion

Temperature influences the creativity and variation of an LLM's responses. Lower temperature generally produces more predictable answers, while higher temperature allows more variation.

## Key Takeaways

- An LLM generates human-like text based on learned language patterns.
- LangChain helps connect applications with language models.
- Groq provides access to the language model.
- System messages guide the model's behaviour and response style.
- Temperature influences how varied the generated responses can be.

## Tools Used

- Python
- LangChain
- LangChain-Groq
- Groq API
- python-dotenv
- VS Code