import os
from dotenv import load_dotenv
from tavily import TavilyClient
load_dotenv()
tv = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
def web_search(query, n=4):
    res = tv.search(query, max_results=n)
    return [{"title": r["title"], "url": r["url"], "content": r["content"]}
            for r in res["results"]]
