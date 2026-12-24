import time
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

start = time.perf_counter()

response = llm.invoke("Say hello in one sentence.")

end = time.perf_counter()

print(response.content)
print("Time taken:", round(end - start, 2), "seconds")