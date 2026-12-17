#!/usr/bin/env python3
"""Builds nidi.life: index.html (one long page, both languages) and the
two old Why URLs, which now point at its #why section.

Copy is written side by side as  [[ English ||| Español ]]  and expanded
into two spans with lang attributes; the page shows one of them. *word*
becomes the italic run Lola puts in every headline. Everything the app's
voice rules forbid (dashes, exclamation marks, urgency) is kept out of
the copy here, not filtered afterwards: read docs/voice.md in nidi-app.

Design source: Lola's guideline (Nidi_Guidelines.pdf) and the app's own
tokens; scratchpad notes in nidi-app/docs/design. The structure follows
how heare.app tells its story (hook, the moment, three steps, proof,
trust, the app, questions, one last ask), in Nidi's own voice.

APP_LIVE: False until Apple releases the app. While it is False, every
call to action is the email form; flip it and run this again and they
all become the store badges. Since 2026-11-10 (Maru: "debería tener los íconos de Apple y Google Play para que cada uno descargue lo que necesita"):
the official App Store and Google Play badges side by side, no "Let's begin", no line about iPhone or Android, and the free days (7 since 2026-11-16, with the 1.0.3 store versions; nidis created before keep 14)
said only in "Free to start". The header button "Download" goes to the right store on a phone and to the badges elsewhere.

Run from the repo root:  python3 scripts/build-home.py
"""

import os
import re

ROOT = os.path.join(os.path.dirname(__file__), '..')
APP_LIVE = True
APP_STORE_URL = 'https://apps.apple.com/app/apple-store/id6774968835?pt=128973002&ct=nidi_web&mt=8'

# PLAY_LIVE: True since Google published Nidi on 2026-11-10: the Google
# Play badge shows next to the App Store one.
# The invitation page (404.html) has its own PLAY_LIVE.
PLAY_LIVE = True
PLAY_URL = 'https://play.google.com/store/apps/details?id=life.nidi.app&referrer=utm_source%3Dnidi_web%26utm_medium%3Dweb%26utm_campaign%3Dnidi_web'

# The wordmark artwork lives in index.html (every build script reads it
# from there), so it is lifted from the page this overwrites.
_old = open(os.path.join(ROOT, 'index.html')).read()
_s = _old.index('<svg class="wordmark"')
WORDMARK = _old[_s:_old.index('</svg>', _s) + len('</svg>')]
WORDMARK_CTA = WORDMARK.replace('class="wordmark"', 'class="wordmark wordmark-cream" aria-hidden="true"', 1) \
                       .replace('role="img" aria-label="nidi" ', '')

