import json
from datetime import date
from research_assistant.config import MODEL
from research_assistant.llm import client
from research_assistant.prompts import SYSTEM_PROMPT
from research_assistant.tools.search import web_search
from research_assistant.tools.reader import read_page

MAX_STEP = 5


TOOL_MENU = [
    {"type": "function", "function": {
        "name": "web_search",
        "description": "Web par taaza ya factual maloomat dhoondta hai",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"]
        }
    }},
     {
        "type": "function", "function": {
            "name": "read_page",
            "description":  "Search se mile link ka poora page parhta hai. Jab search ka khulasa kaafi na ho tab use karo",
            "parameters": {
                "type": "object",
                "properties": {"url": {"type": "string"}, "query": {"type": "string", "description": "Page mein kya dhoondna hai, English mein"}},
                "required": ["url", "query"]
            }
        }
     }   
]


def run_agent(question, history):
    messages = [
        {
            "role": "system",
            "content": f"{SYSTEM_PROMPT}\nAaj ki tareekh: {date.today()}"
        },
        *history,
        {
            "role": "user",
            "content": question
        }
    ]
    sources = []

    for step in range(MAX_STEP):
        response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOL_MENU)
        msg = response.choices[0].message

        if not msg.tool_calls:
            return msg.content, sources

        messages.append({"role": "assistant", "tool_calls": [c.model_dump() for c in msg.tool_calls]})

        for call in msg.tool_calls:
            result = ""
            try:
                args = json.loads(call.function.arguments)

                if call.function.name == "read_page":
                    print("Page parh raha hoon:", args["url"])
                    result = read_page(args["url"], args["query"])
                else:
                    print("Dhoond raha hoon:", args["query"])
                    for r in web_search(args["query"]):
                        sources.append(r["url"])
                        result += f"[{len(sources)}] {r['title']}\nLink: {r['url']}\n{r['content']}\n\n"

            except Exception as e:
                print("TOOL ERROR: ", e)
                result = f"Error: {e}"
            
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    return "Limit reached, ans is not complete: ", sources