from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq()

history = [
    {"role": "system", "content": "Explain things in simple Hinglish. Keep replies short."}
]

while True:
    # message = input("You: ").strip().lower()
    message = input("You: ").strip()

    # if message == "exit":
    #     break
    if message.lower() == "exit":
        break
    if not message:
        continue
    
    history.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=history,
    )

    # if message in ("hi", "hello"):
    #     print("Bot: Hey! What are you learning today?")
    # else:
    #     print("Bot: I only know how to greet you so far.")

    reply = response.choices[0].message.content
    print("Bot:", reply)
    history.append({"role": "assistant", "content": reply})