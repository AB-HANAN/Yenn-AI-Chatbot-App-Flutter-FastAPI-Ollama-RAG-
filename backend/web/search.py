import requests
from bs4 import BeautifulSoup
from urllib.parse import quote


def search_web(query: str, max_results: int = 5) -> list[dict]:
    search_url = f"https://html.duckduckgo.com/html/?q={quote(query)}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(search_url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    for result in soup.select(".result")[:max_results]:
        title_el = result.select_one(".result__title")
        snippet_el = result.select_one(".result__snippet")

        title = title_el.get_text(" ", strip=True) if title_el else ""
        snippet = snippet_el.get_text(" ", strip=True) if snippet_el else ""
        link = ""

        if title_el and title_el.find("a"):
            link = title_el.find("a").get("href", "")

        if title and link:
            results.append({
                "title": title,
                "link": link,
                "snippet": snippet,
            })

    return results