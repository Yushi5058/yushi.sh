"""Single source of truth for everything rendered on the site.

Edit this file to change the site. Copy lives here, not in templates, so facts
can be corrected in one place. Nothing here is generated.
"""

from __future__ import annotations

from dataclasses import dataclass

SITE = {
    "name": "Elias Chakroun",
    "handle": "yushi",
    "domain": "yushi.sh",
    "url": "https://yushi_61.codeberg.page/yushi.sh/",
    "title": "Elias Chakroun | cybersecurity engineering, Python tooling",
    "description": (
        "Computer engineering student in Casablanca building defensive security "
        "tooling in Python: phishing analysis, secret-leak prevention, and the "
        "automation that shortens incident response."
    ),
    "location": "Morocco",
    "timezone": "UTC+1",
    # One contact address only: every extra address on a public page is another
    # vector to scrape, cross-reference and spam.
    "email_primary": "yushi_61@proton.me",
    "codeberg": "https://codeberg.org/yushi_61",
    "github": "https://github.com/Yushi5058",
    "discord": "yushi_61",
    "linkedin": "https://www.linkedin.com/in/eliaschakroun/",
    "cv": "cv.pdf",
    "year": 2026,
}

# ``headline_html`` and ``summary`` are rendered with |safe because they carry
# the <em> and <code> markup used in the design. They are author-controlled
# strings in this file: never wire them to external or user input.
HERO = {
    "headline_html": (
        'Computer engineering student building <em>defensive</em> security '
        "tooling in Python."
    ),
    "lede": (
        "I analyse phishing artefacts, stop secrets from leaking into screen "
        "shares, and automate the dull parts of incident response. Most of what "
        "follows started as a problem I hit myself."
    ),
}

READOUT = (
    ("role", "computer engineering student"),
    ("school", "EMSI Casablanca"),
    ("focus", "security · python · linux"),
    ("status", "open to internships"),
)


@dataclass(frozen=True)
class Link:
    label: str
    href: str
    note: str = ""


@dataclass(frozen=True)
class Project:
    slug: str
    title: str
    kicker: str
    summary: str
    stack: tuple[str, ...]
    links: tuple[Link, ...]
    context: str = ""


