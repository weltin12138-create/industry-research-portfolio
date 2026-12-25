# Report cover motion

The source `FlipCard.jsx` and `FlipCard.css` is the official React Bits JS–CSS registry item, copied verbatim. Do not relicense these files under the portfolio's general license. See [the upstream license](./LICENSE.react-bits.txt) (MIT with Commons Clause) and the site's third-party notices.

- [Component documentation](https://reactbits.dev/micro/flip-card) · [registry discovery](https://reactbits.dev/llms.txt)
- Correct shadcn item: `@react-bits/FlipCard-JS-CSS`. Verified by installing via `npx shadcn@latest add @react-bits/FlipCard-JS-CSS --yes` in a separate test project. The placeholder `undefined-JS-CSS.json` is not the component.
- [Canonical registry JSON pinned to source commit](https://raw.githubusercontent.com/DavidHDev/react-bits/2d616b2e0428225537d51d1ddaae00fa7f50b050/public/r/FlipCard-JS-CSS.json); SHA-256 `8271ad3033aed830fdc4ffc3d31493f6ffb00ef890e31dd98ba0042fae068e1f`.
- Source JSX SHA-256 `02f6ad336e79d8c9fb7f6041b6af5071f3777bcea51297ce4235c3dd31afc5e1`; CSS `81f6125efc1949e552aeac6bd854feb355d189d13560bdb46f6dac1e62495370`.
- The registry declares `motion@^12.23.12`; the website uses the root dependency lockfile. Runtime is bundled locally, with no third-party calls on page load.
- Integration: one cover per real research article; click, tap, horizontal drag or Enter/Space turns the cover. Escape returns focus to the cover. A direct reading link remains outside the button. Summary text and cover information come from the native report index; native document links and disclosures remain when JavaScript is unavailable.
- The requested 300 × 400 base dimensions are fluid on the site's existing responsive media area. The 22 px radius and all requested motion settings are preserved (Y axis, proportional drag, 12° tilt, 0.22 glare, 1.03 hover scale, 1100 perspective, spring 170/20, 0.45 black shadow). The dark face uses #1c1c1e / #f5f5f5, with a paper-toned counterpart in light mode. Reduced motion switches faces without spatial movement.
- Analytics contract: a deliberate state change dispatches `weltin:flip` on the article; the visibility/dwell filter and counting logic belong to the site's independent engagement module. Rendering or simply scrolling past a card emits no view.
