# EcoFinHub

**Economics and Finance Knowledge Hub**

An interactive learning site for economics and finance: 19 full modules at three levels (beginner, intermediate, advanced), 18 interactive models and calculators, 101 study guides with mind maps and figures, learning paths, a searchable glossary and a resource library.

The site is `index.html` plus its app icons and `manifest.webmanifest`. It needs no server code and no paid services.

Developed by **Imran Ruhul**. © 2026 Imran Ruhul. All rights reserved for the original content; external resources belong to their publishers and are linked with attribution.

## Files

| Path | What it is |
|---|---|
| `index.html` | The whole site (built file; open this) |
| `manifest.webmanifest`, `icon-*.png`, `icon.ico` | App name and icons for installing on desktop and phone |
| `brand/` | Logo samples and the open-book app icon (SVG and PNG; `app-icon-1024.png` is the high-resolution icon) |
| `src/base.html` | The page without study guides (modules, labs, glossary, library) |
| `src/guides.py` | Data for all 101 study guides: summary, key ideas, readings, Bangladesh notes, figure type |
| `src/guides.js` | Renders study guides, mind maps and figures |
| `src/build.py` | Combines the sources into `index.html` |

To add or edit a study guide, edit `src/guides.py`, then run:

```
cd src
cp ../icon-64.png ../icon-180.png .   # already present
python build.py .
copy index.html ..\index.html   (Windows)   or   cp index.html ../index.html
```

## Run it on your computer

1. Download the repository: on GitHub press **Code → Download ZIP** and unzip it, or run
   `git clone https://github.com/imranruhul/ecofinhub.git`
2. Double-click `index.html` to open it in your browser.

Optional local server (any computer with Python):

```
cd ecofinhub
python -m http.server 8000
```

Then open http://localhost:8000

## Put it online with GitHub Pages (free)

GitHub Pages is free for **public** repositories. This repository was created **private**, so either make it public or use a paid GitHub plan.

1. Open the repository on GitHub → **Settings → General → Danger Zone → Change visibility → Public**.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to *Deploy from a branch*, **Branch** to `main`, folder `/ (root)`, and press **Save**.
4. After a minute or two the site is live at:
   `https://imranruhul.github.io/ecofinhub/`

Every time you push a change to `main`, the live site updates automatically.

To use your own domain later (for example a name you register), add it under **Settings → Pages → Custom domain** and follow GitHub's DNS instructions. Registering a domain costs money.

## Install it as an app with the open-book icon

**Desktop (Edge or Chrome):** open the GitHub Pages address, then Edge ⋯ → Apps → *Install this site as an app*, or Chrome ⋮ → *Cast, save and share* → *Install page as app*. The open-book icon and the name "EcoFinHub" come from `manifest.webmanifest`.

**iPhone:** open the GitHub Pages address in Safari → Share → *Add to Home Screen*. The open-book icon is used automatically.

## Alternatives to GitHub Pages (free tiers)

- **Netlify** or **Cloudflare Pages**: connect the GitHub repository, leave the build command empty, publish directory `/`. These also work with a private repository.

## Edit and add content

- Edit `index.html` directly on GitHub (pencil icon) or in VS Code, then commit.
- To add a module: copy any `<details class="topic">` block in the Modules section, give it a new `id`, fill the 17-part template, and mark level blocks with `data-l="b"`, `"i"` or `"a"`.
- To add an interactive lab: add `<div class="lab" data-w="yourid">` and a matching function in the `LABS` object near the bottom of the file, using the shared `plot()` and `build()` helpers.
- Link the new module from the subject-area card and, if useful, a learning path. Add terms to the glossary and sources to the library.

The in-page **Guide** section has the content schema, the recommended stack for scaling to hundreds of modules (Astro + MDX), and the roadmap.

## Accuracy notes

- Numbers in labs and worked examples are illustrative and labelled so.
- Country figures cite source and period; values marked "verify" should be checked against the source before citing.
- Video sections currently link to searches in named channels (MIT OpenCourseWare, Khan Academy, Marginal Revolution University). Individual embeds are added only after each video is checked.

