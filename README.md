# Halden Roasters · Liquid menu

Open `index.html` directly in a browser. Keep `assets/` beside it. No server, build step, framework, CDN, or runtime dependency is required.

## Recording

- **T** plays one approximately 5.5-second sequence: flood, five link highlights, drain.
- **R** restores the original closed hero.
- **M** toggles synthesized sound. Sound starts disabled and requires a user gesture.
- Add `?record=1` to hide the sound control and hint and start the sequence after 1.5 seconds. Press M if you want sound in the recording.
- Desktop: hover or keyboard-focus a link for its preview. Touch: tap Roasts, Journal, or Visit once for its preview, then again to navigate.

The brand, address, and editorial destinations are fictional demo content. Navigation changes the local hero copy; this is not a shop or backend integration. The social link opens Instagram's homepage.

## Implementation

The inline `CONFIG` object controls material colours, springs, pixel budget, and noise. The WebGL signed-distance field smoothly joins a button source, a narrow connecting neck, an asymmetric moving body, and satellite drops. Finite-difference edge lighting produces the crema rim and inner shadow. The drain changes the body's shape rather than reversing a timeline. Springs use a fixed 120 Hz timestep; idle rendering stops.

Only the liquid surface uses a reduced rendering resolution, bounded by a 500,000-pixel budget and a maximum device pixel ratio of 2. Photographs and HTML text remain sharp at the browser's normal resolution. Lighting normals are evaluated only near the moving edge. A Canvas2D renderer takes over when WebGL is unavailable or its context is lost; `?fallback=1` exercises it deliberately. Reduced motion uses a short cross-fade.

The menu traps keyboard focus, supports Escape, returns focus to its button, and makes background controls inert. The close button moves inside the modal region while it is open. Rapid taps retain spring position and velocity. Hidden tabs stop animation and cancel the demo schedule.

## Assets and review

All five photographs were generated for this demo with the built-in image tool, visually inspected, and saved as optimized local JPEGs. Exact generation prompts are in `assets/PROMPTS.md`. Instrument Serif regular and italic are self-hosted WOFF2 files; their SIL Open Font License is included in `assets/fonts/OFL.txt`.

`qa/` contains mobile and desktop screenshots, the browser-check scripts, and the latest JSON report. QA scripts use Python Playwright only for development; they are not loaded by the demo. Run `python qa/verify.py` for interaction checks and `python qa/check.py` to refresh the six-state captures.

The visual refinement pass replaced the initial broad oval with a stretched neck and rolling lobes, enlarged and held touch previews, and replaced clipped focus outlines with a visible text underline. Additional fixes removed an angular shader seam and reduced high-DPR GPU cost. Browser measurements are environment-specific; a physical mid-range phone has not been tested.