TEMPLATE = r'''<!doctype html>
<html lang="@@LANG@@" data-live="@@LIVE@@" data-play="@@PLAY@@">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>@@TITLE@@</title>
    <meta name="description" content="@@DESC@@" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="https://nidi.life@@PATH@@" />
    <link rel="alternate" hreflang="en" href="https://nidi.life/" />
    <link rel="alternate" hreflang="es" href="https://nidi.life/es/" />
    <link rel="alternate" hreflang="x-default" href="https://nidi.life/" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Nidi" />
    <meta property="og:locale" content="@@OGLOCALE@@" />
    <meta property="og:title" content="@@TITLE@@" />
    <meta property="og:description" content="@@DESC@@" />
    <meta property="og:url" content="https://nidi.life@@PATH@@" />
    <meta property="og:image" content="https://nidi.life/assets/og.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="@@OGALT@@" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="@@TITLE@@" />
    <meta name="twitter:description" content="@@DESC@@" />
    <meta name="twitter:image" content="https://nidi.life/assets/og.png" />
    <meta name="p:domain_verify" content="193c94ba4e70e3d617a628a346d17bf1" />
    <meta name="business-profile-verification" content="Rc4_A5kZysMCWrzPucWZdGg9H9n92X_Nn0KqBCVWFAE">
    <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
    <meta name="theme-color" content="#F4EFE7" />
    <meta name="color-scheme" content="light" />
    <link rel="preload" href="/assets/fonts/Lora-Regular.ttf" as="font" type="font/ttf" crossorigin />
    <link rel="preload" href="/assets/fonts/HankenGrotesk-Light.ttf" as="font" type="font/ttf" crossorigin />
    <script type="application/ld+json">
      {"@context":"https://schema.org","@graph":[
        {"@type":"Organization","@id":"https://nidi.life/#org","name":"Nidi","url":"https://nidi.life/","logo":"https://nidi.life/assets/favicon.svg","sameAs":["https://www.instagram.com/hello.nidi/"],"parentOrganization":{"@type":"Organization","name":"BALK Creative Studio"}},
        {"@type":"WebSite","@id":"https://nidi.life/#site","url":"https://nidi.life/","name":"Nidi","inLanguage":["en","es"],"publisher":{"@id":"https://nidi.life/#org"}},
        {"@type":"WebPage","url":"https://nidi.life@@PATH@@","name":"@@TITLE@@","description":"@@DESC@@","inLanguage":"@@LANG@@","isPartOf":{"@id":"https://nidi.life/#site"}}
      ]}
    </script>
    <script>
      // One URL per language. On the English address, a first visit from a
      // browser set to Spanish goes to /es/ once, and a choice made with the
      // EN / ES links is kept. The Spanish address is never moved unless the
      // link says ?lang=en, so a shared Spanish link stays Spanish.
      // Every other part of the link (?ref=ar-london) travels with the move,
      // or the visit and the store buttons lose their label (2026-11-12).
      (function () {
        var params = new URLSearchParams(location.search);
        var here = "@@LANG@@", q = params.get("lang"), stored = null;
        try { stored = localStorage.getItem("nidi-lang"); } catch (e) {}
        params.delete("lang");
        var rest = params.toString() ? "?" + params.toString() : "";
        var go = null;
        if (here === "en") {
          var wantEs = q ? q === "es" : stored ? stored === "es" : (navigator.language || "").toLowerCase().indexOf("es") === 0;
          if (wantEs) go = "/es/";
        } else if (q === "en") go = "/";
        if (go) location.replace(go + rest + location.hash);
        else if (q) history.replaceState(null, "", location.pathname + rest + location.hash);
      })();
    </script>
    <style>
      @font-face { font-family: "Lora"; src: url(/assets/fonts/Lora-Regular.ttf) format("truetype"); font-weight: 400; font-style: normal; font-display: swap; }
      @font-face { font-family: "Lora"; src: url(/assets/fonts/Lora-Italic.ttf) format("truetype"); font-weight: 400; font-style: italic; font-display: swap; }
      @font-face { font-family: "Hanken Grotesk"; src: url(/assets/fonts/HankenGrotesk-Light.ttf) format("truetype"); font-weight: 300; font-style: normal; font-display: swap; }
      @font-face { font-family: "Hanken Grotesk"; src: url(/assets/fonts/HankenGrotesk-Medium.ttf) format("truetype"); font-weight: 500; font-style: normal; font-display: swap; }

      :root {
        /* Lola's neutrals (guideline p.32) and the app's text tint. */
        --ink: #2a241d;
        --cream: #f4efe7;
        --paper: #fffef8;
        --ink2: #74695a;
        --line: rgba(42, 36, 29, 0.15);
        --hair: rgba(42, 36, 29, 0.09);
        /* Personal colours stand for people and nothing else (p.35):
           here they only ever colour an orb. Olive and lavender are the
           pair Lola chose to introduce the brand. */
        --olive: #87995b;
        --lavender: #9890b0;
        --honey: #e2a75a;
        --serif: "Lora", Georgia, "Times New Roman", serif;
        --sans: "Hanken Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
        --gutter: max(24px, calc((100vw - 1160px) / 2));
        --ease-out: cubic-bezier(0, 0, 0.58, 1);
      }
      * { box-sizing: border-box; }
      html { scroll-behavior: smooth; -webkit-text-size-adjust: 100%; }
      body {
        margin: 0;
        background: var(--paper);
        color: var(--ink);
        font-family: var(--sans);
        font-weight: 300;
        font-size: 18px;
        line-height: 1.55;
        -webkit-font-smoothing: antialiased;
        font-synthesis: none;
        overflow-x: hidden;
      }
      img, svg { display: block; max-width: 100%; }
      .hero-grid > *, .split > *, .row > *, .arrival-grid > *, .free-grid > * { min-width: 0; }
      a { color: inherit; }
      em { font-style: italic; }
      :focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; border-radius: 4px; }
      .sr-only { position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }
      .skip { position: absolute; left: 16px; top: -60px; background: var(--ink); color: var(--paper); padding: 10px 16px; border-radius: 999px; z-index: 100; text-decoration: none; }
      .skip:focus { top: 12px; }
      .wrap { width: min(1160px, calc(100% - 48px)); margin-inline: auto; }

      /* ── Type (Lola p.26, scaled for a browser) ─────────────────── */
      h1, h2, h3, h4 { margin: 0; font-family: var(--serif); font-weight: 400; text-wrap: balance; }
      h1 { font-size: clamp(34px, 6.1vw, 84px); line-height: 1.06; letter-spacing: -0.012em; }
      html[lang="es"] h1 { font-size: clamp(34px, 5.3vw, 72px); }
      h2 { font-size: clamp(34px, 4.7vw, 62px); line-height: 1.1; letter-spacing: -0.008em; }
      h3 { font-size: clamp(27px, 3.1vw, 40px); line-height: 1.15; }
      h4 { font-size: 22px; line-height: 1.25; }
      p { margin: 0; text-wrap: pretty; }
      .eyebrow { font-weight: 500; font-size: 12px; line-height: 14px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink2); margin-bottom: 20px; }
      .lead { font-size: clamp(19px, 2vw, 23px); line-height: 1.5; color: var(--ink); max-width: 34em; }
      .muted { color: var(--ink2); }
      section { position: relative; padding-block: clamp(76px, 10vw, 148px); }
      section[id], .scroll-anchor { scroll-margin-top: 72px; }
      .bg-cream { background: var(--cream); }
      .bg-paper { background: var(--paper); }
      .bg-ink { background: var(--ink); color: var(--cream); }
      .bg-ink .eyebrow, .bg-ink .muted { color: rgba(244, 239, 231, 0.62); }

      /* ── Buttons and the email form (same controls as the app) ──── */
      .btn { display: inline-flex; align-items: center; justify-content: center; min-height: 52px; padding: 0 28px; border: 0; border-radius: 999px; background: var(--ink); color: var(--paper); font-family: var(--sans); font-weight: 500; font-size: 17px; text-decoration: none; cursor: pointer; transition: transform 0.4s var(--ease-out), background 0.4s var(--ease-out); }
      .btn:hover { background: #3d352b; }
      .btn:active { transform: scale(0.985); }
      .btn:disabled { opacity: 0.55; cursor: default; }
      .btn { white-space: nowrap; }
      .btn-sm { min-height: 44px; padding: 0 20px; font-size: 15px; }
      .btn-light { background: var(--cream); color: var(--ink); }
      .btn-light:hover { background: #fff; }
      form.wl { display: flex; gap: 10px; max-width: 460px; }
      form.wl input[type="email"] { flex: 1; min-width: 0; min-height: 52px; font-family: var(--serif); font-size: 16px; line-height: 22px; color: var(--ink); background: var(--paper); border: 1px solid var(--line); border-radius: 8px; padding: 12px 16px; }
      form.wl input[type="email"]::placeholder { color: #b0a596; }
      form.wl input[type="email"][aria-invalid="true"] { border-color: #cc644c; box-shadow: 0 0 0 1px #cc644c; }
      .wl-done, .wl-error { margin-top: 14px; font-size: 16px; }
      .wl-error { color: #a8442e; }
      .wl-note { margin-top: 14px; font-size: 14px; color: var(--ink2); }
      .bg-ink .wl-note { color: rgba(244, 239, 231, 0.62); }
      .live-only { display: none; }
      html[data-live="true"] .live-only { display: block; }
      html[data-live="true"] .soon-only { display: none; }
      html[data-live="true"] a.live-only.btn { display: inline-flex; }
      .play-only { display: none; }
      html[data-play="true"] .play-only { display: block; }
      .play-only a { color: inherit; }
      /* The store badges, official artwork in /assets/badges (self-hosted: no visitor talks to Apple or Google until they tap).
         Both stand 48px tall; Google's PNG carries transparent padding, cropped by its box. */
      .stores { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; }
      html[data-live="true"] .stores.live-only { display: flex; }
      .store { display: block; line-height: 0; border-radius: 9px; }
      .store img { display: block; height: 48px; width: auto; }
      .store.gp { width: 161px; height: 48px; overflow: hidden; }
      html[data-play="true"] .store.gp.play-only { display: block; }
      .store.gp img.en { height: 71.4px; margin: -11.7px 0 0 -11.7px; }
      .store.gp img.es { height: 62.5px; margin: -7.3px 0 0 0; }
      .store:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
      .finale .stores { justify-content: center; }
      @media (max-width: 520px) { form.wl { flex-direction: column; } form.wl .btn { width: 100%; } }

      /* ── Header ───────────────────────────────────────────────────── */
      header.top { position: sticky; top: 0; z-index: 50; background: rgba(244, 239, 231, 0.88); backdrop-filter: saturate(1.2) blur(14px); -webkit-backdrop-filter: saturate(1.2) blur(14px); border-bottom: 1px solid transparent; transition: border-color 0.4s var(--ease-out); }
      header.top.scrolled { border-bottom-color: var(--hair); }
      .bar { display: flex; align-items: center; justify-content: space-between; gap: 20px; min-height: 68px; }
      #home { display: inline-flex; align-items: center; min-height: 44px; }
      .wordmark { height: 30px; width: auto; animation: appear 0.8s var(--ease-out) both; }
      .wordmark path { fill: currentColor; }
      .wordmark-cream { color: var(--cream); }
      nav.links { display: flex; gap: 6px; margin-left: auto; }
      nav.links a { font-size: 15px; font-weight: 500; text-decoration: none; color: var(--ink2); padding: 10px 14px; min-height: 44px; display: inline-flex; align-items: center; border-radius: 999px; transition: color 0.3s; }
      nav.links a:hover { color: var(--ink); }
      .lang { display: flex; align-items: center; font-size: 12px; letter-spacing: 0.06em; }
      .lang a { font-weight: 500; color: var(--ink2); min-height: 44px; min-width: 40px; padding: 0 6px; display: inline-flex; align-items: center; justify-content: center; text-decoration: none; }
      .lang a[aria-current="true"] { color: var(--ink); }
      .lang .sep { width: 1px; height: 14px; background: var(--line); }
      @media (max-width: 880px) { nav.links { display: none; } .bar { gap: 8px; } .bar .lang { margin-left: auto; } }
      @keyframes appear { from { opacity: 0; } to { opacity: 1; } }

      /* ── The orb: two nests, breathing ───────────────────────────── */
      /* Nine-stop falloff measured off Lola's Figma, flat for the inner
         third and gone into paper at the rim; a hairline ring or it
         reads as a smudge. It breathes 1.000 to 1.077 over 2.5s, and
         two orbs are never quite in step: they are near, not in sync. */
      .orb { --c: var(--olive); --bg: var(--paper); --size: 260px; width: var(--size); height: var(--size); border-radius: 50%; position: relative; border: 1.25px solid color-mix(in srgb, var(--c) 68%, var(--bg));
        background: radial-gradient(circle closest-side,
          var(--c) 0%, color-mix(in srgb, var(--bg) 1%, var(--c)) 36.2%, color-mix(in srgb, var(--bg) 5.5%, var(--c)) 51.5%,
          color-mix(in srgb, var(--bg) 13.2%, var(--c)) 62.9%, color-mix(in srgb, var(--bg) 24.8%, var(--c)) 72.3%,
          color-mix(in srgb, var(--bg) 39.6%, var(--c)) 80.6%, color-mix(in srgb, var(--bg) 57.5%, var(--c)) 88%,
          color-mix(in srgb, var(--bg) 78.4%, var(--c)) 94.6%, var(--bg) 100%); }
      .orb.on-cream { --bg: var(--cream); }
      .orb.lav { --c: var(--lavender); }
      .breathes { animation: breathe 2.5s ease-in-out infinite; }
      @keyframes breathe { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.077); } }

      /* ── Hero ─────────────────────────────────────────────────────── */
      .hero { background: var(--cream); padding-block: clamp(40px, 6vw, 88px) clamp(72px, 9vw, 130px); overflow: hidden; }
      .hero-grid { display: grid; gap: 56px; align-items: center; }
      @media (min-width: 940px) { .hero-grid { grid-template-columns: 1.3fr 0.8fr; gap: 48px; } }
      .hero .lead { margin-top: 28px; }
      .hero .cta { margin-top: 36px; }
      /* A window's shadow drifting over paper: time passing in another house. */
      .light { position: absolute; inset: -20% -10%; pointer-events: none; background: linear-gradient(104deg, transparent 32%, rgba(255, 254, 248, 0.62) 46%, rgba(255, 254, 248, 0.0) 60%); animation: drift 16s ease-in-out infinite alternate; }
      @keyframes drift { from { transform: translateX(-14%); } to { transform: translateX(14%); } }
      .hero > .wrap { position: relative; }
      .homes { position: relative; min-height: clamp(360px, 38vw, 470px); }
      .home { position: absolute; display: flex; flex-direction: column; align-items: center; gap: 20px; text-align: center; }
      .home p { font-size: clamp(14px, 1.2vw, 17px); line-height: 1.25; max-width: 10.5em; text-wrap: balance; letter-spacing: -0.01em; opacity: 0; animation: arrive 1.1s var(--ease-out) forwards; }
      .home-a { left: 4%; bottom: 0; }
      .home-a .orb { --size: clamp(170px, 19vw, 240px); }
      .home-a p { animation-delay: 0.9s; }
      .home-b { right: 2%; top: 0; }
      .home-b .orb { --size: clamp(92px, 10vw, 128px); }
      .home-b p { animation-delay: 1.9s; }
      .drifts-a { animation: float 11s ease-in-out infinite alternate; }
      .drifts-b { animation: float 13s ease-in-out -4s infinite alternate; }
      @keyframes float { from { transform: translate(0, 0); } to { transform: translate(8px, -12px); } }
      /* Words arrive from a third of their strength, never from nothing. */
      @keyframes arrive { from { opacity: 0.0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
      @media (max-width: 939px) { .homes { min-height: 380px; } .home-a .orb { --size: 190px; } .home-b .orb { --size: 104px; } }

      /* ── Pillars ──────────────────────────────────────────────────── */
      .pillars { padding-block: 0; background: var(--paper); border-bottom: 1px solid var(--hair); }
      .pillar-grid { display: grid; }
      .pillar { padding: 34px 0; border-top: 1px solid var(--hair); }
      .pillar:first-child { border-top: 0; }
      .pillar .eyebrow { margin-bottom: 10px; color: var(--ink); }
      @media (min-width: 820px) { .pillar-grid { grid-template-columns: repeat(3, 1fr); } .pillar { border-top: 0; border-left: 1px solid var(--hair); padding: 44px 36px; } .pillar:first-child { border-left: 0; padding-left: 0; } }

      /* ── Her words, up where they are felt ───────────────────────── */
      .stand { padding-block: clamp(72px, 9vw, 128px); }
      .stand { text-align: center; padding-block: clamp(96px, 12vw, 176px); }
      .stand blockquote { margin: 0 auto; max-width: 15em; font-family: var(--serif); font-style: normal; font-size: clamp(32px, 4.8vw, 64px); line-height: 1.14; letter-spacing: -0.008em; text-wrap: balance; }
      .stand-by { margin-top: 32px; max-width: 34em; font-size: 17px; color: var(--ink2); }
      .stand-by a { color: var(--ink); text-underline-offset: 4px; text-decoration-thickness: 1px; white-space: nowrap; }
      /* ── The moment ───────────────────────────────────────────────── */
      .split { display: grid; gap: 48px; align-items: center; }
      @media (min-width: 900px) { .split { grid-template-columns: 1fr 1fr; gap: 88px; } .split.flip > :first-child { order: 2; } }
      .photo { border-radius: 4px; overflow: hidden; background: var(--cream); }
      .bg-ink .photo { background: #3a322a; }
      .photo img { width: 100%; height: auto; }
      .scenes { margin-top: 40px; display: grid; gap: 0; }
      .scene { padding: 22px 0; border-top: 1px solid var(--hair); }
      .scene .eyebrow { margin-bottom: 6px; }
      .scene p { font-family: var(--serif); font-size: 20px; line-height: 1.4; }
      .scene p.eyebrow { font-family: var(--sans); font-size: 12px; line-height: 14px; }
      .resolve { margin-top: 36px; font-size: 20px; max-width: 28em; }

      /* ── How it works ─────────────────────────────────────────────── */
      .steps { margin-top: 44px; display: grid; gap: 0; }
      .step { padding: 28px 0; border-top: 1px solid var(--line); display: grid; gap: 8px; }
      .step h3 { font-size: clamp(25px, 2.6vw, 32px); }
      .step p { color: var(--ink2); max-width: 30em; }
      .photo.tall { max-width: 460px; }

      /* ── Arrival: the orb, opened ────────────────────────────────── */
      .arrival { background: var(--cream); overflow: hidden; }
      .arrival-grid { display: grid; gap: 56px; align-items: center; }
      @media (min-width: 900px) { .arrival-grid { grid-template-columns: 1fr 380px; gap: 96px; } }
      .arrival .lead { margin-top: 24px; }
      .p-orb { transition: transform 0.7s var(--ease-out); }
      .p-orb:hover { transform: scale(1.04); }
      .p-orb:hover .orb { filter: brightness(1.05) saturate(1.05); }
      .p-ring { position: absolute; inset: 0; border-radius: 50%; border: 1.25px solid var(--olive); opacity: 0; pointer-events: none; animation: ring 5s ease-out 1.2s infinite; }
      .phone:not([data-state="idle"]) .p-ring { animation: none; }
      @keyframes ring { 0% { transform: scale(1); opacity: 0.5; } 55%, 100% { transform: scale(1.5); opacity: 0; } }
      .hint { margin-top: 28px; font-size: 14px; color: var(--ink2); letter-spacing: 0.02em; }
      .phone { position: relative; width: min(340px, 82vw); aspect-ratio: 9 / 18.4; border-radius: 46px; overflow: hidden; background: var(--paper); box-shadow: 0 30px 70px rgba(42, 36, 29, 0.16), 0 0 0 1px var(--hair); margin-inline: auto; isolation: isolate; }
      .p-idle { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: flex-start; padding: 0 24px; transition: opacity 0.7s var(--ease-out); }
      .p-status { position: absolute; left: 0; right: 0; top: 0; height: 52px; display: flex; align-items: center; padding: 6px 30px 0; font-weight: 500; font-size: 14px; }
      .p-status i { position: absolute; left: 50%; top: 12px; width: 92px; height: 27px; margin-left: -46px; border-radius: 99px; background: #0b0a09; }
      .p-greet { margin-top: 62px; display: flex; align-items: center; gap: 12px; }
      .av { width: 34px; height: 34px; border-radius: 50%; background: var(--honey); box-shadow: 0 0 0 2px var(--paper), 0 0 0 3px var(--honey); display: grid; place-items: center; color: var(--paper); font-size: 15px; font-weight: 500; flex: none; }
      .gr { font-family: var(--serif); font-style: italic; font-size: 14px; line-height: 1.2; max-width: 11em; }
      .p-tabs { position: absolute; left: 14px; right: 14px; bottom: 14px; height: 50px; border-radius: 999px; background: var(--paper); box-shadow: 0 6px 14px rgba(42, 36, 29, 0.08), 0 0 0 1px var(--hair); display: flex; align-items: center; justify-content: space-between; padding: 0 5px; font-size: 12px; font-weight: 500; }
      .p-tabs span, .p-tabs b { flex: 1 1 0; min-width: 0; text-align: center; }
      .p-tabs b { background: var(--ink); color: var(--paper); border-radius: 999px; height: 40px; display: grid; place-items: center; font-weight: 500; }
      .p-whisper { margin-top: 26px; font-size: 28px; line-height: 1.08; letter-spacing: -0.045em; max-width: 9em; }
      .p-label { margin-top: 26px; font-weight: 500; font-size: 10px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--ink2); }
      .p-orb { position: absolute; left: 50%; top: 58%; width: 62%; aspect-ratio: 1; margin: -31% 0 0 -31%; border: 0; padding: 0; background: none; cursor: pointer; border-radius: 50%; }
      .p-orb .orb { --size: 100%; width: 100%; height: 100%; }
      .p-grow { position: absolute; left: 50%; top: 58%; width: 62%; aspect-ratio: 1; margin: -31% 0 0 -31%; transform: scale(0.0001); pointer-events: none; z-index: 1; }
      .p-grow .orb { --size: 100%; width: 100%; height: 100%; }
      .p-wash { position: absolute; inset: 0; z-index: 2; opacity: 0; pointer-events: none; background: linear-gradient(180deg, color-mix(in srgb, var(--olive) 100%, var(--paper)) 0%, color-mix(in srgb, var(--paper) 22%, var(--olive)) 38%, color-mix(in srgb, var(--paper) 78%, var(--olive)) 72%, var(--paper) 100%); transition: opacity 1.1s var(--ease-out) 0.35s; }
      .p-open { position: absolute; inset: 0; z-index: 3; padding: 66px 22px 22px; display: flex; flex-direction: column; opacity: 0; pointer-events: none; color: var(--paper); }
      .p-meta { font-weight: 500; font-size: 10px; letter-spacing: 0.12em; text-transform: uppercase; opacity: 0; transition: opacity 0.8s var(--ease-out) 0.9s; }
      .p-close { position: absolute; top: 18px; right: 18px; z-index: 5; width: 44px; height: 44px; border: 0; border-radius: 50%; background: none; color: var(--paper); font-size: 24px; line-height: 1; cursor: pointer; opacity: 0; pointer-events: none; transition: opacity 0.6s var(--ease-out) 0.9s; }
      /* Opened */
      .phone[data-state="open"] .p-idle { opacity: 0; pointer-events: none; }
      .phone[data-state="open"] .p-grow { transform: scale(9); transition: transform 1.3s var(--ease-out); }
      .phone[data-state="open"] .p-wash { opacity: 1; }
      .phone[data-state="open"] .p-open { opacity: 1; pointer-events: auto; transition: opacity 0.4s 0.5s; }
      .phone[data-state="open"] .p-close { opacity: 1; pointer-events: auto; }
      .phone[data-state="closing"] .p-grow { transition: transform 0.7s var(--ease-out); }
      .p-orb:focus-visible { outline-offset: 6px; }

      /* The opened voice, as receive/[id].tsx draws it: the sender's colour
         ground, paper meta line, a 96pt translucent ink disc, a 3pt scrubber
         with elapsed on the left and remaining on the right. No transcript
         and no reply card on this screen in V1. */
      .p-open { color: var(--paper); padding: 66px 22px 22px; align-items: stretch; }
      .p-meta { text-align: center; opacity: 0; transition: opacity 0.8s var(--ease-out) 0.9s; }
      .phone[data-state="open"] .p-meta, .phone[data-state="open"] .p-playbtn, .phone[data-state="open"] .p-track, .phone[data-state="open"] .p-times, .phone[data-state="open"] .p-words { opacity: 1; }
      .p-playbtn { align-self: center; margin-top: 14%; width: 96px; height: 96px; border-radius: 50%; border: 1px solid rgba(42, 36, 29, 0.35); background: rgba(42, 36, 29, 0.10); color: var(--ink); display: grid; place-items: center; cursor: pointer; opacity: 0; transition: opacity 0.9s var(--ease-out) 1.2s, background 0.3s; padding: 0; }
      .p-playbtn:hover { background: rgba(42, 36, 29, 0.16); }
      .p-playbtn .tri { width: 0; height: 0; border-left: 22px solid var(--ink); border-top: 13px solid transparent; border-bottom: 13px solid transparent; margin-left: 7px; }
      .p-playbtn.on { background: rgba(42, 36, 29, 0.18); }
      .p-playbtn.on .tri { width: 20px; height: 24px; border: 0; margin: 0; background: linear-gradient(90deg, var(--ink) 0 35%, transparent 35% 65%, var(--ink) 65% 100%); }
      .p-track { margin-top: 34px; height: 3px; border-radius: 2px; background: rgba(42, 36, 29, 0.20); overflow: hidden; opacity: 0; transition: opacity 0.9s var(--ease-out) 1.5s; }
      .p-track span { display: block; height: 100%; width: 0; background: var(--ink); }
      /* Lola's transcription card (p.54): frosted, one light stroke, Lora italic,
         each line coming up as the voice reaches it. */
      .p-words { margin-top: 24px; padding: 18px 20px; border-radius: 22px; background: rgba(255, 254, 248, 0.22); border: 1px solid rgba(255, 254, 248, 0.55); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); font-family: var(--serif); font-style: italic; font-size: 16px; line-height: 1.4; color: var(--ink); opacity: 0; transition: opacity 0.9s var(--ease-out) 1.8s; }
      .p-words > span { display: block; opacity: 0; transform: translateY(5px); transition: opacity 0.8s var(--ease-out), transform 0.8s var(--ease-out); }
      .p-words > span.on { opacity: 1; transform: none; }
      .p-times { margin-top: 8px; display: flex; justify-content: space-between; font-size: 12px; letter-spacing: 0.03em; color: var(--ink); font-variant-numeric: tabular-nums; opacity: 0; transition: opacity 0.9s var(--ease-out) 1.5s; }
      /* ── The app, one screen at a time ───────────────────────────── */
      .tour-head { max-width: 760px; }
      .rows { margin-top: clamp(56px, 8vw, 104px); display: grid; gap: clamp(72px, 10vw, 128px); }
      .row { display: grid; gap: 40px; align-items: center; }
      @media (min-width: 900px) { .row { grid-template-columns: 1fr 1fr; gap: 96px; } .row.flip .copy { order: 2; } }
      .row .copy p { margin-top: 20px; color: var(--ink2); max-width: 26em; font-size: 19px; }
      .screen { width: min(320px, 78vw); margin-inline: auto; border-radius: 44px; overflow: hidden; box-shadow: 0 26px 60px rgba(42, 36, 29, 0.16), 0 8px 18px rgba(42, 36, 29, 0.08), 0 0 0 1px var(--hair); background: var(--cream); }
      .screen img { width: 100%; height: auto; }


      /* ── Screens built in code from the app's own design ─────────── */
      .screen.mock { aspect-ratio: 1206 / 2622; position: relative; container-type: inline-size; background: var(--cream); }
      .m-status { position: absolute; left: 0; right: 0; top: 0; height: 16cqw; display: flex; align-items: center; padding: 2cqw 9cqw 0; font-weight: 500; font-size: 4.4cqw; }
      .m-status i { position: absolute; left: 50%; top: 3.8cqw; width: 28.6cqw; height: 8.4cqw; margin-left: -14.3cqw; border-radius: 99px; background: #0b0a09; }
      .m-eyebrow { position: absolute; left: 0; right: 0; top: 29cqw; text-align: center; font-weight: 500; font-size: 3.3cqw; letter-spacing: 0.12em; text-transform: uppercase; }
      .m-title { position: absolute; left: 8cqw; right: 8cqw; top: 38cqw; text-align: center; font-family: var(--serif); font-size: 8.1cqw; line-height: 1.12; text-wrap: balance; }
      .screen.compose { background: linear-gradient(180deg, #e2a75a 0%, #e8bb82 45%, #ebcc9f 100%); }
      .m-print { position: absolute; left: 14.5cqw; right: 14.5cqw; top: 76cqw; background: var(--paper); padding: 2.8cqw; border-radius: 1cqw; box-shadow: 0 2cqw 5cqw rgba(42, 36, 29, 0.14); }
      .m-print img { width: 100%; aspect-ratio: 1; object-fit: cover; }
      .m-field { position: absolute; left: 14.5cqw; right: 14.5cqw; top: 153cqw; padding: 3.3cqw 4cqw; text-align: center; border: 0.35cqw solid rgba(42, 36, 29, 0.75); border-radius: 2cqw; background: rgba(255, 254, 248, 0.36); font-family: var(--serif); font-style: italic; font-size: 4.2cqw; line-height: 1.25; text-wrap: balance; }
      .m-send { position: absolute; left: 25cqw; right: 25cqw; top: 177cqw; height: 13.4cqw; border-radius: 99px; background: var(--ink); color: var(--paper); display: grid; place-items: center; font-weight: 500; font-size: 5.2cqw; }
      .m-pick { position: absolute; left: 0; right: 0; top: 196cqw; text-align: center; font-weight: 500; font-size: 4cqw; }
      .screen.recv { background: linear-gradient(180deg, #87995b 0%, color-mix(in srgb, var(--paper) 22%, var(--olive)) 38%, color-mix(in srgb, var(--paper) 78%, var(--olive)) 72%, var(--paper) 100%); color: var(--ink); }
      .recv .m-status { color: var(--paper); }
      .m-x { position: absolute; right: 6.5cqw; top: 22cqw; color: var(--paper); font-size: 9cqw; line-height: 1; font-weight: 300; }
      .m-meta { position: absolute; left: 8cqw; right: 8cqw; top: 40cqw; color: var(--paper); font-weight: 500; font-size: 3.1cqw; letter-spacing: 0.12em; text-transform: uppercase; }
      .m-photo { position: absolute; left: 8cqw; right: 8cqw; top: 50cqw; border-radius: 3cqw; overflow: hidden; box-shadow: 0 2cqw 6cqw rgba(42, 36, 29, 0.18); }
      .m-photo img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; }
      .m-line { position: absolute; left: 8cqw; right: 8cqw; top: 163cqw; font-family: var(--serif); font-style: italic; font-size: 5.4cqw; }
      .m-reply { position: absolute; left: 6cqw; right: 6cqw; bottom: 9cqw; height: 16cqw; border-radius: 5cqw; background: var(--paper); box-shadow: 0 1cqw 3cqw rgba(42, 36, 29, 0.08); display: flex; align-items: center; justify-content: space-between; padding: 0 3.5cqw 0 5cqw; font-size: 4.2cqw; }
      .m-reply b { width: 10cqw; height: 10cqw; border-radius: 50%; background: var(--ink); color: var(--paper); display: grid; place-items: center; font-weight: 300; font-size: 5cqw; }
      /* Memory's entry screen, to Lola's own canvas (440 wide): the same
         title, the same three slots and rotations, the same polaroid. */
      .mem { --u: calc(100cqw / 440); }
      .m-av { position: absolute; left: calc(var(--u) * 24); top: calc(var(--u) * 77); width: calc(var(--u) * 50); height: calc(var(--u) * 50); border-radius: 50%; background: var(--honey); box-shadow: 0 0 0 calc(var(--u) * 2) var(--cream), 0 0 0 calc(var(--u) * 4) var(--honey); display: grid; place-items: center; color: var(--paper); font-size: calc(var(--u) * 20); font-weight: 500; }
      .mem-title { left: calc(var(--u) * 24); right: calc(var(--u) * 24); top: calc(var(--u) * 170); font-size: calc(var(--u) * 38); line-height: 1.1; }
      .mem-sub { position: absolute; left: 0; right: 0; top: calc(var(--u) * 282); text-align: center; font-family: var(--serif); font-style: italic; font-size: calc(var(--u) * 19); padding: 0 calc(var(--u) * 24); }
      .print { position: absolute; width: calc(var(--u) * 231); padding: calc(var(--u) * 14) calc(var(--u) * 13) calc(var(--u) * 43); background: #e8eae7; border-radius: calc(var(--u) * 2); box-shadow: 0 calc(var(--u) * 8) calc(var(--u) * 20) rgba(42, 36, 29, 0.14), 0 calc(var(--u) * 1) calc(var(--u) * 3) rgba(42, 36, 29, 0.12); transform: rotate(var(--r)); }
      .print img { width: 100%; aspect-ratio: 1; object-fit: cover; }
      .p3 { --r: 5deg; left: calc(var(--u) * (295.7 - 115.5)); top: calc(var(--u) * (510.8 - 134.9)); }
      .p2 { --r: -5deg; left: calc(var(--u) * (147.3 - 115.5)); top: calc(var(--u) * (560.1 - 134.9)); }
      .p1 { --r: 0deg; left: calc(var(--u) * (218 - 115.5)); top: calc(var(--u) * (653.05 - 134.9)); }
      .js .mem .print { opacity: 0; translate: 0 -3cqw; transition: opacity 1s var(--ease-out), translate 1.1s var(--ease-out); }
      .js .mem.in .print { opacity: 1; translate: 0 0; }
      .js .mem.in .p2 { transition-delay: 0.45s; } .js .mem.in .p1 { transition-delay: 0.9s; }
      /* Sharing: the sky that arrived, and a photo going out with its line. */
      .pair { position: relative; width: min(430px, 90vw); aspect-ratio: 100 / 150; margin-inline: auto; }
      .pair .screen { position: absolute; width: 62%; margin: 0; }
      .pair .back { right: 0; top: 0; }
      .pair .front { left: 0; top: 14%; }
      .pair .screen { transform: none; }

      /* ── Things to do ─────────────────────────────────────────────── */
      .things-head { max-width: 720px; }
      .cards { margin-top: 56px; display: grid; gap: 16px; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); }
      .card { background: var(--paper); border-radius: 14px; padding: 26px 26px 28px; display: flex; flex-direction: column; justify-content: space-between; gap: 34px; min-height: 176px; box-shadow: 0 6px 14px rgba(42, 36, 29, 0.07), 0 0 0 1px var(--hair); }
      .card .eyebrow { margin: 0; font-size: 10px; letter-spacing: 0.12em; }
      .card h4 { font-size: 24px; }
      .arrow { align-self: flex-end; margin-top: -8px; width: 40px; height: 40px; border-radius: 50%; background: var(--ink); color: var(--paper); display: grid; place-items: center; font-size: 17px; }
      .card-foot { display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; }

      /* ── Quiet on purpose ─────────────────────────────────────────── */
      .quiet-grid { margin-top: 72px; display: grid; gap: 0; }
      .q { padding: 28px 0; border-top: 1px solid rgba(244, 239, 231, 0.16); }
      .q .eyebrow { color: var(--cream); margin-bottom: 10px; }
      .q p { color: rgba(244, 239, 231, 0.72); max-width: 22em; font-size: 17px; }
      @media (min-width: 900px) { .quiet-grid { grid-template-columns: repeat(3, 1fr); gap: 48px; } .q { border-top: 0; padding: 0; } }

      /* ── For whom ─────────────────────────────────────────────────── */
      .who-grid { margin-top: 56px; display: grid; gap: 0; }
      .who { padding: 0; }
      .who .photo { margin-bottom: 26px; }
      .who .photo img { aspect-ratio: 4 / 5; object-fit: cover; }
      /* Nidi's own print, as in Memory: a matte frame, the bottom thicker. */
      .who .photo { background: #e8eae7; padding: 5.6% 5.6% 18.6%; border-radius: 2px; box-shadow: 0 8px 20px rgba(42, 36, 29, 0.14), 0 1px 3px rgba(42, 36, 29, 0.12); }
      .who .photo img { aspect-ratio: 1; }
      /* Tape, exactly as the app lays it (components/memory/tape.tsx): a 90:26
         strip, 34% of the print wide, 85% opaque, square-cut, across ONE top
         corner at about 42 degrees. Centred on the top edge it read as a
         label on a box, which is why the app moved it to a corner. Its
         colour is a person's (Lola p.35): one home, one colour. */
      .who { container-type: inline-size; }
      .who .photo { position: relative; overflow: visible; }
      .who .tape { position: absolute; width: 34cqw; aspect-ratio: 90 / 26; top: calc(12cqw - 4.9cqw); opacity: 0.85; }
      .who .tape.l { left: calc(12cqw - 17cqw); transform: rotate(var(--t, -42deg)); }
      .who .tape.r { left: calc(88cqw - 17cqw); transform: rotate(var(--t, 42deg)); }
      .tape.honey { background: var(--honey); } .tape.olive { background: var(--olive); } .tape.lavender { background: var(--lavender); }
      .who h4 { margin-bottom: 10px; }
      .who p { color: var(--ink2); max-width: 24em; }
      @media (min-width: 900px) { .who-grid { grid-template-columns: repeat(3, 1fr); gap: 56px; } }

      /* ── Free to start ────────────────────────────────────────────── */
      .free-grid { display: grid; gap: 48px; }
      @media (min-width: 900px) { .free-grid { grid-template-columns: 5fr 7fr; gap: 96px; } }
      .free-list { display: grid; gap: 0; }
      .free-item { padding: 26px 0; border-top: 1px solid var(--line); }
      .free-item:first-child { border-top: 0; padding-top: 0; }
      .free-item h4 { margin-bottom: 8px; }
      .free-item p { color: var(--ink2); max-width: 32em; }

      /* ── Why ──────────────────────────────────────────────────────── */
      .why-body { max-width: 680px; margin-top: 44px; display: grid; gap: 22px; font-size: clamp(19px, 1.9vw, 22px); line-height: 1.6; }
      .why-turn { margin-top: 64px; position: relative; max-width: 820px; }
      .why-turn blockquote { margin: 0; font-family: var(--serif); font-style: italic; font-size: clamp(30px, 4.2vw, 52px); line-height: 1.2; text-wrap: balance; }
      .doodle { width: 74px; height: auto; opacity: 0.85; }
      .doodles { display: flex; gap: 26px; align-items: flex-end; margin-bottom: 28px; }
      .draws { clip-path: inset(0 100% 0 0); transition: clip-path 1.1s var(--ease-out); }
      .draws.in { clip-path: inset(0 0 0 0); }
      .why-photo { margin-top: 72px; border-radius: 4px; overflow: hidden; max-height: 460px; }
      .why-photo img { width: 100%; height: 460px; object-fit: cover; object-position: 50% 40%; }

      /* ── Questions ────────────────────────────────────────────────── */
      .faq { margin-top: 56px; max-width: 820px; }
      details { border-top: 1px solid var(--line); }
      details:last-child { border-bottom: 1px solid var(--line); }
      summary { list-style: none; cursor: pointer; padding: 24px 44px 24px 0; font-family: var(--serif); font-size: clamp(20px, 2.1vw, 24px); line-height: 1.3; position: relative; min-height: 44px; }
      summary::-webkit-details-marker { display: none; }
      summary::after { content: "+"; position: absolute; right: 4px; top: 50%; transform: translateY(-50%); font-family: var(--sans); font-weight: 300; font-size: 28px; color: var(--ink2); transition: transform 0.4s var(--ease-out); }
      details[open] summary::after { transform: translateY(-50%) rotate(45deg); }
      details > div { padding: 0 44px 28px 0; color: var(--ink2); max-width: 36em; }

      /* ── The last ask ─────────────────────────────────────────────── */
      .finale { text-align: center; padding-block: clamp(96px, 13vw, 180px); overflow: hidden; }
      .finale .wordmark { height: 44px; margin: 0 auto 48px; animation: none; }
      .finale h2 { max-width: 14em; margin-inline: auto; }
      .finale .cta { margin-top: 44px; display: flex; flex-direction: column; align-items: center; }
      .finale form.wl .btn, .finale a.btn { background: var(--cream); color: var(--ink); }
      .finale form.wl .btn:hover, .finale a.btn:hover { background: var(--paper); }
      .finale .orb-bg { position: absolute; border-radius: 50%; pointer-events: none; }

      /* ── Footer ───────────────────────────────────────────────────── */
      footer { background: var(--ink); color: rgba(244, 239, 231, 0.62); padding: 0 0 36px; font-size: 14px; }
      .foot { border-top: 1px solid rgba(244, 239, 231, 0.16); padding-top: 26px; display: flex; flex-wrap: wrap; gap: 8px 22px; align-items: center; justify-content: space-between; }
      .foot a { color: inherit; text-decoration: none; padding: 14px 4px; min-height: 44px; display: inline-flex; align-items: center; }
      .foot a:hover { color: var(--cream); }
      .foot .links2 { display: flex; flex-wrap: wrap; gap: 4px 22px; align-items: center; }
      footer .lang a { color: rgba(244, 239, 231, 0.62); }
      footer .lang a[aria-current="true"] { color: var(--cream); }
      .foot-right { display: flex; align-items: center; gap: 6px; }
      .foot .ig { display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; padding: 0; color: rgba(244, 239, 231, 0.62); }
      .foot .ig:hover { color: var(--cream); }
      footer .lang .sep { background: rgba(244, 239, 231, 0.2); }

      /* ── Reveal: a quiet settle, only for what is below the fold ── */
      .js .rv { opacity: 0; transform: translateY(18px); transition: opacity 0.9s var(--ease-out), transform 0.9s var(--ease-out); transition-delay: var(--d, 0s); }
      .js .rv.in { opacity: 1; transform: none; }
      
      @media (prefers-reduced-motion: reduce) {
        html { scroll-behavior: auto; }
        *, *::before, *::after { animation-duration: 0.001ms !important; animation-delay: 0s !important; animation-iteration-count: 1 !important; transition-duration: 0.001ms !important; transition-delay: 0s !important; }
        .home p { opacity: 1; }
        .p-words > span { opacity: 1; transform: none; }
        .light { display: none; }
        .p-ring { display: none; }
      }
    </style>
  </head>
  <body>
    <a class="skip" href="#main">[[Skip to content ||| Saltar al contenido]]</a>

    <header class="top" id="top">
      <div class="wrap bar">
        <a href="/" id="home" aria-label="Nidi">@@WORDMARK@@</a>
        <nav class="links" aria-label="[[Sections ||| Secciones]]">
          <a href="#how">[[How it works ||| Cómo funciona]]</a>
          <a href="#who">[[Who it is for ||| Para quién]]</a>
          <a href="#why">[[Why ||| Por qué]]</a>
          <a href="#questions">[[Questions ||| Preguntas]]</a>
        </nav>
        <nav class="lang" aria-label="[[Language ||| Idioma]]">
          <a href="/" hreflang="en" lang="en" data-pick="en" @@CUR_EN@@>EN</a>
          <span class="sep" aria-hidden="true"></span>
          <a href="/es/" hreflang="es" lang="es" data-pick="es" @@CUR_ES@@>ES</a>
        </nav>
        <a class="btn btn-sm soon-only" href="#start">[[Stay close. ||| Avísame.]]</a>
        <a class="btn btn-sm live-only" id="get" href="#start">[[Download ||| Descargar]]</a>
      </div>
    </header>

    <main id="main">

      <!-- 1. HERO ───────────────────────────────────────────────── -->
      <section class="hero" id="start">
        <div class="light" aria-hidden="true"></div>
        <div class="wrap hero-grid">
          <div>
            <p class="eyebrow">[[A shared space for two homes ||| Un espacio compartido entre dos hogares]]</p>
            <h1>[[Grow close. From&nbsp;*anywhere.* ||| Crece cerca. Desde&nbsp;*donde&nbsp;estés.*]]</h1>
            <p class="lead">[[Nidi connects two homes: the one where a child is growing up, and one far away. Share a voice, a photo, a video or a few words, and do small things together. Made for children from 0 to 6. ||| Nidi une dos hogares: el de un niño que crece y otro que está lejos. Comparte una voz, una foto, un video o unas palabras, y hagan cosas simples juntos. Pensada para niños de 0 a 6 años.]]</p>
            <div class="cta">
              @@FORM:hero@@
            </div>
          </div>
          <div class="homes" aria-label="[[Two homes, two skies ||| Dos hogares, dos cielos]]">
            <div class="home home-a drifts-a">
              <div class="orb on-cream breathes"></div>
              <p>[[Mid morning for Bea in Buenos&nbsp;Aires. ||| Media mañana para Bea en Buenos&nbsp;Aires.]]</p>
            </div>
            <div class="home home-b drifts-b">
              <p>[[Mid afternoon for Teo in Madrid. ||| Es media tarde para Teo en Madrid.]]</p>
              <div class="orb on-cream lav breathes" style="animation-delay: -1.1s"></div>
            </div>
          </div>
        </div>
      </section>

      <!-- 2b. HER WORDS ────────────────────────────────────────── -->
      <section class="bg-ink stand" id="words">
        <div class="wrap">
          <blockquote class="rv">[[A world where growing up far apart does not mean *growing&nbsp;apart.* ||| Un mundo donde crecer lejos no significa *crecer&nbsp;distanciados.*]]</blockquote>
        </div>
      </section>

      <!-- 5. ARRIVAL: the signature moment, playable ────────────── -->
      <section class="arrival" id="arrival">
        <div class="wrap arrival-grid">
          <div>
            <p class="eyebrow rv">[[When something arrives ||| Cuando algo llega]]</p>
            <h2 class="rv">[[It arrives gently. *Whenever you're ready.* ||| Llega con calma. *Cuando quieras.*]]</h2>
            <p class="lead rv">[[A soft bubble in the colour of the person who sent it breathes until you open it. Then their colour fills the room, and you press play. ||| Una burbuja suave, del color de quien la mandó, respira hasta que la abres. Entonces su color llena la pantalla y le das play.]]</p>
            <p class="hint rv">[[Try it: touch the bubble. ||| Pruébalo: toca la burbuja.]]</p>
          </div>
          <div class="phone rv" id="phone" data-state="idle">
            <div class="p-idle">
              <div class="p-status" aria-hidden="true"><span>15:03</span><i></i></div>
              <div class="p-greet"><span class="av" aria-hidden="true">A</span><span class="gr">[[Good afternoon, Ana. ||| Buenas tardes, Ana.]]</span></div>
              <p class="p-whisper">[[Mid morning for Bea in Buenos Aires. ||| Media mañana para Bea en Buenos Aires.]]</p>
              <p class="p-label">[[Something arrived for you ||| Algo llegó para ti]]</p>
              <div class="p-tabs" aria-hidden="true"><b>[[Today ||| Hoy]]</b><span>[[Activities ||| Actividades]]</span><span>[[Memory ||| Recuerdos]]</span></div>
            </div>
            <div class="p-grow" aria-hidden="true"><div class="orb"></div></div>
            <button class="p-orb" id="orbBtn" type="button" aria-label="[[Open what Bea sent ||| Abrir lo que mandó Bea]]" aria-expanded="false"><span class="p-ring" aria-hidden="true"></span><div class="orb breathes"></div></button>
            <div class="p-wash" aria-hidden="true"></div>
            <div class="p-open" id="pOpen" aria-hidden="true">
              <p class="p-meta">[[From Bea · Today at 3:03 PM ||| De Bea · Hoy a las 15:03]]</p>
              <button class="p-playbtn" id="playBtn" type="button" aria-label="[[Play ||| Reproducir]]" tabindex="-1"><i class="tri"></i></button>
              <div class="p-track"><span id="playFill"></span></div>
              <div class="p-times"><span id="tEl">0:00</span><span id="tRem">-0:15</span></div>
              <div class="p-words" id="pWords" aria-live="off">
                <span>[[Good morning, Teo. ||| Buen día, Teo.]]</span>
                <span>[[I saw a little bird today, ||| Hoy vi un pajarito,]]</span>
                <span>[[and I thought of you. ||| y pensé en ti.]]</span>
                <span>[[It's the same sky. ||| Es el mismo cielo.]]</span>
              </div>
            </div>
            <button class="p-close" id="closeBtn" type="button" aria-label="[[Close ||| Cerrar]]" tabindex="-1">×</button>
          </div>
        </div>
      </section>

      <!-- 3. THE MOMENT ─────────────────────────────────────────── -->
      <section class="bg-paper" id="moment">
        <div class="wrap split">
          <div class="photo rv"><img src="/assets/photos/hand-laptop.jpg" width="1600" height="1025" loading="lazy" alt="[[A baby's hand resting on a laptop trackpad. ||| La mano de un bebé apoyada en el trackpad de una computadora.]]" /></div>
          <div>
            <p class="eyebrow rv">[[The moment ||| El momento]]</p>
            <h2 class="rv">[[Video calls with a baby don't&nbsp;*work.* ||| Las videollamadas con un bebé no&nbsp;*funcionan.*]]</h2>
            <p class="lead rv" style="margin-top: 28px">[[She looks at the ceiling. Grandma talks to the ceiling. Someone says, “She's just shy today.” ||| Ella mira el techo. La abuela le habla al techo. Alguien dice: “Hoy está tímida”.]]</p>
          </div>
        </div>
      </section>

      <!-- 5b. LESS SCREEN ─────────────────────────────────────── -->
      <section class="bg-ink" id="less-screen">
        <div class="wrap split flip">
          <div class="photo rv"><img src="/assets/photos/child-garden.jpg" width="1400" height="934" loading="lazy" alt="[[A toddler watering a vegetable garden with a metal watering can. ||| Un niño pequeño regando una huerta con una regadera de metal.]]" /></div>
          <div>
            <p class="eyebrow rv">[[Less screen, more together ||| Menos pantalla, más juntos]]</p>
            <h2 class="rv">[[Let children be&nbsp;*children.* ||| Dejemos que los niños sean&nbsp;*niños.*]]</h2>
            <p class="lead rv" style="margin-top: 28px; color: var(--cream)">[[No call needed. Nidi suggests something to do, each in your own home, and you share it afterwards. ||| No hace falta una llamada. Nidi te propone algo para hacer, cada uno en su hogar, y después lo comparten.]]</p>
          </div>
        </div>
      </section>

      <!-- 4. HOW IT WORKS ───────────────────────────────────────── -->
      <section class="bg-cream" id="how">
        <div class="wrap split flip">
          <div class="photo tall rv"><img src="/assets/photos/hands-flour.jpg" width="1000" height="1896" loading="lazy" alt="[[Two pairs of hands working with flour on a kitchen table, by a window. ||| Dos pares de manos trabajando con harina en una mesa de cocina, junto a una ventana.]]" /></div>
          <div>
            <p class="eyebrow rv">[[How it works ||| Cómo funciona]]</p>
            <h2 class="rv">[[Three steps, and then it's&nbsp;*every day.* ||| Tres pasos, y después es&nbsp;*todos los días.*]]</h2>
            <div class="steps">
              <div class="step rv"><p class="eyebrow">[[First ||| Primero]]</p><h3>[[Start your nidi ||| Empieza tu nidi]]</h3><p>[[Tell Nidi a little about yourself and the child, and pick the colour that will stand for you. ||| Cuéntale a Nidi un poco sobre ti y sobre el niño, y elige el color que va a ser tuyo.]]</p></div>
              <div class="step rv"><p class="eyebrow">[[Then ||| Después]]</p><h3>[[Invite the other home ||| Invita al otro hogar]]</h3><p>[[Send an invitation to someone far away. One home pays for both. ||| Envía una invitación a alguien que está lejos. Un solo hogar paga por los dos.]]</p></div>
              <div class="step rv"><p class="eyebrow">[[Every day ||| Todos los días]]</p><h3>[[Do something together ||| Hagan algo juntos]]</h3><p>[[Cook the same recipe. Leave a good morning in your own voice. ||| Cocina la misma receta. Deja un buen día con tu propia voz.]]</p></div>
            </div>
          </div>
        </div>
      </section>

      <!-- 6. THE APP ────────────────────────────────────────────── -->
      <section class="bg-paper" id="app">
        <div class="wrap">
          <div class="tour-head">
            <p class="eyebrow rv">[[Inside Nidi ||| Adentro de Nidi]]</p>
            <h2 class="rv">[[A little closer, *every day.* ||| Un poco más cerca, *todos los días.*]]</h2>
          </div>
          <div class="rows">
            <div class="row">
              <div class="copy"><p class="eyebrow rv">[[Today ||| Hoy]]</p><h3 class="rv">[[A line about the *other* home. ||| Una línea sobre el *otro* hogar.]]</h3><p class="rv">[[Today opens with what it is like where they are: their time, their sky. Then, whenever you like, you send something from your day. ||| Hoy empieza con cómo es el día donde están ellos: su hora, su cielo. Y cuando quieras, envías algo de tu día.]]</p></div>
              <div class="screen rv">[[<img src="/assets/screens/en-ana-today-arrived.jpg" width="720" height="1566" loading="lazy" alt="Nidi's Today screen: a line about the other home, and a soft green orb waiting to be opened." /> ||| <img src="/assets/screens/es-ana-today-arrived.jpg" width="720" height="1566" loading="lazy" alt="La pantalla Hoy de Nidi: una línea sobre el otro hogar y una burbuja verde esperando que la abras." />]]</div>
            </div>
            <div class="row flip">
              <div class="copy"><p class="eyebrow rv">[[Activities ||| Actividades]]</p><h3 class="rv">[[Small things, chosen for *their age.* ||| Cosas simples, elegidas para *su edad.*]]</h3><p class="rv">[[Some you do on your own, some are the same thing done in each home, and some are for your next call. ||| Algunas son para hacer por tu cuenta, otras se hacen igual en cada hogar y otras, para la próxima llamada.]]</p></div>
              <div class="screen rv">[[<img src="/assets/screens/en-bea-activities.jpg" width="720" height="1566" loading="lazy" alt="Nidi's activities: cards such as Read the same page, with a label above each." /> ||| <img src="/assets/screens/es-bea-activities.jpg" width="720" height="1566" loading="lazy" alt="Las actividades de Nidi: tarjetas como Leer la misma página, con una etiqueta arriba de cada una." />]]</div>
            </div>
            <div class="row">
              <div class="copy"><p class="eyebrow rv">[[Sharing ||| Compartir]]</p><h3 class="rv">[[A photo, a video, a voice, or a few *words.* ||| Una foto, un video, una voz o unas *palabras.*]]</h3><p class="rv">[[Whatever fits the moment. A video runs up to 15 seconds: record it right there or pick it from your gallery, and in the other home it opens large, with sound. It all stays saved, for both homes. ||| Lo que entre en el momento. Un video dura hasta 15 segundos: lo grabas ahí mismo o lo eliges de tu galería, y en el otro hogar se abre grande, con sonido. Todo queda guardado, para los dos hogares.]]</p></div>
              <div class="pair rv">
                <div class="screen mock recv back" role="img" aria-label="[[A photo from Bea of a grandfather's hand holding a baby's, with a line under it ||| Una foto de Bea de la mano de un abuelo tomando la de un bebé, con una línea debajo]]">
                  <div class="m-status"><span>15:04</span><i></i></div>
                  <span class="m-x" aria-hidden="true">×</span>
                  <p class="m-meta">[[From Bea · Today at 3:03 PM ||| De Bea · Hoy a las 15:03]]</p>
                  <div class="m-photo"><img src="/assets/photos/recv-hands.jpg" alt="" width="700" height="875" loading="lazy" /></div>
                  <p class="m-line">[[grandpa and his favourite hand. ||| el abuelo y su mano favorita.]]</p>
                  <div class="m-reply"><span>[[Whenever you're ready, reply. ||| Cuando quieras, contéstale.]]</span><b aria-hidden="true">→</b></div>
                </div>
                <div class="screen mock compose front" role="img" aria-label="[[Sending a photo of a dog asleep in a sunny armchair, with a line written under it ||| Mandando la foto de una perra dormida en un sillón al sol, con una línea escrita debajo]]">
                  <div class="m-status"><span>15:24</span><i></i></div>
                  <p class="m-eyebrow">[[Anytime ||| Cuando quieras]]</p>
                  <p class="m-title">[[Anything you feel like sharing. ||| Lo que tengas ganas de compartir.]]</p>
                  <div class="m-print"><img src="/assets/photos/send-dog.jpg" alt="" width="520" height="520" loading="lazy" /></div>
                  <div class="m-field">[[Remy found the only sunny spot. ||| Remy encontró el único rincón con sol.]]</div>
                  <div class="m-send">[[Send ||| Enviar]]</div>
                  <p class="m-pick">[[Pick another ||| Elegir otra]]</p>
                </div>
              </div>
            </div>
            <div class="row flip">
              <div class="copy"><p class="eyebrow rv">[[Memory ||| Recuerdos]]</p><h3 class="rv">[[Everything lands in *Memory.* ||| Todo queda en *Recuerdos.*]]</h3><p class="rv">[[By date, from both homes: photos, videos, voice notes and messages. Reply to any of it, and keep all of it. ||| Por fecha, de los dos hogares: fotos, videos, audios y mensajes. A todo le puedes contestar, y todo se queda.]]</p></div>
              <div class="screen mock mem rv" role="img" aria-label="[[Memory: the moments worth keeping, three printed photos stacked one over another ||| Recuerdos: los momentos que vale la pena guardar, tres fotos impresas, una sobre otra]]">
                <div class="m-status"><span>15:21</span><i></i></div>
                <p class="m-title mem-title">[[The moments worth keeping ||| Los momentos que vale la pena guardar.]]</p>
                <p class="mem-sub">[[Take a look back at what you've shared ||| Lo que fueron guardando entre los dos hogares.]]</p>
                <div class="m-av" aria-hidden="true">A</div>
                <div class="print p3"><img src="/assets/photos/mem-canal.jpg" alt="" width="520" height="780" loading="lazy" /></div>
                <div class="print p2"><img src="/assets/photos/mem-home.jpg" alt="" width="520" height="780" loading="lazy" /></div>
                <div class="print p1"><img src="/assets/photos/mem-sky.jpg" alt="" width="520" height="780" loading="lazy" /></div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 8. QUIET ON PURPOSE (trust) ───────────────────────────── -->
      <section class="bg-ink" id="trust">
        <div class="wrap">
          <p class="eyebrow rv">[[Built for families ||| Hecha para familias]]</p>
          <h2 class="rv" style="max-width: 14em">[[Quiet on&nbsp;*purpose.* ||| Silenciosa a&nbsp;*propósito.*]]</h2>
          <div class="quiet-grid">
            <div class="q rv"><p class="eyebrow">[[Private ||| Privado]]</p><p>[[Photos, videos and voice notes are stored privately: never public and never searchable. ||| Las fotos, los videos y los audios se guardan de forma privada: no son públicos ni aparecen en búsquedas.]]</p></div>
            <div class="q rv" style="--d:.1s"><p class="eyebrow">[[Calm ||| Tranquilo]]</p><p>[[No ads, no feed, no counting. A few things a day, and then it lets you go. ||| Sin publicidad, sin feed, sin contadores. Algunos instantes en el día y después te deja ir.]]</p></div>
            <div class="q rv" style="--d:.2s"><p class="eyebrow">[[Simple ||| Simple]]</p><p>[[You sign in with a code sent to your email. No password to remember. ||| Entras con un código que te llega por email. Sin contraseña que recordar.]]</p></div>
            
          </div>
        </div>
      </section>

      <!-- 9. WHO IT IS FOR ──────────────────────────────────────── -->
      <section class="bg-paper" id="who">
        <div class="wrap">
          <p class="eyebrow rv">[[Who it is for ||| Para quién es]]</p>
          <h2 class="rv" style="max-width: 15em">[[Two homes that love the same&nbsp;*child.* ||| Dos hogares que quieren al mismo&nbsp;*niño.*]]</h2>
          <div class="who-grid">
            <div class="who rv"><div class="photo"><img src="/assets/photos/who-home.jpg" width="900" height="1125" loading="lazy" alt="[[A baby playing near a bookshelf and plants, at home. ||| Un bebé jugando junto a un estante de libros y plantas, en casa.]]" /><i class="tape honey l" style="--t:-44deg"></i></div><h4>[[The home where they grow up ||| El hogar donde crecen]]</h4><p>[[Parents who want to share everyday moments with the people far away. Each home can have up to two adults. ||| Madres y padres que quieren compartir con quienes están lejos momentos del día a día. En cada hogar puede haber hasta dos personas adultas.]]</p></div>
            <div class="who rv" style="--d:.1s"><div class="photo"><img src="/assets/photos/who-far.jpg" width="900" height="1125" loading="lazy" alt="[[An older person's hands cooking at a stove. ||| Las manos de una persona mayor cocinando.]]" /><i class="tape olive r" style="--t:40deg"></i></div><h4>[[The home far away ||| El hogar que está lejos]]</h4><p>[[Grandparents, aunts, uncles, godparents: a way to be there, in your own voice. ||| Abuelos, tíos, padrinos: una forma de estar, con tu propia voz.]]</p></div>
            <div class="who rv" style="--d:.2s"><div class="photo"><img src="/assets/photos/who-many.jpg" width="900" height="1125" loading="lazy" alt="[[A canal lined with old houses in Amsterdam, in autumn. ||| Un canal con casas antiguas en Ámsterdam, en otoño.]]" /><i class="tape lavender l" style="--t:-39deg"></i></div><h4>[[More than one nidi ||| Más de un nidi]]</h4><p>[[One person can be part of several nidis, say one with each side of the family. Everyone reads Nidi in their own language, English or Spanish. ||| Una misma persona puede tener más de un nidi, por ejemplo, uno con cada rama de la familia. Cada persona usa Nidi en su idioma, español o inglés.]]</p></div>
          </div>
        </div>
      </section>

      <!-- 10. FREE TO START ─────────────────────────────────────── -->
      <section class="bg-cream" id="free">
        <div class="wrap free-grid">
          <div>
            <p class="eyebrow rv">[[Free to start ||| Gratis para empezar]]</p>
            <h2 class="rv">[[Try it for 7 days, with nothing to&nbsp;*pay.* ||| Pruébala 7 días, sin pagar&nbsp;*nada.*]]</h2>
          </div>
          <div class="free-list">
            <div class="free-item rv"><h4>[[7 free days ||| 7 días gratis]]</h4><p>[[Counted from the day the other home joins. No payment details. ||| Desde el día en que se suma el otro hogar. Sin datos de pago.]]</p></div>
            <div class="free-item rv"><h4>[[To keep sharing… ||| Para seguir compartiendo…]]</h4><p>[[One subscription covers up to three nidis. ||| Una suscripción cubre hasta tres nidis.]]</p></div>
            <div class="free-item rv"><h4>[[One home pays for both ||| Un solo hogar paga por los dos]]</h4><p>[[The other home uses Nidi without a subscription. ||| El otro hogar usa Nidi sin suscribirse.]]</p></div>
          </div>
        </div>
      </section>

      <!-- 11. WHY (Maru's own words) ────────────────────────────── -->
      <section class="bg-paper" id="why">
        <div class="wrap">
          <p class="eyebrow rv">[[Why Nidi exists ||| Por qué existe Nidi]]</p>
          <h2 class="rv">[[Why I made&nbsp;*Nidi.* ||| Por qué hice&nbsp;*Nidi.*]]</h2>
          <div class="why-body">
            <p class="rv">[[I'm an Argentine mother in the Netherlands. When my daughter was born, my parents were 11,430 km away. I wanted her to grow up knowing her grandparents' voices, their stories, the small things they do every day. Not just faces on a screen. So I built Nidi. ||| Soy una mamá argentina que vive en Países Bajos. Cuando nació mi hija, mis papás estaban a 11.430 kilómetros. Yo quería que creciera conociendo la voz de sus abuelos, sus historias, las cosas simples que hacen todos los días. No solo caras en una pantalla. Entonces hice Nidi.]]</p>
            <p class="rv">[[The screen carries it; the moment happens off it. ||| La pantalla lo lleva; el momento pasa afuera de ella.]]</p>
            <p class="rv">[[Since we started testing, my parents have read my daughter bedtime stories, sung to her at breakfast, and left a good morning every day, recorded the night before in Buenos Aires. ||| Desde que empezamos a probarlo, mis papás le leyeron cuentos a mi hija antes de dormir, le cantaron en el desayuno, y le dejaron un buen día todos los días, grabado la noche anterior en Buenos Aires.]]</p>
          </div>
          <div class="why-turn">
            <div class="doodles" aria-hidden="true">
              <img class="doodle draws" src="/assets/doodles/doodle-22-sun.png" alt="" width="74" height="72" loading="lazy" />
              <img class="doodle draws" style="transition-delay:.5s" src="/assets/doodles/doodle-33-moon-stars.png" alt="" width="74" height="73" loading="lazy" />
            </div>
            <blockquote class="rv">[[My daughter is not yet two. She knows her grandparents' voices. ||| Mi hija todavía no cumplió dos. Conoce la voz de sus abuelos.]]</blockquote>
          </div>
        </div>
      </section>

      <!-- 12. QUESTIONS ─────────────────────────────────────────── -->
      <section class="bg-cream" id="questions">
        <div class="wrap">
          <p class="eyebrow rv">[[Questions ||| Preguntas]]</p>
          <h2 class="rv">[[A few things you might be&nbsp;*wondering.* ||| Lo que quizás te estés&nbsp;*preguntando.*]]</h2>
          <div class="faq rv">
            <details><summary>[[Is Nidi free? ||| ¿Nidi es gratis?]]</summary><div>[[7 free days, with no payment details. Then one home chooses a monthly or yearly subscription, and it covers both. ||| 7 días gratis, sin ingresar datos de pago. Después, un solo hogar elige una suscripción mensual o anual, y cubre a los dos.]]</div></details>
            <details><summary>[[Does the other home need the app? ||| ¿El otro hogar necesita la app?]]</summary><div>[[Yes. They install Nidi, sign in with a code sent to their email, and join with your invitation. ||| Sí. Instalan Nidi, entran con un código que les llega por email y se suman con tu invitación.]]</div></details>
            <details><summary>[[Who can see what we share? ||| ¿Quién ve lo que compartimos?]]</summary><div>[[Only the people in your nidi. Nothing is public or searchable. ||| Solo las personas de tu nidi. Nada es público ni aparece en búsquedas.]]</div></details>
            <details><summary>[[What languages does it speak? ||| ¿En qué idiomas está?]]</summary><div>[[English and Spanish, each person in their own language. ||| Español e inglés, cada persona en su idioma.]]</div></details>
            <details><summary>[[How old is the child? ||| ¿Para qué edades es?]]</summary><div>[[From the first months to six years old, with activities chosen for their age. Up to three, the home where they grow up also keeps their firsts. ||| Desde los primeros meses hasta los seis años, con actividades elegidas para cada edad. Hasta los tres, el hogar donde crecen también guarda sus primeras veces.]]</div></details>
            <details><summary>[[What happens if we stop the subscription? ||| ¿Qué pasa si dejamos la suscripción?]]</summary><div>[[The nidi pauses for now and nothing new can be added, but everything already shared stays in Memory for anyone in it. You can manage or cancel a subscription anytime: on iPhone in Settings, on Android in Google Play. ||| El nidi queda en pausa, por ahora, y no se puede sumar nada nuevo, pero todo lo compartido sigue en Recuerdos para cualquiera del nidi. La suscripción la manejas o la cancelas cuando quieras: en el iPhone desde Ajustes, en Android desde Google Play.]]</div></details>
          </div>
        </div>
      </section>

      <!-- 13. THE LAST ASK ──────────────────────────────────────── -->
      <section class="bg-ink finale" id="join">
        <div class="wrap" style="position: relative">
          @@WORDMARK_CTA@@
          <h2 class="rv">[[Be there for the ordinary&nbsp;*days.* ||| Estar ahí, en los días&nbsp;*comunes.*]]</h2>
          <div class="cta">
            @@FORM:end@@
          </div>
        </div>
      </section>
    </main>

    <footer>
      <div class="wrap foot">
        <div class="links2">
          <a id="privacy" href="@@PRIVACY@@">[[Privacy ||| Privacidad]]</a>
          <a id="terms" href="@@TERMS@@">[[Terms ||| Términos]]</a>
          <a id="support" href="@@SUPPORT@@">[[Support ||| Soporte]]</a>
          <a id="companies" href="[[/companies/ ||| /empresas/]]">[[For companies ||| Para empresas]]</a>
          <span>BALK Creative Studio</span>
          <span>[[Photos via Unsplash and Pexels ||| Fotos de Unsplash y Pexels]]</span>
        </div>
        <div class="foot-right">
          <a class="ig" href="https://www.instagram.com/hello.nidi/" target="_blank" rel="noopener" aria-label="[[Nidi on Instagram ||| Nidi en Instagram]]"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"></circle></svg></a>
          <nav class="lang" aria-label="[[Language ||| Idioma]]">
            <a href="/" hreflang="en" lang="en" data-pick="en" @@CUR_EN@@>EN</a>
            <span class="sep" aria-hidden="true"></span>
            <a href="/es/" hreflang="es" lang="es" data-pick="es" @@CUR_ES@@>ES</a>
          </nav>
        </div>
      </div>
    </footer>

    <script>
      // The endpoint is public by design: verify_jwt is false on the
      // function and its CORS is open, so no Supabase key is embedded.
      var ENDPOINT = "https://orqdnuikcdskmvorchly.supabase.co/functions/v1/path-c-waitlist";
      var lang = "@@LANG@@";
      var T = {
        en: { invalid: "Check the email address.", failed: "We couldn't add you just now. Try again in a moment." },
        es: { invalid: "Revisa el email.", failed: "No pudimos anotarte ahora. Prueba de nuevo en un momento." }
      };
      document.querySelectorAll("form.wl input[type=email]").forEach(function (i) { i.placeholder = lang === "es" ? "Tu email" : "Your email"; });
      // Remember a language chosen with the EN / ES links.
      document.querySelectorAll(".lang a").forEach(function (a) { a.addEventListener("click", function () { try { localStorage.setItem("nidi-lang", a.getAttribute("data-pick")); } catch (e) {} }); });

      // ── Email forms (hero and last ask) ───────────────────────────
      document.querySelectorAll("form.wl").forEach(function (form) {
        var wrap = form.parentElement, input = form.querySelector("input"), button = form.querySelector("button");
        var done = wrap.querySelector(".wl-done"), error = wrap.querySelector(".wl-error");
        function showError(kind) {
          error.dataset.kind = kind; error.textContent = T[lang][kind]; error.hidden = false;
          error.classList.toggle("sr-only", kind === "invalid");
          if (kind === "invalid") input.setAttribute("aria-invalid", "true");
        }
        form.addEventListener("submit", function (e) {
          e.preventDefault();
          var email = input.value.trim();
          if (!/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[a-z]{2,}$/i.test(email)) { showError("invalid"); input.focus(); return; }
          error.hidden = true; input.removeAttribute("aria-invalid");
          button.disabled = true; input.disabled = true;
          fetch(ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: email, locale: lang, source: "landing" }) })
            .then(function (res) { if (!res.ok) throw new Error("http " + res.status); return res.json(); })
            .then(function (body) { if (!body || body.ok !== true) throw new Error("not ok"); form.hidden = true; done.hidden = false; })
            .catch(function () { button.disabled = false; input.disabled = false; showError("failed"); });
        });
        input.addEventListener("input", function () { if (input.getAttribute("aria-invalid") === "true") { input.removeAttribute("aria-invalid"); error.hidden = true; } });
      });

      // ── "Stay close." goes to the nearest email field ─────────────
      document.querySelectorAll('a.btn[href="#start"]').forEach(function (a) {
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var nearTop = window.scrollY < window.innerHeight * 0.6;
          var input = document.getElementById(nearTop ? "email-hero" : "email-end");
          input.scrollIntoView({ behavior: "smooth", block: nearTop ? "center" : "center" });
          setTimeout(function () { input.focus({ preventScroll: true }); }, nearTop ? 50 : 650);
        });
      });

      // The logo goes to the very top, whatever the page is doing.
      document.getElementById("home").addEventListener("click", function (e) {
        e.preventDefault();
        window.scrollTo({ top: 0, behavior: "smooth" });
        if (location.hash) history.replaceState(null, "", location.pathname + location.search);
      });

      // ── The orb, opened ───────────────────────────────────────────
      (function () {
        var phone = document.getElementById("phone"), orb = document.getElementById("orbBtn"),
            close = document.getElementById("closeBtn"), openPane = document.getElementById("pOpen");
        function set(state) {
          phone.setAttribute("data-state", state);
          var isOpen = state === "open";
          orb.setAttribute("aria-expanded", isOpen ? "true" : "false");
          openPane.setAttribute("aria-hidden", isOpen ? "false" : "true");
          close.tabIndex = isOpen ? 0 : -1;
        }
        // A pretend 0:15 voice: the scrubber fills in ink and the times count,
        // as in the app. Nothing is played; there is no audio on this page.
        var btn = document.getElementById("playBtn"), fill = document.getElementById("playFill"),
            tEl = document.getElementById("tEl"), tRem = document.getElementById("tRem");
        var DUR = 15000, pos = 0, last = 0, raf = 0, playing = false;
        function fmt(ms) { var t = Math.floor(ms / 1000); return Math.floor(t / 60) + ":" + ("0" + (t % 60)).slice(-2); }
        // one span per line; inside it the English and the Spanish
        var lines = document.querySelectorAll("#pWords > span");
        function paint() {
          fill.style.width = (pos / DUR * 100) + "%"; tEl.textContent = fmt(pos); tRem.textContent = "-" + fmt(DUR - pos);
          lines.forEach(function (l, i) { l.classList.toggle("on", pos > 0 && pos >= i * 2600); });
        }
        function tick(now) {
          pos = Math.min(DUR, pos + (now - last)); last = now; paint();
          if (pos >= DUR) { stop(false); return; }
          raf = requestAnimationFrame(tick);
        }
        function stop(reset) {
          playing = false; cancelAnimationFrame(raf); btn.classList.remove("on");
          btn.setAttribute("aria-label", lang === "es" ? "Reproducir" : "Play");
          if (reset) { pos = 0; paint(); }
        }
        function start() {
          if (playing) return;
          if (pos >= DUR) pos = 0;
          playing = true; btn.classList.add("on");
          btn.setAttribute("aria-label", lang === "es" ? "Pausar" : "Pause");
          last = performance.now(); raf = requestAnimationFrame(tick);
        }
        var auto = 0;
        btn.addEventListener("click", function () { clearTimeout(auto); if (playing) { stop(false); } else { start(); } });
        // Opening it plays it, so the words come up by themselves; press pause to hold them.
        orb.addEventListener("click", function () {
          set("open"); btn.tabIndex = 0;
          setTimeout(function () { close.focus({ preventScroll: true }); }, 600);
          if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) auto = setTimeout(start, 1000);
        });
        close.addEventListener("click", function () { clearTimeout(auto); stop(true); btn.tabIndex = -1; set("closing"); setTimeout(function () { set("idle"); orb.focus({ preventScroll: true }); }, 50); });
      })();

      // ── Quiet reveals, only for what is below the fold ────────────
      (function () {
        var bar = document.querySelector("header.top");
        function onScroll() { bar.classList.toggle("scrolled", window.scrollY > 8); }
        window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
        if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
        var els = document.querySelectorAll(".rv, .draws");
        var h = window.innerHeight;
        document.documentElement.classList.add("js");
        els.forEach(function (el) { if (el.getBoundingClientRect().top < h * 0.92) el.classList.add("in"); });
        var io = new IntersectionObserver(function (entries) {
          entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
        }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
        els.forEach(function (el) { if (!el.classList.contains("in")) io.observe(el); });
        // If the observer never fires (print, odd embeds), nothing stays hidden.
        setTimeout(function () { els.forEach(function (el) { el.classList.add("in"); }); }, 6000);
      })();
    </script>
    <!-- Arrivals: one count, no cookie, no identifier (2026-10-04). See
         the note on the previous version of this page in git history:
         the route and nothing else is sent, credentials are omitted so
         no vendor cookie is ever set, failures are swallowed. -->
    <script>
      (function () {
        try {
          if (location.hostname.replace(/^www\./, "") !== "nidi.life") return;
          // Maru and Claude are not visitors: open nidi.life/?notrack once on a device and it never counts again there.
          if (location.search.indexOf("notrack") > -1) localStorage.setItem("nidi-notrack", "1");
          if (localStorage.getItem("nidi-notrack")) return;
          var p = location.pathname;
          // The label on our own links (nidi.life/?ref=ig in the Instagram bio, ?ref=fam in a WhatsApp group). Any label shaped
          // like ours is sent; the function keeps it only if it is ig, ig-story, wa, li or a ct typed in HQ > Marketing (2026-11-11).
          var ref = (location.search.match(/[?&]ref=([a-z0-9_-]{1,40})(?:&|$)/i) || [])[1] || null;
          if (ref) ref = ref.toLowerCase();
          // The time zone the browser is set to. The function turns it into a country (AR, NL) and stores only that (2026-11-09).
          var tz = null;
          try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || null; } catch (e) {}
          var send = function (extra) {
            var o = { path: p.indexOf("/join/") === 0 ? "/join/:code" : p, lang: document.documentElement.lang === "es" ? "es" : "en", ref: ref, tz: tz };
            for (var k in extra) o[k] = extra[k];
            fetch("https://orqdnuikcdskmvorchly.supabase.co/functions/v1/site-view", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(o), credentials: "omit", keepalive: true, mode: "cors" }).catch(function () {});
          };
          send({ referrer: document.referrer || null });
          // A tap on a store button counts as a click: which store, on which page, nothing else (2026-11-09).
          document.addEventListener("click", function (e) {
            var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
            if (!a) return;
            var t = /^https:\/\/apps\.apple\.com\//.test(a.href) ? "app_store" : /^https:\/\/play\.google\.com\/store\//.test(a.href) ? "google_play" : null;
            if (t) send({ click: t });
          }, true);
        } catch (e) {}
      })();
    </script>
    <!-- "Download" in the header (2026-11-10): the right store on a phone, the badges at the top elsewhere. -->
    <script>
      (function () {
        var a = document.getElementById("get");
        if (!a) return;
        var ua = navigator.userAgent || "";
        var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
        if (ios) a.href = "@@STORE@@";
        else if (/Android/.test(ua) && document.documentElement.getAttribute("data-play") === "true") a.href = "@@PLAYURL_RAW@@";
      })();
      // Where the visit came from goes on to the store (2026-11-10): nidi.life/?ref=ig-boost makes every store link
      // ct=ig-boost on the App Store and utm_source/utm_campaign=ig-boost on Google Play, so each download keeps its
      // origin in App Store Connect and Play Console. Without ?ref the links stay nidi_web.
      (function () {
        var ref = (location.search.match(/[?&]ref=([a-z0-9_-]{1,40})(?:&|$)/i) || [])[1];
        if (!ref) return;
        ref = ref.toLowerCase();
        var play = "https://play.google.com/store/apps/details?id=life.nidi.app&referrer=" + encodeURIComponent("utm_source=" + ref + "&utm_medium=web&utm_campaign=" + ref);
        var links = document.querySelectorAll("a[href]");
        for (var i = 0; i < links.length; i++) {
          var h = links[i].href;
          if (/^https:\/\/apps\.apple\.com\//.test(h)) links[i].href = h.replace(/([?&]ct=)[^&]*/, "$1" + ref);
          else if (/^https:\/\/play\.google\.com\/store\//.test(h)) links[i].href = play;
        }
      })();
    </script>
  </body>
</html>
'''