## How the app is organised (v3)
- Tabs at the top: Home, the nine subject areas (A to I), Glossary, Library, Paths, Saved and About. The ☰ button opens a menu of every topic.
- Each subject area opens its own page with sub-tabs (one per topic) and topic cards.
- Each topic opens its own page: explanation, charts or interactive lab, mind map, a video lesson, links to go deeper, and Previous/Next buttons.
- Videos: every topic has one YouTube lesson (list in `src/videos.py`, sources in `src/videos_pool.txt`). On GitHub Pages they play inside the page; inside the Claude app, which blocks embedded players, a tap opens YouTube.
- Build: `python3 -I src/build.py src` after copying `base.html`, icons and logo into `src` (see Files above).

## Three views on every topic (v4)
- Each topic page has a switch: Quick overview, Detailed discussion, More sources. The choice is remembered.
- Detailed learning notes come from Wikipedia (CC BY-SA 4.0), shortened, with a link to each article: `notes.json`, built by `src/wikiproc.py` from the titles in `src/wiki/titles.txt`. The page credits the source on every topic.
- Mind maps are interactive: tap a branch to open it, pinch or use + and − to zoom, drag to move. Branches come from the hub's own key ideas and the article's section structure.
- `notes.json` must sit next to `index.html`; the page loads it when you open the detailed view.

## Nested tabs (v5)
- Level 1: subject areas (top bar). Each area opens an overview page: overall concept, main components, a mind map and its topics (`src/areas.py`).
- Level 2: topics inside the area, in a sideways-scrolling row.
- Level 3: inside each topic: Overview, Full module (for modules), its components, All notes and Sources.
- Level 4 and deeper: parts of a component, each with its own page, as far as the notes go (up to five levels).
- Glossary has a letter row; Paths and About have section rows.

## Ten field tabs (v6, Dec 25)
- Tabs: Foundations & Micro, Macro & Growth, Public Finance, Money & Banking, Finance & Markets, International & Trade, Development & Welfare, Environment & Climate, Methods & Data, Ideas & History.
- The separate Ministry of Finance and Bangladesh tabs are gone: Finance Division modules sit in Public Finance (financial-sector oversight in Finance & Markets), Bangladesh guides in their fields, each topic has a "Bangladesh in practice" section, and `#bangladesh` lists every Bangladesh topic. Area pages have a "Show only Bangladesh topics" filter.
- `index.html` and `videos.json` here match the live Claude page. `src/regroup.py` made this version from the previous live page; the older build scripts in `src/` do not yet include the Dec 22 to Dec 25 additions (videos page, quizzes, Finance Division modules).

## Field tabs on every screen (v7, Dec 26)
- Desktop home: all 10 fields shown together as wrapped buttons; after scrolling, one sticky tab line with ‹ › arrows.
- iPhone: "Choose a field" button on home opens a full list; a "☰ Fields" button in the header (and in the top corner after scrolling) reopens it on any page.
- Applied with `src/tabsfix.py` on top of the v6 page.
- iPhone (v7.1): the same single swipeable tab row on Home and every page; after scrolling down it hides and the "☰ Fields" corner button brings it back (`src/tabsfix2.py`).

## Book covers (Dec 26)
- The Books list shows each book's cover small; each book page shows it full size with its source under it.
- Cover files are in `images/books/<slug>.jpg`; `books.json` gives each book a `cover` entry (`f` file, `w`/`h` size, `src` and `u` for the source). `cover: null` shows a plain placeholder with the title's initials.
- Sources: Open Library Covers (looked up by ISBN) for nine books; the LSE Press book page for *The London Consensus*. No cover was found for *Behavioural Economics* (Bleichrodt).

## Developer credit (Dec 26)
- The footer on every page now shows "Developed by Imran Ruhul · © 2026 Imran Ruhul. All rights reserved." (Bangla text in `bn.json`).
- `index.html` also has `author` and `copyright` meta tags for Imran Ruhul.
