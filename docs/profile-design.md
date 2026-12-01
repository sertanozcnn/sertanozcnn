# Profile design

The profile uses original editorial artwork: warm amber, lavender and pale blue over charcoal, with the work moving from mobile to web to backend. The reference profile informed the use of local SVG assets; its artwork and layout were not copied. Existing profile copy is the source for skills and contact details. Selected repositories are public; private Ehliyet repositories are omitted because visitors cannot open them.

## Design verification

- Macrostructure: editorial introduction → product layers → public work → toolbox → contact.
- Vibe: editorial / product engineering; visual density 4/10.
- Motion: premium, cubic-bezier(.4,0,.2,1); one small 12-second float and one finite signal in the hero. Body copy stays static.
- Hero: two headline lines; separate mobile artwork at 600px prevents tiny desktop text.
- Bento density: not applicable; no card grid.
- Labels: descriptive; no decorative section numbers.
- Links: native GitHub anchors retain keyboard focus and platform contrast. No simulated buttons or interaction states inside SVG images.
- Copy: no invented metrics, testimonials or project outcomes.
- GSAP: not applicable; GitHub README does not run custom JavaScript.
- Reduced motion: SVG CSS disables hero animation. The optional third-party contribution snake is collapsed by default; its upstream animation does not expose a reduced-motion control.

## Maintenance

Run `python3 scripts/generate-profile.py` after editing artwork. The five committed SVGs have no external fonts, scripts, images or runtime service dependency. Schibsted Grotesk is preferred when installed; system fonts provide the fallback because GitHub image rendering cannot reliably load Google Fonts. CSS is embedded in the SVGs so GitHub can render self-contained images.

README uses native text for biography, project links and toolbox. Each artwork image has a descriptive alternative. The optional snake uses the existing `output` branch and a single scheduled workflow. Statistics services and visitor tracking badges were removed.

This is a GitHub profile repository, not the Varpex Astro application. It has no npm build, routes, SDKs or deployment pipeline. The Varpex working tree is untouched.

## Validation performed

- GitHub Markdown API rendered the README successfully.
- Local browser preview inspected in wide and narrow layouts; mobile SVG sources selected correctly. A 390px override reported 520px, so a true 390px device was not verified.
- Keyboard Tab moved from Portfolio to LinkedIn with a visible focus outline in the preview.
- All five SVG files parsed as XML; generation reproduced identical bytes (15,530 bytes total).
- Reduced-motion rules checked in source; runtime preference emulation was unavailable.
- `git diff --check` passed. npm format/build checks do not apply to this repository.