FORM = '''<div class="wl-wrap">
              <form class="wl soon-only" id="form-@@ID@@" novalidate>
                <label for="email-@@ID@@" class="sr-only">[[Your email ||| Tu email]]</label>
                <input id="email-@@ID@@" type="email" name="email" placeholder="Your email" autocomplete="email" inputmode="email" required />
                <button class="btn" type="submit">[[Stay close. ||| Avísame.]]</button>
              </form>
              <p class="wl-done" hidden role="status">[[You're in. We'll write when Nidi is ready. ||| Listo. Te escribimos cuando Nidi esté disponible.]]</p>
              <p class="wl-error" hidden role="alert"></p>
              <p class="wl-note soon-only">[[Coming soon to the App Store, for iPhone. Android is on its way. Free for 7 days. ||| Muy pronto en el App Store, para iPhone. Android viene en camino. 7 días gratis.]]</p>
              <div class="stores live-only">
                <a class="store" href="@@STORE@@"><img src="/assets/badges/app-store-@@LANG@@.svg" alt="[[Download on the App Store ||| Consíguelo en el App Store]]" width="144" height="48" /></a>
                <a class="store gp play-only" href="@@PLAYURL@@"><img class="@@LANG@@" src="/assets/badges/google-play-@@LANG@@.png" alt="[[Get it on Google Play ||| Descargar en Google Play]]" /></a>
              </div>
            </div>'''

