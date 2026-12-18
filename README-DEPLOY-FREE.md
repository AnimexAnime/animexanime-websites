# ANiMExANiME Websites — Free Deploy Plan (no domain purchase)

Built Dec 18, 2026. Four separate static sites, ready to upload as-is:
- `merch/index.html` — ANiMExANiME Universe (no TECH), store coming-soon, nothing for sale yet
- `developer/index.html` — ANiMExANiME Universe TECH, 7 GitHub projects
- `music/index.html` — ANiMExANiME Universe Music, 5 Suno genre albums separate + YouTube
- `services/index.html` — Network Security / IT / AI services, no private email shown
- `shared/hero.jpg` — clean mystery hero (no face). Keep folder structure when uploading, or copy hero into each site and fix the `../shared/` path.

## Free routes (assign one host per site)
1. Developer → GitHub Pages (`animexanime.github.io` style) then apply for `animexanime.is-a.dev`.
   - is-a.dev rules checked Dec 18: personal/non-commercial developer portfolio only, complete site first, GitHub PR with `domains/animexanime.json`, owner username AnimexAnime, no email in file, maintainer review. AI-generated PRs may be closed — ANiME should submit/fill the PR template himself (agent can prepare the JSON + screenshot).
   - Do NOT use is-a.dev for merch/services (commercial = prohibited).
2. Music → Cloudflare Pages free (`*.pages.dev`), upload `music/` + hero.
3. Merch landing → Netlify free (`*.netlify.app`) until Fourthwall store is live; then point merch page/button to Fourthwall shop URL.
4. Services → Vercel free (`*.vercel.app`) or Netlify. eu.org (`animexanime.eu.org`) is free but manual approval and non-commercial-leaning — only use if eligibility confirmed; do not rely on it for paid services.

## Blockers to go live (need ANiME / browser agent)
- No GitHub/Cloudflare/Netlify/Vercel/Fourthwall sign-in available to this subagent (`gh auth status`: not logged in). Parent browser agent must sign in with ANiME's accounts, create projects, drag-upload each folder, and return the live `*.pages.dev` / `*.netlify.app` / `*.vercel.app` / GitHub Pages URLs.
- is-a.dev: needs live developer site URL + screenshot + PR from ANiME's GitHub.
- Contact form: add free form (e.g. host's form feature) once host chosen; never publish private email.
- Verify each live page: no real name (except none used here), no face, no private email, links work.

## Rules kept
Free only, no domain bought. Brand ANiMExANiME Universe TECH; merch without TECH. No false claims: merch = coming soon, music = Suno links only (YouTube uploads pending rights), services = offerings + GitHub proof, no invented clients/metrics.
