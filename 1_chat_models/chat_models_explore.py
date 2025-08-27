from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

# print(os.getenv("GOOGLE_API_KEY"))

# Testing chat model
# llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
# response = llm.invoke("Answer in brief about Agentic AI")
# print(response)
# print()
# print(response.content)
# print()
# print(response.additional_kwargs)
# print()
# print(response.response_metadata)
# print()
# print(response.usage_metadata)

# Explore the impact of temperature

llm1 = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=0)
response1 = llm1.invoke("Write a creative post in 2 sentences about Zomato")
print(f"Response 1 with temperature 0: {response1.content}")


llm2 = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=1)
response2 = llm2.invoke("Write a creative post in 2 sentences about Zomato")
print(f"Response 2 with temperature 1: {response2.content}")

llm3 = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=2)
response3 = llm3.invoke("Write a creative post in 2 sentences about Zomato")
print(f"Response 3 with temperature 2: {response3.content}")





