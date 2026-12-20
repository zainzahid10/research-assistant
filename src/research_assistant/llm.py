from groq import Groq
from research_assistant.config import GROQ_API_KEY, MODEL
from research_assistant.prompts import SYSTEM_PROMPT

client = Groq(api_key=GROQ_API_KEY)

def ask_llm(question):
    response = client.chat.completions.create(model=MODEL, messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question}
    ])

    return response.choices[0].message.content