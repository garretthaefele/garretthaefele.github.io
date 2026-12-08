# garretthaefele.com — portfolio site

Plain HTML/CSS, no framework. Hosted free on GitHub Pages under your own domain.

## Publish it (about 30 minutes, once)

1. **Buy the domain.** Any registrar works (Cloudflare, Porkbun, Namecheap, Squarespace Domains). If garretthaefele.com is taken, pick another and change the one line in `CNAME` to match.
2. **Create the repo.** On GitHub, create a public repository named exactly `garretthaefele.github.io`.
3. **Upload the files.** In the new repo: *Add file → Upload files*, then drag in everything in this folder (keep the `img`, `files` and `demo` folders). Commit.
4. **Turn on Pages.** Repo *Settings → Pages*: Source = *Deploy from a branch*, Branch = `main`, folder = `/ (root)`. Under *Custom domain* enter `garretthaefele.com` and save.
5. **Point the domain at GitHub.** At your registrar's DNS settings add:

   | Type | Name | Value |
   |---|---|---|
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | CNAME | www | garretthaefele.github.io |

6. **Wait, then lock it.** DNS usually takes 15 minutes to a few hours. When GitHub shows the domain as verified, tick *Enforce HTTPS*.

Reference: GitHub Docs, "Managing a custom domain for your GitHub Pages site".

## Also push the three project repos

The project pages link to `github.com/garretthaefele/contract-to-cash`, `/variance-engine` and `/headcount-reconciler`. Create those three repos and upload the contents of each project zip so the links work.

## Add a project

1. Add an entry to `PROJECTS` in `build_site.py` (newest first).
2. Put screenshots in `img/` and downloads in `files/`.
3. Run `python build_site.py`, then upload the changed files.

## Add a walkthrough video

Record it in Loom, copy the embed code (Share → Embed), and paste it on the project page under the stats block.
