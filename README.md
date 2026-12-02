# Samruddhi (Sammy) Deshpande

A complete static academic portfolio, prepared for review before publishing to GitHub Pages. Research and security lead the homepage; apps follow. Dawn blue surfaces, navy writing and tangerine controls carry through all pages.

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
- `content/projects.yaml`: all eight project stories, roles, captions, evidence and links.
- `content/experience.yaml`: education, teaching, service and professional experience.
- `content/mentions.yaml`: dated external coverage.
- `content/deployment.yaml`: the GitHub Pages base path used by the custom 404.
- `site/assets/site.css` and `site.js`: presentation and progressive enhancement.
- `tools/build.py`: semantic page templates, three schematic SVGs and the curated public CV.
- `content/assets.json`: photograph origins. Original source archives are intentionally excluded.

Run the build after editing. The public CV is generated from curated public content, never from the private application CV. Keep its research disclosure limits intact. The ProVJoes photo is captioned as a composite, and BT2's board is labeled as an in-event snapshot.

## Pages

Home, Research, Publications, Projects, Experience, Teaching & Service, Mentions, About, eight project stories, a custom 404 and a two-page public CV. Navigation and project content work without JavaScript. JavaScript adds the mobile menu and category filters. Images open at full size through ordinary links.

## GitHub Pages

Target repository: `sammy170505/Samruddhi_Deshpande`. This package replaces the old template once the user approves it. No production deployment has been performed.

The project's default URL is configured with `base_path: /Samruddhi_Deshpande/` in `content/deployment.yaml`. For a user site or custom domain, use `/`. Page links and assets are relative and support either location.

After review, put these source files on a branch in the repository, review/merge the replacement, choose **GitHub Actions** as the Pages source, then manually run **Build and deploy GitHub Pages**. The workflow has only a manual trigger, so committing it does not publish the site. GitHub Pages availability for a private repository depends on the account's plan and settings.

The preview-only `tools/review.html` renders genuine 1440px and 390px iframe viewports for browser checks. It is not copied into a normal production build.

## Assets and fonts

Photographs are supplied by Sammy or recovered from the documented team sources. See `content/assets.json`. Noto Sans is self-hosted; its license is in `site/assets/FONT-LICENSE.txt`. Full fonts under `tools/fonts/` make the PDF build portable. Diagrams are labeled as schematics, not application screenshots.
