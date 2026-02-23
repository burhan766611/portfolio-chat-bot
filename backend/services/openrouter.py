import requests
from config.db import OPENAI_API_KEY
from openai import OpenAI
client = OpenAI(api_key=OPENAI_API_KEY)

BASE_URL = "https://api.openai.com" 

def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def ask_llm(context, question):
    prompt = f"""
You are an AI assistant answering questions strictly based on the resume context below.

Resume Context:
{context}

Question:
{question}

If answer is not in resume, say "I don't have that information in my resume."
"""

    try:
        # Use the 'client' you already initialized at the top of the file
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Make sure this is gpt-4o-mini, NOT gpt-5
            messages=[
                {"role": "system", "content": "You answer only using provided resume context."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        print(f"OpenAI SDK Error: {e}")
        return f"Sorry, I encountered an error: {str(e)}"

# def get_embedding(text):
#     response = requests.post(
#         headers={
#             "Authorization": f"Bearer {OPENROUTER_API_KEY}",
#             "Content-Type": "application/json"
#         },
#         json={
#             "model": "text-embedding-3-small",
#             "input": text
#         }
#     )

#     return response.json()["data"][0]["embedding"]