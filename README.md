# likhsout.github.io

Personal portfolio for **Raisul Islam Likhon**, in a crimson Material 3 Expressive style that matches the
[GitHub profile README](https://github.com/likhsout).

**Live:** https://likhsout.github.io/

## What this is

`index.html` is the entire site. Every style, script, icon, font subset, the portrait and the app icons are
inlined in that one file: no frameworks, no bundler, and no network requests other than the ones you click on.
Drop it on any static host and it works.

- **Sections:** intro tiles, projects (two featured cards and a filterable grid, each with a case study),
  about, toolkit, services, process and contact.
- **Navigation:** a side rail on wide screens that becomes a bottom bar on phones.
- **Themes:** light and dark. It follows the device, and the sun/moon button overrides it. On phones the button sits on the name card and fades out on scroll.
- **Contact form:** posts to `formsubmit.co`. The first message sent through the live site triggers a
  one-time activation email to the address in `EMAIL`.

## Editing it

`index.html` is generated. Change the data at the top of `tools/build.py`, then run:

    python3 tools/build.py

It needs Python 3 only.

| What | Where in `tools/build.py` |
| --- | --- |
| Name, tagline, email, links | the constants at the top of the content block |
| Projects and case studies | `PROJECTS` (entries with `featured` are the two big cards) |
| Stats, about text, principles, toolkit | `STATS`, `ABOUT`, `RULES`, `TOOLKIT` |
| Services and process steps | `SERVICES`, `STEPS` |
| Colours | `LIGHT` and `DARK` |
| Portrait, app icons, fonts | files in `tools/assets/` |

## Credits

Icons: Lucide-style stroke icons drawn for this site. Fonts: Outfit and Google Sans Flex (SIL OFL 1.1),
subset to Latin. App icons belong to their projects.

## Hosting

GitHub Pages serves `main` / root directly. Push to `main` and the site updates.
