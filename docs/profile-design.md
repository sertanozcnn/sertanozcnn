# Profile design

Original charcoal, amber and lavender artwork gives the profile an editorial product-engineering direction. The reference inspired self-contained SVG artwork, not copied compositions. The owner’s name, real GitHub avatar and portfolio address lead the profile; native text provides the biography and portfolio destination.

## Visual system

- Original hero with moving UI tiles, React/Python/TypeScript badges, a flowing thread and a breathing light line. Premium easing: cubic-bezier(.4,0,.2,1), 7/9/12-second loops. Body copy remains static.
- Responsive hero, product-layer panel, 16-logo toolbox and public statistics have separate mobile compositions at 600px.
- Portfolio, LinkedIn, GitHub and Email share one row of equally sized icon links; the destination is sertanozcan.dev. Social links appear once at the top.
- `assets/avatar.png` is the owner’s actual GitHub profile mark. The portfolio exposes a default Vite favicon, so that unrelated icon was not reused.
- Icon source, original grid rules and license are documented in [assets/icons/README.md](../assets/icons/README.md). Devicon marks are embedded locally; external runtime icon services are unnecessary.
- No invented metrics, proficiency percentages, endorsements or private repository links.

## Motion and accessibility

`prefers-reduced-motion` disables all custom SVG movement. Contribution snake is visible by default, with static light/dark sources selected first for reduced motion. Static variants preserve upstream colors and disable all CSS/SMIL motion. Images have descriptive alternatives; core links remain native GitHub links. SVG image links cannot expose hover effects inside their image document, so they do not pretend to offer such behavior.

## Generation and daily activity

- `python3 scripts/generate-profile.py` reproduces 11 committed original SVG assets from source and local brand marks.
- `python3 scripts/generate-activity.py` reads the public GitHub REST user/repository endpoints and creates desktop/mobile statistics in `dist/`. Counts are public repositories, followers and stars on owned non-fork repositories; UTC update timestamp is displayed. No token, private contribution claims or visitor tracking.
- `python3 scripts/create-static-snake.py` derives static light/dark variants from the upstream generated files in `dist/`.
- `.github/workflows/snake.yml` runs daily, manually or when generation scripts/workflow change. It generates the snake, static alternatives and statistics, then publishes all six files to the existing `output` branch. Failed generation leaves the previously published output intact.
- `dist/` is ignored. No npm dependencies or SDKs were added. This profile repo has no Astro/npm build; Varpex files are untouched.

## Validation

GitHub Markdown API render passed. Browser preview loaded all images with no horizontal overflow in regular and narrow layouts; mobile sources and two-column social links selected correctly. A 390px viewport request reports 520px in this browser, so true 390px device testing remains unverified. Wide layout and keyboard focus were checked during the original design; this pass inspected the new mobile and regular layouts. Browser computed styles confirm 7/9/12-second hero animations and `animation: none` for static contribution cells. OS reduced-motion emulation was unavailable; media rules and source ordering were inspected. XML parsing and deterministic generation are checked before commit. Live workflow and published assets are checked after push.

## Portfolio address and repository layout update

The owner corrected the canonical portfolio address to `https://sertanozcan.dev`. README destinations, alternative text and both hero variants now use that domain. The portfolio destination remains visible in the hero and biography. Repeated footer links were removed; the project area is an explicit 2×2 layout with shorter cards.

This update passed GitHub Markdown rendering, SVG XML parsing, domain replacement and duplicate-social-link checks. Browser preview showed two equal project columns without overflow in regular and narrow (reported 520px) layouts.

The portfolio link now uses the same 210×64 SVG canvas and 180px README display width as the other social links. The oversized standalone band was removed at the owner’s request.

## Repository section removed

At the owner’s request, Selected repositories was removed entirely from README. The four unused project SVGs and their generation code were also removed. The top GitHub link still opens the repository list. Earlier layout-validation notes describe the previous design.

An extra HTML line break separates the hero from the top social links, providing more breathing room without changing link sizes.

## Schibsted Grotesk

All original SVG labels and generated activity labels now use real Schibsted Grotesk outlines, including small captions. `scripts/profile_typography.py` converts characters from the licensed variable font at each requested weight into SVG paths. Native README paragraphs remain GitHub text. Titles, descriptions, image alternatives and path labels preserve the readable wording for accessibility.

Install build dependencies with `python3 -m pip install -r scripts/requirements.txt` before running the two generation scripts. FontTools is a build-time dependency only. The unmodified font and its OFL license live in `assets/fonts/`; no visitor font request or client script is required. Brand marks retain their original artwork. Desktop/mobile heroes, social card and mobile toolbox were inspected in the browser; XML checks confirm that profile and activity SVGs no longer contain font-dependent text nodes.

## CV-aligned profile language

The biography now follows the owner-supplied CV: web applications, backend services, CMS/management interfaces, REST APIs, Odoo ERP integrations, automation and delivery. Spring Boot and the mobile-first wording were removed. The hero illustration now uses a server panel rather than a phone; the skills panel is Web / Backend / ERP. Toolbox marks were aligned with the CV by replacing Spring, Kotlin, Go and Firebase with Node.js, Express, MySQL and Linux.

Four Schibsted Grotesk SVG heading images live inside native H1/H2/H3 elements with descriptive alternatives. Body paragraphs remain native, selectable text. No CV PDF, references, personal phone numbers or employment dates were copied into the repository. Only the requested professional summary informed public copy.

Generation now produces 15 original SVGs. XML and GitHub Markdown rendering passed; desktop and narrow preview were inspected without horizontal overflow. The narrow viewport still reports 520px for a 390px request, so true 390px device testing remains unverified.

## Compact, borderless headings

The owner requested Varpex-style typography. Live custom-software and AI automation pages were inspected: Schibsted Grotesk 600, tight tracking and unframed headings. Profile headings now use transparent 360×40 canvases, 27px text (24px for the longer contribution heading), -1px tracking, and no visible rectangles, border or left accent. H1/H2/H3 semantics remain. Web / Backend / ERP labels in the product-layer panel use weight 600 instead of 500.

The introduction is now titled “Software, connected.” and mentions AI-assisted content generation and product-data automation, consistent with the owner's CV project description. Hero copy uses software, integrations, AI and automation. This is positioning and copy, not a claim of training models or operating an unverified agent platform.

## About me and corrected skill grouping

The introduction heading is now simply “About me”. Section SVGs use the semantic `section-*` filenames so the old cached `heading-intro.svg` is no longer requested. These headings have only a faint left-to-right gradient wash, no stroke, accent bar or visible frame. The skill panel also starts its gradient on the left and no longer has vertical dividers. Its bold headings are Frontend, Backend and ERP: React Native is in Frontend, Docker is grouped with backend delivery, and ERP contains Odoo, Python, QWeb, custom modules and integrations. Desktop preview and Markdown render were checked.

## Explicit One product skill card update

The skill card itself now lists three rows per category: Frontend (Next.js, React, React Native, TypeScript, JavaScript, Tailwind CSS, responsive UI), Backend (Node.js, NestJS, Express.js, Python, Java, REST API, PostgreSQL, MySQL, Prisma), ERP (Odoo 18, Python, QWeb, custom modules, integrations, automation, XML). Docker is absent from this card. `expertise.svg` and `expertise-mobile.svg` replace the old `layers` paths to avoid requesting cached old artwork. Both desktop/mobile SVG compositions were visually checked and label assertions passed.
