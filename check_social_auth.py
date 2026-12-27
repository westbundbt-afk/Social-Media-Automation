"""Read-only checks for publisher credentials. Never emit an access token."""
import requests
from publish_social import (
    facebook_page_token, GRAPH_BASE, FB_PAGE_ID, META_ACCESS_TOKEN,
    THREADS_ACCESS_TOKEN, THREADS_USER_ID, IG_USER_ID,
)

def get_json(base, path, token, params=None):
    if not token:
        return {}
    try:
        response = requests.get(f"{base}/{path}", headers={"Authorization": f"Bearer {token}"},
                                params=params or {}, timeout=30)
        data = response.json()
        if not response.ok or "error" in data:
            error = data.get("error", {})
            print(f"Read-only request failed (HTTP {response.status_code}, API code {error.get('code', 'unknown')}).")
            return {}
        return data
    except Exception:
        print("Read-only request failed.")
        return {}

def main():
    page = facebook_page_token()
    fb_ok = bool(page) and str(get_json(GRAPH_BASE, "me", page, {"fields": "id"}).get("id")) == str(FB_PAGE_ID)
    print("Facebook Page identity:", "PASS" if fb_ok else "FAIL")
    ig = get_json(GRAPH_BASE, IG_USER_ID, META_ACCESS_TOKEN, {"fields": "id"}) if IG_USER_ID else {}
    ig_ok = bool(IG_USER_ID) and str(ig.get("id")) == str(IG_USER_ID)
    print("Instagram account read:", "PASS" if ig_ok else "FAIL")
    threads_base = "https://graph.threads.net/v1.0"
    thread = get_json(threads_base, "me", THREADS_ACCESS_TOKEN, {"fields": "id"})
    threads_ok = bool(THREADS_USER_ID) and str(thread.get("id")) == str(THREADS_USER_ID)
    print("Threads account identity:", "PASS" if threads_ok else "FAIL")
    if threads_ok:
        limit = get_json(threads_base, "me/threads_publishing_limit", THREADS_ACCESS_TOKEN,
                         {"fields": "quota_usage,config"})
        print("Threads publishing quota:", "PASS" if "data" in limit else "UNVERIFIED")
    print("No posts were created. Identity checks do not prove write permissions.")
    return 0 if fb_ok and ig_ok and threads_ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
