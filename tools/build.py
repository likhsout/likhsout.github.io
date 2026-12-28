#!/usr/bin/env python3
"""Builds index.html, the whole portfolio site, as one self-contained file.

    python3 tools/build.py

Needs Python 3 only. To change a project, a service, a stat or a colour, edit the
data below and run it again. Fonts, the portrait and the two app icons are read
from tools/assets and embedded, so the page makes no network requests of its own.
"""
import base64
import math
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(HERE, "assets")


def data_uri(name, mime):
    with open(os.path.join(ASSETS, name), "rb") as fh:
        return f"data:{mime};base64," + base64.b64encode(fh.read()).decode()


with open(os.path.join(ASSETS, "icons.json"), encoding="utf-8") as _fh:
    ICONS = json.load(_fh)  # 24 x 24 stroke icons, keyed by name

E = html.escape

# ───────────────────────────── content ─────────────────────────────

NAME = "Raisul Islam Likhon"
PLACE = "Dhaka, Bangladesh"
TAGLINE = "I build Android apps, Flutter tools and automation that stay out of your way."
EMAIL = "raisulislamlikhon12@gmail.com"
SITE = "https://likhsout.github.io/"
# Web app URL of tools/contact-form.gs (ends in /exec). Empty: FormSubmit only.
FORM_URL = "https://script.google.com/macros/s/AKfycbwA5mKuxAggrBaFxOXBo7OzRGdUjMSDfu9xJQDH62kxMoT00g55pEruq5q8QamNM9rD/exec"
GITHUB = "https://github.com/likhsout"
INSTAGRAM = "https://www.instagram.com/likhsout"
GH = GITHUB + "/"
PLAY = "https://play.google.com/store/apps/details?id=com.om.diucampusschedule"
DESCRIPTION = ("I'm Likhon, a software engineering student from Bangladesh who builds Flutter apps, native Android apps, "
               "web tools, browser extensions and Python automations. Fast, lightweight and privacy-first.")

STATS = [("15", "", "Public repositories on GitHub"), ("3", "langs", "Dart, Kotlin and Python do most of my work"),
         ("5", "+ yrs", "Tinkering with Android, from modding to shipping"), ("0", "", "Trackers in anything I build")]

ABOUT = [
    "I'm Likhon, a software engineering student at Daffodil International University in Bangladesh. I got here by taking "
    "things apart: first customising Android, then patches and bytecode tweaks, and eventually building my own apps "
    "instead of only modifying other people's.",
    "Today I build Flutter and native Android apps (Dart and Kotlin, Jetpack Compose, Material 3), web tools and sites "
    "(React, TypeScript, plain HTML, CSS and JavaScript) and browser extensions on Manifest V3.",
    "I also write Python automations for the boring parts of student life, like turning messy university routine "
    "spreadsheets into clean, structured JSON.",
]
RULES = [("Private by default", "Everything ships local-only. Offline-first storage, no analytics and no silent network calls."),
         ("Small on purpose", "Every megabyte has to earn its place. Light builds, fast starts, kind to low-end phones."),
         ("Clarity over cleverness", "Plain, readable code and honest interfaces. If something is complicated, that is my problem to solve.")]
TOOLKIT = [("Languages", ["Python", "Dart", "Kotlin", "TypeScript", "JavaScript"]),
           ("Apps and UI", ["Flutter", "Jetpack Compose", "React", "Tailwind CSS", "Material 3"]),
           ("Tools", ["Node.js", "SQLite", "Linux", "GitHub Actions", "Git", "Bash"])]

# icon, title, summary, what you get, tags, value sent with the contact form
SERVICES = [
    ("phone", "Flutter Apps", "One codebase, a native feel everywhere, from idea to signed build.",
     ["Material 3 design that follows your brand", "Offline-first storage and cloud backup",
      "Rich lists, search, filters and stats screens", "Signed release APKs built with GitHub Actions"],
     ["Flutter", "Dart", "Material 3"], "Flutter app"),
    ("android", "Native Android", "Kotlin and Jetpack Compose apps that stay fast on low-end phones and light on memory.",
     ["Jetpack Compose with Material You theming", "Room and SQLite persistence, MVVM architecture",
      "WebView, media session and background work", "Play Store ready builds with CI/CD"],
     ["Kotlin", "Compose", "Room"], "Android app"),
    ("globe", "Web Apps & Sites", "Fast, responsive websites and single-purpose web tools that look right on every screen.",
     ["Mobile-first, responsive layouts", "React and TypeScript, or plain HTML, CSS and JS",
      "Forms wired to APIs, Sheets and email", "Deployed on Vercel, Netlify or GitHub Pages"],
     ["React", "TypeScript", "Tailwind"], "Website / web app"),
    ("puzzle", "Browser Extensions", "Manifest V3 extensions for Chromium browsers: content blockers, privacy tools and small useful things.",
     ["Declarative request filtering and content blocking", "Local-only storage with WebCrypto encryption",
      "Inline autofill, popups and options pages", "Zero telemetry, no remote scripts, strict CSP"],
     ["Manifest V3", "WebCrypto", "JavaScript"], "Browser extension"),
    ("terminal", "Python Automation", "Small command-line programs that kill repetitive work, especially anything that starts with a spreadsheet nobody wants to retype.",
     ["Excel and CSV parsing with pandas and openpyxl", "Web scraping, data cleanup and formatting",
      "JSON, PDF and report generation", "Scheduled or batch scripts you run with one command"],
     ["Python", "pandas", "openpyxl"], "Python automation"),
]
STEPS = [("Discover", "We talk through the idea, who it is for and what has to work on day one, and I tell you honestly what I would skip."),
         ("Plan & design", "Screens, data flow and scope get pinned down before any code, so the look, the stack and the timeline are agreed."),
         ("Build", "Small milestones, shared early. You get working test builds, a live preview or a runnable script as it grows."),
         ("Ship & support", "Signed APKs, deployment and a clean handover with docs. I stay around for fixes and updates afterwards.")]

FILTERS = [("all", "All"), ("flutter", "Flutter"), ("android", "Android"), ("web", "Web"), ("extensions", "Extensions")]

