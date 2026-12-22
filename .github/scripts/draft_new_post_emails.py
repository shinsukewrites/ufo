"""Put a DRAFT email in Buttondown for each newly live post.

Reads _site/announce.json (built by Jekyll, so drafts and future-dated posts
are already left out), compares it with .github/emailed-posts.txt, and for
each post not listed there creates a Buttondown draft. It never sends: Jim
reviews the draft in Buttondown and presses Send himself.

Does nothing unless the BUTTONDOWN_API_KEY secret is set.
"""
import json, os, sys, urllib.request, urllib.error

KEY = os.environ.get("BUTTONDOWN_API_KEY", "").strip()
LEDGER = ".github/emailed-posts.txt"

MARK = "<!-- new post, added by the blog -->"
API = "https://api.buttondown.com"

def api(method, path, data=None):
    req = urllib.request.Request(API + path, method=method,
        data=json.dumps(data).encode() if data is not None else None,
        headers={"Authorization": f"Token {KEY}", "Content-Type": "application/json",
                 "X-API-Version": "2026-04-01"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        print("Buttondown said no:", method, path, e.code, e.read().decode()[:500])
        sys.exit(1)

def find_waiting_draft():
    """A draft this job made that Jim hasn't sent yet, so a second post joins it."""
    try:
        res = api("GET", "/v1/emails?status=draft")
    except SystemExit:
        return None
    for e in (res or {}).get("results", []):
        if e.get("status") == "draft" and MARK in (e.get("body") or ""):
            return e
    return None

def check():
    """Test the key without sending anything: list drafts, then make one test draft."""
    if not KEY:
        print("No key set."); sys.exit(1)
    api("GET", "/v1/emails?status=draft")
    print("Key accepted: drafts can be read.")
    api("POST", "/v1/emails", {"subject": "Test from the blog: please delete",
        "body": "This draft checks that the blog can put drafts here. It was never sent. You can delete it.",
        "status": "draft"})
    print("Test draft made (not sent).")

def main():
    posts = json.load(open("_site/announce.json", encoding="utf-8"))
    done = set()
    if os.path.exists(LEDGER):
        done = {l.strip() for l in open(LEDGER, encoding="utf-8") if l.strip() and not l.startswith("#")}
    new = [p for p in posts if p["url"] not in done]
    if not new:
        print("No new posts.")
        return
    if not KEY:
        print("BUTTONDOWN_API_KEY is not set, so no drafts made. New posts:", [p["title"] for p in new])
        return
    for p in reversed(new):  # oldest first
        if p.get("full"):  # a short piece goes in whole, then a link for comments
            section = f"{MARK}\n**{p['title']}**\n\n{p['full']}\n\n[“{p['title']}” on the blog]({p['url']})\n"
        else:
            section = f"{MARK}\n**{p['title']}**\n\n{p['opening']}\n\n[Read “{p['title']}” on the blog]({p['url']})\n"
        waiting = find_waiting_draft()
        if waiting:
            # Add to the draft that is still waiting, after anything Jim has written there.
            api("PATCH", f"/v1/emails/{waiting['id']}", {"body": waiting["body"].rstrip() + "\n\n" + section})
            print("Added to the waiting draft:", p["title"])
        else:
            api("POST", "/v1/emails", {"subject": p["title"], "body": section, "status": "draft"})
            print("Draft made:", p["title"])
        with open(LEDGER, "a", encoding="utf-8") as f:  # noted at once, so a later failure can't repeat it
            f.write(p["url"] + "\n")

check() if os.environ.get('CHECK_ONLY') == 'true' else main()
