# Trinity Buildmart — Website

Complete, SEO-optimized, animated multi-page website for **Trinity Buildmart** (Palarivattom, Ernakulam, Kerala).

## Local Preview
1. Unzip `trinity-build-mart-website.zip`.
2. Run `npx serve main-site` and open the address it prints. Page links use clean URLs (`/about`, not `about.html`), so opening the HTML file directly shows the homepage but its links will not work.

## Homepage Hero Film
The homepage hero plays four 6.4-second, 60 fps loops, one per material in the hero card: VOX SPC & ceilings, Quick-Step laminate, wood/WPC decking and Saint-Gobain glass. Each clip cross-fades into the next.
- Files: `main-site/assets/media/hero/hero-<n>-<name>-{2160,1080}.{webm,mp4}` plus `hero-<n>-<name>-poster.jpg`.
- Screens 1280px and wider get the 3840×2160 versions. Smaller screens get 1920×1080. Browsers that support it play the WebM (VP9) file, and the rest play the MP4 (H.264).
- Only the first clip loads with the page. Each later clip starts buffering while the one before it plays.
- The film follows the hero card (use its left and right arrows). While the card timer is paused because the pointer is over the hero, it keeps cycling on its own. While the pointer rests on the card, it loops that material.
- Reduced-motion and Save-Data visitors see the posters instead of video. Playback pauses when the hero is scrolled out of view.
- Footage is from Pexels (Pexels License, free for commercial use, no credit required). Clip 1 is by Alef Morais. Clips 2–4 are by "Abdullah | 4K".
- To swap a clip, keep the same file names, or update both `index.html` and the poster path in `styles.css` (`.hero-fallback-bg`).

## SEO
- Canonicals, the sitemap and internal links use clean URLs, because the live host redirects `.html` addresses to them.
- Each page has one JSON-LD block in `<head>`. Its FAQ answers must match the visible FAQ on the page: edit both together, and `llms.txt` too.
- When a page changes, update its `lastmod` in `sitemap.xml` and `dateModified` in its JSON-LD.
