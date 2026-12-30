# Pilots or passengers: the shared folder at a glance

Live at [stevepowell99.github.io/pilots-dashboard](https://stevepowell99.github.io/pilots-dashboard/), published by GitHub Pages from `main` on every push.

A single web page that lets anyone, signed in or not, browse the Pilots or passengers group's shared Google Drive folder: its corpora, the questions set on each, the runs that answered them, and the judgements and experiments that compared the runs' reports.

## Where the data comes from

Each time the page opens it reads two things, both live, and it does not keep any copy of either:

- **The folder.** It lists the shared folder through the Drive API, with the browser key in `config.js`. That gives it the Drive id of every folder, Doc, Sheet and file it links to, found by path and name. It leaves out three things:
  - the documents in each corpus folder;
  - the inside of each run folder, since the page links to the folder;
  - `Call recordings`, which the page does not list.
- **The Sheets.** It reads the Corpora index, every corpus's Questions Sheet (the Sheet named `Questions - <corpus>` in the corpus's folder), the Runs register and the Judgements register as CSV through Google's export link, which their sharing ("anyone with the link") allows without signing in.

So whatever is added to the folder or its Sheets shows the next time the page is opened. The page reads the Sheets' columns by name: if a column it needs is renamed, or a Sheet is missing, the page says so at the top rather than showing an empty table.

## The browser key

`config.js` holds a Google API key, visible there by design, as every key used by a web page is:

- **Where it is:** Google Cloud project `causalmap-docs` (hello@causalmap.app), key "pilots-dashboard browser key, Drive read only, referrer-limited".
- **What limits it:** it works only for the Drive API, and only from pages at `https://stevepowell99.github.io` and at `localhost` or `127.0.0.1` on ports 8765 and 8766. Google refuses it from anywhere else. The address allowed is the whole `stevepowell99.github.io` site, since a browser calling the Drive API from another site reports the site without the page's path. It signs nobody in, so it reads only what is already shared with anyone who has the link.
- **If the page moves** to another address, add that address to the key's allowed referrers (Google Cloud console, APIs and services, Credentials), or the page cannot list the folder.
- **If the key is lost or misused**, delete it and make another with the command below, then put its value in `config.js`:

```
gcloud services api-keys create --project=causalmap-docs --display-name="pilots-dashboard browser key, Drive read only, referrer-limited" --api-target=service=drive.googleapis.com --allowed-referrers="https://stevepowell99.github.io/*,http://localhost:8765/*,http://localhost:8766/*,http://127.0.0.1:8765/*,http://127.0.0.1:8766/*"
```

## Running it locally

```
python -m http.server 8765 --directory C:/dev/pilots-dashboard
```

Then open `http://localhost:8765`. The page is plain HTML and JavaScript, with Bootstrap from a CDN; it does not need a build step.

## Notes

- An experiment or strategy Doc can link to its own page as `#/doc/<the Doc's Drive id>`, which keeps working when the Doc is renamed. Every experiment Doc does so.
- The page is marked `noindex`, so search engines leave it out; the group gets the link from the list.
- What each term means (corpus, question, run, judgement, experiment) is defined in plan v2's Definitions section, which the page links to rather than repeating.
