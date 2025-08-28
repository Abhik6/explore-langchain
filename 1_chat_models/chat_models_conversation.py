from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, AIMessageChunk
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

messages = [
                SystemMessage( 
                    content="You are a helpful assistant! Your name is Bob."
                )
            ]
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

while True:
    print("You: ",end="")
    human_msg = input()
    if "exit" in human_msg:
        break
    messages.append(HumanMessage(content=human_msg))
    # response = model.invoke(messages)
    # messages.append(AIMessage(content=response.content))
    # print(f"AI: {response.content}")
    stream = model.stream(messages)
    full = AIMessageChunk(content="")
    print(f"AI: ", end="")
    for chunk in stream:
        print(chunk.content, flush=True, end="")
        full+=chunk
    messages.append(AIMessage(content=full.content))
    print()
    