SITEMAP = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url><loc>https://nidi.life/</loc>
    <xhtml:link rel="alternate" hreflang="en" href="https://nidi.life/"/>
    <xhtml:link rel="alternate" hreflang="es" href="https://nidi.life/es/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://nidi.life/"/></url>
  <url><loc>https://nidi.life/es/</loc>
    <xhtml:link rel="alternate" hreflang="en" href="https://nidi.life/"/>
    <xhtml:link rel="alternate" hreflang="es" href="https://nidi.life/es/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://nidi.life/"/></url>
  <url><loc>https://nidi.life/privacy/</loc></url>
  <url><loc>https://nidi.life/privacidad/</loc></url>
  <url><loc>https://nidi.life/terms/</loc></url>
  <url><loc>https://nidi.life/terminos/</loc></url>
  <url><loc>https://nidi.life/support/</loc></url>
  <url><loc>https://nidi.life/soporte/</loc></url>
</urlset>
'''

# Redirects: the old Why pages now live inside the home page.
REDIRECT = '''<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8" />
    <title>Nidi</title>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="robots" content="noindex" />
    <link rel="canonical" href="https://nidi.life/" />
    <meta http-equiv="refresh" content="0; url={to}" />
    <script>location.replace("{to}");</script>
  </head>
  <body style="background:#fffef8;font-family:sans-serif"><p><a href="{to}">nidi.life</a></p></body>
