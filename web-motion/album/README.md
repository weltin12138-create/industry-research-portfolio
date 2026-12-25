# Homepage research album

The homepage uses a continuously centered, horizontally expanding version of the supplied
React Bits AccordionGallery (JS/CSS), with GSAP animation, perspective, parallax,
grayscale previews and localized report links from the static HTML. The images,
runtime bundle, and license notices ship with the website. No runtime CDN is required.

- The selected cover is at the center at rest. Three covers fit narrower views and five
  fit wider views. An offscreen buffer on either side supports continuous navigation
  around the ring. Cards retain identity between turns, including the last-to-first turn.
- Edge arrows, left/right keys on the current image, touch swipes and intentional
  horizontal wheel gestures change the current cover. Normal vertical scrolling is native.
  Click a side preview to center it; click the active cover to read that report.
- Hover gently magnifies the image without shifting the carousel beneath the pointer.
  Autoplay advances every five seconds while visible; hover and keyboard focus pause it.
  The play/pause control remains available. Reduced motion disables autoplay initially
  and uses instant changes. The original static image/link remains if scripts fail.
- Theme colors and the real localized cover links come from the existing portfolio.
