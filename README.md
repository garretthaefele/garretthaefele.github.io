# garretthaefele.com — portfolio site

Plain HTML and CSS, no framework. Hosted free on GitHub Pages at **garretthaefele.com** (domain registered at Cloudflare).

All projects use synthetic data for fictional companies.

## What's here

| Path | What it is |
|---|---|
| `index.html` | Home page: hero, My view of FP&A, how I use AI, models and tools, about |
| `contract-to-cash.html`, `marketing-guardrails.html`, `variance-engine.html`, `headcount-reconciler.html` | Case studies (Situation, Task, Action, Result) |
| `demo/` | Live demos: one folder per project |
| `img/` | Screenshots used on the pages |
| `files/` | Downloads (sample invoice, AR ledger, flux report, models) |
| `style.css` | Shared styles |
| `CNAME` | The custom domain (GitHub manages this file) |

## Update the site

1. Make the change (or get the updated files).
2. In this repo: **Add file → Upload files**, drag in the changed files, keeping their folders (`img/`, `files/`, `demo/<project>/`).
3. **Commit changes.** The site updates in a minute or two.

GitHub's web upload takes fewer than 100 files at a time; upload big folders separately.

## Add a project

1. Add an entry to `PROJECTS` in `build_site.py`, with its category (AI, Business Partnering, Corporate FP&A, FP&A Systems) and tags.
2. Put screenshots in `img/`, downloads in `files/`, and any live demo in `demo/<project>/`.
3. Run `python build_site.py`, then upload `index.html`, the new page and the new files.

## Domain settings (for reference)

Cloudflare DNS, proxy off (grey cloud):

| Type | Name | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | garretthaefele.github.io |

GitHub: Settings → Pages → Custom domain = `garretthaefele.com`, **Enforce HTTPS** on.
