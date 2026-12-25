# Weltin Research · motion islands

Two homepages share a locally bundled React layer. Report URLs, native summary disclosures, report text, PDF files, metrics/privacy controls, and the static document hierarchy remain independent of JavaScript. No production CDN, sample images, or API keys. Components are enhancements of existing static markup, not a new router.

**Build from the repository root:** `npm ci` then `npm run build:motion`. Node 24 was used for the checked-in build. Both bilingual homepage HTML files reference the same committed JS/CSS under `docs/assets/`; end users and static hosts do not install packages. The existing `npm run build` command still builds report documents, not website animation. The site generator may be run separately. For a standalone hostname use `python scripts/prepare_static.py --site-url https://your-domain.example/ --out <new-empty-path>`; this bundles local documents too.

| Feature | Implementation |
| --- | --- |
| Theme-aware hero | Supplied ParticleRays and TechText, composed over the two existing background photos; bilingual semantic title remains in the HTML. Requested green–coral rays and pointer-only title reveal, with device/reduced-motion fallbacks. |
| Album | Supplied AccordionGallery. Responsive horizontal cover panels use actual bilingual study titles, local photos and report links. Start at index 2; hover/touch/keyboard selection, 0.65s panel transition, cyclic arrows and user-pausable five-second progression. |
| Report covers | Official React Bits FlipCard registry JSX/CSS, with accessible flips and study summaries. The surrounding article listing stays flat. Y-axis, click/drag, tilt up to 12°, glare 0.22, scale 1.03, perspective 1100, spring 170/20, radius 22; dimensions follow the existing responsive grid rather than hard-coding a fixed 300 × 400 card. |
| Stats | Opening the reverse face deliberately can count as a summary view if the text is visible for the reading threshold. No read on render; respects existing privacy and backend settings. |

**Sources and notices.** React Bits: https://reactbits.dev/ and https://github.com/DavidHDev/react-bits . For FlipCard, use https://github.com/DavidHDev/react-bits/blob/main/public/r/FlipCard-JS-CSS.json ; the snippet's undefined registry placeholder is not used. ParticleRays, TechText and AccordionGallery were supplied for this integration. Components have site-specific accessibility, responsive, theme and performance adaptations. See REACT-BITS-LICENSE.txt, GSAP-LICENSE.txt and generated docs/assets/research-motion.NOTICES.txt for separate third-party terms; this site does **not** relicense or offer these components as a standalone library. Package integrity and exact versions are recorded in package-lock.json.

**Performance fallback.** Known software WebGL renderers skip the ray shader before it is compiled. Unknown devices may also revert to the matching static artwork after several very slow visible frames. This affects only the decorative light rays; semantic heading, gallery and report actions remain usable. No renderer names are logged or sent to a server.

**Daylight palette.** Light mode uses cobalt-blue shafts (#4A64BE), warm copper particles (#B8623B), a theme-specific 0.93 layer opacity and a pale blue-grey wash over the untouched original photograph. Dark mode retains #10b989 / #ff9270 and its original exposure. The blue-grey wash also applies when decorative WebGL is unavailable.

**Pointer-only heading.** The semantic H1 is unchanged. The decorative TechText title paints its complete glyphs immediately, never types or sweeps unattended, and never leaps on click. The corresponding glyph eases into its dashed outline only when pointed at, then settles back to the exact original raster; a touch releases it on lift/cancel. Reduce-motion, print and no-JavaScript use the static semantic heading. On small light-mode screens the ray mask protects the copy while preserving full-strength beams in the album region.