</html>
'''


def italics(s):
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)


def expand(html, lang):
    """Pick one side of every [[ English ||| Español ]]; the page carries
    one language only, so nothing hidden is left for a reader to find."""
    side = 0 if lang == 'en' else 1
    html = re.sub(r'\[\[(.*?)\|\|\|(.*?)\]\]',
                  lambda m: italics((m.group(1), m.group(2))[side].strip()), html, flags=re.S)
    return html


META = {
    'en': dict(
        title='Nidi: Long Distance Family app, for families far apart',
        desc='The app for families who live far apart. Voices, photos, videos and small things to do together with grandparents, aunts and uncles. For kids 0 to 6.',
        og_locale='en_GB', og_alt='Nidi: Grow close. From anywhere.',
        path='/', privacy='/privacy/', terms='/terms/', support='/support/'),
    'es': dict(
        title='Nidi: familia a distancia. La app para familias que viven lejos',
        desc='La app para familias que viven lejos. Voces, fotos, videos y cosas simples para hacer juntos con abuelos y tíos. Para niños de 0 a 6 años.',
        og_locale='es_AR', og_alt='Nidi: Crece cerca. Desde donde estés.',
        path='/es/', privacy='/privacidad/', terms='/terminos/', support='/soporte/'),
}


def render(lang):
    m = META[lang]
    out = TEMPLATE
    for fid in ('hero', 'end'):
        out = out.replace(f'@@FORM:{fid}@@', FORM.replace('@@ID@@', fid))
    out = (out.replace('@@WORDMARK@@', WORDMARK)
              .replace('@@WORDMARK_CTA@@', WORDMARK_CTA)
              .replace('@@STORE@@', APP_STORE_URL)
              .replace('@@LIVE@@', 'true' if APP_LIVE else 'false')
              .replace('@@PLAYURL_RAW@@', PLAY_URL)
              .replace('@@PLAYURL@@', PLAY_URL.replace('&', '&amp;'))
              .replace('@@PLAY@@', 'true' if PLAY_LIVE else 'false')
              .replace('@@LANG@@', lang)
              .replace('@@TITLE@@', m['title']).replace('@@DESC@@', m['desc'])
              .replace('@@OGLOCALE@@', m['og_locale']).replace('@@OGALT@@', m['og_alt'])
              .replace('@@PATH@@', m['path'])
              .replace('@@PRIVACY@@', m['privacy']).replace('@@TERMS@@', m['terms']).replace('@@SUPPORT@@', m['support'])
              .replace('@@CUR_EN@@', 'aria-current="true"' if lang == 'en' else '')
              .replace('@@CUR_ES@@', 'aria-current="true"' if lang == 'es' else ''))
    return expand(out, lang)


def build():
    os.makedirs(os.path.join(ROOT, 'es'), exist_ok=True)
    for lang, path in (('en', 'index.html'), ('es', os.path.join('es', 'index.html'))):
        html = render(lang)
        with open(os.path.join(ROOT, path), 'w') as f:
            f.write(html)
        print('wrote', path, len(html), 'bytes')
    for folder, lang in (('why', 'en'), ('por-que', 'es')):
        with open(os.path.join(ROOT, folder, 'index.html'), 'w') as f:
            f.write(REDIRECT.format(lang=lang, to='/#why' if lang == 'en' else '/es/#why'))
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
        f.write(SITEMAP)
    with open(os.path.join(ROOT, 'robots.txt'), 'w') as f:
        f.write('User-agent: *\nAllow: /\nDisallow: /join/\n\nSitemap: https://nidi.life/sitemap.xml\n')


if __name__ == '__main__':
    build()
