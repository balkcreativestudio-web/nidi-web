#!/usr/bin/env python3
"""Builds /companies/ and /empresas/: Nidi as a benefit for companies.

    python3 scripts/build-companies.py

Copy approved by Maru on 2026-12-16. Rules she set for this page: no prices,
no names of companies, nothing about calls, never "the only" or "the first",
and no promise that a relocation won't end early.

The tokens, the steps, the hero phone and the footer are the home page's.
The wordmark, the Instagram icon and the rest of the footer are read out of
index.html and es/index.html, so they can't drift from it.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

T = {
    "en": dict(
        path="/companies/", home="/", home_file="index.html", locale="en_US",
        title="Nidi for companies: a benefit for families who move for work",
        desc="A year of Nidi for employees who move with kids 0 to 6, and for the family far away. It starts with a pilot of 10 families.",
        skip="Skip to content", lang_label="Language",
        eyebrow="For companies",
        h1="A benefit for families who move for&nbsp;<em>work.</em>",
        lead="With Nidi, your employees and the family far away do something together with the kids every day, in two minutes. Each home does its part when it suits them, with a photo, a voice note or a video. For families with kids&nbsp;0&nbsp;to&nbsp;6.",
        btn="Write to us",
        note="For companies that relocate their people, and for relocation companies.",
        shot_alt="Nidi's Today screen: “Ana left you two moments.”, a bubble in Ana's colour and the day's activity.",
        inc="What's included", inc_h="A year of Nidi, for both&nbsp;<em>homes.</em>",
        fam_h="For the family",
        fam=[
            ("A full year", "For the home that moves and the home far away. The family pays nothing, and the year doesn't renew by itself."),
            ("A new activity every day", "Chosen for the child's age. For example, each home finds something red outside and sends the photo."),
            ("Everything kept by date", "Photos, videos, voice notes and messages from both homes."),
            ("iPhone and Android", "In English and Spanish, each person in their own language."),
        ],
        com_h="For your company",
        com=[
            ("One more benefit in the package", "To add to what you already offer when a family moves to another city or country."),
            ("One personal link per family", "Your team hands it over. We activate the year and answer the family's questions."),
            ("No employee data", "You don't need to send us any."),
            ("A gesture for both homes", "We know what it's like to be far from the people you love. With this benefit, your company thinks of them too."),
        ],
        how="How it starts", how_h="A pilot with 10&nbsp;<em>families.</em>",
        steps=[
            ("You write to us", "Tell us how many families with kids 0 to 6 move each year. We send you the pilot proposal."),
            ("You hand over the links", "One per family. Each family signs up, gets their year and invites the home far away."),
            ("We review it together", "After 90 days we look at how many families used it and what they think, and decide what comes next."),
        ],
        end="Tell us about your&nbsp;<em>company.</em>",
        subject="Nidi%20for%20companies",
    ),
    "es": dict(
        path="/empresas/", home="/es/", home_file="es/index.html", locale="es_AR",
        title="Nidi para empresas: un beneficio para familias que se mudan por trabajo",
        desc="Un año de Nidi para empleados que se mudan con niños de 0 a 6 años y para la familia que queda lejos. Empieza con un piloto de 10 familias.",
        skip="Saltar al contenido", lang_label="Idioma",
        eyebrow="Para empresas",
        h1="Un beneficio para las familias que se mudan por&nbsp;<em>trabajo.</em>",
        lead="Con Nidi, tus empleados y la familia que queda lejos hacen algo juntos con los niños cada día, en dos minutos. Cada hogar hace su parte cuando puede, con una foto, un audio o un video. Para familias con niños de&nbsp;0&nbsp;a&nbsp;6&nbsp;años.",
        btn="Escríbenos",
        note="Para empresas que trasladan a su gente y para empresas de relocation.",
        shot_alt="La pantalla Hoy de Nidi: «Ana te dejó dos momentos.», una burbuja del color de Ana y la actividad del día.",
        inc="Qué incluye", inc_h="Un año de Nidi, para los dos&nbsp;<em>hogares.</em>",
        fam_h="Para la familia",
        fam=[
            ("Un año completo", "Para el hogar que se muda y el que queda lejos. La familia no paga nada y el año no se renueva solo."),
            ("Una actividad nueva cada día", "Elegida para la edad del niño. Por ejemplo, cada hogar busca algo rojo afuera y envía la foto."),
            ("Todo guardado por fecha", "Fotos, videos, audios y mensajes de los dos hogares."),
            ("iPhone y Android", "En español y en inglés, cada persona en su idioma."),
        ],
        com_h="Para tu empresa",
        com=[
            ("Un beneficio más en el paquete", "Para sumar a lo que ya ofreces cuando una familia se muda de ciudad o de país."),
            ("Un link personal por familia", "Tu equipo lo entrega. Nosotros activamos el año y respondemos las consultas."),
            ("Sin datos de tus empleados", "No hace falta que nos envíes ninguno."),
            ("Un gesto para los dos hogares", "Sabemos lo que es estar lejos de los seres queridos. Con este beneficio, tu empresa también piensa en ellos."),
        ],
        how="Cómo empieza", how_h="Un piloto con 10&nbsp;<em>familias.</em>",
        steps=[
            ("Nos escribes", "Cuéntanos cuántas familias con niños de 0 a 6 años se mudan por año. Te enviamos la propuesta del piloto."),
            ("Entregas los links", "Uno por familia. Cada una se anota, recibe su año e invita al hogar que está lejos."),
            ("Lo evaluamos juntos", "A los 90 días vemos cuántas familias lo usaron y qué opinan, y decidimos cómo seguir."),
        ],
        end="Cuéntanos de tu&nbsp;<em>empresa.</em>",
        subject="Nidi%20para%20empresas",
    ),
}

CSS = """
      @font-face { font-family: "Lora"; src: url(/assets/fonts/Lora-Regular.ttf) format("truetype"); font-weight: 400; font-style: normal; font-display: swap; }
      @font-face { font-family: "Lora"; src: url(/assets/fonts/Lora-Italic.ttf) format("truetype"); font-weight: 400; font-style: italic; font-display: swap; }
      @font-face { font-family: "Hanken Grotesk"; src: url(/assets/fonts/HankenGrotesk-Light.ttf) format("truetype"); font-weight: 300; font-style: normal; font-display: swap; }
      @font-face { font-family: "Hanken Grotesk"; src: url(/assets/fonts/HankenGrotesk-Medium.ttf) format("truetype"); font-weight: 500; font-style: normal; font-display: swap; }
      :root {
        --ink: #2a241d; --cream: #f4efe7; --paper: #fffef8; --ink2: #74695a; --line: rgba(42, 36, 29, 0.15);
        --on-ink: rgba(244, 239, 231, 0.62);
        --serif: "Lora", Georgia, "Times New Roman", serif;
        --sans: "Hanken Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
        --ease-out: cubic-bezier(0, 0, 0.58, 1);
      }
      * { box-sizing: border-box; }
      html { -webkit-text-size-adjust: 100%; }
      body { margin: 0; background: var(--paper); color: var(--ink); font-family: var(--sans); font-weight: 300; font-size: 18px; line-height: 1.55; -webkit-font-smoothing: antialiased; font-synthesis: none; overflow-x: hidden; }
      img, svg { display: block; max-width: 100%; }
      a { color: inherit; }
      :focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; border-radius: 4px; }
      .bg-ink :focus-visible, footer :focus-visible { outline-color: var(--cream); }
      .skip { position: absolute; left: 16px; top: -60px; background: var(--ink); color: var(--paper); padding: 10px 16px; border-radius: 999px; z-index: 100; text-decoration: none; }
      .skip:focus { top: 12px; }
      .wrap { width: min(1160px, calc(100% - 48px)); margin-inline: auto; }

      h1, h2, h3 { margin: 0; font-family: var(--serif); font-weight: 400; text-wrap: balance; }
      h1 { font-size: clamp(34px, 6.1vw, 84px); line-height: 1.06; letter-spacing: -0.012em; }
      html[lang="es"] h1 { font-size: clamp(34px, 5.3vw, 72px); }
      h2 { font-size: clamp(34px, 4.7vw, 62px); line-height: 1.1; letter-spacing: -0.008em; }
      h3 { font-size: clamp(27px, 3.1vw, 40px); line-height: 1.15; }
      p { margin: 0; text-wrap: pretty; }
      .eyebrow { font-weight: 500; font-size: 12px; line-height: 14px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink2); margin-bottom: 20px; }
      .lead { font-size: clamp(19px, 2vw, 23px); line-height: 1.5; max-width: 34em; margin-top: 28px; }
      section { padding-block: clamp(76px, 10vw, 148px); }
      .bg-cream { background: var(--cream); }
      .bg-ink { background: var(--ink); color: var(--cream); }

      .btn { display: inline-flex; align-items: center; justify-content: center; min-height: 52px; padding: 0 28px; border-radius: 999px; background: var(--ink); color: var(--paper); font-weight: 500; font-size: 17px; text-decoration: none; white-space: nowrap; transition: transform 0.4s var(--ease-out), background 0.4s var(--ease-out); }
      .btn:hover { background: #3d352b; }
      .btn:active { transform: scale(0.985); }
      .btn-sm { min-height: 44px; padding: 0 20px; font-size: 15px; }

      header.top { position: sticky; top: 0; z-index: 50; background: rgba(244, 239, 231, 0.88); backdrop-filter: saturate(1.2) blur(14px); -webkit-backdrop-filter: saturate(1.2) blur(14px); }
      .bar { display: flex; align-items: center; gap: 24px; min-height: 68px; }
      #home { display: inline-flex; align-items: center; min-height: 44px; margin-right: auto; }
      .wordmark { height: 30px; width: auto; }
      .wordmark path { fill: currentColor; }
      .lang { display: flex; align-items: center; font-size: 12px; letter-spacing: 0.06em; }
      .lang a { font-weight: 500; color: var(--ink2); min-height: 44px; min-width: 40px; padding: 0 6px; display: inline-flex; align-items: center; justify-content: center; text-decoration: none; }
      .lang a[aria-current="true"] { color: var(--ink); }
      .lang .sep { width: 1px; height: 14px; background: var(--line); }
      @media (max-width: 880px) { .bar { gap: 12px; } }

      .hero { background: var(--cream); padding-block: clamp(40px, 6vw, 88px) clamp(72px, 9vw, 130px); overflow: hidden; }
      .hero-grid { display: grid; gap: 56px; align-items: center; }
      .hero-grid > * { min-width: 0; }
      @media (min-width: 940px) { .hero-grid { grid-template-columns: 1.3fr 0.8fr; gap: 48px; } }
      .hero .btn { margin-top: 36px; }
      .note { margin-top: 28px; font-size: 14px; color: var(--ink2); }
      .hero-phone { justify-self: center; width: min(320px, 72vw); border-radius: 48px; background: #141414; padding: 10px; box-shadow: 0 40px 80px rgba(42,36,29,.22), 0 10px 24px rgba(42,36,29,.14); }
      .hero-phone img { width: 100%; height: auto; border-radius: 38px; }
      @media (max-width: 939px) { .hero-phone { width: min(300px, 78vw); } }

      /* Two lists side by side, their rows on the same lines (subgrid);
         one under the other on a phone. */
      .two { margin-top: 56px; display: grid; gap: 56px; }
      .two h3 { padding-bottom: 20px; }
      .two ul { list-style: none; margin: 0; padding: 0; border-bottom: 1px solid var(--line); }
      .two li { border-top: 1px solid var(--line); padding: 20px 0; }
      .two strong { display: block; font-weight: 500; }
      .two li p { color: var(--ink2); margin-top: 2px; }
      @media (min-width: 900px) {
        .two { grid-template-columns: 1fr 1fr; gap: 0 72px; margin-top: 64px; }
        .two > div { display: grid; grid-row: span 5; grid-template-rows: subgrid; }
        .two ul { display: grid; grid-row: span 4; grid-template-rows: subgrid; }
      }

      .steps { list-style: none; margin: 48px 0 0; padding: 0; border-bottom: 1px solid var(--line); }
      .step { display: grid; grid-template-columns: 52px minmax(0, 1fr); column-gap: 16px; row-gap: 6px; padding: 24px 0; border-top: 1px solid var(--line); }
      .step-n { grid-row: span 2; font-family: var(--serif); font-size: 48px; line-height: 0.9; }
      .step h3 { font-size: clamp(25px, 2.6vw, 32px); }
      .step p { color: var(--ink2); max-width: 30em; }
      @media (min-width: 900px) {
        .steps { margin-top: 64px; }
        .step { grid-template-columns: 150px minmax(0, 1fr) minmax(0, 1.2fr); column-gap: 48px; align-items: center; padding: 36px 0; }
        .step-n { grid-row: auto; font-size: 96px; }
      }

      .finale { text-align: center; padding-block: clamp(96px, 13vw, 180px); }
      .finale h2 { max-width: 14em; margin-inline: auto; }
      .finale .btn { margin-top: 44px; background: var(--cream); color: var(--ink); }
      .finale .btn:hover { background: var(--paper); }
      /* The address in words, once: on a computer with no mail app the
         button opens nothing, and this can be copied. */
      .finale .mail { margin-top: 4px; font-size: 16px; }
      .finale .mail a { display: inline-flex; align-items: center; min-height: 44px; text-underline-offset: 4px; text-decoration-thickness: 1px; }

      footer { background: var(--ink); color: var(--on-ink); padding: 0 0 36px; font-size: 14px; }
      .foot { border-top: 1px solid rgba(244, 239, 231, 0.16); padding-top: 26px; display: flex; flex-wrap: wrap; gap: 8px 22px; align-items: center; justify-content: space-between; }
      .foot a { color: inherit; text-decoration: none; padding: 14px 4px; min-height: 44px; display: inline-flex; align-items: center; }
      .foot a:hover { color: var(--cream); }
      .foot .links2 { display: flex; flex-wrap: wrap; gap: 4px 22px; align-items: center; }
      footer .lang a { color: var(--on-ink); }
      footer .lang a[aria-current="true"] { color: var(--cream); }
      .foot-right { display: flex; align-items: center; gap: 6px; }
      .foot .ig { justify-content: center; width: 44px; height: 44px; padding: 0; }
      footer .lang .sep { background: rgba(244, 239, 231, 0.2); }
      @media (prefers-reduced-motion: reduce) { .btn { transition: none; } }
"""

# The visit counter of the home page: one count, no cookie, no identifier.
# site-view stores a path it doesn't know as '/other'.
BEACON = """
      (function () {
        document.querySelectorAll(".lang a").forEach(function (a) { a.addEventListener("click", function () { try { localStorage.setItem("nidi-lang", a.getAttribute("data-pick")); } catch (e) {} }); });
        try {
          if (location.hostname.replace(/^www\\./, "") !== "nidi.life") return;
          if (location.search.indexOf("notrack") > -1) localStorage.setItem("nidi-notrack", "1");
          if (localStorage.getItem("nidi-notrack")) return;
          var ref = (location.search.match(/[?&]ref=([a-z0-9_-]{1,40})(?:&|$)/i) || [])[1] || null;
          if (ref) ref = ref.toLowerCase();
          var tz = null;
          try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || null; } catch (e) {}
          fetch("https://orqdnuikcdskmvorchly.supabase.co/functions/v1/site-view", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ path: location.pathname, lang: document.documentElement.lang, ref: ref, tz: tz, referrer: document.referrer || null }), credentials: "omit", keepalive: true, mode: "cors" }).catch(function () {});
        } catch (e) {}
      })();