# The two big cards come first (featured), then the grid in this order.
# links: label, url, icon
PROJECTS = [
    dict(id="diu", featured="crim", eyebrow="Flagship", appicon="icon-diu.webp", icon="calendar", cat="android",
         title="DIU Campus Schedule", kicker="Flagship · Campus app · On Google Play",
         short="The class routine, tasks, exam dates and empty classrooms of Daffodil International University, in one Android app that students and teachers open every day.",
         tagline="The whole campus in one Android app: routine, tasks, exams and free rooms.",
         stats=[("5K+", "Play downloads"), ("5.0★", "Play rating"), ("270", "Reviews")], chips=["Kotlin", "Jetpack Compose", "Firebase"],
         overview="DIU Campus Schedule is a campus companion for Daffodil International University: the class routine, tasks, notes, exam dates, faculty details and empty classrooms that thousands of students and teachers use every day. It is a team product from NeoTechDev, the small studio I am part of, and it ships on Google Play, written in Kotlin with Jetpack Compose on a clean MVVM architecture.",
         highlights=["Live class routine with a today view, a clickable mini calendar and 30-minute class reminders.",
                     "Offline-first by design: Room keeps the routine on the device while Firebase Firestore syncs changes in the background.",
                     "Empty-classroom finder, faculty directory, previous exam questions and department notices in one place.",
                     "A home-screen Glance widget showing today's classes and tasks without opening the app.",
                     "Routine and exam updates pushed to every device with Firebase Cloud Messaging, with cancelled and rescheduled classes clearly flagged.",
                     "Clean MVVM with Hilt, Coroutines and Flow. Material 3 throughout, API 26 and up."],
         stack=["Kotlin", "Jetpack Compose", "Material 3", "Firebase", "Firestore", "Room", "Hilt", "Glance widgets"],
         links=[("Get it on Google Play", PLAY, "play"), ("NeoTechDev team", "https://github.com/NeoTechDev", "github")]),
    dict(id="photonest", featured="plum", eyebrow="Now building", appicon="icon-photonest.webp", icon="image", cat="android",
         title="Google Photonest", kicker="Now building · Patch bundle",
         short="Unofficial Morphe-compatible patch bundle for the Google Photos Android app.",
         tagline="A patch bundle for Google Photos, built on your own phone.",
         stats=[], chips=["Java", "Morphe"],
         overview="Google Photonest is a patch bundle for the Google Photos Android app, used with Morphe Manager. You pick a stock Google Photos APK, choose the patches you want, and Morphe builds your patched copy on your own phone. The repository ships source code and patch bundles only, never a patched APK. It is unofficial and not affiliated with Google or the Morphe project.",
         highlights=["22 modular patches, all configured in one place inside the app under Morphe Settings.",
                     "Backup and storage: Pixel backup behaviour, folder backup control and a read-only Storage Rescue planner.",
                     "Optional full-speed background transfer with timed boosts and Wi-Fi, charging and thermal guards.",
                     "Privacy: telemetry and analytics removal, plus share-link and EXIF/GPS scrubbing.",
                     "Interface: dynamic colour, AMOLED dark theme, floating tab bar and declutter filters.",
                     "Stock by default: add-on engines stay off, and do no background work, until you turn them on."],
         stack=["Java", "Kotlin", "Morphe", "GPL-3.0"],
         links=[("View repository", GH + "google-photonest", "github"), ("Latest release", GH + "google-photonest/releases/latest", "download")]),
    dict(id="resonance", icon="music", cat="flutter", title="Resonance", kicker="Flutter app · Music player", tags="Flutter · Dart",
         short="Fully offline local music player for Android, designed in Material 3 Expressive.",
         tagline="A music player that never asks for the internet.",
         overview="Resonance is a 100% offline local music player for Android, built with Flutter and designed in Material 3 Expressive. It has no internet permission at all: no analytics, no telemetry, and read-only access to your music.",
         highlights=["Dynamic theming from your wallpaper and the current album art, with light, dark and true AMOLED black modes.",
                     "Now Playing with an artwork carousel, an optional vinyl turntable view and spring-driven motion.",
                     "Playback speed from 0.25x to 4x, a custom sleep timer and A to B section looping.",
                     "Synced lyrics from .lrc files with tap-to-seek, and a live stats overlay for the curious.",
                     "Smart resume that remembers your position, plus songs, albums, artists, folders and playlists.",
                     "Clean three-layer architecture with flutter_bloc, Hive storage and an Android media session."],
         stack=["Flutter", "Dart", "Material 3 Expressive", "flutter_bloc", "Hive"],
         links=[("Download latest APK", GH + "resonance/releases/latest", "download"), ("Source code", GH + "resonance", "github")]),
    dict(id="rvx", icon="layers", cat="android", title="Likhsout RVX Patches", kicker="Patch bundle · YouTube & YouTube Music", tags="Java · Kotlin",
         short="Morphe-compatible YouTube and YouTube Music patches with MicroG support.",
         tagline="Community patches for YouTube and YouTube Music, in crimson.",
         overview="Likhsout RVX Patches is an independent, community-maintained bundle of Morphe-compatible patches for YouTube and YouTube Music. It builds on the work of Morphe, RVX, ReVanced and others under GPLv3, with full attribution kept inside the patched apps.",
         highlights=["Custom Likhsout Crimson icons for both apps, including adaptive, themed and splash variants.",
                     "Morphe MicroG 8+ as the default, with other vendors kept as selectable presets.",
                     "YouTube Music defaults that avoid the one-minute mute and cutoff issue.",
                     "Animated artwork and glass menus enabled by default.",
                     "An in-app licences and credits screen with the complete upstream notices.",
                     "Add it to Morphe Manager with one tap or by pasting the repository URL."],
         stack=["Java", "Kotlin", "Morphe", "GPLv3"],
         links=[("View repository", GH + "likhsout-rvx-patches", "github"), ("Latest release", GH + "likhsout-rvx-patches/releases/latest", "download")]),
    dict(id="watcher", icon="film", cat="flutter", title="Watcher", kicker="Flutter app · Movies & series", tags="Flutter · Dart",
         short="Track what you watch and what to watch next, with cloud backup.",
         tagline="Track what you watch, and what to watch next.",
         overview="Watcher is a personal movie and series manager built with Flutter. It helps you discover new titles, organise a watchlist, keep episode progress in sync and back the whole collection up.",
         highlights=["Smart discovery: trending titles, new and upcoming releases, genre browsing and detailed search.",
                     "Watch management across Plan to Watch, Watching, Completed and On Hold lists.",
                     "Season and episode progress tracking with automatic completion handling.",
                     "Cast, director and person profiles with full filmography, plus similar-title recommendations.",
                     "Cloud backup, so the collection survives a new phone.",
                     "Signed release APKs published straight from GitHub Releases."],
         stack=["Flutter", "Dart", "Material 3", "REST APIs"],
         links=[("Download latest APK", GH + "watcher/releases/latest", "download"), ("Source code", GH + "watcher", "github")]),
    dict(id="cashbook", icon="wallet", cat="flutter", title="CashBook", kicker="Flutter app · Personal finance", tags="Flutter · SQLite",
         short="A simple money ledger and debt tracker that never needs the internet.",
         tagline="A simple money ledger that never needs the internet.",
         overview="CashBook is a simple, fast, offline-first personal finance app built with Flutter. It keeps daily income, expenses, savings and debts in one place, without an account and without a connection.",
         highlights=["Add, edit, search and filter Cash In and Cash Out transactions by category and date.",
                     "Balance overview with savings tracking and budget management.",
                     "Debt ledger: money you owe, money owed to you, payments and payment history.",
                     "Reports that make the month readable at a glance.",
                     "Offline-first local storage. Your finances stay on your device.",
                     "Signed release APKs published from GitHub Releases."],
         stack=["Flutter", "Dart", "SQLite", "Material 3"],
         links=[("Download latest APK", GH + "cashbook/releases/latest", "download"), ("Source code", GH + "cashbook", "github")]),
    dict(id="authenticator", icon="shield", cat="extensions", title="Buffer Authenticator", kicker="Browser extension · Security", tags="TypeScript · WebCrypto",
         short="Two-factor codes that never leave your browser, encrypted with WebCrypto.",
         tagline="Two-factor codes that never leave your browser.",
         overview="Buffer Authenticator is a modern, privacy-first, 100% offline 2FA/TOTP browser extension with a Material 3 design and no compromises on local cryptography. No accounts, no cloud, no telemetry.",
         highlights=["AES-256-GCM vault with PBKDF2-HMAC-SHA256 key derivation (310,000 iterations plus a random 16-byte salt).",
                     "Strictly offline: no external requests, no tracking scripts, and the all-urls permission is never requested.",
                     "Contextual inline autofill with in-field unlock and complete host-page keystroke isolation.",
                     "Add accounts by QR scan, or import from Aegis, Google Authenticator, 2FAS, Bitwarden and otpauth:// lists.",
                     "Guarded settings, password-protected backups and configurable auto-lock on idle or screen lock.",
                     "50 automated unit and security tests, verified against the official RFC 6238, 4226 and 7914 vectors."],
         stack=["TypeScript", "WebCrypto", "Manifest V3", "AES-256-GCM", "PBKDF2", "TOTP"],
         links=[("Latest release", GH + "buffer-authenticator/releases/latest", "download"), ("Source code", GH + "buffer-authenticator", "github")]),
    dict(id="feather", icon="feather", cat="android", title="Feather Browser", kicker="Android app · Privacy", tags="Built with aanneion · Kotlin",
         short="An under-2 MB privacy-first Android browser with isolated profiles and ad blocking.",
         tagline="A tiny, privacy-first web browser for Android.",
         overview="Most mobile browsers weigh 90 to 150 MB and ship with analytics SDKs. Feather Browser, built together with aanneion, is the opposite: an open-source Android browser under 2 MB, written in Kotlin with Jetpack Compose and Material Design 3. It is quick to start, light on memory and respectful of your privacy.",
         highlights=["Isolated browsing profiles with their own tabs, bookmarks, history, downloads, cookies and site storage.",
                     "Per-profile web identity: user agent, ad blocking, third-party cookie policy and background play.",
                     "A built-in ad and tracker blocker with no external add-ons.",
                     "Background media playback with lock screen and notification controls.",
                     "Material You dynamic theming and smooth 120 Hz scrolling.",
                     "No analytics SDKs and no background services."],
         stack=["Kotlin", "Jetpack Compose", "Material 3", "WebView", "Room"],
         links=[("Download APK", "https://github.com/aanneion/feather_browser/releases/latest", "download"), ("Source code", GH + "feather_browser", "github")]),
    dict(id="retailsync", icon="box", cat="web", title="RetailSync", kicker="Web platform · SE capstone", tags="Next.js · FastAPI · PostgreSQL",
         short="Inventory that stays synchronised across every store. My software engineering capstone.",
         tagline="Inventory that stays synchronised across every store.",
         overview="RetailSync is my Software Engineering capstone at DIU: an automated, high-concurrency warehouse management and inventory optimisation system for Bangladeshi modern trade, with real-time POS synchronisation, directed spatial putaway, strict FEFO/FIFO batch tracking and algorithmic replenishment.",
         highlights=["A 4-tier architecture, defined through a full C4 model.",
                     "3NF relational schema with a written data dictionary and SQL DDL.",
                     "An OpenAPI 3.1 specification covering the REST API surface.",
                     "FEFO/FIFO batch tracking with directed spatial putaway.",
                     "Algorithmic replenishment and reorder-point logic.",
                     "A 14-week Agile Scrum backlog with personas, SLOs and acceptance criteria."],
         stack=["Next.js", "FastAPI", "PostgreSQL 16", "Redis 7", "MinIO", "Docker", "OpenAPI 3.1"],
         links=[("Visit the project", "https://retailsync-two.vercel.app", "external")]),
    dict(id="tblock", icon="block", cat="extensions", title="T-Block Origin", kicker="Browser extension · Content blocker", tags="JavaScript · MV3",
         short="A fully declarative Manifest V3 content blocker with a Material Design 3 face.",
         tagline="A fully declarative ad blocker, with a nicer face.",
         overview="T-Block Origin is a Manifest V3 content blocker for Chromium and other MV3 browsers. It is derived from uBlock Origin Lite and the wider uBlock Origin project by Raymond Hill, keeping the fully declarative filtering engine while adding a redesigned Material Design 3 popup panel and dashboard.",
         highlights=["Keeps the fully declarative MV3 filtering engine from uBO Lite.",
                     "Redesigned Material Design 3 popup panel and dashboard.",
                     "No remote code: the filtering engine and its rules ship inside the extension.",
                     "GPLv3, with attribution to uBlock Origin and its contributors retained."],
         stack=["JavaScript", "Manifest V3", "uBO Lite", "Material 3"],
         links=[("Source code", GH + "T-Block-Origin", "github")]),
    dict(id="maker", icon="site", cat="web", title="Portfolio Maker", kicker="Generator · Web", tags="Python · HTML · SVG",
         short="Makes a portfolio website and a matching GitHub README from one content file.",
         tagline="One content file in, a website and a GitHub README out.",
         overview="Portfolio Maker builds the two pages a developer needs most: a portfolio website and a GitHub profile README in the same design. You fill in one content file, or hand the repo to a coding agent with the included instructions, and it does the rest. This website uses the same design.",
         highlights=["Website in a single self-contained HTML file, with case studies, filters, dark mode and a contact form.",
                     "Animated README banner and project cards that follow the reader's light or dark theme.",
                     "Step-by-step guides for people, and an AGENTS.md for coding agents.",
                     "All colours in one theme file, for both light and dark.",
                     "A checker that finds missing fields, dead links, weak contrast and leftover sample text."],
         stack=["Python", "HTML", "CSS", "JavaScript", "SVG", "GitHub Actions"],
         links=[("View live demo", "https://likhsout.github.io/Portfolio-Maker/", "external"), ("Source code", GH + "Portfolio-Maker", "github")]),
]

# ───────────────────────────── colours ─────────────────────────────

