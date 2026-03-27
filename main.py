import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(".env")
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.2,
    timeout=30,
    max_tokens=120,
    max_retries=6,
)

conversation = [
    {
        "role": "system",
        "content": (
            "You are a career coach. Always give a short, direct career path. "
            "Do not ask questions. Keep the answer under 3 sentences."
        ),
    }
]

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    # add user message
    conversation.append({"role": "user", "content": user_input})

    # get response
    response = model.invoke(conversation)
    reply = response.content.strip()

    # print only text
    print("Coach:", reply)

    # add model reply to conversation
    conversation.append({"role": "assistant", "content": reply})