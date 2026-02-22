# wiki_private.py

from mediawiki import MediaWiki

API_URL = "http://10.3.17.189:8080/api.php"
USERNAME = "admin"
PASSWORD = "kXHHMyDOxl8Wlz3kxD06"

wikitest = MediaWiki(url=API_URL)
wikitest.login(username=USERNAME, password=PASSWORD)
print("✅ Logged in")

def get_all_titles(limit=500):
    params = {
        "action": "query",
        "list": "allpages",
        "aplimit": str(limit),
        "format": "json"
    }
    r = wikitest.wiki_request(params)
    titles = [p["title"] for p in r["query"]["allpages"]]
    return titles
titles = get_all_titles()
print("✅ Total pages:", len(titles))
print(titles)

def get_wikitext(title: str) -> str:
    params = {
        "action": "query",
        "prop": "revisions",
        "rvprop": "content",
        "rvslots": "main",
        "format": "json",
        "titles": title
    }
    r = wikitest.wiki_request(params)
    page = next(iter(r["query"]["pages"].values()))
    revs = page.get("revisions", [])
    if not revs:
        return ""
    return revs[0]["slots"]["main"]["*"]

text = get_wikitext("Patient:Patient001")
print("\n--- Patient:Patient001 wikitext ---\n")
print(text)