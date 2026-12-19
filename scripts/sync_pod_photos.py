"""Sync todo comment images from the Kisumallow Simple Outcome pod into photo/."""
import json
import os
import sys
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PHOTO_ROOT = REPO_ROOT / "photo"
POD_ID = "f13cecb0-edc4-4de5-b531-2bc7a7d307dc"
TODO_MCP_URL = "https://simpleoutcome.dev/api/mcp/todo"

CARD_FOLDER: dict[str, str] = {
    "Finalise Luna character style": "models/luna",
    "Finalise Marshy character style": "models/marshy",
    "Finalise Timmie character style": "models/timmie",
    "Christmas artwork: trio designs": "themes/christmas",
    "Brand logo pendant designs": "accessories",
}


def folder_for(card_title: str) -> str:
    if card_title in CARD_FOLDER:
        return CARD_FOLDER[card_title]
    if "Luna" in card_title:
        return "models/luna"
    if "Marshy" in card_title:
        return "models/marshy"
    if "Timmie" in card_title:
        return "models/timmie"
    if "Christmas" in card_title:
        return "themes/christmas"
    if "pendant" in card_title.lower() or "logo" in card_title.lower():
        return "accessories"
    return "misc"


def mcp_call(api_key: str, name: str, arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }
    req = urllib.request.Request(
        TODO_MCP_URL,
        data=json.dumps(payload).encode(),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as response:
        outer = json.loads(response.read().decode())
    return json.loads(outer["result"]["content"][0]["text"])


def download_url(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "cat-shop-sync"})
    with urllib.request.urlopen(req, timeout=120) as response:
        return response.read()


def main() -> int:
    api_key = os.environ.get("SIMPLEOUTCOME_API_KEY")
    if not api_key:
        print("Set SIMPLEOUTCOME_API_KEY", file=sys.stderr)
        return 1

    listed = mcp_call(api_key, "list_todo_pod_images", {"podId": POD_ID})
    images = listed["images"]
    paths = [img["storagePath"] for img in images]
    signed_by_path: dict[str, str] = {}

    for offset in range(0, len(paths), 50):
        chunk = paths[offset : offset + 50]
        resolved = mcp_call(
            api_key,
            "resolve_pod_storage_urls",
            {"podId": POD_ID, "storagePaths": chunk},
        )
        signed_by_path.update(
            {item["path"]: item["signedUrl"] for item in resolved["items"]}
        )

    for img in images:
        storage_path = img["storagePath"]
        signed_url = signed_by_path.get(storage_path)
        if not signed_url:
            print(f"missing signed URL: {storage_path}", file=sys.stderr)
            return 1
        rel = folder_for(img["cardTitle"])
        dest_dir = PHOTO_ROOT / rel
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / img["fileName"]
        dest.write_bytes(download_url(signed_url))
        print(f"wrote {dest.relative_to(REPO_ROOT)} ({dest.stat().st_size} bytes)")

    print(f"synced {len(images)} images")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())