# Pilots or passengers: the shared folder at a glance

A single web page that lets anyone, signed in or not, browse the Pilots or passengers group's shared Google Drive folder: its corpora, the questions set on each, the runs that answered them, and the judgements and experiments that compared the runs' reports.

## Where the data comes from

- **The Sheets, read live.** Each time the page opens it reads the Corpora index, every corpus's Questions Sheet, the Runs register and the Judgements register as CSV through Google's export link. Their sharing ("anyone with the link") allows this without signing in. The page does not keep any copy of their rows, so it shows whatever the Sheets say at that moment.
- **The Drive links, from `ids.js`.** The CSV export drops the links in linked cells, so the page finds each folder, Doc and file by its path in `ids.js`. `make_ids.py` writes that file from Drive, read only. Until `make_ids.py` is run again, a new run or judgement is listed without its link. A new corpus, or an approach or experiment that has only a Doc, does not appear at all, because the page finds Questions Sheets and Docs through `ids.js`. The page says when `ids.js` was written.
- **The diagram** comes from the PNG in the shared folder, so the page shows whatever version is there now.

The page reads the Sheets' columns by name. If a column it needs is renamed, the page names the missing column at the top rather than showing an empty table.

## Updating the links

```
python make_ids.py
```

Run it after runs, judgements, experiments or corpora are added. It needs causalmap-google's Google sign-in (`C:/dev/causalmap-google`, `gauth.creds`). Commit and push the new `ids.js`.

`ids.js` leaves out three things:
- the documents in each corpus folder;
- the contents of each run folder, since the page links to the folder;
- `Call recordings`, which the page does not list.

## Running it locally

```
python -m http.server 8765 --directory C:/dev/pilots-dashboard
```

Then open `http://localhost:8765`. The page is plain HTML and JavaScript, with Bootstrap from a CDN; it does not need a build step.

## Notes

- The page is marked `noindex`, so search engines leave it out; the group gets the link from the list.
- What each term means (corpus, question, run, judgement, experiment) is defined in plan v2's Definitions section, which the page links to rather than repeating.
