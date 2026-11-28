# DEPLOY — fresh-as-duck-cafe (Fresh as Duck Cafe, Yardley PA)

Card t_3e2424a5 · built 2026-11-28 · template v2, 10 pages (7 core + privacy + 404 + thanks), facts-only.

## Live topology (co-host, account project cap)
- GitHub: github.com/gnaritas/fresh-as-duck-cafe (public, no secrets)
- Railway workspace: "Ramon Leon's Projects" (bb7847d9-4d70-4c84-906c-94c0a92e34a1)
- Project (shell): the-plain-bar — id 604a72a9-09eb-4169-920d-e64619651640
  (dead-shell co-host rule 2026-11-25; sibling capitol-locksmith-demo rides same shell)
- Service: fresh-as-duck-cafe — id 9a945b88-23f1-44a8-ae27-cee8259e7934
- Domain: fresh-as-duck-cafe-demo.up.railway.app (created via `railway domain`, renamed via
  `railway domain update 00c6e325-… --domain fresh-as-duck-cafe-demo`; canonical/og/sitemap pinned to -demo, noindex on every page + X-Robots-Tag proven live)
- Node 22 via railway.json (RAILFILE builder, npm install --no-audit --no-fund, start `node server.js`)
- Secrets: BREVO_API_KEY (xkeysib…, sha256[:16] cffe2fd403422f54 — == working sibling fuego-de-brasa var == local secret file slice)
- First deploy 213e6407-b44c-41b4-9735-582ca1fab09a — status SUCCESS; 16/16 served files sha256 == local (close-out re-proof 2026-11-28)

## Form path
POST /contact → server.js → Brevo v3 HTTP API (htmlContent/textContent) → jarvis+websites@onsmalltalk.com
(subject line carries "Fresh as Duck Cafe website message from …"). 303 → /thanks. No SMTP.
Fail-closed: 400 name/message guard, 502 relay failure, MAILERR auth guard.
Relay proven live: runtime log `MAILSENT 201 <202611281920.79088056838@smtp-relay.mailin.fr>`.

## Regenerate + deploy
```
python3 build_pages.py && python3 make_og.py
python3 /Users/rleon/sites/_verify.py public https://fresh-as-duck-cafe-demo.up.railway.app
railway up -d -y -s fresh-as-duck-cafe   # from repo dir, project linked to the-plain-bar
```

## Notes
- Owners Doug Phillips + Melanie Rivera (first-time operators), press: phillyburbs.com Courier Times 2026-10-23
  (address/phone/owners/planned hours) + cumberlink/Yahoo (menu/space) + whatnow.com (opening window Nov 30–Dec 1,
  target via owners' Instagram @freshasduckcafe) + own FB Page (intro "Scratch Kitchen", email + phone self-published).
- Hours on site = PLANNED-only copy (press-stated Sun & Tue–Sat 8 a.m.–4 p.m., closed Mon; explicitly labeled planned).
- Menu items = only press/own-Instagram-announced teasers, flagged as announced-so-far; zero invented prices.
- Mural tribute by local artist Jaileen Nieves (press) on /story.
- Owner-held pre-launch domains: freshasduckcafe.com (Wix connectyourdomain 404 shell, wixdns NS) +
  freshasduck.com (Squarespace "account expired" 301→404). Pitch angle: point a real site at the name they already hold.
  If the owner launches their own site mid-ladder, HAS-SITE kill guard = brand-title AND Yardley-NAP body, no-redirect.
- Map embed keyless eager (no lazy — full-page capture rule). Pixel: GET /open?t=<token> 43B gif.
- Pilot arm v6 (sha256(slug)%2=0), founder bundle $249 + $39/mo care line quoted.
