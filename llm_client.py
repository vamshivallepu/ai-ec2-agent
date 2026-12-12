
import os
from groq import Groq

# Step 1: Get API key from environment
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key is missing!")

# Step 2: Connect to Groq
client = Groq(api_key=api_key)

# Step 3: Send a question to the AI model
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are an AI assistant that helps manage AWS EC2 resources."
        },
        {
            "role": "user",
            "content": "Explain what an EC2 instance is in simple terms."
        }
    ],
    temperature=0.2
)

# Step 4: Display AI response
print("\nAI RESPONSE:")
print(response.choices[0].message.content)
