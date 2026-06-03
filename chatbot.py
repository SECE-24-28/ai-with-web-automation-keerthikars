from groq import Groq

client = Groq(api_key="API_KEY")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    print("\nBot:", response.choices[0].message.content)