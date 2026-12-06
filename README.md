# Almas — personal portfolio

Open site/index.html in a desktop browser, or serve the site directory locally:

    python -m http.server 8000 --directory site

Open http://localhost:8000 in a browser. The Russian home page links to Kazakh, English and Japanese. All four HTML pages and their assets also work directly from disk. No libraries, web fonts, build services or credentials are required to view the site.

## Edit and rebuild
Edit src/content.json for copy and src/page.html for structure. Run python tools/build.py from the project directory with Python 3.10+. The generated pages share the files in site/assets. The illustration can optionally be regenerated with Python and Pillow: python tools/draw_figure.py.

## Verification and evidence
The docs directory contains the original engineering plan, design decisions and editable diagrams. The evidence directory contains the first working revision identifier, actual test outputs and local screenshots. For browser tests, install Python Playwright and a compatible Chromium executable. Run python tools/check.py, setting CHROMIUM_BIN to the executable path if needed. The test starts its own loopback HTTP server and stops it afterward.

## Deployment
Upload only the contents of site/ to the InfinityFree subdomain's public document directory, keeping assets/ intact. Open the assigned HTTPS URL, check all four pages on desktop and mobile, test language navigation from the project section and record the live URL, date, results and revision. Never upload the project history, engineering notes or hosting credentials to the public site.

## Submission

The deployed portfolio is available at https://almas-portfolio.freehosting.dev/. The separately submitted source archive contains the full local Git history and the prototype-v1 tag.
