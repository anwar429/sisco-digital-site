# Sisco Digital website: experience upgrade (branch `experience-2027`)

Status on 30 Nov 2026: built and tested on a separate branch. **Not live.** `main` (the live site) is unchanged.

## 1. Audit of the site as it was (baseline)

Rating: **7.5 / 10**. Strong foundations, thin on interaction and proof.

| Area | Finding |
|---|---|
| Speed | Lighthouse (mobile, local server): Performance 100, Accessibility 98, Best practices 100, SEO 100. LCP 1.5 s, CLS 0. |
| Identity | Distinct and not template-like: forest/leaf/turmeric palette, search-bar motif, plain local copy. Worth keeping. |
| Hero | Clear headline and a working search simulator, but flat: one static gradient, no depth. |
| Services | A plain list of rows. Informative, not engaging. |
| Tools | One plan estimator on Pricing. No website cost estimator, no visual proof of design skill. |
| Portfolio | Honest (own businesses only), but nothing shows what a client design could look like. |
| Motion | Fade-in on scroll only. No page transitions, no pointer feedback. |
| Accessibility | Heading order skipped levels (menu and footer used h4). Pricing options overflowed at 320 px. |
| Mobile | Good. One overflow bug at 320 px on Pricing. |
| SEO | Titles, descriptions, canonical, schema, sitemap, llms.txt all present. Nothing to repair. |

## 2. Research (what was and was not done)

- **Checked today:** browser support for the platform features used. CSS scroll-driven animations became Baseline in October 2026 (Chrome, Safari, Firefox 159). Cross-document view transitions work in Chrome/Edge 126+ and Safari 18.2+; Firefox support is partial, so they are used as an enhancement only.
- **Trend reading (2026-27 round-ups):** fewer decorative effects, more "ownable" ones; kinetic type; light 3D; design tokens; accessibility and consent design treated as quality signals; mobile-first for Indian audiences; designing for AI search.
- **Not done:** I did not open and study each of the 22 listed sites one by one, and Firecrawl was out of credits. The effect library below is scored from my working knowledge of those libraries (Aceternity, Magic UI, React Bits, Motion Primitives, GSAP, Lenis and so on), not from a fresh crawl. Treat it as an informed shortlist, not a survey.

## 3. Three directions, and the choice

| Direction | Fit for Sisco Digital | Verdict |
|---|---|---|
| 1. Premium corporate technology | Matches buyers (clinic, school, shop owners) who want to trust a local firm. | **Base** |
| 2. Cinematic digital agency (WebGL, scroll-jacking) | Impressive, but slow on average Android phones and at odds with the plain-spoken brand. | Rejected |
| 3. Luxury futuristic minimalism | Restraint and glass depth suit the dark hero and tool panels. | **Accent** |

Chosen: direction 1 with selected touches of 3. No framework added; everything is CSS plus about 8 KB of plain JavaScript.

## 4. Design system additions (tokens in `src/experience.css`)

- Colour: existing Ink, Forest, Leaf, Turmeric, Paper, plus `--leaf-l` for glows on dark.
- Radius scale: 8 / 16 / 28 / 36 px. The "one soft corner" card shape is kept as the signature.
- Shadows: two levels (`--sh-1`, `--sh-2`), both forest-tinted.
- Glass: only on dark surfaces (`--glass`, `--glass-b`), never over text-heavy light sections.
- Motion: 0.18 s feedback, 0.4 s movement, 0.9 s entrances; one ease curve and one spring.
- Dark and light: dark slabs are for hero, the "how it works" sequence, tools and the final call to action. Everything else is light.

## 5. Motion rules

Five signature effects, each with a job:

1. **Aurora and pointer light in the hero**: depth and a memorable first screen. Static on phones.
2. **Spotlight bento cards**: feedback on which service you are pointing at.
3. **Scroll-linked depth** (progress line, hero stage, section scale): orientation while reading. Pure CSS.
4. **Page-to-page transitions**: the site feels like one product. CSS only.
5. **One shimmer on the primary button**: draws the eye to the single main action.

Rules: animate only transform and opacity; nothing blocks content; every effect is off under "reduce motion"; pointer effects are off on touch devices.

## 6. Effect and component library (52 evaluated)

Scores 1-5. V = visual quality, B = business value, C = cost to build, M = mobile fit, P = performance safety. **Used** = shipped on this branch.

