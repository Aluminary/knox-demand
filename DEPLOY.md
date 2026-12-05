# Cloudflare Deploy Runbook — Knox Demand

## Status: READY TO DEPLOY (blocked only by an invalid API token)

Everything is built and pushed to `github.com/Aluminary/knox-demand` (main).
The only thing stopping a live Cloudflare Pages deploy is that the stored
Cloudflare API token (`cfk_...`) is **invalid/expired** — Cloudflare returns
`9109 Invalid access token`, NOT a rate limit. An earlier misdiagnosis treated
it as rate-limit and caused a retry loop; that was the error.

## What is ready (verified)
- 694+ pages: original content, matching photos, meta/OG/schema.
- `content/privacy.html` added (fixes `/privacy` 404).
- Sitemap 699 entries.
- Pushed to Aluminary `main` at `b76cfdff` (email fix + privacy page).
- Deploy script `_deploy_pages.py` reads `CF_API_KEY` / `CF_EMAIL` from env
  (no secret committed). Correct email: `nathan.saunders2005@gmail.com`.

## How to deploy — pick ONE (no code changes needed)

### Option A — GitHub auto-deploy (best: zero credentials, deploys on every push)
1. Cloudflare dashboard → Workers & Pages → Create → Pages → **Connect to Git**.
2. Repo: `Aluminary/knox-demand`, branch `main`.
3. Build command: *(leave blank)*  Output dir: `content`
4. Save. Every future `git push` deploys automatically.

### Option B — fresh API token + one command
1. Cloudflare dashboard → My Profile → API Tokens → Create Token →
   **Cloudflare Pages:Edit** (and Account read).
2. Export and run:
   ```
   export CLOUDFLARE_API_TOKEN='<new token>'
   node_modules/.bin/wrangler pages deploy content \
     --project-name=knox-demand --branch=main
   ```
   Or use the env-var script:
   ```
   CF_API_KEY='<new token>' CF_EMAIL='nathan.saunders2005@gmail.com' \
     python3 _deploy_pages.py
   ```

## Why the old token fails
- `wrangler whoami` → `Invalid access token [code: 9109]`.
- `GET /accounts` → `403 ... 9109 Invalid access token`.
- A token that merely got rate-limited returns `10429`, not `9109`.
- The `cfk_...` string is a legacy/global-key style value, not a scoped
  API token, and it is no longer valid.

## Notes / pitfalls
- Never commit the token. `_deploy_pages.py` uses `os.environ` only.
- Don't loop-retry on 9109 — it will never succeed; it needs a NEW token.
- Do not redeploy repeatedly in a tight loop; Cloudflare will 429 you.
- The live `knox-demand.nathan-saunders2005.workers.dev` still serves the
  OLD build until a deploy runs.