PROJECTS: tuple[Project, ...] = (
    Project(
        slug="fakefinder",
        title="FakeFinder",
        kicker="Phishing triage for .eml artefacts",
        summary=(
            "Django platform that scores uploaded email files through three "
            "layers: cryptographic signature matching for known campaigns, "
            "trusted-domain allowlists maintained from the admin panel, and a "
            "Random Forest over TF-IDF plus header structure for everything "
            "unseen. Returns LOW / MEDIUM / HIGH with the extracted indicators."
        ),
        stack=("Python", "Django", "scikit-learn", "SQL"),
        context="End-of-year project · defended June 2026",
        links=(Link("code", "https://codeberg.org/yushi_61/FakeFinder"),),
    ),
    Project(
        slug="soteria",
        title="Soteria",
        kicker="Stopping screen-share leaks",
        summary=(
            "Firefox and Chromium extension that masks secrets and identity "
            "signals in the live DOM before they reach a call or a recording. "
            "Matching runs in Rust compiled to WASM, using Aho-Corasick plus "
            "regex sets, and a debounced MutationObserver keeps full-page "
            "rescans off the critical path. Same value, same mask, for the "
            "whole session."
        ),
        stack=("TypeScript", "Rust → WASM", "Manifest V3"),
        links=(Link("code", "https://codeberg.org/yushi_61/soteria"),),
    ),
    Project(
        slug="morgana",
        title="Morgana",
        kicker="Zero-knowledge credential vault",
        summary=(
            "Desktop vault where only ciphertext reaches disk: an Argon2id KEK "
            "wraps a random DEK, every entry is sealed with AES-256-GCM and "
            "bound to its own identifier as AAD. The offline auditor ranks weak "
            "and reused passwords with a Random Forest trained on labels from "
            "real hashcat cracking runs."
        ),
        stack=("Java 21", "JavaFX", "SQLite", "Weka"),
        links=(Link("code", "https://github.com/Knizmo/morgana"),),
    ),
    Project(
        slug="aevum",
        title="aevum",
        kicker="Planning engine that never phones home",
        summary=(
            "Local-only decision support for work that has to be scheduled under "
            "uncertainty: PERT and Bayesian duration estimates, Monte Carlo "
            "simulation across the task graph, constraint-based scheduling, and "
            "local embeddings for retrieval. No network calls by default, no "
            "account, SQLite on disk."
        ),
        stack=("Python", "pydantic", "NumPy / SciPy", "Textual", "sqlite-vec"),
        context="Private repository · walkthrough on request",
        links=(),
    ),
    Project(
        slug="sophatel",
        title="Sophatel log supervision",
        kicker="Nginx fleet visibility, built on internship",
        summary=(
            "Collects access logs from a fleet of VPS over SSH/SFTP, parses them "
            "into PostgreSQL, and serves traffic, latency, error-rate and "
            "top-endpoint dashboards with alerting behind a JWT-secured FastAPI. "
            "Collection and analysis run on a scheduler, so the picture stays "
            "current without anyone opening an SSH session."
        ),
        stack=("Python", "FastAPI", "Paramiko", "PostgreSQL", "APScheduler"),
        context="Software engineering internship · Sophatel, July 2026",
        links=(Link("code", "https://codeberg.org/yushi_61/sophatel_LogAnalyze"),),
    ),
    Project(
        slug="memleak",
        title="memLeak",
        kicker="A platformer about spending a finite budget of time",
        summary=(
            "PyWeek entry where standing still costs the planet years: reach the "
            "gate before your allocation runs out. Shipped as Windows, AppImage "
            "and source builds, each release published with a checksum and a "
            "plain-language note about why SmartScreen complains."
        ),
        stack=("Python", "pygame", "PyInstaller"),
        links=(
            Link("play", "https://codeberg.org/yushi_61/memLeak/releases"),
            Link("code", "https://codeberg.org/yushi_61/memLeak"),
        ),
    ),
    Project(
        slug="fodmapbulk",
        title="FodmapBulk",
        kicker="Offline nutrition and training tracker for IBS",
        summary=(
            "Android app built around a real constraint: lean bulking while "
            "holding a strict low-FODMAP phase-one diet. Monash-style daily cap "
            "guardrails, Open Food Facts lookup, symptom and wrist-pain "
            "biometrics, and a GZCLP logger that respects the joint that is "
            "already sore. No Google Play Services, no account, no cloud."
        ),
        stack=("Kotlin", "Android", "offline-first"),
        links=(
            Link("code", "https://codeberg.org/yushi_61/FodmapBulk"),
            Link("releases", "https://github.com/Yushi5058/FodmapBulk/releases"),
        ),
    ),
    Project(
        slug="opencode-presence",
        title="opencode-discord-presence",
        kicker="Maintaining the V2 fork of an npm package",
        summary=(
            "Upstream OpenCode V2 dropped the plugin contract the original "
            "package used, so this fork carries V2 support from the same source "
            "tree while V1 keeps working. Live file spotlight, task board, and "
            "presence rotation published to npm as "
            "<code>@yushi_61/opencode-discord-presence</code>."
        ),
        stack=("TypeScript", "Node", "Discord RPC"),
        links=(
            Link("npm", "https://www.npmjs.com/package/@yushi_61/opencode-discord-presence"),
            Link("code", "https://github.com/Yushi5058/opencode-discord-presence"),
        ),
    ),
)


ARCHIVE: tuple[Link, ...] = (
    Link("iJoin", "https://github.com/Omux25/iJoin", "Django + Ninja community API, team project"),
    Link(
        "Speed WMS",
        "https://codeberg.org/yushi_61/speedwms-internship",
        "warehouse module from my internship",
    ),
    Link(
        "crafted_symfony",
        "https://codeberg.org/yushi_61/crafted_symfony",
        "PHP / Symfony MVC, auth and Doctrine ORM",
    ),
    Link(
        "gym-system",
        "https://codeberg.org/yushi_61/gym-system",
        "CRUD console app in C, dynamic memory",
    ),
    Link(
        "techstore_devweb",
        "https://codeberg.org/yushi_61/techstore_devweb",
        "JS inventory dashboard, Chart.js",
    ),
    Link(
        "admin-dashboard",
        "https://codeberg.org/yushi_61/admin-dashboard",
        "CSS grid layout, Odin Project",
    ),
    Link(
        "dotfiles",
        "https://codeberg.org/yushi_61/dotfiles",
        "chezmoi-managed Arch setup, sway and scripts",
    ),
    Link(
        "yushi.sh",
        "https://codeberg.org/yushi_61/yushi.sh",
        "this site, Python and Jinja2",
    ),
)