| # | Effect | V | B | C | M | P | Decision |
|---|---|---|---|---|---|---|---|
| 1 | Animated mesh/aurora gradient (CSS) | 4 | 3 | 1 | 4 | 4 | **Used** (hero) |
| 2 | Cursor-following light | 4 | 2 | 1 | n/a | 5 | **Used** (hero, cards) |
| 3 | Spotlight cards | 4 | 3 | 1 | 3 | 5 | **Used** |
| 4 | Animated bento grid | 4 | 4 | 2 | 4 | 5 | **Used** (services) |
| 5 | Border beam | 4 | 2 | 1 | 4 | 4 | **Used** (one card only) |
| 6 | Shimmer button | 3 | 3 | 1 | 5 | 5 | **Used** (primary only) |
| 7 | Magnetic buttons | 3 | 2 | 1 | n/a | 5 | **Used** (desktop) |
| 8 | 3D card tilt | 4 | 2 | 1 | n/a | 5 | **Used** (hero simulator) |
| 9 | Split-line headline reveal | 4 | 3 | 1 | 5 | 5 | **Kept** (already there) |
| 10 | Staggered reveals | 3 | 3 | 1 | 5 | 5 | **Kept** |
| 11 | CSS scroll-driven animation | 4 | 3 | 1 | 5 | 5 | **Used** |
| 12 | Scroll progress line | 2 | 3 | 1 | 5 | 5 | **Used** |
| 13 | View Transitions (cross-page) | 4 | 3 | 1 | 5 | 5 | **Used** |
| 14 | Animated nav indicator | 3 | 3 | 1 | n/a | 5 | **Used** |
| 15 | Before/after comparison | 4 | 5 | 2 | 5 | 5 | **Used** |
| 16 | Browser-frame mockups | 4 | 4 | 2 | 5 | 5 | **Used** (gallery) |
| 17 | Hover-scroll inside mockup | 3 | 3 | 1 | 2 | 5 | **Used** (desktop) |
| 18 | Animated marquee | 3 | 2 | 1 | 5 | 5 | **Kept** (search ticker) |
| 19 | Multi-step wizard | 3 | 5 | 2 | 5 | 5 | **Used** (estimate) |
| 20 | Glassmorphism panels | 4 | 2 | 1 | 4 | 4 | **Used** (dark sections only) |
| 21 | Floating label chips | 3 | 2 | 1 | 2 | 5 | **Used** (desktop hero) |
| 22 | Filter chips | 2 | 4 | 1 | 5 | 5 | **Used** (gallery) |
| 23 | Kinetic/variable-font type | 4 | 2 | 2 | 4 | 4 | Later |
| 24 | Text morphing | 3 | 1 | 2 | 4 | 4 | No: decorative |
| 25 | Blur-to-focus text | 3 | 1 | 1 | 4 | 3 | No: blur is costly on phones |
| 26 | Mask image reveals | 4 | 2 | 2 | 4 | 4 | Later, when real photos exist |
| 27 | Parallax depth layers | 3 | 1 | 2 | 2 | 3 | No |
| 28 | Image distortion on hover (WebGL) | 5 | 1 | 4 | 1 | 2 | No |
| 29 | Horizontal scroll portfolio | 4 | 2 | 3 | 2 | 4 | No: hurts usability |
| 30 | Scroll-jacked storytelling | 5 | 2 | 4 | 2 | 3 | No |
| 31 | Lenis smooth scroll | 3 | 1 | 1 | 3 | 4 | No: native scrolling is better on phones |
| 32 | GSAP ScrollTrigger | 5 | 2 | 2 | 4 | 4 | Not needed: CSS now does this |
| 33 | Motion (library) | 4 | 2 | 2 | 4 | 4 | Not needed without React |
| 34 | Three.js hero object | 5 | 1 | 5 | 1 | 1 | No |
| 35 | WebGL shader background | 5 | 1 | 4 | 2 | 2 | No: CSS aurora gives most of the effect |
| 36 | Spline 3D scene | 5 | 1 | 3 | 1 | 1 | No |
| 37 | Rive interactive icons | 4 | 2 | 3 | 5 | 4 | Later (service icons) |
| 38 | Lottie illustrations | 3 | 2 | 2 | 4 | 3 | No: SVG and CSS suffice |
| 39 | SVG path drawing | 3 | 2 | 2 | 5 | 5 | Later (process page) |
| 40 | Particle system | 3 | 0 | 3 | 1 | 2 | No |
| 41 | Liquid glass/chrome | 5 | 1 | 4 | 2 | 2 | No |
| 42 | Ripple click feedback | 2 | 1 | 1 | 5 | 5 | No: adds little |
| 43 | Gradient border animation | 3 | 1 | 1 | 4 | 4 | Covered by the border beam |
| 44 | Expandable service cards | 3 | 3 | 2 | 5 | 5 | Later |
| 45 | Animated project timeline | 3 | 3 | 2 | 5 | 5 | Partly: estimate "what happens next" rail |
| 46 | Number count-up | 2 | 1 | 1 | 5 | 5 | No: we publish no statistics yet |
| 47 | Testimonial carousel | 2 | 4 | 1 | 5 | 5 | No: no real testimonials exist |
| 48 | Logo cloud | 2 | 4 | 1 | 5 | 5 | No: no client logos to show |
| 49 | Command palette search | 3 | 2 | 3 | 2 | 4 | No |
| 50 | Dark mode toggle | 3 | 1 | 3 | 5 | 5 | No |
| 51 | Intro loader | 3 | 0 | 1 | 2 | 1 | No: delays content |
| 52 | Custom cursor | 3 | 0 | 2 | n/a | 4 | No: hurts usability |

