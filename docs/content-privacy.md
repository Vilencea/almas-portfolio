# Content inventory and privacy review

All public content entries have Russian, Kazakh and English fields in src/content.json. Sources below identify provenance for this prototype. The author should review the translations personally before publication.

| Item | Source / owner | Publication decision |
|---|---|---|
| First name, city, university | Almas's descriptions and assignment context | Public draft for author review |
| School, major, future plans and public contact | Request directly from Almas | Publish only the approved values |
| Study examples | Software engineering and gamification coursework discussed by Almas | Learning portfolio; no marks or certificates |
| Brand Print | User's project account of order entry, mobile editing, stock adjustment | Describe the workflows; no customer names, financial figures or live dashboard link |
| Telescope and listening habits | Almas's own descriptions of his 10-inch Dobsonian and Japanese music preferences | Personal interests approved for inclusion |
| Telescope picture | Original schematic generated from tools/draw_figure.py for this portfolio | Not a photo of Almas's actual instrument |
| Monogram and interface | Original mark and local CSS; operating-system font fallbacks | No remote font or third-party design library is bundled |
| Artist names | Plain-text mentions of Ado and ZUTOMAYO | No album covers, recordings, lyrics, photographs or endorsements |
| Private material | IDs, addresses, phone numbers, marks, transcripts, client data, credentials and other people's photos | Omitted from public release |

Risks: overstated personal contribution, translations changing the meaning, accidental oversharing, unlicensed imagery and exposure of hosting credentials. Controls: confirm the first-person claims with Almas; have him read all versions; publish only approved contact details; use original artwork; keep hosting credentials outside the repository. No account system, database, form submission or analytic script is included. A local Git history and an exported bundle preserve source revisions. Features that collect input would require a new privacy and security review.