LIGHT = """--hi:inset 0 1px 0 rgba(255,255,255,.5);--e1:0 1px 2px rgba(64,0,12,.07),0 10px 26px -10px rgba(64,0,12,.24);--e2:0 2px 4px rgba(64,0,12,.08),0 24px 44px -14px rgba(64,0,12,.34);
--bg:#FFF8F7;--surface:#FFFFFF;--on:#22191A;--muted:#534345;--outline:#D8C2C3;--error:#BA1A1A;--scrim:rgba(64,0,12,.45);
--hero:#FFDADB;--hero-fg:#40000C;--hero-sub:#5C1A24;--hero-shape:#A8243B;--hero-pill:#FFC94D;
--primary:#A8243B;--on-primary:#FFFFFF;--pc:#FFDADB;--on-pc:#40000C;--gold:#FFC94D;--on-gold:#3D2E00;
--crim-bg:#A8243B;--crim-deco:#B4314A;--crim-sub:#FFDADB;--crim-btn:#FFFFFF;--crim-btn-fg:#8C1D2F;--crim-chip:#8C1D2F;
--plum-bg:#5B2A4E;--plum-deco:#69365C;--plum-sub:#F6D9EC;--plum-shape:#FFB3B6;--plum-btn:#FFFFFF;--plum-btn-fg:#5B2A4E;--plum-chip:#47203D;
--rose-bg:#FFE9E8;--rose-fg:#22191A;--rose-sub:#534345;--rose-ibg:#A8243B;--rose-ifg:#FFFFFF;--rose-deco:#FFD9D8;
--amber-bg:#FFF1CC;--amber-fg:#241A00;--amber-sub:#4F4530;--amber-ibg:#5B2A4E;--amber-ifg:#FFFFFF;--amber-deco:#FFE6A6;"""
DARK = """--hi:inset 0 1px 0 rgba(255,255,255,.1),inset 0 0 0 1px rgba(255,255,255,.04);--e1:0 1px 2px rgba(0,0,0,.5),0 12px 28px -10px rgba(0,0,0,.8);--e2:0 2px 4px rgba(0,0,0,.5),0 26px 46px -14px rgba(0,0,0,.95);
--bg:#1A1112;--surface:#2B2122;--on:#F1DEDF;--muted:#D8C2C3;--outline:#5E4B4D;--error:#FFB4AB;--scrim:rgba(0,0,0,.6);
--hero:#5C1A24;--hero-fg:#FFFFFF;--hero-sub:#FFDADB;--hero-shape:#FFB3B6;--hero-pill:#FFC94D;
--primary:#FFB3B6;--on-primary:#680018;--pc:#5C1A24;--on-pc:#FFDADB;--gold:#FFC94D;--on-gold:#3D2E00;
--crim-bg:#8C1D2F;--crim-deco:#9A2A3D;--crim-sub:#FFDADB;--crim-btn:#FFDADB;--crim-btn-fg:#680018;--crim-chip:#6E1525;
--plum-bg:#4A2440;--plum-deco:#58304D;--plum-sub:#F6D9EC;--plum-shape:#FFB3B6;--plum-btn:#F6D9EC;--plum-btn-fg:#3A1730;--plum-chip:#3A1B32;
--rose-bg:#2E2223;--rose-fg:#F1DEDF;--rose-sub:#D8C2C3;--rose-ibg:#FFB3B6;--rose-ifg:#680018;--rose-deco:#3A2B2C;
--amber-bg:#2C2618;--amber-fg:#F3E6C8;--amber-sub:#D6C7A8;--amber-ibg:#FFC94D;--amber-ifg:#3D2E00;--amber-deco:#3A3220;"""

# ───────────────────────────── pieces ─────────────────────────────

COOKIE = ('<circle r="40"/><circle r="40" fill="none" stroke-width="16" stroke-dasharray="0 20.944" stroke-linecap="round"/>')
ANDROID = ('<path d="M3 18a9 9 0 0118 0z" fill="currentColor" stroke="none"/><path d="M7.200 10.300L5.200 6.800M16.800 10.300l2-3.500" stroke-width="1.400"/>'
           '<circle cx="8.100" cy="14.400" r="1" fill="var(--eye,#000)" stroke="none"/><circle cx="15.900" cy="14.400" r="1" fill="var(--eye,#000)" stroke="none"/>')


def sprite():
    """Every icon once, as a symbol. The page then refers to them with <use>."""
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    syms += f'<symbol id="i-android" viewBox="0 0 24 24">{ANDROID}</symbol>'
    syms += f'<symbol id="ck" viewBox="-50 -50 100 100"><g fill="currentColor" stroke="currentColor">{COOKIE}</g></symbol>'
    syms += '<symbol id="spark" viewBox="-12 -12 24 24"><path fill="currentColor" stroke="none" d="M0-12C2-3 3-2 12 0 3 2 2 3 0 12-2 3-3 2-12 0-3-2-2-3 0-12Z"/></symbol>'
    return f'<svg aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">{syms}</svg>'


def ic(name, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def cookie(cls=""):
    return f'<svg class="cookie {cls}" aria-hidden="true"><use href="#ck"/></svg>'


def spark(cls):
    return f'<svg class="spark {cls}" aria-hidden="true"><use href="#spark"/></svg>'


def _frame(t, n=96):
    """The frame outline at time t (0 to 1). Two waves around a circle, a 4-lobed and an 8-lobed one, swell and
    fade smoothly, so the outline flows from clover to flower to circle to rounded square and back without stopping."""
    a4 = .085 * math.cos(2 * math.pi * t)
    a8 = .045 * math.sin(4 * math.pi * t)
    pts = []
    for k in range(n):
        th = 2 * math.pi * k / n
        r = 40 * (1 + a4 * math.cos(4 * th) + a8 * math.cos(8 * th))
        pts.append(f"{r * math.sin(th):.1f} {-r * math.cos(th):.1f}")
    return "M" + "L".join(pts) + "Z"


FRAME_STEPS = 36


def avatar():
    """The portrait sits in a frame that keeps changing shape. A gold layer and a plum layer share that shape and
    rock gently behind the photo, which stays upright. The outline is written once and reused for all three."""
    frames = [_frame(k / FRAME_STEPS) for k in range(FRAME_STEPS)]
    morph = f'<animate attributeName="d" dur="20s" repeatCount="indefinite" values="{";".join(frames + frames[:1])}"/>'
    return ('<div class="avatar"><svg class="ph" viewBox="-53 -53 106 106" role="img" aria-label="Portrait of Raisul Islam Likhon">'
            f'<defs><path id="frp" d="{frames[0]}">{morph}</path><clipPath id="ckm"><use href="#frp"/></clipPath></defs>'
            '<g class="fr-plum"><use href="#frp" transform="scale(1.1)"/></g><g class="fr-gold"><use href="#frp" transform="scale(1.1)"/></g>'
            f'<g clip-path="url(#ckm)"><image href="{data_uri("portrait.webp", "image/webp")}" x="-46" y="-46" width="92" height="92" '
            'preserveAspectRatio="xMidYMid slice"/></g></svg></div>')


def badge(icon):
    return f'<span class="badge">{cookie("spin")}<span class="pop">{ic(icon)}</span></span>'


def head(title, hid):
    return f'<div class="label" id="{hid}"><h2 class="h2 rv">{cookie("spin")}<span>{title}</span></h2></div>'


def fcards():
    o = []
    for p in PROJECTS:
        if not p.get("featured"):
            continue
        label, href, licon = p["links"][0]
        st = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["stats"])
        o.append(
            f'<article class="fcard r-{p["featured"]} rv">{cookie("deco slow")}'
            f'<span class="fbadge"><img src="{data_uri(p["appicon"], "image/webp")}" alt="" width="192" height="192"></span>'
            f'<div class="fbody"><span class="eyebrow">{E(p["eyebrow"])}</span><h3>{E(p["title"])}</h3><p>{E(p["short"])}</p>'
            + (f'<ul class="fstats">{st}</ul>' if st else "")
            + f'<div class="frow"><a class="btn onfill" href="{href}" target="_blank" rel="noopener">{ic(licon)}{E(label)}</a>'
            f'<button class="btn ghost" type="button" data-case="{p["id"]}">Case study{ic("arrow")}</button></div>'
            '<div class="frow chipsrow">' + "".join(f'<span class="chip">{E(c)}</span>' for c in p["chips"]) + "</div></div></article>")
    return '<div class="fcards">' + "".join(o) + "</div>"


def pcards():
    o, n = [], 0
    for p in PROJECTS:
        if p.get("featured"):
            continue
        role = "rose" if n % 4 in (0, 3) else "amber"
        n += 1
        o.append(f'<button type="button" class="pcard r-{role} rv" data-cat="{p["cat"]}" data-case="{p["id"]}" aria-haspopup="dialog">'
                 f'{badge(p["icon"])}<h3>{E(p["title"])}</h3><p>{E(p["short"])}</p><span class="tags">{E(p["tags"])}</span>'
                 f'<span class="go">{ic("arrow")}</span>{cookie("deco slow")}</button>')
    return '<div class="pgrid">' + "".join(o) + "</div>"


def filters():
    return ('<div class="label sub"><div class="filters rv" role="group" aria-label="Filter projects">'
            + "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in FILTERS)
            + "</div></div>")


def stats():
    return '<div class="stats">' + "".join(
        f'<div class="stat s{i} rv"><b>{a}<small>{u}</small></b><span>{E(t)}</span></div>' for i, (a, u, t) in enumerate(STATS)) + "</div>"


def services():
    o = []
    for i, t, d, ticks, tags, value in SERVICES:
        o.append(f'<article class="svc rv">{badge(i)}<h3>{E(t)}</h3><p>{E(d)}</p><ul class="ticks">'
                 + "".join(f"<li>{ic('check')}<span>{E(x)}</span></li>" for x in ticks) + '</ul><div class="chips">'
                 + "".join(f'<span class="chip">{E(c)}</span>' for c in tags)
                 + f'<a class="quote" href="#contact" data-quote="{E(value)}">Get a quote{ic("arrow")}</a></div></article>')
    return '<div class="svcs">' + "".join(o) + "</div>"