## 7. What was implemented

| Item | Where | Tested |
|---|---|---|
| Hero: aurora, grid, pointer light, glass frame and tilt on the simulator, channel chips, eyebrow line, "Estimate my website" button | Home | Yes |
| Services bento with spotlight and one border-beam card | Home | Yes |
| "See the difference" section: before/after slider plus three tool cards | Home | Yes |
| **Website estimate** wizard, 5 steps, prices read from the published price chart, sends to WhatsApp | `/estimate/` (new) | Yes: sums checked against the price list |
| **Design gallery**: 10 labelled demonstration concepts with industry filter, plus the before/after slider | `/design-gallery/` (new) | Yes |
| Header: "Get an estimate" link, pointer-following nav pill, reading progress line | All pages | Yes |
| Page-to-page transitions | All pages | Chrome only |
| Footer and mobile menu: links to the new pages | All pages | Yes |
| Fixes: heading order (menu, footer), Pricing overflow at 320 px | All pages | Yes |
| New analytics events: `estimate_step`, `estimate_complete` | Estimate | Fires to dataLayer; not yet marked as key events in GA |

Honesty rules kept: the gallery and the before/after are labelled as demonstrations, no client, testimonial, award or result is invented, and items without a published price show "Quoted" instead of a number.

## 8. Test results (measured, local server, 30 Nov 2026)

| Test | Before | After |
|---|---|---|
| Lighthouse Performance (mobile), Home | 100 | 98 |
| Lighthouse Accessibility, Home | 98 | 100 |
| Best practices / SEO, Home | 100 / 100 | 100 / 100 |
| LCP / CLS, Home | 1.5 s / 0 | 1.8 s / 0 |
| Estimate and Gallery pages | n/a | Performance 99, Accessibility 98 before the heading fixes (not re-run after) |
| Internal links | n/a | 4,759 checked, 0 broken |
| Layout at 320, 375, 390, 430, 768, 1024, 1440, 1920 px on 8 pages | 1 overflow (Pricing, 320) | 64 of 64 clean, no console errors |
| Reduced motion | n/a | Animations confirmed off |
| CSS + JS size | 30 KB + 9 KB | 50 KB + 17 KB (before compression) |

**Not verified:** real-device testing, Safari and Firefox, field Core Web Vitals (INP needs real users), a full WCAG 2.2 AA audit (only automated checks were run), and live-server speed. Lighthouse on a local server flatters network timings.

## 9. Changed files

- New: `src/experience.py`, `src/experience.css`, `src/experience.js`, `docs/EXPERIENCE-2027.md`
- Edited: `src/build.py` (hero, bento, tools section, header, menu, footer, asset bundling with a version tag)
- Regenerated: every `index.html`, `assets/site.css`, `assets/site.js`, `sitemap.xml`
- New pages: `/estimate/`, `/design-gallery/` (53 pages in the sitemap, up from 51)
- Dependencies added: none

## 10. Going live and rolling back

- **Go live:** merge `experience-2027` into `main`. Cloudflare publishes within a few minutes.
- **Roll back:** `git revert` the merge commit on `main`, or reset `main` to the tag `pre-experience-2027`. No database or settings are involved.

## 11. Not done, and the roadmap

| Item | Why not now | Next step |
|---|---|---|
| Live automated audit tool | Needs a server-side API key (PageSpeed) and a place to run it | Add a Cloudflare Worker endpoint; until then the audit stays a request form |
| Client project portal | Needs login, permissions and storage | Separate phase; the offline Command Centre already tracks projects |
| CRM integration for enquiries | Site has no backend; enquiries go to WhatsApp | Worker endpoint posting to the Command Centre or a sheet |
| Process page as an interactive timeline | Time | Reuse the rail from the estimate page with SVG path drawing |
| About page brand story | Needs your real story and photos | Short interview, then write |
| Real photography, WebP/AVIF | The site has no photos yet | Shoot the office and team; add responsive images |
| Self-hosted fonts | Small gain; fonts load from Google today | Subset and self-host both families |
| Industry pages for the other gallery concepts | Only write pages for services actually offered | Add as clients arrive |
| Safari, Firefox and real Android testing | No devices here | Test on the preview before merging |
