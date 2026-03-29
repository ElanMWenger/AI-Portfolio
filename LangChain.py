from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

openai_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=.7)
claude_llm = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0.7)

response = openai_llm.invoke("Explain what an API is.")
print(response.content)