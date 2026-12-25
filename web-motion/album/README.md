# Homepage research album

The horizontally expanding cover strip is based on the supplied React Bits
AccordionGallery (JavaScript/plain CSS). It retains the original GSAP flex,
tilt, parallax, grayscale and caption animations. index.jsx supplies actual
localized cover images and report links from the static HTML. There are no
demo images, webfonts, online API calls, or runtime CDN dependencies here.
Retain the third-party license notices included with the site distribution.

Import mountAlbum from this module as a named export; call it on a home page
after the static markup exists. Do not start the site's superseded album.js
carousel on the same section. The static first link remains if scripts fail
before mount. The function returns a cleanup function that restores the
original HTML nodes.

- Initial selection: third report (index 2). Expansion: 52%; hover trigger;
  650 ms, 19 px corners, black overlay on photographic covers in either theme.
- Up to five panels on wider album containers; three under 510 px. It remains
  horizontal on mobile. Previous/next wraps across every source report.
- Playback: 5 s when visible, paused while reviewing a cover via mouse or
  keyboard. The toolbar toggles autoplay. Reduced-motion disables autoplay
  initially and uses immediate transitions; explicit Play is still available.
- Touch: tap a collapsed cover to expand; tap the selected cover to open its
  localized report. Horizontal swipes change selection; vertical scroll remains
  native. Desktop anchors, keyboard arrows/Tab/Enter and normal modifier-click
  navigation stay available.
- Album colors follow site CSS theme tokens. Cover labels retain high-contrast
  white against a darkened photo independent of the surrounding theme.

