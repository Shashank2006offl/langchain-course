import os
from langchain_core.output_parsers import StrOutputParser # pyright: ignore[reportMissingImports]
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv, find_dotenv
from fastapi import FastAPI
from langserve import add_routes
import uvicorn

_ = load_dotenv(find_dotenv(),override=True)
groq_api_key = os.environ["GROQ_API_KEY"]
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1
)
parser = StrOutputParser()

system_prompt = "Translate the following into {language}:"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{text}"),
    ]
)
chain = prompt | llm | parser

app=FastAPI(
    title="Simple Translator",
    version= "1.0",
    description="A simple translator API using LangServe and Groq LLM"
)

add_routes(
    app,
    chain,
    path="/chain"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8002)
