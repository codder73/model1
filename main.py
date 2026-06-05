from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

load_dotenv()

#setup an LLM
# llm = ChatOpenAI(model="gpt-5")
llm = ChatAnthropic(model="claude-4.6-sonnet")

response = llm.invoke("Hello World, what is the meaning of life?")
print(response)