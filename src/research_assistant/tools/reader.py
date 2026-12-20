from tavily import TavilyClient
from research_assistant.config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)

def read_page(url):
    response = client.extract(url)
    if not response["results"]:
        return "Page is not opened"

    return response["results"][0]["raw_content"][:4000]