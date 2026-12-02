# Samruddhi (Sammy) Deshpande

A complete static academic portfolio published on GitHub Pages. Research and security lead the homepage; apps follow. Dawn blue surfaces, navy writing and tangerine controls carry through all pages.

## Run and build

Requires Python 3.12 or later.

```sh
python -m pip install -r requirements.txt
python tools/build.py
python tools/check.py
python -m http.server 8000 --directory dist
```

Open http://localhost:8000. The generated `dist/` directory also works as a static artifact. No Node build, database, API keys or external font requests are required.

## Edit

- `content/profile.yaml`: introduction, public contact details and accepted citation.
- `content/projects.yaml`: the project stories, roles, captions, evidence and links.
- `content/experience.yaml`: education, teaching, service and professional experience.
- `content/mentions.yaml`: dated external coverage.
- `content/deployment.yaml`: the GitHub Pages base path used by the custom 404.
- `site/assets/site.css` and `site.js`: presentation and progressive enhancement.
- `tools/build.py`: semantic page templates, page layouts and the supplied CV asset.
- `content/assets.json`: photograph origins. Original source archives are intentionally excluded.

Run the build after editing. The CV download is the exact PDF supplied by Samruddhi for publication. Replace site/assets/Samruddhi_Deshpande_CV.pdf to update it; the build copies it without rewriting. Other page prose retains the agreed research disclosure limits. The ProVJoes photo is captioned as a composite, and BT2's board is labeled as an in-event snapshot.

## Pages

Home, Research, Publications, Projects, Experience, Teaching & Service, Mentions, About, nine project stories, a custom 404 and the supplied CV. Navigation and project content work without JavaScript. JavaScript adds the mobile menu and category filters. Images open at full size through ordinary links.

## GitHub Pages

Public repository: `sammy170505/Samruddhi_Deshpande`.

Live website: https://sammy170505.github.io/Samruddhi_Deshpande/

The reviewed replacement is merged into `main` and deployed. Pages uses **GitHub Actions** as its publishing source. The historical `gh-pages` branch is retained but is no longer the configured publishing source.

The project's default URL is configured with `base_path: /Samruddhi_Deshpande/` in `content/deployment.yaml`. For a user site or custom domain, use `/`. Page links and assets are relative and support either location.

To publish changes, merge the reviewed source into `main`, open **Actions → Build and deploy GitHub Pages → Run workflow**, select `main`, and run it. The workflow builds the site and copies the supplied CV, checks local links and disclosure boundaries, and deploys the generated `dist/` artifact. Publishing is manual; a source commit alone does not update the live site.

Desktop and mobile layouts were reviewed at 1440px and 390px. The preview-only capture harness is excluded from the published source and build.

## Assets and fonts

Photographs are supplied by Sammy or recovered from the documented team sources. See `content/assets.json`. Noto Sans is self-hosted; its license is in `site/assets/FONT-LICENSE.txt`. PDF fonts under `tools/fonts/` make the PDF build portable. Diagrams are labeled as schematics, not application screenshots.
