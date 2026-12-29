"""Write ids.js: the Drive ids of what the dashboard links to in the Pilots or passengers shared folder, read from Drive (read only).

The Sheets themselves are read live by the page; their CSV loses the links in linked cells, so the page finds each folder,
Doc and file here by its path. Rerun after anything is added that the page finds through Drive (README.md, "Where the data
comes from"), then commit and push ids.js.

Left out: the .txt documents in each corpus folder, the contents of each run folder (the page links to the folder), and
Call recordings, which the dashboard does not list.

python make_ids.py            needs causalmap-google's Google sign-in (C:/dev/causalmap-google, gauth.creds)
"""
import datetime, json, sys
from pathlib import Path

sys.path.insert(0, "C:/dev/causalmap-google")
from googleapiclient.discovery import build
from gauth import creds

ROOT = "1hRI6F1GCJiF6W_T-zgla8kmUcZG09ne-"  # Pilots or passengers - shared
SKIP = {"Call recordings"}
KIND = {"application/vnd.google-apps.folder": "folder", "application/vnd.google-apps.document": "doc",
        "application/vnd.google-apps.spreadsheet": "sheet"}
svc = build("drive", "v3", credentials=creds(), cache_discovery=False)


def children(parent: str) -> list[dict]:
    out, token = [], None
    while True:
        res = svc.files().list(q=f"'{parent}' in parents and trashed = false", fields="nextPageToken, files(id,name,mimeType)",
                               pageSize=1000, pageToken=token).execute()
        out += res.get("files", [])
        token = res.get("nextPageToken")
        if not token:
            return out


def walk(parent: str, path: list[str], items: list) -> None:
    for f in sorted(children(parent), key=lambda f: f["name"]):
        kind = KIND.get(f["mimeType"], "file")
        p = path + [f["name"]]
        if (not path and f["name"] in SKIP) or f["name"] == "desktop.ini":
            continue
        if path[:1] == ["Corpora"] and len(path) == 2 and f["name"].endswith(".txt"):
            continue  # the corpus documents themselves
        items.append({"path": "/".join(p), "id": f["id"], "kind": kind})
        if kind == "folder" and not (path[:1] == ["Runs"] and len(path) == 3):  # a run folder: link to it, do not list it
            walk(f["id"], p, items)


items: list = []
walk(ROOT, [], items)
out = {"generated": datetime.datetime.now().astimezone().isoformat(timespec="minutes"), "root": ROOT, "items": items}
dest = Path(__file__).resolve().parent / "ids.js"
dest.write_text("// Written by make_ids.py; do not edit by hand.\nwindow.PILOTS_IDS = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n",
                encoding="utf-8")
counts = {}
for i in items:
    counts[i["kind"]] = counts.get(i["kind"], 0) + 1
print(f"wrote {dest.name}: {len(items)} items {counts}")
runs = [i for i in items if i["path"].startswith("Runs/") and i["path"].count("/") == 3 and i["kind"] == "folder"]
print(f"run folders: {len(runs)}")
