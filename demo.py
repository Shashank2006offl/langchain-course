import os
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq # type: ignore
_ = load_dotenv(find_dotenv(), override=True)
groq_api_key = os.environ["GROQ_API_KEY"]

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1
)
# Syntax to stream the response from the model
prompts = [
    "Explain Johnny Depp's acting career.",
    "Describe Johnny Depp's contribution to cinema.",
    "What makes Johnny Depp a versatile actor?"
]

for prompt in prompts:
    print(f"\n\nPrompt: {prompt}")
    for chunk in llm.stream(prompt):
        print(chunk.content, end="", flush=True)