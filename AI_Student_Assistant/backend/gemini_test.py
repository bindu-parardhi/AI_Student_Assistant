from google import genai
import os
from dotenv import load_dotenv

print("Program Started")


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


print("Client Created")

response = client.models.generate_content(
      model="gemini-3-flash-preview",
    contents="What is AI?"
)

print("Response Received")
print(response.text)