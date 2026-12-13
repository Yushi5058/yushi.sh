# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Python 3.12 + Jinja2 generator (`build.py`), hand-written CSS and ~2 KB of JS,
static output in `public/`, served by Codeberg Pages with GitHub as a mirror.
Chosen deliberately: Python is the owner's working language, the output needs
no runtime, and any host that serves files can take over tomorrow.

## Users

1. **Recruiters and hiring managers**, screening for internships or junior
   security-engineering roles, on a phone between other tasks.
2. **Engineers and CTF players**, arriving from a repository, a CV link or a
   chat message, who care whether the code is real.
3. **Secondary:** university staff and competition organisers verifying claims.

## Product Purpose

One page that answers four questions in under thirty seconds: who is this, what
does he build, can I read the code, how do I reach him. Success is a CV download
or an email from a recruiter, and a repository visit from a peer.

## Positioning

Proof-first and privacy-first. Every claim links to source a reader can open,
and the page itself demonstrates the security posture it claims: no trackers,
no third-party requests, a sanitized CV, one contact address, no phone number.
A neighbouring portfolio can copy the layout but not the receipts.

## Operating Context

Read on a phone over mobile data, usually from a link in a CV, a message or a
profile. Also opened on a laptop next to a repository, and sometimes printed
for an interview folder. Evaluated in seconds by someone who has twenty other
tabs open.

## Capabilities and Constraints

- Static files only. No backend, no database, no build server, no CMS.
- Must work from a sub-path (`/yushi.sh/`) and later from a custom domain.
- Must be complete without JavaScript.
- One contact address, no phone number anywhere, country instead of city, CV
  metadata stripped.
- Private repositories are named without links rather than linked to 404s.
- Deploy runs on Codeberg only: Forgejo Actions when hosted runners are
  available, `scripts/deploy-pages.sh` when they are queued.
- Explicitly out of scope: blog, analytics, newsletter, cookie banner, chat
  widget, "hire me" modal.

## Brand Commitments

- Public identity is the handle **Yushi** / `yushi_61`. The legal name is not
  published on the page or in the repository; it sits behind the LinkedIn link,
  where a reader has chosen to look for it.
- Voice: direct, technical, no superlatives, no marketing verbs.
- Blue blizzard `#ace5ee` is the committed accent; there is no second hue.

## Evidence on Hand

- `src/assets/cv.pdf`: real CV, phone removed, PDF metadata cleared.
- Public repositories: `codeberg.org/yushi_61`, `github.com/Yushi5058`.
- Internship, mentoring, competition and certification facts from the owner's
  own CV and repository history. No invented metrics, employers or dates.
- `docs/HOSTING.md`: domain and host research with checked prices.

## Product Principles

1. Every claim links to something a reader can open and judge.
2. Privacy is shown, not stated: nothing loads from a third party, nothing is
   measured, nothing about the visitor is stored.
3. Fast on a phone over mobile data. Text first, no image weight above the fold.
4. If a fact cannot be verified, it does not ship.
