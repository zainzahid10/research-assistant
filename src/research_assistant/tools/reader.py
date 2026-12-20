from tavily import TavilyClient
from research_assistant.config import TAVILY_API_KEY
from research_assistant.rag import best_chunks

client = TavilyClient(api_key=TAVILY_API_KEY)

def read_page(url, query):
    response = client.extract(url)
    if not response["results"]:
        return "Page is not opened"

    text = response["results"][0]["raw_content"][:60000]
    return best_chunks(text, query)