"""


def lang_nav(lang, label):
    def link(code):
        here = ' aria-current="true"' if code == lang else ""
        return f'<a href="{T[code]["path"]}" hreflang="{code}" lang="{code}" data-pick="{code}"{here}>{code.upper()}</a>'
    return f'<nav class="lang" aria-label="{label}">{link("en")}<span class="sep" aria-hidden="true"></span>{link("es")}</nav>'


def page(lang):
    t = T[lang]
    home = (ROOT / t["home_file"]).read_text()
    wordmark = re.search(r'<svg class="wordmark".*?</svg>', home, re.S).group(0)
    footer = re.search(r"<footer>.*?</footer>", home, re.S).group(0)
    nav = lang_nav(lang, t["lang_label"])
    footer, n = re.subn(r'<nav class="lang".*?</nav>', lambda _: nav, footer, flags=re.S)
    assert n == 1 and f'href="{t["path"]}"' in footer, "the home footer must link to this page"
    mail = f'mailto:hello@nidi.life?subject={t["subject"]}'
    rows = lambda items: "\n".join(f"                <li><strong>{a}</strong><p>{b}</p></li>" for a, b in items)
    steps = "\n".join(
        f'            <li class="step"><span class="step-n" aria-hidden="true">{i}</span><h3>{a}</h3><p>{b}</p></li>'
        for i, (a, b) in enumerate(t["steps"], 1))
    url = f'https://nidi.life{t["path"]}'
    return f"""<!doctype html>
