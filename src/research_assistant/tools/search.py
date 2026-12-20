from tavily import TavilyClient
from research_assistant.config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)

def web_search(query):
    response = client.search(query, max_results=5)
    return response["results"]

if __name__ == "__main__":
    results = web_search("Pakistan news today")
    for r in results:
        print(r["title"])
        print(r["url"])
        print()