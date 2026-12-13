# PRODUCT

## What this is

Personal site for **Elias Chakroun** (handle `yushi` / `yushi_61`), a computer
engineering student in Casablanca, Morocco, moving from web development into
cybersecurity (DFIR, web exploitation, security tooling).

One page, one job: in under thirty seconds a recruiter or a fellow engineer
understands what he builds, sees proof (real repositories), and can contact him
or download the CV.

## Audience

1. Recruiters and hiring managers screening for internships / junior security
   engineering roles.
2. Engineers and CTF people who arrive from a repository, talk, or a link in a
   CV.
3. Secondary: university staff and competition organisers verifying claims.

## Success criteria

- The headline states the specialisation without jargon.
- Every featured project links to real, public source.
- Contact and CV are reachable in one click from any scroll position.
- Page loads fast on a phone over mobile data, works without JavaScript, and
  reads correctly at 320 px wide.

## Content truth

All claims come from the owner's CV (`Elias_Chakroun_CV_2026.pdf`), his Codeberg
and GitHub repositories, and his own project notes. No invented metrics, no
invented employers, no invented certifications. Project copy is stored in
`src/content.py` so it can be corrected in one place.

## Explicitly not included

- No blog, no CMS, no analytics, no cookie banner, no newsletter.
- No backend: the site is generated to static HTML by Python and served as
  files.
- No dark-pattern "hire me" popups.
- No phone number on the page.

## Tech

Python 3.12 generator (`build.py` + Jinja2 templates + hand-written CSS) that
emits `public/`: HTML, CSS, JS, fonts, sitemap, robots. Deployed to Codeberg
Pages from the `pages` branch; GitHub is a mirror only.