def steps():
    return '<div class="steps">' + "".join(
        f'<div class="step rv"><span class="snum">{cookie("spin")}<b>{n + 1}</b></span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for n, (t, d) in enumerate(STEPS)) + "</div>"


def toolkit():
    return '<div class="t t-kit rv">' + "".join(
        f'<div class="kit"><h3>{E(g)}</h3><div class="chips">' + "".join(f'<span class="chip">{E(x)}</span>' for x in items) + "</div></div>"
        for g, items in TOOLKIT) + "</div>"


def contact():
    picks = "".join(f'<label class="pick"><input type="radio" name="project" value="{E(v)}"><span>{E(v)}</span></label>'
                    for v in [s[5] for s in SERVICES] + ["Something else"])
    return f"""<div class="t t-contact rv">{cookie("deco slow")}<h2>Have a project in mind? Let's build it.</h2>
<p>Tell me what you need: an app, a website, a browser extension or a script that kills a repetitive task. I read every message and reply personally.</p>
<div class="mailrow"><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><button class="copy" type="button" id="copy-mail" aria-label="Copy email address">{ic("copy")}</button></div>
<div class="cbtns"><a class="btn filled" href="{GITHUB}" target="_blank" rel="noopener">{ic("github")}GitHub</a>
<a class="btn tonal" href="{INSTAGRAM}" target="_blank" rel="noopener">{ic("camera")}Instagram</a>
<a class="btn tonal" href="{PLAY}" target="_blank" rel="noopener">{ic("play")}Google Play</a></div>
<ul class="meta"><li>{ic("clock")}<span>It is <b id="dhaka-time">daytime</b> in Dhaka (GMT+6)</span></li>
<li>{ic("briefcase")}<span>Open to freelance work and internships</span></li>
<li>{ic("lang")}<span>Happy to talk in English or <span lang="bn">বাংলা</span></span></li></ul></div>
<div class="t t-form rv"><form id="contact-form" novalidate>
<h3>Send a message</h3><p class="hint">Fill this in and it lands straight in my inbox.</p>
<div class="two"><div class="field"><input id="f-name" name="name" type="text" placeholder=" " required maxlength="80" autocomplete="name"><label for="f-name">Your name</label></div>
<div class="field"><input id="f-email" name="email" type="email" placeholder=" " required maxlength="120" autocomplete="email"><label for="f-email">Your email</label></div></div>
<fieldset><legend>What do you need?</legend><div class="picks">{picks}</div></fieldset>
<div class="field"><textarea id="f-msg" name="message" placeholder=" " required maxlength="2000" rows="5"></textarea><label for="f-msg">Tell me about your project</label><span class="count" id="f-count">0 / 2000</span></div>
<label class="honey" aria-hidden="true">Leave this empty <input name="_honey" tabindex="-1" autocomplete="off"></label>
<div class="msg" id="form-msg" role="alert" hidden></div>
<div class="send"><span class="hint">Prefer email? Write to <a href="mailto:{EMAIL}">{EMAIL}</a></span>
<button class="btn filled" id="f-submit" type="submit">{ic("send")}<span class="lbl">Send message</span></button></div></form>
<div class="success" id="form-success" hidden><span class="snum big">{cookie("spin")}<b>{ic("check")}</b></span><h3>Message sent!</h3>
<p id="success-text">Thanks for reaching out. I'll get back to you soon.</p><button class="btn tonal" type="button" id="send-another">Send another message</button></div></div>"""


def cases_json():
    out = {}
    n = 0
    for p in PROJECTS:
        if p.get("featured"):
            role = p["featured"]
        else:
            role = "rose" if n % 4 in (0, 3) else "amber"
            n += 1
        out[p["id"]] = dict(role=role, icon=p["icon"], app=data_uri(p["appicon"], "image/webp") if p.get("appicon") else "",
                            title=p["title"], kicker=p["kicker"], tagline=p["tagline"], overview=p["overview"],
                            highlights=p["highlights"], stack=p["stack"], links=[list(x) for x in p["links"]])
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\/")


def noscript():
    items = "".join(f'<li><a href="{p["links"][-1][1]}">{E(p["title"])}</a>: {E(p["short"])}</li>' for p in PROJECTS if not p.get("featured"))
    return f'<noscript><ul class="t nolist">{items}</ul></noscript>'


RAILPEEK = f'<button class="rpeek" type="button" aria-label="Show the navigation">{ic("chev")}</button>'
RAILTOG = (f'<button class="rtog" type="button" aria-expanded="true" aria-label="Hide the navigation">'
           f'{ic("rail-hide", "i hide")}{ic("rail-show", "i show")}</button>')
TOGGLE = f'<button class="tgl" type="button" aria-label="Switch light and dark theme">{ic("sun", "i sun")}{ic("moon", "i moon")}</button>'

CSS = """
@font-face{font-family:'GSF';src:url(@@FONT@@) format('woff2');font-weight:400 900;font-display:swap}
@font-face{font-family:'Outfit';src:url(@@OUTFIT@@) format('woff2');font-weight:100 900;font-display:swap}
:root{color-scheme:light;@@LIGHT@@}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;@@DARK@@}}
:root[data-theme=dark]{color-scheme:dark;@@DARK@@}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;scroll-padding-top:16px}
body{margin:0;padding-left:96px;background:var(--bg);color:var(--on);font:400 1rem/1.6 'GSF',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
h1,h2,h3,p,ul,fieldset{margin:0;padding:0}ul{list-style:none}a{color:inherit;text-decoration:none}img{display:block;max-width:100%}fieldset{border:0;min-width:0}
h1,h2,h3,.stat b,.fstats b,.snum b,.logo b{font-family:'Outfit','GSF',system-ui,sans-serif}
button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-align:inherit}
input,textarea{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:12px}
.skip{position:fixed;left:112px;top:-60px;z-index:60;padding:10px 18px;border-radius:999px;background:var(--primary);color:var(--on-primary);font-weight:700;transition:top .2s}.skip:focus{top:12px}
.i{width:1.25em;height:1.25em;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.cookie{display:block}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 26px;border-radius:999px;font-weight:700;white-space:nowrap;transition:transform .25s cubic-bezier(.34,1.56,.64,1),border-radius .25s}
.btn:hover{transform:scale(1.04);border-radius:18px}.btn:active{transform:scale(.97)}
.btn.filled{background:var(--primary);color:var(--on-primary)}.btn.tonal{background:var(--pc);color:var(--on-pc)}.btn.outline{box-shadow:inset 0 0 0 2px currentColor}
.btn[disabled]{opacity:.6;pointer-events:none}
.chip{display:inline-flex;align-items:center;height:36px;padding:0 16px;border-radius:12px;font-weight:600;font-size:.92rem;white-space:nowrap}
.tgl{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:var(--pc);color:var(--on-pc);transition:transform .3s}
.tgl:hover{transform:rotate(30deg)}.tgl .moon{display:none}
:root[data-theme=dark] .tgl .sun{display:none}:root[data-theme=dark] .tgl .moon{display:block}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .tgl .sun{display:none}:root:not([data-theme=light]) .tgl .moon{display:block}}
.avatar{position:relative;aspect-ratio:1}.avatar .ph{position:absolute;inset:0;width:100%;height:100%}
.badge,.snum{position:relative;display:grid;place-items:center;flex:none}
.badge .cookie,.snum .cookie{position:absolute;inset:0;width:100%;height:100%}.badge .pop,.snum b{position:relative;display:grid;place-items:center}
.r-crim{--bgc:var(--crim-bg);--fg:#fff;--sub:var(--crim-sub);--deco:var(--crim-deco);--btn:var(--crim-btn);--btn-fg:var(--crim-btn-fg);--chip:var(--crim-chip);--ibg:var(--gold);--ifg:var(--on-gold)}
.r-plum{--bgc:var(--plum-bg);--fg:#fff;--sub:var(--plum-sub);--deco:var(--plum-deco);--btn:var(--plum-btn);--btn-fg:var(--plum-btn-fg);--chip:var(--plum-chip);--ibg:var(--plum-shape);--ifg:#4A1320}
.r-rose{--bgc:var(--rose-bg);--fg:var(--rose-fg);--sub:var(--rose-sub);--ibg:var(--rose-ibg);--ifg:var(--rose-ifg);--deco:var(--rose-deco);--chip:var(--rose-deco)}
.r-amber{--bgc:var(--amber-bg);--fg:var(--amber-fg);--sub:var(--amber-sub);--ibg:var(--amber-ibg);--ifg:var(--amber-ifg);--deco:var(--amber-deco);--chip:var(--amber-deco)}
.spark{position:absolute;pointer-events:none}

/* navigation rail (a bottom bar on phones) */
.rail{position:fixed;inset:0 auto 0 0;width:96px;z-index:20;display:flex;flex-direction:column;align-items:center;gap:6px;padding:18px 0;background:var(--rose-bg)}
.logo{width:74px;height:74px;position:relative;display:grid;place-items:center;color:var(--primary);margin-bottom:18px}
.logo .cookie{position:absolute;inset:0;width:100%;height:100%}.logo b{position:relative;color:var(--on-primary);font-weight:800;font-size:1.3rem}
.rail a.n{display:flex;flex-direction:column;align-items:center;gap:4px;width:80px;padding:6px 0;font-size:.76rem;font-weight:600;color:var(--muted)}
.rail a.n span{display:grid;place-items:center;width:58px;height:34px;border-radius:999px;transition:background .25s,width .25s}
.rail a.n:hover span,.rail a.n.on span{background:var(--pc);color:var(--on-pc);width:64px}.rail a.n.on{color:var(--on)}
.rail .i{width:22px;height:22px}.rail .tgl{margin-top:8px}.tgl.ph-only{display:none}
/* hide the rail; while hidden it slides back out when the pointer reaches the left edge */
.rtog{margin-top:auto;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:var(--muted);transition:background .25s,color .25s}
.rtog:hover{background:var(--pc);color:var(--on-pc)}.rtog .show{display:none}
/* the tab that brings a hidden rail back: big enough to tap */
.rpeek{display:none;position:absolute;left:100%;top:50%;width:30px;height:96px;margin-top:-48px;place-items:center;border-radius:0 18px 18px 0;
  background:var(--primary);color:var(--on-primary);box-shadow:var(--e1);transition:width .25s,opacity .45s ease,transform .6s cubic-bezier(.34,1.45,.64,1)}
.rpeek::before{content:"";position:absolute;inset:-14px -14px -14px 0}.rpeek .i{width:20px;height:20px;transition:transform .3s}
.rpeek:hover{width:36px}
/* out of the way while the page is scrolling */
.scrolling .rail:not(.peek) .rpeek{opacity:0;transform:translateX(-100%);pointer-events:none;transition:width .25s,opacity .3s ease,transform .4s cubic-bezier(.3,0,.8,.15)}
@media (pointer:coarse){.rpeek{width:40px;height:120px;margin-top:-60px;border-radius:0 22px 22px 0}.rpeek .i{width:26px;height:26px}}
@media (min-width:701px){
body{transition:padding-left .35s cubic-bezier(.2,0,0,1)}.rail{transition:transform .35s cubic-bezier(.2,0,0,1) .18s,box-shadow .35s}
.rail-off body{padding-left:0}.rail-off .skip{left:16px}
.rail-off .rail{transform:translateX(-100%)}
.rail-off .rail:hover,.rail-off .rail:focus-within{transform:none;transition-delay:0s;box-shadow:8px 0 32px rgba(0,0,0,.18)}
.rail-off .rail.shut{transform:translateX(-100%);box-shadow:none}
.rail-off .rail::before{content:"";position:absolute;inset:0 -16px 0 100%}
.rail-off .rpeek{display:grid}
.rail-off .rail.peek{transform:none;transition-delay:0s;box-shadow:8px 0 32px rgba(0,0,0,.18)}
.rail-off .rail.peek .rpeek .i{transform:rotate(180deg)}
.rail-off .rtog .hide{display:none}.rail-off .rtog .show{display:block}}

/* tiles */
main{width:min(1260px,100% - 32px);margin:16px auto 40px;display:grid;grid-template-columns:repeat(12,1fr);gap:16px}
.t{border-radius:36px;padding:28px;position:relative;overflow:hidden;background:var(--surface);box-shadow:inset 0 0 0 1px var(--outline),var(--e1)}
.t-intro{grid-column:span 7;grid-row:span 2;background:var(--hero);color:var(--hero-fg);box-shadow:var(--hi),var(--e1);padding:clamp(28px,4vw,52px);display:flex;flex-direction:column;justify-content:center;min-height:440px}
.place{display:inline-flex;align-self:flex-start;align-items:center;gap:8px;height:38px;padding:0 18px;border-radius:999px;background:var(--hero-shape);color:var(--bg);font-weight:700;font-size:.95rem}
.t-intro h1{font-weight:800;font-size:clamp(2.6rem,5.4vw,4.6rem);line-height:.98;letter-spacing:-.03em;margin:18px 0 16px}
.t-intro .sub{font-size:1.2rem;color:var(--hero-sub);max-width:26em}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.t-intro .k1{width:26px;height:26px;right:9%;top:12%;color:var(--hero-shape)}.t-intro .k2{width:18px;height:18px;right:16%;top:24%;color:var(--hero-pill);animation-delay:1.2s}
.t-photo{grid-column:span 5;background:var(--crim-bg);box-shadow:var(--hi),var(--e1);display:grid;place-items:center;min-height:280px;padding:10px}
.t-photo .avatar{width:min(100%,300px)}.avatar .ph{overflow:visible}.logo .cookie{overflow:visible}
/* the signature is a mask, so it takes the theme's colour */
.logo .sig{position:relative;width:54px;aspect-ratio:240/127;background:var(--on-primary);--sig:url(@@SIG@@);-webkit-mask:var(--sig) center/contain no-repeat;mask:var(--sig) center/contain no-repeat}.fr-main{fill:var(--primary)}
.fr-gold{fill:var(--gold)}.fr-plum{fill:var(--plum-bg);opacity:.6;transform:rotate(12deg)}.fr-gold{transform:rotate(-7deg)}
.t-photo .pill{position:absolute;left:8%;top:10%;width:92px;height:40px;border-radius:20px;background:var(--crim-sub)}
.t-photo .blob{position:absolute;right:8%;bottom:9%;width:58px;height:58px;border-radius:50%;background:var(--plum-bg)}
.t-avail{grid-column:span 3;background:var(--gold);color:var(--on-gold);box-shadow:var(--hi),var(--e1);display:flex;flex-direction:column;justify-content:space-between;gap:14px}
.t-avail i{width:16px;height:16px;border-radius:50%;background:var(--crim-bg);display:block}.t-avail b{font-size:1.25rem;line-height:1.15;font-weight:800}
.t-loc{grid-column:span 2;background:var(--plum-bg);color:#fff;box-shadow:var(--hi),var(--e1);display:flex;flex-direction:column;justify-content:space-between;gap:14px;padding:24px}
.t-loc b{font-size:1.1rem;line-height:1.2}.t-loc small{color:var(--plum-sub);font-weight:600}
.stats{display:contents}
.stat{grid-column:span 3;border-radius:36px;padding:24px;display:flex;flex-direction:column;justify-content:space-between;min-height:160px;background:var(--rose-bg);color:var(--rose-fg);box-shadow:var(--hi),var(--e1)}
.stat b{font-weight:800;font-size:3.2rem;line-height:1;letter-spacing:-.04em;color:var(--primary)}.stat small{font-size:.4em;margin-left:6px;letter-spacing:0}.stat span{font-weight:600;font-size:.93rem}
.s1,.s2{background:var(--amber-bg);color:var(--amber-fg)}
.label{grid-column:1/-1;display:flex;align-items:center;gap:12px;margin:22px 6px 0;flex-wrap:wrap;scroll-margin-top:16px}.label.sub{margin-top:8px}
.h2{display:flex;align-items:center;gap:12px;font-weight:800;font-size:clamp(1.7rem,3vw,2.2rem);letter-spacing:-.02em;margin-right:auto}
.h2 .cookie{width:.8em;height:.8em;color:var(--primary)}

/* the two big project cards */
.fcards{display:contents}
.fcard{position:relative;overflow:hidden;background:var(--bgc);color:var(--fg);border-radius:36px;padding:32px;display:flex;flex-direction:column;justify-content:flex-end;min-height:400px;box-shadow:var(--hi),var(--e1);transition:transform .35s cubic-bezier(.2,0,0,1),box-shadow .35s}
.fcard:hover{transform:translateY(-4px);box-shadow:var(--hi),var(--e2)}
.fcard:first-child{grid-column:span 7}.fcard:last-child{grid-column:span 5}
.fcard .deco{position:absolute;color:var(--deco);pointer-events:none;width:320px;height:320px;right:-120px;top:-130px}
.fbadge{width:104px;height:104px;margin-bottom:auto;align-self:flex-start}.fbody{margin-top:28px}
.fbadge img{width:100%;height:100%;object-fit:cover;border-radius:26%;box-shadow:0 10px 26px -10px rgba(0,0,0,.55)}
.eyebrow{font-weight:700;font-size:.85rem;letter-spacing:.1em;text-transform:uppercase;color:var(--sub)}
.fcard h3{font-weight:800;letter-spacing:-.015em;line-height:1.05;font-size:clamp(1.8rem,3vw,2.5rem);margin:8px 0}.fcard p{color:var(--sub)}
.fstats{display:flex;flex-wrap:wrap;gap:10px 34px;margin-top:14px}.fstats b{display:block;font-weight:800;font-size:1.9rem;line-height:1.1}.fstats span{font-size:.85rem;color:var(--sub);font-weight:600}
.frow{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:18px}.frow.chipsrow{margin-top:12px}
.btn.onfill{background:var(--btn);color:var(--btn-fg);height:46px;padding:0 22px}
.btn.ghost{height:46px;padding:0 20px;box-shadow:inset 0 0 0 2px var(--sub);color:#fff}.btn.ghost .i{width:1.05em;height:1.05em}
.fcard .chip{background:var(--chip);color:#fff}

/* project grid */
.filters{display:flex;flex-wrap:wrap;gap:8px}
.filters button{height:40px;padding:0 18px;border-radius:999px;font-weight:600;box-shadow:inset 0 0 0 1.5px var(--outline);transition:background .25s,color .25s,border-radius .25s}
.filters button[aria-pressed=true]{background:var(--primary);color:var(--on-primary);box-shadow:none;border-radius:14px}
.pgrid{display:contents}
.pcard{position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start;grid-column:span 4;border-radius:32px;padding:22px;min-height:190px;background:var(--bgc);color:var(--fg);box-shadow:var(--hi),var(--e1);transition:transform .35s cubic-bezier(.34,1.56,.64,1),border-radius .35s,box-shadow .35s}
.pcard:hover{transform:scale(1.025);border-radius:48px;box-shadow:var(--hi),var(--e2)}.pcard[hidden]{display:none}
.pcard .badge{width:52px;height:52px;color:var(--ibg)}.pcard .badge .pop{color:var(--ifg);--eye:var(--ibg)}.pcard .badge .i{width:24px;height:24px}
.pcard h3{position:absolute;left:86px;top:22px;height:52px;right:66px;display:flex;align-items:center;font-size:1.25rem;font-weight:700;line-height:1.15}
.pcard p{margin:14px 0;font-size:.95rem;color:var(--sub)}.pcard .tags{margin-top:auto;font-size:.85rem;font-weight:700}
.pcard .go{position:absolute;right:22px;top:28px;width:38px;height:38px;display:grid;place-items:center;border-radius:50%;background:var(--deco);transition:transform .3s,background .3s,color .3s}
.pcard .go .i{width:17px;height:17px}.pcard:hover .go{transform:rotate(45deg);background:var(--ibg);color:var(--ifg)}
.pcard .deco{position:absolute;color:var(--deco);pointer-events:none;width:150px;height:150px;right:-62px;bottom:-70px}
.nolist{grid-column:1/-1;display:grid;gap:8px}.nolist a{font-weight:700;color:var(--primary)}

/* about, toolkit, services, process */
.t-about{grid-column:span 7;display:grid;gap:14px;align-content:center}.t-about p{color:var(--muted);font-size:1.05rem}
.t-rules{grid-column:span 5;background:var(--plum-bg);color:#fff;box-shadow:var(--hi),var(--e1);display:grid;gap:16px;align-content:center}
.t-rules h3{font-size:1.4rem;font-weight:800}.t-rules ul{display:grid;gap:14px}
.t-rules li{display:flex;gap:12px;align-items:flex-start}.t-rules li .i{color:var(--plum-shape);margin-top:3px}
.t-rules li b{display:block;font-weight:700}.t-rules li span span{color:var(--plum-sub);font-size:.95rem}
.t-kit{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr);gap:20px 28px}
.kit h3{font-size:.85rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:10px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.kit .chip{background:var(--pc);color:var(--on-pc)}
.svcs{display:contents}
.svc{grid-column:span 4;border-radius:32px;padding:24px;background:var(--surface);box-shadow:inset 0 0 0 1px var(--outline),var(--e1);display:flex;flex-direction:column;gap:10px;transition:transform .35s cubic-bezier(.2,0,0,1),box-shadow .35s}
.svc:hover{transform:translateY(-4px);box-shadow:inset 0 0 0 1px var(--outline),var(--e2)}
.svc:nth-child(n+4){grid-column:span 6}
.svc .badge{width:52px;height:52px;color:var(--primary)}.svc .badge .pop{color:var(--on-primary);--eye:var(--primary)}.svc .badge .i{width:24px;height:24px}
.svc h3{font-size:1.25rem;font-weight:700}.svc p{color:var(--muted);font-size:.97rem}
.ticks{display:grid;gap:7px;margin:4px 0}.ticks li{display:flex;gap:10px;align-items:flex-start;font-size:.94rem}.ticks .i{color:var(--primary);margin-top:3px;width:1.05em;height:1.05em}
.svc .chips{margin-top:auto;padding-top:8px;align-items:center}.svc .chip{background:var(--pc);color:var(--on-pc);height:30px;font-size:.82rem;padding:0 12px}
.quote{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-weight:700;color:var(--primary);font-size:.92rem}.quote .i{width:1em;height:1em;transition:transform .25s}.quote:hover .i{transform:translate(2px,-2px)}
.steps{display:contents}
.step{grid-column:span 3;border-radius:32px;padding:24px;background:var(--amber-bg);color:var(--amber-fg);box-shadow:var(--hi),var(--e1)}.step:nth-child(even){background:var(--rose-bg);color:var(--rose-fg)}
.snum{width:50px;height:50px;margin-bottom:14px;color:var(--primary)}.snum b{color:var(--on-primary);font-weight:800}
.step h3{font-size:1.15rem;font-weight:700;margin-bottom:4px}.step p{font-size:.93rem;opacity:.85}

/* contact */
.t-contact{grid-column:span 5;background:var(--crim-bg);color:#fff;box-shadow:var(--hi),var(--e1);padding:clamp(28px,3.4vw,44px);--pc:var(--crim-btn);--on-pc:var(--crim-btn-fg);--primary:var(--gold);--on-primary:var(--on-gold)}
.t-contact .deco{position:absolute;width:340px;height:340px;right:-120px;bottom:-150px;color:var(--crim-deco)}
.t-contact>*{position:relative}.t-contact>.deco{position:absolute}
.t-contact h2{font-weight:800;font-size:clamp(1.9rem,3.4vw,2.8rem);line-height:1.02;letter-spacing:-.03em}
.t-contact p{color:var(--crim-sub);font-size:1.04rem;margin:14px 0 22px}
.mailrow{display:flex;align-items:center;gap:10px;margin-bottom:18px}
.mail{font-weight:700;font-size:clamp(.95rem,1.5vw,1.15rem);border-bottom:2px solid var(--gold);word-break:break-all}
@media (min-width:901px) and (max-width:1120px){.mail{font-size:.8rem}}
.copy{width:40px;height:40px;flex:none;border-radius:50%;display:grid;place-items:center;background:var(--crim-chip)}.copy .i{width:18px;height:18px}
.cbtns{display:flex;flex-wrap:wrap;gap:10px}.cbtns .btn{height:46px;padding:0 20px}
.meta{display:grid;gap:10px;margin-top:24px;color:var(--crim-sub);font-size:.96rem}.meta li{display:flex;gap:10px;align-items:center}.meta b{color:#fff}
.t-form{grid-column:span 7;padding:clamp(24px,3vw,36px)}
.t-form h3{font-size:1.5rem;font-weight:800}.hint{color:var(--muted);font-size:.93rem}.hint a{color:var(--primary);font-weight:600}
form{display:grid;gap:16px}.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.field{position:relative}
.field input,.field textarea{display:block;width:100%;border:0;border-bottom:2px solid var(--outline);border-radius:16px 16px 0 0;background:var(--rose-bg);padding:26px 16px 8px;outline:0;resize:vertical;transition:border-color .2s}
.field textarea{min-height:130px}
.field label{position:absolute;left:16px;top:17px;color:var(--muted);pointer-events:none;transition:top .18s,font-size .18s,color .18s}
.field input:focus,.field textarea:focus{border-color:var(--primary)}
.field input:focus+label,.field input:not(:placeholder-shown)+label,.field textarea:focus+label,.field textarea:not(:placeholder-shown)+label{top:6px;font-size:.75rem;font-weight:600;color:var(--primary)}
.field.bad input,.field.bad textarea{border-color:var(--error)}.err{display:block;margin:6px 16px 0;color:var(--error);font-size:.85rem;font-weight:600}
.count{position:absolute;right:14px;top:8px;font-size:.75rem;color:var(--muted)}
legend{font-weight:700;margin-bottom:10px;padding:0}.picks{display:flex;flex-wrap:wrap;gap:8px}
.pick input{position:absolute;opacity:0;pointer-events:none}
.pick span{display:inline-flex;align-items:center;height:38px;padding:0 16px;border-radius:999px;font-weight:600;font-size:.92rem;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--outline);transition:background .2s,color .2s,border-radius .2s}
.pick input:checked+span{background:var(--primary);color:var(--on-primary);box-shadow:none;border-radius:12px}
.pick input:focus-visible+span{outline:3px solid var(--gold);outline-offset:3px}
.honey{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.msg{padding:14px 16px;border-radius:16px;background:var(--pc);color:var(--on-pc);font-size:.95rem}.msg a{font-weight:700;text-decoration:underline}
.send{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px}
.success{display:grid;justify-items:center;text-align:center;gap:12px;padding:40px 10px}.success[hidden],form[hidden]{display:none}
.snum.big{width:96px;height:96px}.snum.big .i{width:40px;height:40px;stroke-width:2.6}
.foot{grid-column:1/-1;display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;padding:18px 8px 0;color:var(--muted);font-size:.93rem}
.foot nav{display:flex;flex-wrap:wrap;gap:6px 18px}.foot a:hover{color:var(--primary)}

/* case study dialog */
dialog{border:0;padding:0;border-radius:36px;background:var(--surface);color:var(--on);width:min(780px,100% - 24px);max-height:min(88vh,920px);overflow:hidden}
dialog[open]{display:flex;flex-direction:column}
dialog::backdrop{background:var(--scrim);backdrop-filter:blur(6px)}
.m-head{position:relative;overflow:hidden;background:var(--bgc);color:var(--fg);padding:28px 80px 26px 28px;display:flex;gap:18px;align-items:center;flex:none}
.m-head .deco{position:absolute;width:240px;height:240px;right:-70px;top:-110px;color:var(--deco);pointer-events:none}
.m-icon{width:72px;height:72px;flex:none;position:relative}.m-icon img{width:100%;height:100%;border-radius:26%;object-fit:cover}
.m-icon .badge{width:72px;height:72px;color:var(--ibg)}.m-icon .badge .pop{color:var(--ifg);--eye:var(--ibg)}.m-icon .badge .i{width:32px;height:32px}
.m-head .eyebrow{font-size:.78rem}.m-head h3{font-weight:800;font-size:clamp(1.5rem,3.4vw,2.1rem);line-height:1.05;letter-spacing:-.02em;margin:4px 0}
.m-head p{color:var(--sub)}.m-head>div{position:relative}
.m-close{position:absolute;right:20px;top:20px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--chip);color:var(--fg);z-index:2}
.m-body{padding:26px 28px 30px;overflow-y:auto;overscroll-behavior:contain;display:grid;gap:22px}
.m-body h4{margin:0 0 10px;font:700 .85rem 'GSF',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.m-body .ov{font-size:1.05rem;color:var(--muted)}
.m-body .ticks li{font-size:.98rem}.m-body .chip{background:var(--pc);color:var(--on-pc)}
.m-links{display:flex;flex-wrap:wrap;gap:10px}
.toast{position:fixed;left:50%;bottom:28px;translate:-50% 0;z-index:80;padding:12px 20px;border-radius:999px;background:var(--on);color:var(--bg);font-weight:600;opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;transform:translateY(12px)}
.toast.show{opacity:1;transform:none}

@keyframes spin{to{transform:rotate(360deg)}}@keyframes float{50%{transform:translateY(-14px)}}@keyframes pop{50%{transform:scale(1.12)}}
@keyframes morph{0%,100%{border-radius:50%;transform:rotate(0)}33%{border-radius:26%;transform:rotate(60deg)}66%{border-radius:38%;transform:rotate(120deg)}}
@keyframes twinkle{0%,100%{transform:scale(1) rotate(0)}50%{transform:scale(.55) rotate(45deg)}}
@keyframes rise{from{opacity:0;transform:translateY(26px) scale(.96)}}
@media (prefers-reduced-motion:no-preference){
.fr-gold{animation:rock 11s cubic-bezier(.45,0,.55,1) infinite alternate}.fr-plum{animation:rock2 13s cubic-bezier(.45,0,.55,1) infinite alternate}
@keyframes rock{from{transform:rotate(-8deg)}to{transform:rotate(8deg)}}@keyframes rock2{from{transform:rotate(14deg)}to{transform:rotate(-6deg)}}
.spin{animation:spin 24s linear infinite}.unspin{animation:spin 24s linear infinite reverse}.slow{animation:spin 60s linear infinite}
.float{animation:float 5s ease-in-out infinite}.pop{animation:pop 3.2s cubic-bezier(.34,1.56,.64,1) infinite}
.morph{animation:morph 7s ease-in-out infinite}.spark{animation:twinkle 2.8s ease-in-out infinite}
.cookie.spin,.cookie.slow{transform-origin:center}
.js .rv{opacity:0;transform:translateY(26px) scale(.98);transition:opacity .7s,transform .7s cubic-bezier(.2,.9,.3,1.15)}.js .rv.in{opacity:1;transform:none}
.js .pcard.rv.in{transition:transform .35s cubic-bezier(.34,1.56,.64,1),border-radius .35s,opacity .7s}
dialog[open]{animation:rise .35s cubic-bezier(.2,.9,.3,1.15)}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media (max-width:900px){.t-intro,.t-photo{grid-column:1/-1}.t-avail{grid-column:span 7}.t-loc{grid-column:span 5}.stat{grid-column:span 6}
.fcard:first-child,.fcard:last-child,.t-about,.t-rules,.t-contact,.t-form{grid-column:1/-1}.pcard,.svc,.svc:nth-child(n+4),.step{grid-column:span 6}}
@media (max-width:700px){body{padding-left:0;padding-bottom:84px}.skip{left:12px}
.rail{inset:auto 0 0 0;width:auto;height:76px;flex-direction:row;justify-content:space-around;padding:6px 4px;box-shadow:0 -1px 0 var(--outline)}
.logo,.rtog,.rail .tgl{display:none}.rail a.n{width:58px}.rail a.n span{width:50px}.rail a.n:hover span,.rail a.n.on span{width:54px}
main{width:calc(100% - 24px);gap:12px}.t{border-radius:28px;padding:22px}.t-intro{min-height:0}
.pcard,.svc,.svc:nth-child(n+4),.step,.t-avail,.t-loc{grid-column:1/-1}.stat{min-height:130px}.t-kit{grid-template-columns:1fr}.two{grid-template-columns:1fr}
.m-head{padding:22px 70px 20px 20px}.m-icon,.m-icon .badge{width:56px;height:56px}.m-body{padding:20px}dialog{border-radius:28px}.toast{bottom:92px}
/* phones: the theme button sits on the name card and fades out when the card starts to leave */
.tgl.ph-only{display:grid;position:fixed;top:32px;right:28px;z-index:19;width:46px;height:46px;background:var(--rose-bg);color:var(--on);transition:transform .3s,opacity .32s cubic-bezier(.2,0,0,1),scale .32s cubic-bezier(.2,0,0,1),visibility 0s}
.tgl.ph-only.away{opacity:0;scale:.8;visibility:hidden;pointer-events:none;transition:transform .3s,opacity .26s ease-out,scale .26s ease-out,visibility 0s .26s}
.spark.k1,.spark.k2{translate:0 56px}}
@media (max-width:700px) and (prefers-reduced-motion:reduce){.tgl.ph-only.away{scale:1}}
"""

JS = """
(function(){'use strict';
var EMAIL='@@EMAIL@@';
// The form goes to the owner's own Google Apps Script (tools/contact-form.gs),
// which content blockers leave alone. FormSubmit is the second try.
var FORM_URL='@@FORM_URL@@',FORMSUBMIT='https://formsubmit.co/ajax/'+EMAIL;
var CASES=JSON.parse(document.getElementById('cases').textContent);
var root=document.documentElement,$=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var icon=function(n,c){return '<svg class="'+(c||'i')+'" aria-hidden="true"><use href="#i-'+n+'"/></svg>'};

/* theme */
$$('.tgl').forEach(function(b){b.addEventListener('click',function(){
  var dark=root.dataset.theme?root.dataset.theme==='dark':matchMedia('(prefers-color-scheme:dark)').matches;
  root.dataset.theme=dark?'light':'dark';try{localStorage.setItem('pf-theme',root.dataset.theme)}catch(e){}})});

/* hide and show the rail */
var rail=$('.rail'),rtog=$('.rtog');
function railState(){var off=root.classList.contains('rail-off');rtog.setAttribute('aria-expanded',String(!off));
  rtog.setAttribute('aria-label',off?'Keep the navigation open':'Hide the navigation');rtog.title=off?'Keep open':'Hide'}
rtog.addEventListener('click',function(e){var off=root.classList.toggle('rail-off');
  try{localStorage.setItem('pf-rail',off?'off':'on')}catch(x){}railState();
  rail.classList.remove('peek');if(off&&e.detail>0){rail.classList.add('shut');rtog.blur()}});
rail.addEventListener('mouseleave',function(){rail.classList.remove('shut')});railState();
var rpeek=$('.rpeek');
rpeek.addEventListener('click',function(e){e.stopPropagation();rail.classList.remove('shut');var on=rail.classList.toggle('peek');
  rpeek.setAttribute('aria-label',on?'Hide the navigation':'Show the navigation');if(!on){rail.classList.add('shut');rpeek.blur()}});
var scrollT;addEventListener('scroll',function(){root.classList.add('scrolling');clearTimeout(scrollT);scrollT=setTimeout(function(){root.classList.remove('scrolling')},650)},{passive:true});
document.addEventListener('click',function(e){if(rail.classList.contains('peek')&&(!rail.contains(e.target)||e.target.closest('a.n'))){rail.classList.remove('peek');rpeek.setAttribute('aria-label','Show the navigation')}});

/* toast */
var toastEl=$('#toast'),toastT;
function toast(m){toastEl.textContent=m;toastEl.classList.add('show');clearTimeout(toastT);toastT=setTimeout(function(){toastEl.classList.remove('show')},2400)}

/* reveal on scroll */
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});
  $$('.rv').forEach(function(el){io.observe(el)})}else{$$('.rv').forEach(function(el){el.classList.add('in')})}

/* phones: fade the theme button out once the name card starts to leave */
var ptgl=$('.tgl.ph-only');function themeFade(){ptgl.classList.toggle('away',scrollY>36)}
addEventListener('scroll',themeFade,{passive:true});themeFade();

/* the rail shows which section is on screen */
var navs=$$('.rail a.n'),marks=navs.map(function(a){return $(a.getAttribute('href'))}),tick=false;
function spy(){tick=false;var y=innerHeight*.4,on=0;marks.forEach(function(m,i){if(m&&m.getBoundingClientRect().top<=y)on=i});
  if(innerHeight+scrollY>=document.body.scrollHeight-4)on=marks.length-1;
  navs.forEach(function(a,i){a.classList.toggle('on',i===on);if(i===on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(spy)}},{passive:true});spy();

/* project filters */
$$('.filters button').forEach(function(b){b.addEventListener('click',function(){
  $$('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  var f=b.dataset.f;$$('.pcard').forEach(function(c){c.hidden=f!=='all'&&c.dataset.cat!==f})})});

/* case study dialog */
var dlg=$('#case');
function openCase(id){var p=CASES[id];if(!p)return;
  $('#m-head').className='m-head r-'+p.role;
  $('#m-icon').innerHTML=p.app?'<img src="'+p.app+'" alt="">':'<span class="badge"><svg class="cookie spin" aria-hidden="true"><use href="#ck"/></svg><span class="pop">'+icon(p.icon)+'</span></span>';
  $('#m-kicker').textContent=p.kicker;$('#m-title').textContent=p.title;$('#m-tag').textContent=p.tagline;$('#m-ov').textContent=p.overview;
  $('#m-hi').innerHTML=p.highlights.map(function(h){return '<li>'+icon('check')+'<span>'+esc(h)+'</span></li>'}).join('');
  $('#m-stack').innerHTML=p.stack.map(function(s){return '<span class="chip">'+esc(s)+'</span>'}).join('');
  $('#m-links').innerHTML=p.links.map(function(l,i){return '<a class="btn '+(i?'tonal':'filled')+'" href="'+esc(l[1])+'" target="_blank" rel="noopener">'+icon(l[2])+esc(l[0])+'</a>'}).join('');
  if(dlg.showModal){dlg.showModal();$('.m-body',dlg).scrollTop=0}else{location.href=p.links[0][1]}}
$$('[data-case]').forEach(function(b){b.addEventListener('click',function(){openCase(b.dataset.case)})});
$('#m-close').addEventListener('click',function(){dlg.close()});
dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});

/* copy email, local time */
$('#copy-mail').addEventListener('click',function(){
  if(navigator.clipboard)navigator.clipboard.writeText(EMAIL).then(function(){toast('Email address copied')},function(){toast(EMAIL)});else toast(EMAIL)});
function clock(){try{$('#dhaka-time').textContent=new Intl.DateTimeFormat('en-GB',{hour:'numeric',minute:'2-digit',hour12:true,timeZone:'Asia/Dhaka'}).format(new Date())}catch(e){}}
clock();setInterval(clock,30000);

/* contact form: Apps Script, then FormSubmit, then a mailto fallback */
var form=$('#contact-form'),box=$('#form-msg'),btn=$('#f-submit'),lbl=$('.lbl',btn),success=$('#form-success'),count=$('#f-count');
var F={name:$('#f-name'),email:$('#f-email'),message:$('#f-msg')};
var RULES={name:function(v){return v.length>=2||'Please tell me your name.'},
  email:function(v){return /^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(v)||"That email doesn't look quite right."},
  message:function(v){return v.length>=10||'A few more words, please (10+ characters).'}};
function check(k){var el=F[k],res=RULES[k](el.value.trim()),field=el.closest('.field'),err=$('.err',field);
  if(res===true){field.classList.remove('bad');el.removeAttribute('aria-invalid');if(err)err.remove();return true}
  field.classList.add('bad');el.setAttribute('aria-invalid','true');
  if(!err){err=document.createElement('span');err.className='err';err.id=el.id+'-err';field.appendChild(err);el.setAttribute('aria-describedby',err.id)}
  err.textContent=res;return false}
Object.keys(F).forEach(function(k){
  F[k].addEventListener('input',function(){if(F[k].closest('.field').classList.contains('bad'))check(k)});
  F[k].addEventListener('blur',function(){if(F[k].value.trim())check(k)})});
F.message.addEventListener('input',function(){count.textContent=F.message.value.length+' / 2000'});
function mailto(d){return 'mailto:'+EMAIL+'?subject='+encodeURIComponent('Project inquiry from '+d.name)+'&body='+encodeURIComponent(d.message+'\\n\\n'+d.name+' ('+d.email+')\\nProject: '+d.project)}
function fail(d,serverMsg){box.innerHTML=(serverMsg?esc(serverMsg)+'<br>':"The message couldn't be sent from here right now. ")+
  '<a href="'+mailto(d)+'">Send it with your email app</a> (your text is already filled in), or write to <a href="mailto:'+EMAIL+'">'+EMAIL+'</a>.';box.hidden=false}
function done(name){form.hidden=true;success.hidden=false;$('#success-text').textContent='Thanks, '+name.split(' ')[0]+". I'll get back to you soon.";
  form.reset();count.textContent='0 / 2000';toast('Message sent. Talk soon!');$('#send-another').focus({preventScroll:true})}
form.addEventListener('submit',function(e){e.preventDefault();box.hidden=true;
  var d={name:F.name.value.trim(),email:F.email.value.trim(),message:F.message.value.trim(),
    project:(form.querySelector('input[name="project"]:checked')||{}).value||'Not specified'};
  if(form.elements._honey.value){done(d.name||'friend');return}
  var ok=['name','email','message'].map(check).every(Boolean);
  if(!ok){var bad=form.querySelector('[aria-invalid="true"]');if(bad)bad.focus();return}
  btn.disabled=true;lbl.textContent='Sending…';
  var data={name:d.name,email:d.email,project:d.project,message:d.message};
  // text/plain keeps the request "simple": Apps Script does not answer a CORS preflight
  var tries=[];
  if(FORM_URL)tries.push([FORM_URL,{'Content-Type':'text/plain;charset=utf-8'},data]);
  tries.push([FORMSUBMIT,{'Content-Type':'application/json',Accept:'application/json'},
    {name:d.name,email:d.email,project:d.project,message:d.message,
      _subject:'New project inquiry from '+d.name+' (portfolio)',_replyto:d.email,_template:'table',_captcha:'false'}]);
  var serverMsg='';
  function attempt(i){
    if(i>=tries.length){fail(d,serverMsg);return Promise.resolve()}
    var t=tries[i],ctrl='AbortController' in window?new AbortController():null,timer=setTimeout(function(){if(ctrl)ctrl.abort()},15000);
    return fetch(t[0],{method:'POST',headers:t[1],body:JSON.stringify(t[2]),signal:ctrl?ctrl.signal:undefined})
      .then(function(res){return res.json().catch(function(){return {}}).then(function(j){
        clearTimeout(timer);if(res.ok&&String(j.success)==='true'){done(d.name);return}
        if(j&&j.message)serverMsg=j.message;return attempt(i+1)})},
      function(){clearTimeout(timer);return attempt(i+1)})}
  attempt(0).catch(function(){fail(d)}).then(function(){btn.disabled=false;lbl.textContent='Send message'})});
$('#send-another').addEventListener('click',function(){success.hidden=true;form.hidden=false;F.name.focus()});
$$('[data-quote]').forEach(function(a){a.addEventListener('click',function(){
  var r=form.querySelector('input[name="project"][value="'+a.dataset.quote+'"]');if(r)r.checked=true;
  if(success.hidden===false){success.hidden=true;form.hidden=false}})});
/* the frame's shape change is SVG animation: stop it for people who ask for less motion */
if(matchMedia('(prefers-reduced-motion:reduce)').matches){var ph=$('.avatar .ph');if(ph&&ph.pauseAnimations)ph.pauseAnimations()}
window.__pfOK=true;
})();
"""


def page():
    nav = [("home", "Home", "#top"), ("grid", "Work", "#work"), ("user", "About", "#about"), ("tool", "Services", "#services"), ("send", "Contact", "#contact")]
    css = (CSS.replace("@@FONT@@", data_uri("GoogleSansFlex-subset.woff2", "font/woff2"))
           .replace("@@OUTFIT@@", data_uri("Outfit-subset.woff2", "font/woff2")).replace("@@SIG@@", data_uri("signature.png", "image/png")).replace("@@LIGHT@@", LIGHT).replace("@@DARK@@", DARK))
    title = f"{NAME} · Developer & Automation Builder"
    favicon = ("data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-50 -50 100 100'%3E%3Cg fill='%23A8243B' stroke='%23A8243B'%3E"
               "%3Ccircle r='40'/%3E%3Ccircle r='40' fill='none' stroke-width='16' stroke-dasharray='0 20.944' stroke-linecap='round'/%3E%3C/g%3E"
               "%3Cpath d='M-9-20V10a8 8 0 0 0 8 8h14' fill='none' stroke='%23fff' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")
    ld = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": NAME, "alternateName": "Likhon", "url": SITE,
                     "jobTitle": "Software Engineering Student · Flutter & Android Developer", "email": "mailto:" + EMAIL,
                     "image": "https://avatars.githubusercontent.com/u/102575935?v=4", "address": {"@type": "PostalAddress", "addressCountry": "BD"},
                     "sameAs": [GITHUB, INSTAGRAM],
                     "knowsAbout": ["Flutter", "Dart", "Kotlin", "Jetpack Compose", "Android", "Python", "pandas", "TypeScript", "React",
                                    "JavaScript", "Browser extensions", "Manifest V3", "Automation"]})
    rules = "".join(f"<li>{ic('check')}<span><b>{E(a)}</b><span>{E(b)}</span></span></li>" for a, b in RULES)
    return f"""<!DOCTYPE html>
<!-- Generated by tools/build.py. Edit the data there, then run it again. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(DESCRIPTION)}">
<meta name="author" content="{NAME}">
<meta name="theme-color" content="#FFDADB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1A1112" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Likhon">
<meta property="og:url" content="{SITE}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="Flutter and Android apps, web tools, browser extensions and Python automations, built lightweight and privacy-first in Bangladesh.">
<meta property="og:image" content="https://avatars.githubusercontent.com/u/102575935?v=4">
<meta property="og:image:alt" content="Portrait of {NAME}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{favicon}">
<script type="application/ld+json">{ld}</script>
<script>(function(){{var d=document.documentElement;d.classList.add('js');try{{var t=localStorage.getItem('pf-theme');if(t==='light'||t==='dark')d.dataset.theme=t;if(localStorage.getItem('pf-rail')==='off')d.classList.add('rail-off')}}catch(e){{}}setTimeout(function(){{if(!window.__pfOK)d.classList.remove('js')}},4000)}})();</script>
<style>{css}</style>
</head>
<body>
{sprite()}
<a class="skip" href="#work">Skip to projects</a>
<aside class="rail" aria-label="Sections"><a class="logo" href="#top" aria-label="Likhon: back to top"><svg class="cookie" viewBox="-45 -45 90 90" aria-hidden="true"><g class="fr-gold"><use href="#frp" transform="scale(1.1)"/></g><use class="fr-main" href="#frp"/></svg><span class="sig"></span></a>
{"".join(f'<a class="n" href="{h}"><span>{ic(icn)}</span>{l}</a>' for icn, l, h in nav)}{RAILTOG}{TOGGLE}{RAILPEEK}</aside>
{TOGGLE.replace('class="tgl"', 'class="tgl ph-only"')}
<main id="top">
<div class="t t-intro">{spark("k1")}{spark("k2")}<span class="place">{ic("pin")}{PLACE}</span><h1>Raisul Islam<br>Likhon</h1>
<p class="sub">{E(TAGLINE)}</p>
<div class="cta"><a class="btn filled" href="#contact">{ic("send")}Start a project</a><a class="btn outline" href="#work">See my work</a></div></div>
<div class="t t-photo"><span class="pill float"></span><span class="blob morph"></span>{avatar()}</div>
<div class="t t-avail rv"><i class="pop"></i><b>Available for new projects</b></div>
<div class="t t-loc rv">{ic("pin")}<div><b>Dhaka</b><br><small>GMT+6 · DIU</small></div></div>
{stats()}
{head("Projects", "work")}
{fcards()}
{filters()}
{pcards()}
{noscript()}
{head("About", "about")}
<div class="t t-about rv">{"".join(f"<p>{E(p)}</p>" for p in ABOUT)}</div>
<div class="t t-rules rv"><h3>How I build</h3><ul>{rules}</ul></div>
{toolkit()}
{head("Services", "services")}
{services()}
{head("Process", "process")}
{steps()}
{head("Contact", "contact")}
{contact()}
<footer class="foot"><span>© 2026 {NAME} · Built as a single HTML file</span>
<nav aria-label="Footer"><a href="#work">Work</a><a href="#about">About</a><a href="#services">Services</a><a href="{GITHUB}">GitHub</a><a href="{INSTAGRAM}">Instagram</a><a href="mailto:{EMAIL}">Email</a></nav></footer>
</main>
<dialog id="case" aria-labelledby="m-title"><div class="m-head" id="m-head">{cookie("deco slow")}<span class="m-icon" id="m-icon"></span>
<div><span class="eyebrow" id="m-kicker"></span><h3 id="m-title"></h3><p id="m-tag"></p></div>
<button class="m-close" id="m-close" type="button" aria-label="Close">{ic("close")}</button></div>
<div class="m-body"><p class="ov" id="m-ov"></p><div><h4>Highlights</h4><ul class="ticks" id="m-hi"></ul></div>
<div><h4>Built with</h4><div class="chips" id="m-stack"></div></div><div class="m-links" id="m-links"></div></div></dialog>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script type="application/json" id="cases">{cases_json()}</script>
<script>{JS.replace("@@EMAIL@@", EMAIL).replace("@@FORM_URL@@", FORM_URL)}</script>
</body>
</html>
"""


if __name__ == "__main__":
    doc = page()
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("index.html", len(doc.encode()) // 1024, "KB")
