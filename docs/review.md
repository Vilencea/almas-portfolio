# Engineering review • local prototype

Review scope: public identity and authorship, all three pages, generated markup, local assets, language navigation, keyboard and mobile usability, and reproducibility. These are the implementation agent's decisions; the student's independent evaluation is still required.

| Finding | Implementation decision | Verification |
|---|---|---|
| First prototype explains CRM controls but gives no first-person account of the problem. | Accepted. Added the author's own story about his relatives, WhatsApp, notes and successive releases. | All three localized project-section checks require WhatsApp and the case-study paragraphs. |
| The education section used examples from current coursework. | Accepted. Replace the examples with the two completed subjects supplied by Almas. | Six language-by-course checks verify CSCI2105 and LAN1176. |
| Small language chips are hard to tap on mobile. | Accepted. Make every mobile language option at least 44 by 44 CSS pixels. | Test the rendered bounding rectangles at 320, 390 and 670 px. |
| The suggested school field can refer to two different stages of education. | Corrected. ШИТиИ is the KBTU school. Keep the pre-university institution independent and use only the author's approved value. | The public page identifies the university and program; inspect the separate school field if supplied. |
| Optional sign-in for a private section. | Declined for this design. The portfolio contains public content only and has no authenticated use case. | No forms, inputs, frames or private content in the public payload. |

Data exposure review: static pages send no form data or analytics. There is no backend, password field, API key or remote resource dependency. The build escapes content before interpolation. The page requests a no-referrer policy for outbound links. Any future form or account system requires a fresh review.

Open checks: author approval of wording in each language, live HTTPS and assets on the real host, another person's usability session, and official supervision feedback. A successful automated run is not evidence of these activities.
