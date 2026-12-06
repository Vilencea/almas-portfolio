# Requirements baseline • 6 December 2026

Audience: classmates, the Software Engineering instructor and people who want to understand Almas's work. A visitor should understand who he is, see a concrete example of his work, and explore his life outside university. This is an individual student portfolio.

Scope: public biography, education, learning, one project, personal interests, future plans, contact and privacy in Kazakh, Russian and English. Limit the scope to a static personal site that can run on InfinityFree. Keep personal identifiers, client records, marks, account credentials and other people's photos outside the release. Confirm all educational and contact details with Almas. Confirm the public deployment separately.

| ID | Observable functional requirement |
|---|---|
| FR-01 | Introduce Almas on the home page in the first person. |
| FR-02 | Link to education, project and interests from the page navigation. |
| FR-03 | Present KBTU, major, previous school and completed courses or a learning portfolio, using the owner's approved wording. |
| FR-04 | Explain Brand Print with a concrete workflow and identify Almas's contribution where confirmed. |
| FR-05 | Describe personal interests and activities, including astronomy and listening to music. |
| FR-06 | Include an achievement and a future goal confirmed by the owner. |
| FR-07 | Provide complete Kazakh, Russian and English versions, including metadata and accessible labels. |
| FR-08 | Change language while preserving the current section when the URL includes a section fragment. |
| FR-09 | Show an approved contact method and a short privacy notice. |
| FR-10 | Open the complete release on its public InfinityFree HTTPS address. |

| ID | Non-functional requirement / acceptance threshold |
|---|---|
| NFR-01 | No horizontal overflow at 320, 390, 768 or 1440 CSS pixels. |
| NFR-02 | Distinct keyboard focus, skip link, one h1 and a logical heading hierarchy. |
| NFR-03 | Mark up the page language and UTF-8 correctly; no replacement characters. |
| NFR-04 | Site sends no analytics, remote font, form or third-party asset requests. |
| NFR-05 | Usable without a login, no personal or customer identifiers in deployed assets. |
| NFR-06 | Each language page plus its local assets fits in a 500 KiB initial transfer budget. |
| NFR-07 | Keep strings, presentation and behavior in separate editable files; one repeatable build command. |
| NFR-08 | Essential content and navigation work with JavaScript disabled. |

| Story | Acceptance criterion |
|---|---|
| US-01 As a classmate I want to recognise the author. | AC-01 Given a fresh visit, when the home loads, then one heading names Almas and the introduction is visible. |
| US-02 As a teacher I want to review education and work. | AC-02 Given the navigation, when I follow the education and project links, then both sections display their corresponding material. |
| US-03 As a bilingual visitor I want to keep my place. | AC-03 Given a section reached via a link, when I change language, then the translated page opens at the same section. |
| US-04 As a mobile visitor I want to read without panning. | AC-04 Given a 320–390 px viewport, when I read any section, then all text and controls fit. |
| US-05 As a keyboard user I want to bypass navigation. | AC-05 Given a fresh page, when I press Tab and Enter, then the skip link moves focus to main. |
| US-06 As a curious reader I want to understand Almas outside class. | AC-06 Given the interests area, when I read both entries, then I can describe a specific observation or listening habit. |
| US-07 As a visitor I want a contact and an explanation of privacy. | AC-07 Given the footer, when I inspect it, then I find the approved public contact and privacy note. |
| US-08 As a reviewer I want to try the real release. | AC-08 Given the submitted HTTPS URL, when I open it, then each language, navigation path and asset works on the host. |

## Prioritized backlog and iterations
1. Iteration 1, P0: public content inventory, agreed scope, sketches, diagrams, working three-language first version.
2. Iteration 2, P0: confirm personal wording, verify translations, keyboard access, mobile bounds, links, section continuity, assets, performance and security.
3. Iteration 2, P0 before submission: peer session, author verification, correct defects, deploy, retest, record final commit, release tag, URL and reflection.

## Supervision log
Requirements approval, design approval, prototype, quality and launch are five separate teacher checkpoints. No meeting or teacher approval has been reported. Enter the actual date, feedback and resulting change after each checkpoint.

After the core portfolio was complete, Almas requested an additional Japanese version. The same template and checks were used for all four languages.