@dataclass(frozen=True)
class StackGroup:
    title: str
    items: tuple[str, ...]


STACK: tuple[StackGroup, ...] = (
    StackGroup(
        "Security",
        (
            "Phishing and .eml artefact analysis",
            "Header and indicator triage",
            "Web application testing (OWASP)",
            "CTF: web, reversing, crypto, forensics",
            "Threat modelling",
            "Argon2id, AES-256-GCM, key hierarchy",
        ),
    ),
    StackGroup(
        "Python",
        (
            "FastAPI, Django, Django Ninja",
            "Jinja2, Textual, discord.py",
            "pydantic, pytest, Hypothesis",
            "NumPy, SciPy, scikit-learn",
            "asyncio, APScheduler, Paramiko",
        ),
    ),
    StackGroup(
        "Systems & data",
        (
            "Linux (Arch), bash, systemd",
            "PostgreSQL, SQLite, Alembic",
            "Docker, SSH fleet operations",
            "C, Java, Kotlin, C#, PHP",
            "Git, Forgejo Actions, CI",
        ),
    ),
)


@dataclass(frozen=True)
class Entry:
    period: str
    role: str
    org: str
    detail: str


TIMELINE: tuple[Entry, ...] = (
    Entry(
        "Jul 2026",
        "Software engineering intern",
        "Sophatel",
        "Built the VPS log supervision platform: SSH collection, PostgreSQL "
        "ingestion, FastAPI dashboards, scheduled analysis.",
    ),
    Entry(
        "2025 – 2026",
        "Peer mentor",
        "EMSI LEVEL UP",
        "Selected to tutor fellow engineering students; completed the "
        "programme's leadership and pedagogy training.",
    ),
    Entry(
        "Nov 2025",
        "Competitor",
        "Huawei Developer Competition",
        "EchoLess, regional Northern Africa round: full technical "
        "implementation, API engineering and external service integration.",
    ),
    Entry(
        "Jul 2024",
        "Web development observation intern",
        "BK Systèmes (BKSM)",
        "Shadowed the web team: project structure, delivery workflow, client "
        "handover.",
    ),
    Entry(
        "2025 – present",
        "Student",
        "Cisco Networking Academy",
        "Cybersecurity, networking and AI fundamentals; NetAcad summer camp "
        "intensive.",
    ),
    Entry(
        "Dec 2025 – present",
        "Member",
        "Google Developer Groups",
        "Practical cloud infrastructure sessions hosted on campus.",
    ),
    Entry(
        "Ongoing",
        "CTF player",
        "TryHackMe · CTF competitions",
        "Forensics, web exploitation, reversing and crypto challenges; "
        "self-directed web penetration testing.",
    ),
)


EDUCATION: tuple[Entry, ...] = (
    Entry(
        "2024 – present",
        "Engineering degree, Computer Science",
        "EMSI Casablanca",
        "Engineering cycle: software engineering, networks, security, databases.",
    ),
    Entry(
        "2023 – 2024",
        "Classes préparatoires",
        "EMSI Orangers",
        "Mathematics, physics and computer science foundation year.",
    ),
    Entry(
        "2020",
        "Baccalauréat BIOF, SVT",
        "Écoles Yassamine",
        "French international option, life and earth sciences.",
    ),
)


# Contact + footer
CONTACT = {
    "headline": "Hiring, collaborating, or just want the code?",
    "note": "Fastest route is email. I answer in French, English or Moroccan Arabic.",
}

COLOPHON = (
    "Generated with Python and Jinja2, served as plain files from Codeberg Pages. "
    "No analytics, no cookies, no trackers."
)