<!-- Generated by scripts/build-companies.py. Edit the copy there. -->
<html lang="{lang}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{t["title"]}</title>
    <meta name="description" content="{t["desc"]}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{url}" />
    <link rel="alternate" hreflang="en" href="https://nidi.life/companies/" />
    <link rel="alternate" hreflang="es" href="https://nidi.life/empresas/" />
    <link rel="alternate" hreflang="x-default" href="https://nidi.life/companies/" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Nidi" />
    <meta property="og:locale" content="{t["locale"]}" />
    <meta property="og:title" content="{t["title"]}" />
    <meta property="og:description" content="{t["desc"]}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="https://nidi.life/assets/og-{lang}.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
    <meta name="theme-color" content="#F4EFE7" />
    <link rel="preload" href="/assets/fonts/Lora-Regular.ttf" as="font" type="font/ttf" crossorigin />
    <link rel="preload" href="/assets/fonts/HankenGrotesk-Light.ttf" as="font" type="font/ttf" crossorigin />
    <style>{CSS}    </style>
  </head>
  <body>
    <a class="skip" href="#main">{t["skip"]}</a>

    <header class="top">
      <div class="wrap bar">
        <a href="{t["home"]}" id="home" aria-label="Nidi">{wordmark}</a>
        {nav}
        <a class="btn btn-sm" href="{mail}">{t["btn"]}</a>
      </div>
    </header>

    <main id="main">
      <section class="hero">
        <div class="wrap hero-grid">
          <div>
            <p class="eyebrow">{t["eyebrow"]}</p>
            <h1>{t["h1"]}</h1>
            <p class="lead">{t["lead"]}</p>
            <a class="btn" href="{mail}">{t["btn"]}</a>
            <p class="note">{t["note"]}</p>
          </div>
          <div class="hero-phone"><img src="/assets/screens/{lang}-bea-today-waiting.jpg" width="720" height="1566" fetchpriority="high" alt="{t["shot_alt"]}" /></div>
        </div>
      </section>

      <section>
        <div class="wrap">
          <p class="eyebrow">{t["inc"]}</p>
          <h2>{t["inc_h"]}</h2>
          <div class="two">
            <div>
              <h3>{t["fam_h"]}</h3>
              <ul role="list">
{rows(t["fam"])}
              </ul>
            </div>
            <div>
              <h3>{t["com_h"]}</h3>
              <ul role="list">
{rows(t["com"])}
              </ul>
            </div>
          </div>
        </div>
      </section>

      <section class="bg-cream">
        <div class="wrap">
          <p class="eyebrow">{t["how"]}</p>
          <h2>{t["how_h"]}</h2>
          <ol class="steps" role="list">
{steps}
          </ol>
        </div>
      </section>

      <section class="bg-ink finale">
        <div class="wrap">
          <h2>{t["end"]}</h2>
          <a class="btn" href="{mail}">{t["btn"]}</a>
          <p class="mail"><a href="{mail}">hello@nidi.life</a></p>
        </div>
      </section>
    </main>

    {footer}

    <script>{BEACON}    </script>
  </body>
</html>
"""


for lang, t in T.items():
    out = ROOT / t["path"].strip("/") / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(lang))
    print(out.relative_to(ROOT))
