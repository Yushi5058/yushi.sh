# Hosting, domains and DNS

Prices and free tiers move. Everything below was checked on **13 December
2026** — re-check before paying.

## Where it runs today

**Codeberg Pages** (git-pages), published by Forgejo Actions.

- URL: <https://yushi_61.codeberg.page/yushi.sh/>
- Deploy, primary path: push to `main` → `.forgejo/workflows/ci.yml` builds
  `public/` and uploads it with
  [`git-pages/action@v2`](https://codeberg.org/git-pages/action). No token to
  manage: the action uses the workflow's own `forge.token`.
- Deploy, fallback that always works: `scripts/deploy-pages.sh` builds locally
  and force-pushes the output to a `pages` branch, which git-pages publishes.
  Use it when the hosted runners are queued for hours, which is normal:
  Codeberg describes its hosted Actions as a limited service and points people
  at Woodpecker for anything heavier.

Why it wins for now: free, no ads, no telemetry, FLOSS host, and the site is a
single directory of static files, which is exactly the shape git-pages serves
best.

One caveat: Codeberg is a non-profit for Free Software. A personal portfolio
belongs there; a commercial product site would not.

A second caveat: crawlers only read `robots.txt` and `sitemap.xml` at the host
root, so at `/yushi.sh/robots.txt` they are informational rather than
authoritative. Use Codeberg Pages search settings or submit
`https://yushi_61.codeberg.page/yushi.sh/sitemap.xml` manually in Google Search
Console. Both files become effective the moment the site moves to `yushi.sh/`.

## Domain: `yushi.sh`

`.sh` is Saint Helena, and doubles as **shell**. For a Linux/security profile
it is the most honest TLD available, and it matches the terminal `~` mark on
the page.

| Registrar | `.sh` first year | Renewal | Notes |
| --- | --- | --- | --- |
| Porkbun | ≈ $31 | ≈ $47 | free WHOIS privacy, free DNS, good API |
| Cloudflare Registrar | at-cost | at-cost | no markup, but no first-year discount |
| Namecheap | ≈ $34 | ≈ $47 | frequent transfer promos |

Budget honestly: renewals are the real price, roughly **$45/year** for `.sh`.

### Cheaper or free alternatives that still read "security"

| Domain | Rough cost | Why it fits |
| --- | --- | --- |
| `yushi.dev` | $12–15/yr | `.dev` forces HTTPS — a nice signal |
| `yushi.cc` | $8–12/yr | short, neutral |
| `yushi.cyou` | $4–6/yr | cheapest readable option |
| `yushi.me` | $10–20/yr first year | personal, familiar to recruiters |
| `yushi.net` | $12–15/yr | conventional fallback if `.sh` is taken |
| `yushi.is-a.dev` | free | developer subdomain via a PR to `is-a-dev/register` |
| `yushi.duckdns.org` | free | dynamic-DNS subdomain, good for a lab/VPS |
| `yushi.eu.org` | free | free `eu.org` subdomain, manual approval, slow |

**Student trick worth checking first:** the GitHub Student Developer Pack
includes free domain offers (Namecheap `.me` for a year, `.tech` for a year,
plus credits). If the student status is still active, that is a free year of a
real TLD — put `yushi.sh` on hold and use the free one as a stopgap.

### Free email on the domain

- **Cloudflare Email Routing** — free, forwards `hello@yushi.sh` to the existing
  Gmail/Proton inbox, no mailbox to maintain.
- **Proton Mail custom domain** — paid (~$5/month), keeps the privacy story
  intact if a domain mailbox is needed later.

Keep the two current addresses on the page until a domain mailbox actually
exists.

## Attaching `yushi.sh` to Codeberg Pages

Four records, then one workflow edit.

1. **Point DNS at Codeberg Pages.** Use a CNAME for `www` and an ALIAS
   (or flattened CNAME) for the apex:

   | Name | Type | Value |
   | --- | --- | --- |
   | `www` | CNAME | `codeberg.page.` |
   | `@` | ALIAS | `codeberg.page` |

   If the provider refuses ALIAS, use the A/AAAA pair Codeberg publishes
   (`217.197.84.141`, `2a0a:4580:103f:c0de::2`) and watch their changelog —
   those IPs can change.

2. **Authorise the repository for the domain** (this replaces the old
   `.domains` file, which git-pages no longer needs):

   | Name | Type | Value |
   | --- | --- | --- |
   | `_git-pages-forge-allowlist` | TXT | `https://codeberg.org/yushi_61/yushi.sh.git` |
   | `_git-pages-forge-allowlist.www` | TXT | `https://codeberg.org/yushi_61/yushi.sh.git` |

   Suffix differs by deploy method: `_git-pages-repository` for a webhook,
   `_git-pages-forge-allowlist` for Forgejo Actions. Use the allowlist one here.

3. **Tell the action the new site URL** in `.forgejo/workflows/deploy.yml`:

   ```yaml
   with:
     site: https://yushi.sh/
     server: codeberg.page   # required the first time, breaks the TLS chicken-and-egg
     token: ${{ forge.token }}
     source: public/
   ```

4. **Update the canonical URL in the content** so `<link rel="canonical">`,
   the Open Graph tags, `sitemap.xml` and `robots.txt` stop pointing at the
   `codeberg.page` address: set `SITE["url"]` in `src/content.py` to
   `https://yushi.sh/`. `build.py` and the templates read that one value.

5. **Pick the canonical host** and redirect the other one with a `_redirects`
   file at the site root:

   ```
   //www.yushi.sh/* https://yushi.sh/:splat 302!
   ```

   Deploy both hosts (two actions) if both must answer.

If certificates fail: check for a `CAA` record and allow Let's Encrypt, per the
[Codeberg custom-domain docs](https://docs.codeberg.org/codeberg-pages/using-custom-domain/).

## Fallback hosts, if Codeberg Pages ever gets in the way

| Host | Free tier shape | Deploy from | Good for |
| --- | --- | --- | --- |
| **Cloudflare Pages** | generous requests/bandwidth, ~500 builds/month | git repo or `wrangler` | easiest custom domain + DNS in one place |
| **GitHub Pages** | 1 GB site, ~100 GB/month soft | Actions | what the old site used |
| **Netlify** | ~100 GB/month, build minutes | git or CLI drag-drop | zero-config previews |
| **Vercel Hobby** | personal projects, ~100 GB/month | git or CLI | fastest rollbacks |

All four accept the same `public/` output, so switching is a build-step change,
not a rewrite: `python build.py` then upload `public/`.

### Self-hosted, if the VPS route is wanted later

Oracle Cloud **Always Free** still gives an Ampere A1 instance (up to 4 OCPU /
24 GB RAM) plus small AMD micro instances, free indefinitely. Put Caddy in
front of `public/` and TLS is automatic:

```caddy
yushi.sh {
    root * /srv/yushi.sh/public
    file_server
    encode zstd gzip
}
```

Upside: full control, real HTTP headers, a server to harden and monitor —
useful material for the security story. Downside: patching, backups, and a
public attack surface that now belongs to the site owner. Not worth it for a
one-page static file; worth it once there is a lab or demo apps to host.

## Recommendation

1. Ship now on Codeberg Pages, no domain, zero cost.
2. Watch for the GitHub Student Pack domain; take the free year if available.
3. Buy `yushi.sh` when the budget allows (~$31 first year, ~$45 after) and
   attach it with the four DNS records above.
4. Add free Cloudflare Email Routing for `hello@yushi.sh` at the same time.
5. Keep Cloudflare Pages configured as a cold standby with the same output
   directory — a five-minute failover if Codeberg Pages has an outage during a
   job search.
