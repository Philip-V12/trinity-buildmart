# Trinity BuildMart — Multi-Page & Multi-Subdomain Website

Complete, SEO-optimized, animated multi-page website + 4 standalone subdomain portals for **Trinity BuildMart** (Palarivattom, Ernakulam, Kerala).

## Local Preview
1. Unzip `trinity-build-mart-website.zip`.
2. Open `main-site/index.html` directly in Chrome, Edge, or Safari.
3. Open any subdomain folder under `subdomains/<subdomain>/index.html` to preview each standalone portal.

## Homepage Hero Film
The homepage hero plays four 6.4-second, 60 fps loops, one per material in the hero card: VOX SPC & ceilings, Quick-Step laminate, wood/WPC decking and Saint-Gobain glass. Each clip cross-fades into the next.
- Files: `main-site/assets/media/hero/hero-<n>-<name>-{2160,1080}.{webm,mp4}` plus `hero-<n>-<name>-poster.jpg`.
- Screens 1280px and wider get the 3840×2160 versions. Smaller screens get 1920×1080. Browsers that support it play the WebM (VP9) file, and the rest play the MP4 (H.264).
- Only the first clip loads with the page. Each later clip starts buffering while the one before it plays.
- The film follows the hero card (use its left and right arrows). While the card timer is paused because the pointer is over the hero, it keeps cycling on its own. While the pointer rests on the card, it loops that material.
- Reduced-motion and Save-Data visitors see the posters instead of video. Playback pauses when the hero is scrolled out of view.
- Footage is from Pexels (Pexels License, free for commercial use, no credit required). Clip 1 is by Alef Morais. Clips 2–4 are by "Abdullah | 4K".
- To swap a clip, keep the same file names, or update both `index.html` and the poster path in `styles.css` (`.hero-fallback-bg`).
