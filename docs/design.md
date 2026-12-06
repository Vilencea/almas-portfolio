# Design before implementation

## Sitemap and wireframes
Each language has a full page with the same ordered landmarks: introduction → education → Brand Print → interests → future → contact and privacy. Navigation uses the same fragment identifiers in every language.

| Desktop | Mobile |
|---|---|
| Name and main section links on the left; language links on the right | Name and language links first, section links wrapped underneath |
| Two columns: first-person introduction and telescope illustration | Introduction, then illustration |
| Education, project case study and interests separated by headings, with details in columns | Each section in one reading column; text wraps naturally |
| Future goal, public contact and privacy | Same order and actions |

## Architecture and trade-offs
- Generate three static HTML pages from shared content and one template. This repeats a little HTML in exchange for independent URLs, translated metadata and full reading access without JavaScript. Supported by standard static hosting.
- Use an original telescope-view illustration, rather than a private photograph or a screenshot from the CRM. The design can reference the author's interests without showing customers or granting access to the operational system.
- Limit JavaScript to carrying the section fragment across language changes. Use normal links and native document navigation throughout. No server database, cookies, forms or login. The hosting provider may process ordinary request logs.
- Layout: a reader first meets Almas, then sees his university and project, then his life away from coursework. Use a book-like serif for titles and a plain sans serif for body text. Avoid dashboards and invented project metrics.
